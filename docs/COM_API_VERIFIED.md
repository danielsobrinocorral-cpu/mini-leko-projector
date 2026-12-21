# Solid Edge COM API — Verified Protocol Specification *(Archived / Optional Reference)*

> **Status (2026-12-13): Archived / Not Used for 3D Solid Generation.**
> This project now generates all parametric 3D B-Rep solids using Google's Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d` / `CadQuery` on OpenCASCADE) and exports clean **`.step`** files (plus `.stl` / `.3mf` for 3D printing). Any post-generation tweaks in **Solid Edge** are performed manually by the user from those `.step` files. This document is preserved strictly as an optional reference (e.g., if automated Solid Edge Draft/PDF export is ever desired later).

Forensic extraction of verified Solid Edge COM behaviors, signatures, units, and failure modes observed in this repository plus live read-only probes in Solid Edge v226.00.01.04.

---

## 1. Cross-PC COM Connection & Messaging Architecture

### 1.1 Discovery, Attach, and Launch Sequence
- **COM ProgID:** `"SolidEdge.Application"` (out-of-process local server: `Edge.exe /automation -Embedding`).
- **Attach-first, launch-fallback pattern:**
  1. Call `win32com.client.GetActiveObject("SolidEdge.Application")` to attach to an existing instance registered in the Windows Running Object Table (ROT).
  2. If no ROT-registered instance is available (`pywintypes.com_error` `-2147221021` / `MK_E_UNAVAILABLE`), fall back to `win32com.client.Dispatch("SolidEdge.Application")`, which launches a fresh hidden `Edge.exe /automation -Embedding` via `CoCreateInstance`.
- **Cold-start latency:** Launching via `Dispatch` takes ~15–35 seconds before the first COM call returns. Freshly launched instance starts with `Visible == False`.
- **Process / Elevation / Sandbox constraints:**
  - COM client and `Edge.exe` must run in the same user session and integrity level. Launching from a restricted sandbox fails at `CoCreateInstance` with `E_ACCESSDENIED` (`-2147024891`).
  - Multiple `Edge.exe` processes can coexist simultaneously. `GetActiveObject` attaches to at most one ROT-registered instance.

### 1.2 `pywin32` Binding (Early vs. Late Binding)
- **Mandatory Late-Binding Guard:**
  ```python
  import win32com.client
  import win32com.client.gencache

  win32com.client.gencache.GetClassForCLSID = lambda *_args, **_kwargs: None
  ```
- Neutralizes IID `{61F55454-5269-11CE-9CFE-08003637FB01}` collision between `Part.SketchDrawingViews` and `Draft.DrawingViews` without mutating `%TEMP%\gen_py`.

### 1.3 Threading & RPC Resilience
- **Worker-thread COM initialization (`pythoncom.CoInitialize` / `CoUninitialize`):** **Verified.** Background worker thread calling `CoInitialize()` → `GetActiveObject("SolidEdge.Application")` / `Dispatch(...)` → `CoUninitialize()` succeeds cleanly (`app.Version == '226.00.01.04'`).
- **RPC retry wrapper:** Wrap transient COM calls with bounded retry on `RPC_E_CALL_REJECTED` (`-2147418111` / `0x80010001`) and `RPC_E_SERVERCALL_RETRYLATER` (`-2147417846` / `0x8001010A`).

---

## 2. Headless & Non-Intrusive Behavior

### 2.1 Verified Application Flags
| Property | Verified Setting | Effect | Restore on Exit |
|---|---|---|---|
| `app.DisplayAlerts` | `False` | Suppresses modal prompts/alerts during `Open`, `SaveAs`, `Close` | `True` (always) |
| `app.ScreenUpdating` | `False` (in `try/except`) | Suppresses viewport redraws during batch COM mutations | Previous boolean value (when attached) |
| `app.Visible` | `False` (**only when freshly launched**) | Keeps automation-launched `Edge.exe` invisible; zero focus theft (`GetForegroundWindow()` unchanged) | Previous boolean value (when attached) |
| `app.Interactive` | `False` (**only when freshly launched**) | **Verified.** Disables UI interactivity during headless batch; restore `True` on exit | `True` |
| `app.DelayCompute` | `True` / `False` | **Verified.** Delays recompute if needed; restore `False` | `False` |

### 2.2 Already-Open vs. Closed Solid Edge Quirks
- **When freshly launched (`Dispatch`):**
  - Always wrap execution in `try/finally`.
  - On teardown: iterate `app.Documents` backwards (`Count` down to `1`) and call `Item(idx).Close(False)`, call `gc.collect()` **before** `app.Quit()`, clear `app = None`, `gc.collect()`.
- **When attached to an existing instance (`GetActiveObject`):**
  - Do **not** call `app.Quit()` and do **not** close unrelated user documents (track only documents opened/created by this script).
  - Save `bool(app.Visible)`, `bool(app.ScreenUpdating)`, `bool(app.Interactive)`; do not set `Visible = False` on a user's visible GUI window; restore saved values on exit.

---

## 3. Verified Solid Edge COM API Table

> **Global Unit & Indexing Conventions (Verified):**
> - All COM collection indices (`.Item(i)`) are **1-based** (`1..Count`).
> - All internal linear coordinates, lengths, diameters, radii, text sizes, widths, and offsets are in **meters** (`mm / 1000.0`).
> - All internal angles (`SetRotationAngle`, angular `Dimension.Value`, radial/diameter `TrackDistance`) are in **radians**.
> - Colors are `int` RGB/BGR values (`0x000000` = black).

