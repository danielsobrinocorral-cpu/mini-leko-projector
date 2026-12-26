# AGENTS.md — Modular DIY Theatrical Spot Projector (Mini Leko)

> **Auto-loaded project context for Antigravity (PC & Laptop).**
> Always read [`CONTEXT.md`](./CONTEXT.md) and [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md) at the start of every session to pick up exact project state across devices.

---

## 1. Agent Operating Directive (`/plan` & "Grill Me" Mode)

You are the **Lead Mechanical & Optical CAD Designer**. The user is your hands, camera, and 3D-printing fabricator (they handle all physical cutting, soldering, wiring, and bench measurements separately). You generate parametric 3D B-Rep solids using Google's official Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d` / `CadQuery` on OpenCASCADE `OCP`), exporting clean **`.step`** solids and **`.stl` / `.3mf`** print meshes. If manual touch-ups, direct edits, or native assembly/drawing tweaks are needed, the user imports the exported `.step` files into **Solid Edge** and adjusts them manually. *(This supersedes the Solid Edge COM automation directive in the original v4 reference PDF.)*

### Strict Execution Sequence
1. **Verify the engineering plan first (`/plan` mode):** Do **not** generate any CAD geometry until the engineering plan is verified sound, flagging any optical, thermal, mechanical, or DFM/printability risks and design trade-offs.
2. **Align on design changes:** Present proposed design changes/trade-offs and wait for user alignment.
3. **"Grill Me" in small, focused batches:** Only after alignment, ask in small batches for caliper measurements (2–3 readings averaged), empirical optical tests (including condenser focal length), photos (only when calipers cannot capture a contour), and hardware decisions. Record every confirmed value in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md).
4. **Never assume unverified dimensions or optical parameters.** Keep all unmeasured values parametric / `TBD`.

---

## 2. Project Goal & Optical System

Design a 3D-printable (Bambu Lab A1), theatrical-style optical spot projector (Mini Leko) built around an existing **Reflecta Agomar 90 mm f/2.8 MC** projector lens (32.14 mm entrance pupil, 8.1 cm², verified `Ø 42.25 mm` barrel + `Ø 62.0 × 15.5 mm` knurled front head), with two standardized, interchangeable rear light-source modules sharing one permanently mounted **Ø 37.90 mm (nominal 37.5 mm) asymmetric biconvex condenser lens** in Module 2.

