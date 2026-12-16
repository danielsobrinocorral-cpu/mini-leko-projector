# Bench Measurements, Optical Tests & Fit Deltas

> **How to take each reading:** Follow the step-by-step instructions and copy-paste reply sheet in [`docs/BENCH_MEASUREMENT_GUIDE.md`](./BENCH_MEASUREMENT_GUIDE.md).
> **Rule:** Never assume unverified dimensions or optical parameters.
> Take 2–3 caliper readings per dimension and average them. Reserve orthographic photos (Sony a6600 + 105 mm lens at 1.5–2.0 m perpendicular with ruler in plane) only for irregular contours or port/button layouts.
> Confirmed values here (in **mm**) drive the shared parametric configuration (`scripts/params.py`) used by Google's Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d` / `CadQuery`) to export `.step` solids (for optional manual fixes in Solid Edge) and `.stl` / `.3mf` print meshes.

---

## 1. Reflecta Agomar 90 mm f/2.8 MC (Module 1) *(Batch 1 — VERIFIED 2026-12-16)*

> **Reference photos:** [`reflecta_90mm_side_ortho_ruler.jpg`](./photos/batch1/reflecta_90mm_side_ortho_ruler.jpg), [`reflecta_90mm_front_ortho_ruler.jpg`](./photos/batch1/reflecta_90mm_front_ortho_ruler.jpg), [`reflecta_90mm_rear_oblique_grooves.jpg`](./photos/batch1/reflecta_90mm_rear_oblique_grooves.jpg), [`reflecta_90mm_bench_setup_2m_wide.jpg`](./photos/batch1/reflecta_90mm_bench_setup_2m_wide.jpg), [`reflecta_90mm_bench_setup_closeup_flipped_note.jpg`](./photos/batch1/reflecta_90mm_bench_setup_closeup_flipped_note.jpg), [`reflecta_focus_test_howto.png`](./photos/batch1/reflecta_focus_test_howto.png)

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Barrel outer diameter (OD) | **`42.2–42.3 mm`** *(nominal `42.25 mm`)* | Smooth `Ø 42.25 mm` rear cylinder (`~67.5 mm` long) with recessed helical focusing grooves (not raised ribs) |
| Front knurled rim (OD × length) | **`Ø 62.0 mm × 15.5 mm`** | Large factory knurled front head (+ `~1.5–2 mm` stepped collar underneath); serves as natural front push-pull grip |
| Barrel total length | **`~83.0 mm`** | End-to-end (narrow rear barrel rim to big front rim; verified via caliper & ortho ruler) |
| Barrel retaining/guide features | **Recessed helical focusing grooves (`~19.2 mm` pitch)** | Two recessed spiral tracks on lower `~30 mm` of `Ø 42.25 mm` barrel — slides cleanly into smooth bore and allows hidden axial lock/pin or light adhesive |
| Rear glass recess depth | **`~27.7 mm`** | Rear optical element recessed `~27.7 mm` inside narrow rear barrel rim (generous safe clearance for Module 1B rear seating shoulder) |
| Empirical flange-to-focal-plane distance at ∞ | **`~35.8 mm`** *(derived from `2.0 m`; sun reading `~30 mm`)* | Right-way-around optical fit ($f = 90\text{ mm}$, front principal plane $\delta_H \approx 30\text{ mm}$ behind `Ø 62 mm` front rim → $D_\infty \approx 40 - 4.2 = 35.8\text{ mm}$) |
| Empirical distance at ~2.0 m throw | **`~40.0 mm`** | Right-way-around re-check (2026-12-16): big `Ø 62 mm` front facing lamp at `2.0 m` → narrow rear rim to sharp white card |
| Empirical distance at ~0.50 m throw | **`~55.0 mm`** | Right-way-around re-check (`+15 mm` vs `2.0 m`, matching thin-lens `+14.2 mm` to `< 1 mm`!) |
| Empirical distance at ~0.35 m throw | **`~60.0–64.0 mm`** *(bench reading `~60 mm`)* | Right-way-around re-check (`+20 mm` measured vs `+23.8 mm` thin-lens theoretical; well within handheld ruler tolerance) |
| Derived sliding focus travel required | **`42.0 mm` stroke (`30.0 mm` to `72.0 mm` rear-rim-to-`SK23`)** | Covers `∞` (`~35.8 mm`) + `~6 mm` inward soft-halo defocus (`30.0 mm`) through `35 cm` (`~60–64 mm`) + `~8–12 mm` outward defocus/macro (`72.0 mm`) |

---

## 2. Shared Condenser Lens — Ø 37.9 mm (Nominal 37.5 mm) Asymmetric Biconvex (Module 2) *(Batch 1 — Caliper Verified 2026-12-16; Side Photo Pending)*