### 3.1 Documents, Templates, Foreign CAD Conversion & Export

| Object / Path | Member / Signature | Units / Types | Status / Notes |
|---|---|---|---|
| `app.Documents` | `.Add("SolidEdge.DraftDocument")` | `str` ProgID | **Verified.** Opens default machine Draft template (`ISO (mm)` dim style). |
| `app.Documents` | `.Add("SolidEdge.PartDocument")` | `str` ProgID | **Verified.** Creates blank part (used as cross-PC template for `.step`/`.x_t`). |
| `app.Documents` | `.Open(full_path)` | `str` absolute path | **Verified** on `.par`, `.psm`, `.dft`. Acquires lock until `.Close(False)`. |
| `app.Documents` | `.OpenWithTemplate(src_path, blank_par_tpl)` | `str`, `str` | **Verified.** Silently converts `.step`/`.stp`/`.x_t`/`.x_b` into a Solid Edge PartDocument using a blank `.par` saved via `Add("SolidEdge.PartDocument")`. Then `.SaveAs(tmp_par)` + `.Close(False)`. |
| `app.Documents` | `.Count`, `.Item(idx)` | 1-based `int` | **Verified.** |
| `Document` (`dft`/`par`) | `.Name`, `.Close(save_bool)` | `bool` (`False` = discard) | **Verified.** |
| `DraftDocument` | `.SaveAs(path)` | `str` (`.dft` or `.pdf`) | **Verified** headlessly (`Visible=False`). PDF exports exact A4 Portrait vector sheet (`209.90 × 297.04 mm`). |
| Raster PNG export | `pymupdf` (`fitz`) on exported `.pdf` | DPI `200` → `1653×2339 px` | **Verified.** Deterministic headless high-res PNG rendering directly from Solid Edge vector PDF. |
| `app` | `.Quit()`, `.Version` | — | **Verified.** |

### 3.2 Sheet Setup & A4 Portrait Sizing

| Object / Path | Member / Signature | Units / Types | Status / Notes |
|---|---|---|---|
| `DraftDocument` | `.ActiveSheet`, `.Sheets.Item(1)` | 1-based `int` | **Verified.** |
| `Sheet` | `.BackgroundVisible = False` | `bool` | **Verified.** Hides background sheet/border. |
| `Sheet.SheetSetup` | `.SheetWidth`, `.SheetHeight` | **meters** (`0.210`, `0.297` for A4 portrait) | **Verified.** |
| `Sheet.SheetSetup` | `.SheetSizeOption` | `int` (read verified = `28`) | **Verified** (prefer explicit `SheetWidth`/`SheetHeight`). |

### 3.3 Model Links, Orthographic Views, Projection Standard & Section Cuts