### Light Sources (Interchangeable Rear Modules)
- **Module 3A — DIY 12.4 W LED COB (Milestone 1 — Active Build, Continuous Video, Modeling & Spot Projection, 35 cm – 2.0 m):**
  - 12.4 W flat COB LED (`13.5 × 13.5 × 1.7 mm`, verified **`Ø 9.3 mm` LES**, 6500 K, 1610 lm nominal / `~93–205 lm` realistic étendue-limited spot output — bright at `0.35–1.0 m`, studio/dim-room at `2.0 m`; see [`docs/ENGINEERING_PLAN.md`](./docs/ENGINEERING_PLAN.md) §2.4), `120°`, `32.2–37.4 V DC`.
  - **Uncut Pentium III Slot 1** black aluminum heatsink (`60.9 mm` center walls / `103.4 mm` finned wings / `134.3 mm` tabs × `47.3 mm` tall × `29.5 mm` deep, `4.0 mm` baseplate, **vertical `±Z` center fins** + angled `±Y` wings) + recessed flush `50 × 50 × 10 mm` 12 V ball-bearing axial fan (`0.9 mm` recessed inside `29.5 mm` walls; **rear fan safety shroud SKIPPED** per user 2026-12-21). Held directly by its **4 factory brass retention pins (`Ø 2.40 × 15.3 mm` @ `48.0 × 33.9 mm` C2C)** shifted **`+0.25 mm Y, +1.68 mm Z`** so the glued COB LES sits dead-center on `(0, 0)`.
  - Power & thermal regulation (built separately by user; see [`docs/references/Guía de Montaje Físico, Cableado y Mediciones — Módulo COB 12,4 W.pdf`](./docs/references/Gu%C3%ADa%20de%20Montaje%20F%C3%ADsico%2C%20Cableado%20y%20Mediciones%20%E2%80%94%20M%C3%B3dulo%20COB%2012%2C4%20W.pdf)):
    - **Hosyond ZK-5KX** buck-boost CC/CV (`35.5–36.0 V`, `0.34–0.36 A` CC → `12.4 W` @ `35.5 V`; **bench-calibrated `LVP = 6.2 V`** for longevity [rebounds to `7.03 V` resting; `37 min` verified no-fan / `~33–35 min` w/ fan under real `0.71 V` sag: `8.06 → 7.55 V` tabs / `7.35 V` ZK] or `6.0 V` max safe runtime; **note: `LVP` cuts only the COB, not `LM2577`+Fan — always pull `NP-FZ100` out!**) for the COB.
    - **LM2577** (`43.0 × 21.0 × 13.0 mm` vertical) step-up calibrated to **`15.3 V`** feeding a **Source-Follower smooth fan controller (`10 kΩ NTC` in center fin-valley floor directly under fan hub w/ `STARS-922` windbreak + `3296Y 10k` trimmer + `IRLZ24N` MOSFET [`D = +15.3 V`, `S → Fan+`] + `1N4007` + `100 µF/50 V`)** on the user's **hand-soldered bakelite perfboard (`30.0 × 27.0 × 20.0 mm` vertical; EasyEDA custom PCB cancelled; skip `KSD9700` per user)**.
    - **Self-contained packaging on Module 3A:** `88.0 mm` wide Open-Top Dorsal Chassis Tray + Removable `4×M3` Flush-Counterbored Top Lid (4 solid `45°`-chamfered corner bosses @ `Y = ±36.0..±44.0`, `Ø 6.2 × 3.0 mm` CBs, `2.20 mm` battery-to-PCB divider w/ `10×10 mm` wire notch, bolted to overhead gantry rails via `4×M3` brass inserts) housing `ZK-5KX` (verified `71.45 × 38.85 × 46.3 mm` cutout; **switchless — toggle COB via `ZK-5KX SW` button with power-on default `OFF`, and pull `NP-FZ100` out for true `0.00 mA` isolation**), `LM2577`, bakelite perfboard, and a **3D-printed vertical top-drop-in reverse-polarity-proof Sony `NP-FZ100` battery chute** (`7.2–8.4 V`, `37 min` verified @ `12.4 W`, no-trim melt-in `6.0×0.40×4.40 mm` Faston floor tabs w/ `1.25 mm` belly overhang; skip main switch & 12 V PD port). Keeps vertical `±Z` fin exhausts, angled `±Y` wings, and open rear fan intake 100% clear.
- **Module 3B — Godox iT32 Flash (Milestone 2 — Deferred until COB Milestone 1 is working):**
  - Godox iT32 flash with detachable X5 wireless trigger. *(All Module 3B measurements, test slices, and CAD are deferred until Milestone 1 works; Module 2 preserves the standardized universal rear flange for drop-in expansion.)*
  - When Milestone 2 begins: bench-test **bare first** (`+0.7` to `+1.3` stops output; check ~21 mm vertical Fresnel window across ~20–40 mm behind condenser); verify target apertures (`f/11–f/16` at ISO 100–400) empirically.

---

## 3. Non-Negotiable Optical & Mechanical Constraints