> **Reference guide:** [`condenser_measurement_howto.png`](./photos/batch1/condenser_measurement_howto.png) *(Side-profile photo still pending upload for exact flatter vs. steeper dome sag split)*

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Exact outer diameter (OD) | **`37.9 mm`** *(everywhere around rim)* | Caliper verified `37.9 mm` across all axes (`+0.4 mm` larger than nominal `37.5 mm` listing — critical catch before test slice!) |
| Edge thickness | **`~1.0 mm`** *(knife/thin rim — no wide flat band)* | Too thin for a sharp square step; Module 2 seat & retaining ring MUST use a gentle **beveled/chamfered circular lip** cradling the glass perimeter safely |
| Center thickness | **`13.0 mm`** | Caliper apex-to-apex (`12.0 mm` total dome sag across `Ø 37.9 mm`!) |
| Empirical focal length (`f`) | **`~23–28 mm` BFL** *(sun-to-card; thick-lens $f_{\text{EFL}} \approx 31$–$34\text{ mm}$)* | Direct sun was too bright to pinpoint exact sharp edge; matches thick-lens physics (`12 mm` total sag → high-NA `~f/0.85` condenser!). Optional 30-second re-check against a dim overcast window/ceiling light if desired; final COB spacing gets bench-tuned in Batch 2 |
| Orientation verified | `Pending side photo` | Flatter face rearward (toward COB), steeper face forward (toward `SK23` iris); upload side-profile photo so we extract exact front vs. rear dome sag to clear `SK23` blades |
| Condenser-to-iris axial offset | `TBD` | Keep minimal (`< 2–3 mm` clear of `SK23` blade plane once steeper dome sag + `SK23` body offset are verified) |

---

## 3. All-Metal `SK23` Mechanical Iris — Ø 1.5–23 mm (Module 2) *(On Arrival)*

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Selected mechanism | `All-metal SK23 iris (1.5–23 mm, permanent mount in Module 2)` | 12–14 steel blades; max spot `6.6 cm @ 35 cm` to `48.8 cm @ 2.0 m`, zero lux/`f/` loss |
| Exact outer diameter (OD) | `TBD` | Nominal `~37.0 mm` — caliper across 2–3 axes |
| Body axial thickness | `TBD` | Nominal `~5.5–7.0 mm` — caliper body thickness (excluding handle protrusion if stepped) |
| Actuation lever geometry & travel arc | `TBD` | Pin diameter/thread (removable?), radial overhang past OD, axial offset, and full open-to-closed sweep angle (`deg`) |
| Blade plane axial offset | `TBD` | Distance from front/rear iris housing face to actual blade plane (focal datum) |

---

## 4. Self-Contained Module 3A — Cut Heatsink, 12.4 W COB, On-Board Electronics & Slide-In `NP-FZ100` Slot

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Electronics housing plan | `Self-contained on Module 3A (ZK-5KX + LM2577 + NTC fan PCB + switch + 3D-printed NP-FZ100 slot; no 12V PD port; fin exits & fan intake 100% clear)` | Offset side saddle/frame around closed heatsink sides; air-gapped corner heatsink ribs (`1.5–2.0 mm` gap) + chevron light-trap vents |
| Sony/Neewer `NP-FZ100` battery body (`W × T × L`) & contour | **`38.5 × 22.7 × 51.6 mm`** *(VERIFIED 2026-12-16)* | Caliper `L = 51.6 mm` + 4 ortho ruler photos ([`end`](./photos/batch1/npfz100_end_pins_ortho_ruler.jpg), [`side`](./photos/batch1/npfz100_side_profile_ortho_ruler.jpg), [`belly`](./photos/batch1/npfz100_belly_face_ortho_ruler.jpg), [`charger`](./photos/batch1/npfz100_charger_pins_ortho_ruler.jpg)): `SIDE` ruler `L = 51.58 mm`, `T = 22.61–22.73 mm` (`22.7 mm`), `W = 38.50 ± 0.10 mm`. Cross-section: flat top **`24.8 mm`** with symmetric **`6.1 × 6.1 mm` (`45°`)** upper back bevels, vertical sides `11.4 mm`, lower step **`5.1 mm`** above flat belly stepping inward **`4.2 mm`** per side to **`30.1 mm`** narrow belly (`~30.8 mm` over guide nubs) → chute contour is **100% reverse-polarity-proof**! |
| Sony/Neewer `NP-FZ100` `(+)` and `(−)` terminal slots & polarity | **`5.0 mm` C-to-C (`±2.50 mm` from center); `1.05 mm` slot W; `2.3 mm` contact depth; `1.4 mm` above belly** *(VERIFIED 2026-12-16)* | 3 active gold forks (`+`, `C`, `-`) at `2.50 mm` pitch dead-centered on battery width (`C = 0.0 mm`, `(+)` & `(-)` at `±2.50 mm`). Slot width **`1.05 mm`**, total slot depth along `L` **`4.9 mm`**, gold fork center **`2.3 mm`** deep from end face, vertical fork band **`0.8–2.0 mm`** above flat belly (center **`1.4 mm`**, pocket roof **`3.5 mm`**). **Polarity lock:** looking straight DOWN into vertical top-drop-in chute with **flat belly wall closest to you** & **beveled wall away**: **LEFT = `(−)`**, **RIGHT = `(+)`** |
| DIY contact blades (`Thickness × Width × Protrusion`) | **Target: `0.2–0.5 mm` thick × `~2.2 mm` wide × `~3.4 mm` tall** *(charger ref verified; DIY stock `TBD`)* | Commercial Neewer charger uses **`~0.2 mm` thick** thin blades protruding **`~3.4 mm`** (`2.8 mm` exposed metal) straight into the `1.05 mm` slots. Standard `0.8 mm` auto spade tabs are too thick/wide unless trimmed — use thin `0.2–0.5 mm` brass/copper/nickel strips, bent brass sheet, or salvaged spring blades! |
| Main power switch (`≥ 3 A`) panel cutout (`W × H` or thread `Ø`) & rear depth | `TBD` | *(Unblocked Now — Batch 1)* Rocker/toggle body cutout + terminal clearance behind panel |
| Cut heatsink aluminum block (`W × L × H`) | `TBD` | *(On arrival)* Measure after cutting wings flush to `~50 × 50 mm` |
| Total heatsink height with 50 mm fan mounted | `TBD` | *(On arrival)* Including fan screw heads / wire exit |
| Fin orientation & air exit channel clearance | `TBD` | *(On arrival)* Both fin-channel exits + rear fan intake must remain 100% unobstructed |
| COB emission surface height above heatsink base | `TBD` | *(On arrival)* COB is `13.5 × 13.5 × 1.7 mm` + thermal adhesive |
| Optimal COB → condenser distance | `TBD` | *(On arrival)* Bench test with COB powered behind condenser (flatter face toward COB) until `SK23` fills uniformly without hotspots |
| Wire routing & NTC cable exit side | `TBD` | *(On arrival)* Note side/clearance for COB + NTC + fan leads |
| Hosyond `ZK-5KX` bezel OD, snap-in panel cutout (`W × H`) & rear depth | `TBD` | *(On arrival)* Include rear screw-terminal block & wire bend radius |
| `LM2577` step-up PCB (`L × W × H`) & mounting holes | `TBD` | *(On arrival)* Measure PCB footprint, trimpot access height, and corner hole spacing |
| Trimmed NTC + `IRLZ24N` fan controller protoboard (`L × W × H`) | `TBD` | *(After soldering)* Measure finished trimmed perfboard including `100 µF` cap & TO-220 height |