| Object / Path | Member / Signature | Units / Types | Status / Notes |
|---|---|---|---|
| `DraftDocument.ModelLinks` | `.Add(par_path)` | `str` absolute path → `ModelLink` | **Verified.** Must re-add if all views using it are deleted. |
| `Sheet.DrawingViews` | `.AddPartView(link, orient_enum, scale, x, y, view_type_enum)` | `scale`: float; `x, y`: **meters**; `sePartDesignedView = 1` | **Verified (live basis vectors):** `1=Top` (`+X→+u,+Y→+v`), `2=Right` (`+Y→+u,+Z→+v`), `3=Left` (`+Y→-u,+Z→+v`), `4=Front` (`+X→+u,+Z→+v`), `5=Bottom` (`+X→-u,+Y→+v`), `6=Back` (`+X→-u,+Z→+v`), `7..10=Top Isometrics` (`8` = Front-Right-Top iso: `+X→(0.707,0.408), +Y→(-0.707,0.408), +Z→(0,0.816)`), `11..12=Bottom Isometrics`. |
| `Sheet.DrawingViews` | `.AddByFold(parent_view, fold_dir_enum, x, y)` | `x, y`: **meters** | **Verified First-Angle (European) from Front (`4`):** `1=igFoldUp` → Bottom (`+X→+u,+Y→-v`, above front); `2=igFoldDown` → Top (`+X→+u,+Y→+v`, below front); `3=igFoldRight` → Left (`+Y→-u,+Z→+v`, right of front); `4=igFoldLeft` → Right (`+Y→+u,+Z→+v`, left of front). |
| `Sheet.DrawingViews` | `.AddByAuxiliaryFold(parent_view, x1, y1, x2, y2, x3, y3)` | **meters** | **Verified.** Creates auxiliary view folded across line `(x1,y1)-(x2,y2)` toward `(x3,y3)`. |
| `Sheet.DrawingViews` | `.AddDetailView(parent_view, cx, cy, r, ox, oy, scale, display_env)` | **meters**, float, `bool` | **Verified.** Note: initial `ScaleFactor` and origin may differ from positional args; explicitly set `vd.ScaleFactor = target_scale`, `vd.ForceUpdate()`, then align via `vd.SetOrigin(...)` using `vd.Range()` delta so clipped circular patch centers on `(ox, oy)`. `vd.GetReferenceToGraphicMember(...)` + `AddRadius`/`AddDistanceBetweenObjects` verified (`12E` `R 0.250`). |
| `DraftDocument.SelectSet` / `DrawingViews` | `dft.SelectSet.RemoveAll()`, `.Add(view)`, `ws.DrawingViews.Unalign()` | `DrawingView` | **Verified.** Breaks orthographic/section view alignment. |
| `DrawingView` | `.Defaults_ShowHiddenEdges`, `.Defaults_ShowEdgesHiddenByOtherParts`, `.Defaults_ShowTangentEdges` | `bool` | **Verified.** |
| `DrawingView.ModelMembers` | `.Count`, `.Item(i)` → `.ShowHiddenEdges`, `.ShowEdgesHiddenByOtherParts`, `.ShowTangentEdges` | 1-based `int`, `bool` | **Verified.** |
| `DrawingView` | `.ForceUpdate()`, `.Update()`, `.Delete()` | — | **Verified.** |
| `DrawingView` | `.ScaleFactor` (get & set) | float | **Verified** (both read and write). |
| `DrawingView` | `.GetOrigin()` → `(ox, oy)`; `.SetOrigin(ox, oy)` | sheet **meters** | **Verified** (works on standard and section views). |
| `DrawingView` | `.SetRotationAngle(rad)` | **radians** | **Verified.** |
| `DrawingView` | `.Range()` → `(xmin, ymin, xmax, ymax)` | sheet **meters** | **Verified.** Includes captions/annotations (not tight geometry). |
| `DrawingView` | `.ModelToView(x, y, z)` → `(vx, vy)` | model/view **meters** | **Verified.** |
| `DrawingView` | `.ViewToSheet(vx, vy)` → `(sx, sy)` | view → sheet **meters** | **Verified.** |
| `DrawingView` | `.GetReferenceToGraphicMember(dv_obj)` | `DV*2d` → `Reference` | **Verified.** Required by `ws.Dimensions.Add*`. |
| `DrawingView` | `.HatchRibsInSectionViews`, `.CaptionDefinitionTextPrimary`, `.PrimaryCaptionFont`, `.PrimaryCaptionTextSize`, `.PrimaryCaptionColor`, `.DisplayCaption`, `.DisplayCaptionPrimary`, `.CaptionDefinitionTextSecondary`, `.SecondaryCaptionFont`, `.SecondaryCaptionTextSize`, `.SecondaryCaptionColor`, `.DisplayCaptionSecondary`, `.DisplayRotationAngle`, `.SetCaptionPosition(x, y)` | sizes/coords in **meters** | **Verified.** Secondary caption (`ROT. XX,X°`) with `DisplayRotationAngle = False` verified on `VIEW B` (`1-1.par`). |
| `DrawingView.Annotation` | `.TextFont`, `.TextHeight`, `.TextColor`, `.DisplayCaption`, `.Range()` | height/range in **meters** | **Verified** on `AddByAuxiliaryFold` viewing-direction arrow & label (`VIEW B`, `1-1.par`). |
| `DrawingView.CuttingPlanes` | `.Add()` → `cp` | — | **Verified.** |
| `CuttingPlane` | `cp.Profile.BeginEdit()`, `cp.Profile.Lines2d.AddBy2Points(x1, y1, x2, y2)`, `cp.Profile.EndEdit()` | sheet **meters** | **Verified** for BOTH single straight cuts (horizontal on Top OR vertical `X=0` on uncut Front → First-Angle Left section `(0,-1,0)/(0,0,1)` with `ViewSide=2`) AND multi-segment stepped Offset Cuts (3 connected `AddBy2Points` segments verified on `2C`, requires `Unalign()` + `SetOrigin()`). |
| `CuttingPlane` | Deleting parent view after `Unalign()` | — | **Dead-End Verified:** Deleting parent view (`vt.Delete()`) cascades and deletes its dependent section view even after `Unalign()` (`Remaining DrawingViews.Count = 0`). Keep parent view on sheet. |
| `CuttingPlane` | `cp.ViewSide` (`igLeftProfileSide = 1`, `igRightProfileSide = 2`), `cp.Caption`, `cp.DisplayCaption`, `cp.CaptionDefinitionText`, `cp.TextFont`, `cp.TextHeight` (**m**), `cp.TextColor` | enums `int`, height **meters** | **Verified.** |
| `CuttingPlane` | `cp.CreateView(1)` (`seDraftSectionViewTypeStandard = 1`) | → `DrawingView` | **Verified.** Exposes internal bore/pocket edges as visible `DVLines2d` directly dimensionable via `AddDistanceBetweenObjects`. |
| `DrawingView.BrokenOutSectionProfiles` | `.Add(target_view)` → `bos`; `bos.Profile.BeginEdit()`, `bos.Profile.Lines2d.AddBy2Points(...)`, `bos.Profile.EndEdit()`, `bos.Depth = depth_m`, `bos.DepthPlaneOffset`, `target_view.ForceUpdate()` | sheet **meters**; `Depth` in **meters** (measured from frontmost silhouette into the part, e.g., `D/2` for revolved symmetry plane) | **Verified** on `12E.par` (`vf.BrokenOutSectionProfiles.Add(vf)`, right-half rectangle `[cx, xmax+2mm] × [ymin-2mm, ymax+2mm]`, `bos.Depth = 0.00415` → `vf.IsCut == True`, `DVLines2d = 26`, `DVArcs2d = 3`). **Enables true 1-view 1/4 (quarter) cuts** without any parent Top view (bypassing `CuttingPlane`'s parent-delete dead end) and 1/4 cuts on almost-revolved parts (`13E_creo`, `14E_creo`, `16E`). Explicitly set `vf.Defaults_ShowHiddenEdges = False` and `mm.ShowHiddenEdges = False` (`ISO-CUT-03`), then hide the vertical seam segments along view-space `x == 0` via `ln.ShowHideEdgeOverride = 2` + `vf.ForceUpdate()` so ONLY the thin `"Dash Dot"` centerline separates exterior and interior (`L4 p.17`, `ISO-CUT-03`). |
| `DVLine2d` | `.ShowHideEdgeOverride` (`0` = default, `2` = hide edge override), `.EdgeType` (`1` = visible/section, `2` = silhouette/hidden) | `int` | **Verified** on `12E.par` Broken-Out 1/4 cut: setting `.ShowHideEdgeOverride = 2` on all view-space `x == 0` seam segments + `view.ForceUpdate()` cleanly hides the vertical solid seam line while preserving the underlying `DVLine2d` reference for `AddSymmetricalDiameter`! Note: passing `bool` or `0`/`3`/`-1` raises `E_INVALIDARG`; set `2` directly. |

### 3.4 Reading 2D View Geometry & Sheet Annotations

| Object / Path | Member / Signature | Units / Types | Status / Notes |
|---|---|---|---|
| `DrawingView.DVLines2d` | `.Count`, `.Item(i)` → `.GetStartPoint()`, `.GetEndPoint()` | view-space **meters** `(x, y)` | **Verified.** Map via `v.ViewToSheet(x, y)` for sheet coords. Note: `DVLines2d` exposes visible edges (`ShowHiddenEdges` does not inject hidden lines into `DVLines2d`). |
| `DrawingView.DVCircles2d` | `.Count`, `.Item(i)` → `.GetCenterPoint()`, `.Radius`, `.Diameter` | view-space **meters** | **Verified.** Sheet radius = `c.Radius * v.ScaleFactor`. |
| `DrawingView.DVArcs2d` | `.Count`, `.Item(i)` → `.GetCenterPoint()`, `.GetStartPoint()`, `.GetEndPoint()`, `.Radius` | view-space **meters** | **Verified.** |
| `DrawingView.DVEllipses2d` | `.Count`, `.Item(i)` → `.GetCenterPoint()`, `.MajorRadius`, `.MinorRadius` | view-space **meters** | **Verified.** |
| `Sheet.Lines2d` | `.AddBy2Points(x1, y1, x2, y2)` → `.Style.Width`, `.Style.LinearColor`, `.Style.DashName` | sheet **meters**, `Width` **meters** (`"Dash Dot"` verified) | **Verified.** |
| `Sheet.TextBoxes` | `.Add(x, y, 0.0)` → `tb.Text = str`, `tb.Edit.TextSize = m`, `tb.Delete()` | sheet **meters** | **Verified.** |
| `Sheet.Balloons` | `.Add(x, y, 0.0)` → `b.BalloonText = str`, `b.Leader = bool`, `b.BalloonType = int` | sheet **meters** | **Verified.** |

### 3.5 Dimensions & Dimension Styles

| Object / Path | Member / Signature | Units / Types | Status / Notes |
|---|---|---|---|
| `DraftDocument.DimensionStyles` | `.Count`, `.Item(i)` → `.Name`, `.Height`, `.TerminatorType`, `.TextOrientation`, `.TextPosition`, `.PulledOutTextOrientation`, `.PulledOutTextPosition`, `.PrimaryUnits`, `.PrimaryUnitLabel`, `.PrimaryDecimalRoundOff`, `.Delimiter`, `.DrivenColor`, `.DrivingColor` | `Height` **meters** (`0.0035`); `igDimStyleTermFilled = 2`; `Delimiter`: `2` = `,`, `1` = `.` | **Verified.** Default active style is `'ISO (mm)'` (`Height=0.0035`, `Term=2`, `Delim=2`, `Label=''`). |
| `Sheet.Dimensions` | `.Count`, `.Item(i)` | 1-based `int` | **Verified.** |
| `Sheet.Dimensions` | `.AddDistanceBetweenObjects(ref1, x1, y1, z1, kp1, ref2, x2, y2, z2, kp2)` | sheet **meters** (`z = 0.0`), `kp`: `bool` | **Verified** on lines, arcs, circles, and section views. `kp2=True` at arc quadrant `(cx, cy±r)` measures exact tangent/apex overall height (`E6.par`: `10.50 mm`); `kp1=True, kp2=True` at arc/circle centers measures exact center-to-center distance (`5E.par`: `8.70 mm`). Note: two `kp=True` line endpoints measure Euclidean distance unless one reference is an axis-aligned line (`kp=False`). |
| `Sheet.Dimensions` | `.AddRadialDiameter(ref_circle_or_arc)` | `Reference` (`DVCircle2d` or `DVArc2d`) | **Verified** on both `DVCircles2d` and `DVArcs2d` (`sweep > 180°`, e.g., `5E.par` `Ø 4,50` and `G8.par` 300° metric thread arc `M2`). For metric threads (`M<N>`), set `dim.Style.AutoSuppressDiameter = True` (per-dimension style override; does NOT mutate global ISO style!) + `dim.PrefixString = "M"` + `dim.EnablePrefix = True` to render pure `M2` without `Ø`! |
| `Sheet.Dimensions` | `.AddSymmetricalDiameter(ref_axis, x1, y1, 0.0, False, ref_edge, x2, y2, 0.0, False)` | `Reference` (view-space axis + visible edge), sheet **meters** | **Verified** on `12E.par` Broken-Out 1/4 cut: BOTH references must come from the SAME `DrawingView` (use the hidden view-space `x == 0` seam `DVLine2d` BEFORE `ForceUpdate()` as `ref_axis`, and a visible cut-half vertical edge as `ref_edge`). Set `d.MeasurementAxis = True` (verify `MeasurementAxisDirection` polarity against expected diameter!), `d.DisplayHalf = True`, `d.Style.ProjectionLineDisplay = 1`, `d.Style.TerminatorDisplay = 1` → renders textbook UNE-EN ISO 129-1 half-diameter line extending past the symmetry axis with single arrowhead (`Ø 4,2`, exact `4.200 mm`)! |
| `Sheet.Dimensions` | `.AddRadius(ref_arc)` | `Reference` | **Verified.** |
| `Sheet.Dimensions` | `.AddAngleBetweenObjects(ref1, x1, y1, z1, kp1, ref2, x2, y2, z2, kp2)` | sheet **meters** (`z = 0.0`), `kp`: `bool` | **Verified.** Returns angle in **radians** (`dim.Value`). |
| `Dimension` | `.Value` | **meters** (linear) / **radians** (angular) | **Verified** (read-only). |
| `Dimension` | `.MeasurementAxis`, `.MeasurementAxisDirection` | `bool` | **Verified** (on distance dims). |
| `Dimension` | `.TrackDistance` | **meters** (linear/angle) or **radians** (radial/diameter) | **Verified.** Unit depends on dimension type. |
| `Dimension` | `.BreakPosition`, `.BreakDistance` | `igDimBreakRight = 1`, `igDimBreakCenter = 2`, `igDimBreakLeft = 3`; distance in **meters** | **Verified** on radial/diameter AND **linear `AddDistanceBetweenObjects` dims!** On narrow vertical/horizontal linear dims, `BreakPosition = 1` pulls text cleanly ABOVE/RIGHT outside the extension line, `3` pulls cleanly BELOW/LEFT outside the extension line, `2` centers between extension lines. `BreakDistance` (m) sets shoulder offset (`0.004–0.014 m`). Text stays ISO-aligned with zero extension-line slicing! |
| `Dimension` | `.PrefixString`, `.EnablePrefix`, `.SuffixString` | `str`, `bool` | **Verified.** Set `.SuffixString` directly (do NOT set `.EnableSuffix`). |
| `Dimension` | `.Range()` → `(xmin, ymin, xmax, ymax)` | sheet **meters** | **Verified.** |
| `Dimension` | `.GetDisplayData().GetTextCount()`, `.GetTextAtIndex(i)` → `(txt, ox, oy, oz, dx, dy, ...)` | sheet **meters** (10-tuple) | **Verified.** Prefix/main value/suffix are separate text runs (`GetTextCount()` = 1..3, e.g. `t[0]='0,95'`, `t[1]=' × 45°'`); `(ox, oy)` is the baseline start point along unit vector `(dx, dy)` (NOT box center!). Must iterate `0..GetTextCount()-1` for exact text bbox. |
| `Dimension` | `.Style.Name`, `.Delete()` | — | **Verified.** |

### 3.6 Part Inspection (`.par` Read-Only Metadata & B-Rep Faces)

| Object / Path | Member / Signature | Units / Types | Status / Notes |
|---|---|---|---|
| `PartDocument.RefPlanes` | `.Count`, `.Item(i)` → `.Name`, `.GetNormal()`, `.GetRootPoint()` | unit vector; root in **meters** | **Verified.** |
| `PartDocument.Models` | `.Count`, `.Item(i)` → `.Body.GetRange()`, `.Body.Volume` | **meters**, **m³** | **Verified.** |
| `Body.Faces(1)` (`igQueryAll = 1`) | `.Count`, `.Item(i)` → `.ID`, `.GeometryForm`, `.Area`, `.GetRange()`, `.Geometry` | `int`, **meters**, **m²** | **Verified.** `Face.ID` uniquely matches faces returned by `feature.Faces(1)` across `ExtrudedProtrusions`, `ExtrudedCutouts`, `RevolvedProtrusions`, `RevolvedCutouts`, `Rounds`, `Chamfers`, `Holes` for exact B-Rep provenance (convex protrusion vs concave cutout vs round fillet). `GeometryForm`: `9` = Plane (`geom.GetPlaneData()` → `(root, normal)`), `10` = Cylinder (`geom.GetCylinderData()` → `(root, axis, radius)` or `geom.Radius`), `5`/`11`/`12` = Cone/Torus/BSpline. |
| `Model` Feature Collections | `.Features`, `.Holes`, `.Threads`, `.Rounds`, `.Chamfers`, `.Ribs`, `.ExtrudedProtrusions`, `.ExtrudedCutouts`, `.RevolvedProtrusions`, `.RevolvedCutouts`, `.Patterns` | `.Count`, `.Item(i)` | **Verified** across all 17 test `.par` files. `Model.Patterns.Item(i)` exposes `.Name`, `.PatternType` (`0` = Linear, `1` = Circular), and `.NumberOfOccurrences` (`16E`: Circular `16`; `23E`: Linear `3`; `27E`: Linear `21`). |
| `Feature.Profile` / `Hole.Profile` | `.Plane` → `.GetNormal()`, `.GetRootPoint()`; `.Circles2d` → `.Count`, `.Item(i)` (`.GetCenterPoint()`, `.Radius`) | normal unit vector; coords/radii **meters** | **Verified** on `1-1.par` (`ExtrudedProtrusion_1` oblique `RefPlane` normal `(-0.802, -0.597, 0.0)` with sketch circle `Ø 5.57 mm`). Enables automatic UC3M/ISO auxiliary view (`VIEW B`, `ROT. XX,X°`) generation via `AddByAuxiliaryFold`. |
| `Model.Threads` | `.Item(i)` → `.Name`, `.Suppress`, `.HoleData` (`.ThreadDescription`, `.ThreadNominalDiameter`, `.ThreadExternalDiameter`, `.ThreadMinorDiameter`, `.HoleDiameter`, `.ThreadOffset`), `.Faces(1)` → `face.GetRange()` | **meters** | **Verified.** |
| `Model.Holes` | `.Item(i)` → `.Name`, `.Suppress`, `.HoleData` (`.HoleDiameter`, `.HoleDepth`, `.SubType` (**str**, e.g. `"Standard Thread"`, `"Tamaño de broca"` — NEVER cast to `int`!), `.ThreadDescription`, `.ThreadNominalDiameter`, `.ThreadExternalDiameter`, `.ThreadMinorDiameter`, `.ThreadTapDrillDiameter`, `.ThreadDepth`, `.CounterboreDiameter`, `.CounterboreDepth`, `.CountersinkDiameter`, `.CountersinkAngle`), `.Faces(1)` → `face.GetRange()` | **meters** / **radians** / `str` | **Verified** on `G8.par` (`Hole_5`: `SubType="Standard Thread"`, `ThreadDescription="M2"`, `ThreadNominalDiameter=0.002`, `ThreadTapDrillDiameter=0.0016`, `ThreadMinorDiameter=0.001567`, `ThreadDepth=0.002`) and `P5 mod.par` (`Hole_1`: `SubType="Tamaño de broca"`). Tapped holes live in `Model.Holes` (NOT `Model.Threads`) and project a 300° `DVArc2d` at nominal diameter `Ø 2.0 mm` in Draft views! |
| `PartDocument.Variables` | `.Query("*")` → `.Count`, `.Item(i)` → `.DisplayName`, `.Value`, `.Formula` | **meters** (linear vars) | **Verified.** |

---

## 4. Dead-End Graveyard (`Do Not Retry`)

| Dead End / Anti-Pattern | Exact Observed Error / Symptom | One-Line Root Cause |
|---|---|---|
| Calling `win32com.client.Dispatch` / `GetActiveObject` without neutralizing `gencache.GetClassForCLSID` | `AttributeError: '...SketchDrawingViews' object has no attribute 'AddPartView'` | Part Type Library's `SketchDrawingViews` collides on IID `{61F55454-5269-11CE-9CFE-08003637FB01}` with Draft's `DrawingViews`. |
| Running Solid Edge COM activation inside a restricted Windows sandbox | `com_error: (-2147024891, 'Acceso denegado.')` (`E_ACCESSDENIED`) | DCOM activation of `SolidEdge.Application` is denied across sandbox/integrity boundaries. |
| Calling `GetActiveObject("SolidEdge.Application")` without fallback | `com_error: (-2147221021, 'Operación no disponible')` (`MK_E_UNAVAILABLE`) | Fails when no Solid Edge process is running; must fall back to `Dispatch`. |
| Calling `ws.SaveAsImage(png_path, w, h)` on a Draft `Sheet` | `AttributeError: <unknown>.SaveAsImage` | Draft `Sheet` does not implement `SaveAsImage`; export `.pdf` via `dft.SaveAs(pdf_path)` and rasterize with `pymupdf`. |
| Calling `app.Documents.Open(step_or_xt_path)` or `OpenWithTemplate(path, "")` | `com_error: E_FAIL (-2147467259)` / `STG_E_PATHNOTFOUND (-2147287037)` | Foreign CAD files require `OpenWithTemplate(src, valid_blank_par_path)`. |
| Accessing `app.InstallDirectory`, `app.FullName`, `app.Path`, `app.FileLocations`, `app.ApplicationFolder` | `AttributeError` | Not exposed on `SolidEdge.Application` via late binding; create temp blank `.par` via `Documents.Add("SolidEdge.PartDocument")` instead. |
| Accessing `tb.TextSize = ...` on `TextBox` | `AttributeError: Property 'Item.TextSize' can not be set.` | Must set `tb.Edit.TextSize = meters` instead. |
| Accessing `dim.StyleName` | `AttributeError` | Read `dim.Style.Name`; modify style properties via `dft.DimensionStyles`. |
| Accessing `ln.Style` on `DVLine2d` | `AttributeError: Item.Style` | `DVLine2d` does not expose `.Style` (unlike `Sheet.Lines2d`). |
| Calling `m.Body.Faces(4)` | `com_error: E_INVALIDARG (-2147024809)` | Use `m.Body.Faces(1)` (`igQueryAll = 1`) and filter by `face.GeometryForm`. |
| Calling `ws.Balloons.AddByTerminator(...)` with 6 args | `TypeError: takes from 1 to 6 positional arguments but 7 were given` | Use `ws.Balloons.Add(x, y, 0.0)` or `ws.TextBoxes.Add(x, y, 0.0)`. |
| Reading thread properties directly from `Thread` (`th.NominalDiameter`, etc.) | `AttributeError` | Thread parameters live on `th.HoleData`. |
| Unpacking `th.Range()` as `rmin, rmax = th.Range()` | `ValueError: too many values to unpack` | `Thread.Range()` returns a flat tuple; use `face.GetRange()` on `th.Faces(1)`. |
| Calling `d.SetTextOffsets(x, y, z)` with 3 arguments | `TypeError: takes from 1 to 3 positional arguments but 4 were given` | `SetTextOffsets` takes `(x, y)` and couples displacement on rotated dims. |
| Exiting without `doc.Close(False)` + `gc.collect()` + `app.Quit()` on a launched instance | `WinError 32` / `PermissionError(13)` | Orphaned headless `Edge.exe` holds exclusive file locks. |
| Using `DrawingView.Range()` as tight 2D part bounding box | Inflated/shifted bboxes overlapping margins or views | `Range()` includes captions/annotations; compute tight bbox from `DVLines2d`/`DVCircles2d`/`DVArcs2d` via `ViewToSheet`. |
| Passing meters to `TrackDistance` on `AddRadialDiameter`/`AddRadius` (or radians on linear dims) | Leaders placed wildly off-sheet | `TrackDistance` is **meters** for linear/angle dims, **radians** for radial/diameter dims. |
| Reusing a `ModelLink` after deleting all referencing `DrawingViews` | `com_error: El objeto no está conectado al servidor` | Solid Edge invalidates `ModelLink` once its last view is deleted; re-add via `dft.ModelLinks.Add(par_path)`. |
| Setting `d.MeasurementAxis = True; d.MeasurementAxisDirection = True` without checking `d.Value` | Dimension silently measures perpendicular span | Verify `d.Value` against expected span and flip `MeasurementAxisDirection = False` if mismatched. |
| Setting `dim.EnableSuffix = True` on `Dimension` | `AttributeError: Property 'AddDistanceBetweenObjects.EnableSuffix' can not be set.` | `EnableSuffix` is not exposed; set `dim.SuffixString = ...` directly (`.EnablePrefix` exists for prefix). |
| Using `igDimBreakLeft = 3` expecting leader at `TrackDistance` | Leader flips 180° | `igDimBreakRight = 1` keeps leader at `TrackDistance`; `igDimBreakLeft = 3` reflects it by `π`. |
| Calling `section_view.CuttingPlanes.Add()` on a Section View | `com_error: E_INVALIDARG (-2147024809)` | Solid Edge forbids adding a cutting plane onto a section view; parent must be an orthographic view (`Top`, `Front`, `Bottom`, `Left`). |

---

## 5. Remaining COM & Geometric Blockers Identified Across 3 Cold-Subagent Audit Cycles

The following specialized Solid Edge COM & B-Rep capabilities remain unverified / unimplemented after the 3 autonomous cold-audited fix cycles *(historical note from the prior Solid Edge drafting project; the referenced rubric file is not part of this repository)*:

| Blocker | Affected Parts | Missing COM / Geometric Capability |
|---|---|---|
| **Multi-segment Offset / Stepped `CuttingPlane.Profile` Routing (L4 p.12)** | `2C.par`, `3C.par`, `5E.par` | Single straight `CuttingPlane` (`AddBy2Points`) works cleanly; multi-segment bent profiles (`Lines2d` chain with bend-line suppression in section) passing through non-collinear internal bore/arch centroids require dedicated COM verification. |
| **Dual Cutting Planes on One Parent View / Independent `CORTE B-B` (`X = 0` Left Section)** | `19E.par`, `C_14.par`, `E4.par` | Placing two `CuttingPlanes` (`A-A` + `B-B`) on the same `Top` view corrupted `Top` view geometry when unaligning `CORTE B-B` (`19E`); creating an independent `X = 0` Left section while keeping an uncut Front view (without erasing `-Y` front arches/pins on `C_14`/`E4`) requires dedicated COM verification of `CuttingPlane` on `Front`/`Left`. |
| **Parametric `Model.Patterns` Count, Pitch & Gear/Rack Tooth Metadata (L5 p.16)** | `16E.par`, `23E.par`, `27E.par` | `Model.Patterns.Count` is verified, but individual `Pattern` item properties (linear pitch `n× p (= total)`, circular tooth count `16×`, pitch cone angle, rack tooth depth) are unverified via late-bound COM. |
| **Automated `AddDetailView` Micro-Feature Dimensioning & Removed Cross-Sections (`SECCIÓN`)** | `12E.par`, `16E.par`, `19E.par`, `20E.par`, `22E.par`, `23E.par`, `24E.par`, `27E.par`, `7E.par` | `ws.DrawingViews.AddDetailView(...)` creation is verified, but automatic clustering of dense sub-2 mm micro-features (torus bead `R 0,25`, rack teeth, cruciform `+` bases, 3× `1,0` head steps) and Removed Cross-Section (`SECCIÓN` without background geometry) COM flags require dedicated verification. |
| **3D-to-2D B-Rep Face Provenance & Torus/Partial-Cylinder Surface Data** | `12E.par`, `C_14.par`, `E4.par`, `5E.par`, `20E.par`, `3C.par` | `Body.Faces(1)` exposes `GeometryForm == 9` (Plane) and `10` (Cylinder), while partial-arch B-Splines/Tori (`GeometryForm` 5/11/12) and direct 3D-face-to-2D-`DVLine2d`/`DVArc2d` provenance mapping (preventing mis-pointed `Ø` or unplaced inner shell `R`) are not exposed via the verified late-bound `DV*2d` API. |
| **Standalone `AddPartView(ORIENT_BOTTOM)` Rotation Workaround (Verified & Fixed!)** | `5E.par`, `16E.par`, `2C.par`, `3C.par` | **Resolved in Rev 5:** Standalone `ORIENT_BOTTOM` (`5`) returns `(+X → -u, +Y → +v)`; calling `view.SetRotationAngle(math.pi)` converts it cleanly to exact European First-Angle `(+X → +u, +Y → -v)` matching `AddByFold(front, FOLD_UP)`. |

---

## 6. v2 B-Rep Graph, STL Raycast & Multi-Section Probes (Verified)

| Capability / API Path | Verified Signature / Behavior | Notes / Pitfalls |
|---|---|---|
| Isolated Headless Launch (`DispatchEx`) | `win32com.client.DispatchEx("SolidEdge.Application")` with `Visible=False`, `Interactive=False`, `DisplayAlerts=False` | Never touches existing user Solid Edge window. **CRITICAL:** Keep `DisplayAlerts=False` during teardown (`Close(False)` + `Quit()`); restoring `DisplayAlerts=True` *before* closing docs causes `Edge.exe` shutdown hangs. |
| Face Surface Classification via `Face.Geometry` | `hasattr(face.Geometry, method)`: `GetPlaneData()`, `GetCylinderData()`, `GetConeData()` (also `.HalfAngle`, `.Radius`), `GetTorusData()`, `GetSphereData()`, `GetBSplineData()` | **Critical trap:** `Face.GeometryForm == 9` is returned for **BOTH** Planes and Cones (`G8.par`), so classify strictly by `face.Geometry` method presence rather than `GeometryForm`. |
| Full B-Rep Adjacency (`Face.Edges`, `Body.Edges(1)`) | `face.Edges` (`1..Count`) exposes `.ID`, `.GetEndPoints()`, `.GetParamRange()`, `.Geometry` (`GetLineData`, `GetCircleData`, `GetEllipseData`, `GetBSplineData`) | Verified 100% across all tested parts (`E12`, `G8`, `E16`, `E27`, `E4`, `C2`, `E19`). Shared `Edge.ID` across two faces builds the exact watertight 3D adjacency graph. |
| Binary STL Export for Outward Normals & 6-Axis Raycasting | `part_doc.SaveAs(tmp_stl)` | **Verified:** Exports clean binary STL (`84 + 50*N` bytes, ~300–1900 triangles, `<0.5s`) headlessly. Replaces `Body.GetFacetData` (which throws `E_INVALIDARG`) and provides exact outward triangle normals for concave/convex polarity + 6-axis visibility raycasting. |
| Pattern Topology & Pitch Extraction | `m.Patterns.Item(i)` → `.PatternType` (`0`=Linear, `1`=Circular), `.NumberOfOccurrences`, `.Faces(1)` (`1..Count`) | `Pattern.Faces(1)` returns all face IDs belonging to the pattern, enabling exact coordinate clustering for linear pitch `n× p (= total)` and circular BCD even when variable formulas aren't named. |
| Dual Orthogonal Cuts on Separate Parents | Cut `A` (`Top` parent) + Cut `B` (`Front` parent) via `CuttingPlanes.Add()` + `.CreateView(1)` + `.ForceUpdate()` | **Verified** on `E19.par`: `sa.IsCut=True (DVLines=48)`, `sb.IsCut=True (DVLines=65)`, parents `vt`/`vf` remain completely intact (`48`/`34` lines). Always use separate parent views! |
| Multi-Segment Orthogonal Offset Cut | 3-segment H-V-H `CuttingPlane.Profile.Lines2d.AddBy2Points(...)` + `.ForceUpdate()` | **Verified** on `C2.par` (`DVLines=138`); note `7` vertical bend-plane lines appear at `x=cx2` and must be suppressed/filtered via `ShowHideEdgeOverride = 2` when not backed by a real 3D step edge. |
| Orthogonal Projection on `AddDistanceBetweenObjects` | `dim.MeasurementAxisEx = 0; dim.MeasurementAxis = True; dim.MeasurementAxisDirection = (False for X / True for Y)` | **Verified** (`P6.par`): `MeasurementAxis = True` alone leaves staggered keypoint dims in Euclidean `ByTwoPoints` mode (`2`); setting `MeasurementAxisEx = 0` first forces orthogonal projection where `MeasurementAxisDirection = False` measures ΔX and `True` measures ΔY. |
| `DraftDocument.SaveAs` Temp Path Uniqueness | Unique monotonic sequence filename per `SaveAs` (`f"{tag}_{seq}_qa.dft"`) | **Verified:** Reusing the exact same `SaveAs` temp path inside the same `Edge.exe` session after closing an earlier draft throws `E_INVALIDARG` (`-2147024809`); incrementing `_save_seq` eliminates it completely. |