1. **Perfectly sharp circular spots + swappable flush circular cartridges:** Place the focal plane cleanly at `X = -1.70 mm` inside a **flush circular drop-in pinch-and-pull labyrinth cartridge bay** (`R = 34.0 mm`, zero rectangular protrusion): **Cartridge A** (`11.2 mm` thick, `X = -5.2..+6.0`, `1.70 mm` walls, flush `-X` flat bed face, `0.40 mm` rotating-ring clearance relief, `104°` arc slot, `8.86 MPa` low-stress watertight detent arms, labyrinth crest capped `Y >= -14.0 mm`) holds the verified all-metal **`SK23` mechanical iris** (`1.52–23.51 mm`, `Ø 37.05 × 7.0 mm`, `12` blades, `85.3°` sweep, **blades `1.80 mm` from shallow condenser-facing side / lever pin on deep `5.20 mm` forward side**, removable `Ø 2.28 mm` pin + `Ø 4.8 mm` slip-on printed thumb extension) via 1-piece Bambu A1 print-pause encapsulation; **Cartridge B (Rev 17 Reusable 3-Piece Gobo Holder)** uses a support-free `45°` 3-lug bayonet holder + tool-free twist-lock retaining ring (`+48°` unlock, `0.0000 mm³` overlap) clamping flat **`Ø 34.0 × 1.00 mm`** (`~0.85 g`, `360°` rotatable, `0.00 mm` parfocal at `X = -1.70 mm`) swappable gobo discs (`Ø 24.0 mm` active aperture, `0.2 mm` nozzle owned; print in Light Grey PETG or white/silver COB-side backing!).
2. **Sharp-to-soft edge focus & permanent Reflecta mount:** **Push-pull keyed sliding lens tube** with locked **`42.0 mm` travel (`30.0–72.0 mm` rear-rim-to-`SK23`, `16/16 mm` continuous clamp grip & `26.5 mm` full-OUT overlap)**, permanent circular `Ø 42.25 mm` Reflecta bore + **`Ø 48.0 × 3.0 mm` front stepped-collar relief** (no front split-collar ears), and **ONE** top light-tight split-collar **`M3 × 20 mm`** thumb-screw focus lock (`2.0 mm` knob collar, `6.5 mm` pocket, `1.50 mm` inner wall; unified `M3 × Ø 4.5 mm` brass heat-set insert).
3. **Shared condenser permanently in Module 2 — NO aluminum-tape recycling bay:** Mount the verified **`Ø 37.90 × 13.01 mm`** asymmetric biconvex condenser permanently behind the cartridge bay (`40.0 mm` locked COB → rear apex gap!) in Module 2 with zero-rattle true tangential dome cradle lips (`39.7°` front / `26.7°` rear @ `r = 18.0 mm`) & `Ø 53.6 mm` bolted `3×M3` retainer (`+0.85 / +0.60 mm` radial head clearance, `+2.00 mm` PETG wall to glass bore). Rear interiors stay standard Black PETG (no reflective aluminum tape).
4. **Front of aperture = maximum light absorption:** Model **`3` true `≤ 45.0°` support-free circular macro baffles (`B0` in `Mod2` + `B1/B2` in `Mod1B`, `≥ 1.20 mm` tips for `+X`-up printing!)** inside Module 1/2 (keeping mating/sliding/insert bores 100% smooth while leaving inner clearance safe for an optional Bambu Studio `Fuzzy Skin` cylinder modifier).
5. **Design for Assembly (DFA / Buildability) is Co-Equal with Printability (DFM) — MANDATORY:**
   - A pretty enclosure that cannot be physically wired, soldered, tightened, calibrated, and serviced on a real workbench is a design failure *(lesson learned in Concept Rev 4 → fixed in Rev 5; wire continuity verified across 18/18 open probes in Rev 16)*.
   - **No sealed monolithic electronics housings:** Use an **open-top electronics tray + removable `4×M3` flush-counterbored top lid** (with brass `M3` heat-set inserts) so hands, pliers, soldering irons, and screwdrivers have 100% overhead access to `ZK-5KX` rear screw terminals, DIY `NP-FZ100` melt-in Faston contacts, and wire channels (COB chamber notch, `1.8×2.4×2.5 mm` Faston exits, `10×10 mm` divider notch).
   - **No "ship-in-a-bottle" trapped hardware:** Every hardware component (`COB + Uncut Heatsink + 4 Brass Pins + Recessed 50 mm Fan`, `SK23` iris, `Ø 37.90 mm` condenser, `Reflecta 90 mm`, `ZK-5KX`, `LM2577`, `NTC` bakelite perfboard, `NP-FZ100`) must have a verified physical insertion/extraction path (open-airflow 4-brass-pin heatsink mount with twin overhead gantry rails — **no rear fan shroud**; **1-piece Bambu A1 print-pause encapsulated flush circular `SK23` cartridge**; **vertical top-drop-in `NP-FZ100` chute** with bottom DIY Faston blades & ~1/4 proud grab section; open-top dorsal tray + removable `4×M3` lid).