---

## 5. Fasteners & Thread Hardware — Modules 1, 2, 3A *(Unblocked Now — Batch 1)*

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| `M3` brass heat-set insert (`knurl OD × length`, pilot step `OD` if any) | `TBD` | Caliper outer knurl diameter, unknurled pilot nose diameter, and total length |
| `M3` socket-head cap screw (`head OD × head height`, threaded length) | `TBD` | Needed for press-fit 3D-printed thumb knobs (focus lock, lens clamp, rear bayonet lock) and `SK23` / condenser retainer screws |
| `1/4"-20` tripod mount hardware (`3/8"-to-1/4"` camera bushing vs. `1/4"-20` hex nut) | `TBD` | Specify which part you found + caliper OD / across-flats × height/length |

---

## 6. Godox iT32 Flash (Module 3B) *[DEFERRED TO MILESTONE 2]*

> **Status (2026-12-13):** All Module 3B / Godox iT32 measurements, bench tests, and CAD are skipped until Milestone 1 (`Modules 1 + 2 + 3A` COB projector) is printed and working. Module 2 keeps the standardized hybrid rear bayonet flange ready for Milestone 2.

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Optical bench test result (bare vs. diffuser) | `TBD` | Test bare first at ~20–40 mm behind condenser with `SK23` wide open (`23 mm`); check vertical clipping (~21 mm Fresnel window) & ring hotspots |
| Optimal iT32 → condenser distance | `TBD` | Distance giving uniform aperture fill |
| Head dimensions in chosen config (`W × H × D`) | `TBD` | Bare or with magnetic diffuser installed |
| Fresnel bezel recess & lip | `TBD` | Adapter must grip outer housing only, never touching Fresnel glass |
| Tilt-hinge & rear control/port clearances | `TBD` | Rear stays open for controls, screen, USB-C/sync ports, X5 trigger |
| Empirical flash exposure test (`f/` @ ISO, distance) | `TBD` | Verify target `f/11–f/16` at ISO 100–400 at 35 cm – 2.0 m |

---

## 7. Test-Slice Fit Deltas (Bambu Lab A1 — Normal Black PETG)

| Test Slice (3–4 mm thick) | Nominal CAD (mm) | Material / Nozzle | Fit Result & Delta (`±0.1 mm`) | Approved? |
|---|---|---|---|---|
| 1. Reflecta 90 mm split-collar barrel clamp | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 2. `Ø 37.5 mm` condenser + `SK23` (`~Ø 37 mm`) dual-seat ring | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 3. Post-cut heatsink air-gapped corner-rib pocket slice | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 4. Sliding focus tube + split-collar lock interface | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 5. Sony `NP-FZ100` slide-in battery profile + `ZK-5KX` cutout frame | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 6. *[Deferred — Milestone 2]* Godox iT32 head collar | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
