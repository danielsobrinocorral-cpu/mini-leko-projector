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

Design a 3D-printable (Bambu Lab A1), theatrical-style optical spot projector (Mini Leko) built around an existing **Reflecta Agomar 90 mm f/2.8 MC** projector lens (32.14 mm entrance pupil, 8.1 cm²), with two standardized, interchangeable rear light-source modules sharing one permanently mounted **Ø 37.5 mm asymmetric biconvex condenser lens** in Module 2.

### Light Sources (Interchangeable Rear Modules)
- **Module 3A — DIY 12.4 W LED COB (Milestone 1 — Active Build, Continuous Video, Modeling & Spot Projection, 35 cm – 2.0 m):**
  - 12.4 W flat COB LED (`13.5 × 13.5 × 1.7 mm`, 6500 K, 1610 lm, 120°, `32.2–37.4 V DC`).
  - User-modified **Pentium III Slot 1** black aluminum heatsink (wings cut flush to `~50 × 50 × 25 mm`) + 50 mm 12 V ball-bearing axial fan.
  - Power & thermal regulation (built separately by user; see [`docs/references/Guía de Montaje Físico, Cableado y Mediciones — Módulo COB 12,4 W.pdf`](./docs/references/Gu%C3%ADa%20de%20Montaje%20F%C3%ADsico%2C%20Cableado%20y%20Mediciones%20%E2%80%94%20M%C3%B3dulo%20COB%2012%2C4%20W.pdf)):
    - **Hosyond ZK-5KX** buck-boost CC/CV (`35.5–36.0 V`, `0.34–0.36 A` CC) for the COB.
    - **LM2577** step-up fixed at `12.0 V` feeding a **10 kΩ NTC + 3296Y 10k trimmer + IRLZ24N MOSFET + 1N4007 + 100 µF/50 V** fan controller (skip optional `KSD9700` cutoff; tune for quiet continuous idle spin).
    - **Self-contained packaging on Module 3A:** Houses `ZK-5KX`, `LM2577`, NTC fan protoboard, main power switch cutout, and a **3D-printed slide-in Sony `NP-FZ100` battery slot** (`7.2–8.4 V`, ~58–62 min runtime at 100%, DIY metal spade/wire contacts; skip any 12 V USB-C PD / DC port). Offset saddle keeps both fin-channel exits and rear fan intake 100% clear.
- **Module 3B — Godox iT32 Flash (Milestone 2 — Deferred until COB Milestone 1 is working):**
  - Godox iT32 flash with detachable X5 wireless trigger. *(All Module 3B measurements, test slices, and CAD are deferred until Milestone 1 works; Module 2 preserves the standardized universal rear flange for drop-in expansion.)*
  - When Milestone 2 begins: bench-test **bare first** (`+0.7` to `+1.3` stops output; check ~21 mm vertical Fresnel window across ~20–40 mm behind condenser); verify target apertures (`f/11–f/16` at ISO 100–400) empirically.

---

## 3. Non-Negotiable Optical & Mechanical Constraints

1. **Perfectly sharp circular spots — NO gobo/shutter slot:** Omit the gobo/shutter-blade slot so the aperture plane sits cleanly at the exact focal plane. **Locked Phase 2 choice:** Permanently mount an all-metal **`SK23` mechanical iris** (`Ø 1.5–23.0 mm`, `~Ø 37 mm` OD, 12–14 steel blades, external lever) directly in front of the condenser in Module 2.
2. **Sharp-to-soft edge focus:** **Push-pull keyed sliding lens tube** with `~40–45 mm` parametric travel (`≥ 25–30 mm` telescopic overlap) measured from the **lens principal plane** to the `SK23` blade plane (`~2 m` down to `~35–50 cm`), locked with **non-marring split-collar M3 thumb-screw clamps** (using brass M3 heat-set inserts).
3. **Shared condenser permanently in Module 2 — NO aluminum-tape recycling bay:** Mount the Ø 37.5 mm asymmetric biconvex condenser permanently behind the `SK23` iris in Module 2. Rear interiors stay standard Black PETG (no reflective aluminum tape).
4. **Front of aperture = maximum light absorption:** Model **`4–5` macro `45°` knife-edge circular baffles + camera-lens `45°` V-groove micro-ribs directly in CAD** inside Module 1 (keeping mating/sliding/insert bores 100% smooth while leaving inner clearance safe for an optional Bambu Studio `Fuzzy Skin` cylinder modifier).
5. **Design for Assembly (DFA / Buildability) is Co-Equal with Printability (DFM) — MANDATORY:**
   - A pretty enclosure that cannot be physically wired, soldered, tightened, calibrated, and serviced on a real workbench is a design failure *(lesson learned in Concept Rev 4 → fixed in Rev 5)*.
   - **No sealed monolithic electronics housings:** Use an **open-top electronics tray + removable M3 bolted top lid** (with brass M3 heat-set inserts) so hands, pliers, soldering irons, and screwdrivers have 100% overhead access to `ZK-5KX` rear screw terminals, DIY `NP-FZ100` spade contacts, rocker switch crimps, and wire channels — plus top calibration holes directly over `LM2577` and `3296Y` trimpots.
   - **No "ship-in-a-bottle" trapped hardware:** Every hardware component (`COB + Heatsink + 50 mm Fan`, `SK23` iris, `Ø 37.5 mm` condenser, `Reflecta 90 mm`, `ZK-5KX`, `LM2577`, `NTC` PCB, `NP-FZ100`) must have a verified physical insertion/extraction path (e.g. open-rear heatsink cage + **bolt-on 4×M3 rear fan safety shroud plate**; **1-piece Bambu A1 print-pause encapsulated flush circular `SK23` cartridge**; **vertical top-drop-in `NP-FZ100` chute** with bottom DIY spade pins & ~1/4 proud grab section; open-top dorsal tray + removable 4×M3 lid).