6. **Modular Architecture:**
   - **Module 1 (Front Optical Tube — Rev 19 Tool-Free CW-Locking Detent Front Bayonet):** `Mod1A` (Reflecta 90 mm `Ø 42.25 mm` sleeve + `Ø 48.0 × 3.0 mm` collar relief + keyed `42.0 mm` sliding focus tube + `45°` support-free external flex groove + single top split-collar `M3 × 20` focus lock w/ `5.65 mm` AF hex-socket thumb knob) swaps tool-free via `+60°` CCW insert / `-60°` CW lock + 3-point click-detent with pre-caliper prototype `Mod1C` (Auto Chinon `50 mm f/1.9` Pentax K stub, exact `45.46 mm` FFD, `0.00 mm` bias — **verify `TS02` on calipers after arrival before printing `03_Mod1C`!**). Print-ready STLs & `PRINT_GUIDE_BAMBU_A1.md` export reproducibly via `scripts/export_print_stls.py` → `cad/print_stls_rev19/`.
   - **Module 2 (Aperture Hub, Shared Condenser & Rear Flange):** Flush circular pinch-and-pull drop-in cartridge bay (`Cartridge A` `SK23` iris + **reusable 3-piece twist-lock `Cartridge B` gobo holder** for `Ø 34.0 × 1.00 mm` discs, both parfocal at `X = -1.70 mm`), permanent `Ø 37.90 mm` condenser tangential dome seat & zero-rattle bolted `3×M3` retaining ring (`Ø 53.6 mm`, `R = 23.2 mm` bolt circle), **sculpted `1/4"-20` tripod hill only** (`14.3 × 23.0 mm` flat pad at `X = -16.2 mm`, no Arca rail; hardware type parametric/`TBD`), and **0°-twist Cinema PL / Canon FD-style captive rotating breech-lock ring** (`Ø 77 mm`, `Ø 54.4 mm` spigot, `+40°..+45°` unlock while staying captive, `+72°` service removal *after removing Module 3A first*, compact `Ø 12 × 7 mm` `M3 × 12` lock w/ `3.2 mm` collar centered dead-on Mod 2 thrust lug at **`X = -28.60 mm`**).
   - **Module 3A (Self-Contained DIY 12.4 W COB Rear Module):** Open-airflow **4-brass-pin uncut heatsink mount** (`cob_x_emit = -60.0 mm`, locked **`40.0 mm`** COB → condenser apex gap, `1.5 mm` thermal standoffs, `Ø 2.4 × 15.3 mm` sockets shifted `+0.25 Y / +1.68 Z`, `10.40 mm` closed front wall to PL ring, **vertical `±Z` center fins + angled `±Y` wings + recessed flush 50 mm fan**, **rear fan shroud skipped**) + twin overhead gantry rails (`Z = 30–35 mm`, `+0.82 mm` fan extraction clearance under rear boss pads) + verified-open **`85.2 mm²`** 2-bounce V-chevron light-trap louvers (`0/480` direct light leaks) + `88.0 mm` wide Open-Top Dorsal Chassis Tray & Removable `4×M3` Flush Top Lid (`X = 21.0 mm` front CBs `+0.90 mm` clear of `45°` bevel; `ZK-5KX`, `LM2577`, bakelite perfboard, vertical top-drop-in `NP-FZ100` chute — switchless!).
   - **Module 3B (Godox iT32 Rear Module — Milestone 2 Deferred):** Grips outer flash head housing (never touching Fresnel glass), vent slots, rear open for controls/ports; mates to shared rear flange once Milestone 1 works.

---

## 4. Fabrication, Tolerances & Antigravity CAD Plugin Workflow

- **Materials (Bambu Lab A1):** Print in **normal Black PETG** (no PLA due to ~50–60 °C heatsink/enclosure heat; active NTC/IRLZ24N continuous idle spin + `1.5 mm` standoff air gap + operator supervision protect PETG; `KSD9700` skipped per user). Minimum wall thickness `≥ 1.2 mm` (`≥ 2.4–3.2 mm` at rear flange and structural lugs). Use **Unified `13× M3 × Ø 4.5 mm` mixed-length brass heat-set inserts** (`M3×3/4/5/6 × Ø 4.5 mm`, 4 kit bins = 80 pcs; Phase-4 PETG pilot `Ø 4.15 mm`) + ferretería **`M3` screws** (`11× M3×8`, `1× M3×12`, `1× M3×20`) with printed thumb knobs on the 2 lock screws.
- **Test-Slice-First Workflow (Mandatory):** Before full-length parts, export and print `3–4 mm` thick test rings/collars for Milestone 1:
  1. Permanent Reflecta 90 mm `Ø 42.25 mm` barrel sleeve
  2. `Ø 37.90 mm` beveled condenser seat + flush circular `SK23` (`Ø 37.05 mm`) cartridge bay slice
  3. Uncut heatsink 4-brass-pin socket plate (`Ø 2.40 mm` @ `48.0 × 33.9 mm` C2C)
  4. Sliding focus tube + single split-collar lock interface
  5. Vertical beveled Sony `NP-FZ100` chute + `ZK-5KX` (`71.45 × 38.85 mm`) cutout frame
  *(Deferred to Milestone 2: 6. Godox iT32 head collar.)*
  Test-fit on real hardware and record `±0.1 mm` deltas in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md) before generating final parts.
- **Antigravity CAD Plugin & Solid Edge Handoff Rules:**
  - Generate all 3D parametric B-Rep solids using Google's official Antigravity **CAD and Simulation (`cad`)** plugin (`gemcad-opensource` adapter — `Build123d` or `CadQuery` on OpenCASCADE `OCP`). Do **not** automate Solid Edge via COM for 3D solid modeling.
  - **Real-kernel verification:** Run `os_cad_capabilities_audit()` before first generation; validate every generated solid with `BRepCheck_Analyzer` / watertightness checks (`boundary_half_edges == 0`), additive DFM checks (wall thickness `≥ 1.2 mm`, overhangs, mating clearances), assembly interference/section checks, and inspect outputs in the plugin's interactive 3D viewport.
  - **Single parametric source of truth:** Drive all mating dimensions, tolerances, and bench-measured values in **millimeters** from a shared parametric module (`scripts/params_concept.py` during Concept Mockup, promoted to `scripts/params.py` in Phase 5), synced with [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md). Keep all unmeasured values explicitly `TBD` / placeholder until verified.
  - **Versioned modular scripts:** Persist all part and assembly build scripts in `scripts/` so any module can be cleanly regenerated after measurement updates or test-slice fit deltas.
  - **Clean `.step` handoff for manual Solid Edge fixes:** Build additive geometry first, cuts next, and fillets/chamfers last; export healed, clean B-Rep `.step` files (per-part and full assembly) to `cad/` so the user can import them into **Solid Edge** for manual fixes, Synchronous Technology edits, or native drawings whenever needed.
  - **Print exports:** Export 3D-printable `.stl` / `.3mf` test slices and final parts to `exports/` for Bambu Lab A1 slicing.
  - [`docs/COM_API_VERIFIED.md`](./docs/COM_API_VERIFIED.md) is archived as an optional legacy reference only.

---

## 5. Cross-Device Continuity Protocol (PC ↔ Laptop — Auto-Sync)

Because chat transcripts stay local to each device:
1. At the **start** of a session on either machine, read [`CONTEXT.md`](./CONTEXT.md) and [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md).
2. **Automatically after every substantive reply (do not wait for the user to ask):** Whenever a turn produces new decisions, progress, risks, bench measurements, test-slice fit deltas, or spec/workflow changes, automatically update the affected files (`CONTEXT.md`, `docs/MEASUREMENTS.md`, `AGENTS.md`, `README.md`, and/or `.agents/rules/*`), commit, and push to GitHub before finishing the reply (see [`.agents/rules/auto-sync-docs.md`](./.agents/rules/auto-sync-docs.md)). Skip empty commits on pure Q&A turns with no state change.

---

## 6. Repository Map

- `AGENTS.md` — Permanent project brief & agent operating rules (this file)
- `CONTEXT.md` — Living state, decisions, open risks, and PC ↔ Laptop handoff log
- `.agents/rules/cad-workflow.md` — Auto-loaded Antigravity CAD plugin & Solid Edge `.step` handoff rules
- `.agents/rules/auto-sync-docs.md` — Auto-loaded rule enforcing automatic per-reply file updates, commit, and push
- [`docs/ENGINEERING_PLAN.md`](./docs/ENGINEERING_PLAN.md) — Verified Phase 1 optical, thermal, electrical, mechanical, and DFM engineering review & risk mitigations
- `docs/MEASUREMENTS.md` — Caliper readings, optical bench tests, and test-slice fit deltas
- `docs/COM_API_VERIFIED.md` — *(Archived / optional reference)* Legacy Solid Edge COM protocol notes
- `docs/references/` — Original reference PDFs (Document 1 CAD Master Prompt v4 & Document 2 Workshop/Electronics Guide; note: v4 PDF Solid Edge COM section is superseded by the Antigravity `cad` plugin workflow)
- `scripts/` — Versioned parametric `Build123d` / `CadQuery` CAD generation scripts and shared parameter table (`params_concept.py` now; `params.py` in Phase 5)
- `cad/` — Exported B-Rep `.step` parts/assemblies from the Antigravity `cad` plugin, plus any manually adjusted Solid Edge files (`.par`, `.asm`, `.dft`)
- `exports/` — 3D-printable `.stl` / `.3mf` test slices and final exports for Bambu Lab A1