6. **Modular Architecture:**
   - **Module 1 (Front Optical Tube):** Reflecta 90 mm split-collar M3 clamp + keyed sliding focus tube + split-collar focus lock + `45°` baffles/V-groove anti-glare bore.
   - **Module 2 (Aperture Hub, Shared Condenser & Rear Flange):** Permanent `SK23` metal iris at focal plane, permanent Ø 37.5 mm condenser seat & bolted retaining ring, **`1/4"-20` tripod pocket only** near assembled CoM (no Arca rail; hardware type parametric/`TBD`), and **hybrid concentric spigot (`3–4 mm` pilot) + keyed quarter-turn wedge-ramp bayonet + single captive M3 thumb-screw lock** rear flange.
   - **Module 3A (Self-Contained DIY 12.4 W COB Rear Module):** Air-gapped corner-rib pocket (`1.5–2.0 mm` air gap) gripping the cut heatsink while leaving **both fin-channel air exits and rear fan intake 100% unobstructed**, angled chevron light-trap COB-chamber louvers, plus offset electronics saddle (`ZK-5KX`, `LM2577`, NTC fan PCB, power switch, slide-in `NP-FZ100` battery slot); mates to shared rear flange.
   - **Module 3B (Godox iT32 Rear Module — Milestone 2 Deferred):** Grips outer flash head housing (never touching Fresnel glass), vent slots, rear open for controls/ports; mates to shared rear flange once Milestone 1 works.

---

## 4. Fabrication, Tolerances & Antigravity CAD Plugin Workflow

- **Materials (Bambu Lab A1):** Print in **normal Black PETG** (no PLA due to ~50–60 °C heatsink/enclosure heat; active NTC/IRLZ24N continuous idle spin + air-gapped ribs protect PETG). Minimum wall thickness `≥ 1.2 mm` (`≥ 2.4–3.0 mm` at rear bayonet and structural lugs). Use **brass `M3` heat-set inserts** for all M3 locks/clamps/retainers + printed thumb knobs on M3 SHCS.
- **Test-Slice-First Workflow (Mandatory):** Before full-length parts, export and print `3–4 mm` thick test rings/collars for Milestone 1:
  1. Reflecta 90 mm split-collar barrel clamp
  2. Ø 37.5 mm condenser + `SK23` (`~Ø 37 mm`) dual-seat ring
  3. Post-cut heatsink air-gapped corner-rib pocket
  4. Sliding focus tube + split-collar lock interface
  5. Sony `NP-FZ100` slide-in battery profile + `ZK-5KX` cutout frame
  *(Deferred to Milestone 2: 6. Godox iT32 head collar.)*
  Test-fit on real hardware and record `±0.1 mm` deltas in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md) before generating final parts.
- **Antigravity CAD Plugin & Solid Edge Handoff Rules:**
  - Generate all 3D parametric B-Rep solids using Google's official Antigravity **CAD and Simulation (`cad`)** plugin (`gemcad-opensource` adapter — `Build123d` or `CadQuery` on OpenCASCADE `OCP`). Do **not** automate Solid Edge via COM for 3D solid modeling.
  - **Real-kernel verification:** Run `os_cad_capabilities_audit()` before first generation; validate every generated solid with `BRepCheck_Analyzer` / watertightness checks (`boundary_half_edges == 0`), additive DFM checks (wall thickness `≥ 1.2 mm`, overhangs, mating clearances), assembly interference/section checks, and inspect outputs in the plugin's interactive 3D viewport.
  - **Single parametric source of truth:** Drive all mating dimensions, tolerances, and bench-measured values in **millimeters** from a shared parametric module (`scripts/params.py`), synced with [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md). Keep all unmeasured values explicitly `TBD` / placeholder until verified.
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
- `scripts/` — Versioned parametric `Build123d` / `CadQuery` CAD generation scripts and shared parameter table (`params.py`)
- `cad/` — Exported B-Rep `.step` parts/assemblies from the Antigravity `cad` plugin, plus any manually adjusted Solid Edge files (`.par`, `.asm`, `.dft`)
- `exports/` — 3D-printable `.stl` / `.3mf` test slices and final exports for Bambu Lab A1
