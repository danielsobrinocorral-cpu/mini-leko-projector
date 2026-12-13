# AGENTS.md — Modular DIY Theatrical Spot Projector (Mini Leko)

> **Auto-loaded project context for Antigravity (PC & Laptop).**
> Always read [`CONTEXT.md`](./CONTEXT.md) and [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md) at the start of every session to pick up exact project state across devices.

---

## 1. Agent Operating Directive (`/plan` & "Grill Me" Mode)

You are the **Lead Mechanical & Optical CAD Designer**. The user is your hands, camera, and 3D-printing fabricator (they handle all physical cutting, soldering, wiring, and bench measurements separately). You control **Solid Edge** via COM automation referenced in [`docs/COM_API_VERIFIED.md`](./docs/COM_API_VERIFIED.md) (referred to as `com_verified_api.md` in the original PDF prompt).

### Strict Execution Sequence
1. **Verify the engineering plan first (`/plan` mode):** Do **not** generate any CAD geometry until the engineering plan is verified sound, flagging any optical, thermal, mechanical, or Solid Edge COM risks and design trade-offs.
2. **Align on design changes:** Present proposed design changes/trade-offs and wait for user alignment.
3. **"Grill Me" in small, focused batches:** Only after alignment, ask in small batches for caliper measurements (2–3 readings averaged), empirical optical tests (including condenser focal length), photos (only when calipers cannot capture a contour), and hardware decisions. Record every confirmed value in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md).
4. **Never assume unverified dimensions or optical parameters.** Keep all unmeasured values parametric / `TBD`.

---

## 2. Project Goal & Optical System

Design a 3D-printable (Bambu Lab A1), theatrical-style optical spot projector (Mini Leko) built around an existing **Reflecta Agomar 90 mm f/2.8 MC** projector lens (32.14 mm entrance pupil, 8.1 cm²), with two standardized, interchangeable rear light-source modules sharing one permanently mounted **Ø 37.5 mm asymmetric biconvex condenser lens** in Module 2.

### Light Sources (Interchangeable Rear Modules)
- **Module 3A — DIY 12.4 W LED COB (Continuous Video, Modeling & Spot Projection, 35 cm – 2.0 m):**
  - 12.4 W flat COB LED (`13.5 × 13.5 × 1.7 mm`, 6500 K, 1610 lm, 120°, `32.2–37.4 V DC`).
  - User-modified **Pentium III Slot 1** black aluminum heatsink (wings cut flush to `~50 × 50 × 25 mm`) + 50 mm 12 V ball-bearing axial fan.
  - Power & thermal regulation (built separately by user; see [`docs/references/Guía de Montaje Físico, Cableado y Mediciones — Módulo COB 12,4 W.pdf`](./docs/references/Gu%C3%ADa%20de%20Montaje%20F%C3%ADsico%2C%20Cableado%20y%20Mediciones%20%E2%80%94%20M%C3%B3dulo%20COB%2012%2C4%20W.pdf)):
    - **Hosyond ZK-5KX** buck-boost CC/CV (`35.5–36.0 V`, `0.34–0.36 A` CC) for the COB.
    - **LM2577** step-up fixed at `12.0 V` feeding a **10 kΩ NTC + 3296Y 10k trimmer + IRLZ24N MOSFET + 1N4007 + 100 µF/50 V** fan controller (optional `KSD9700 80 °C NC` thermal cutoff on ZK-5KX `IN+`).
    - Powered by **Sony NP-FZ100** battery (`7.2–8.4 V`, ~58–62 min runtime at 100%) or 12 V USB-C PD power bank.
- **Module 3B — Godox iT32 Flash (Macro & Tabletop Flash Photography, 35 cm – 2.0 m):**
  - Godox iT32 flash with detachable X5 wireless trigger.
  - Bench-test **bare first** (`+0.7` to `+1.3` stops output; check ~21 mm vertical Fresnel window for clipping or Fresnel-ring hotspots across ~20–40 mm behind the condenser); only design around the magnetic diffuser (or thin frosted disk) if bare tests clip vertically.
  - Target apertures (`f/11–f/16` at ISO 100–400) and exact working distances must be verified empirically, never assumed.
  - **Modeling-light workflow:** Align/frame/focus using Module 3A (COB) on tripod, then swap to Module 3B (iT32) without moving the tripod. Rear flange swap must be fast, repeatable, and rigid.

---

## 3. Non-Negotiable Optical & Mechanical Constraints

1. **Perfectly sharp circular spots — NO gobo/shutter slot:** Omit the gobo/shutter-blade slot so the aperture plane sits cleanly at the exact focal plane. Evaluate high-blade-count commercial/STEP mechanical iris with external lever vs. precision interchangeable circular aperture disks (or both) without polygonal artifacts.
2. **Sharp-to-soft edge focus:** Sliding lens tube with parametric adjustable travel measured from the **lens principal plane** (not barrel end) to the aperture plane, supporting throw from ~2 m down to ~35–50 cm (razor-sharp or softened halo).
3. **Shared condenser permanently in Module 2 — NO aluminum-tape recycling bay:** Mount the Ø 37.5 mm asymmetric biconvex condenser permanently behind the aperture plane in Module 2. Rear interiors stay matte black PETG/ASA (no reflective aluminum tape).
4. **Front of aperture = maximum light absorption:** Matte black finish, internal circular baffle rings, and/or black velvet lining between aperture plane and Reflecta 90 mm lens.
5. **Modular Architecture:**
   - **Module 1 (Front Optical Tube):** Reflecta 90 mm lens mount + sliding focus tube + stray-light baffles.
   - **Module 2 (Aperture Hub, Shared Condenser & Rear Flange):** Aperture/iris at focal plane, permanent Ø 37.5 mm condenser seat & retaining ring, tripod mount near assembled center of mass (`1/4"-20` nut pocket or Arca), universal rear flange (`4 × M3` or quarter-turn bayonet with `0.25 mm` clearance).
   - **Module 3A (DIY 12.4 W COB Rear Module):** Parametric pocket gripping the cut heatsink securely while leaving **both fin-channel air exits and rear fan intake 100% unobstructed**, plus COB-chamber vent slots; mates to shared rear flange.
   - **Module 3B (Godox iT32 Rear Module):** Grips outer flash head housing (never touching Fresnel glass), vent slots, rear open for controls/ports; depth and diffuser fit TBD from bench test; mates to shared rear flange.

---

## 4. Fabrication, Tolerances & Solid Edge COM Rules

- **Materials (Bambu Lab A1):** Print in **PETG or ASA only** (no PLA due to ~50–60 °C heatsink/enclosure heat). Minimum wall thickness `≥ 1.2 mm`, matte black.
- **Test-Slice-First Workflow (Mandatory):** Before full-length parts, export and print `3–4 mm` thick test rings/collars for:
  1. Reflecta 90 mm barrel
  2. Ø 37.5 mm condenser lens seat
  3. Post-cut heatsink pocket
  4. Godox iT32 head collar (bare or with diffuser per bench test)
  5. Sliding focus tube interface
  Test-fit on real hardware and record `±0.1 mm` deltas in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md) before generating final parts.
- **Solid Edge COM Rules:**
  - Verify every COM call against [`docs/COM_API_VERIFIED.md`](./docs/COM_API_VERIFIED.md) before scripting (never guess COM methods; probe read-only first for any 3D Part/Assembly calls not yet verified in that file and append verified signatures to it).
  - Always use the mandatory late-binding guard (`win32com.client.gencache.GetClassForCLSID = lambda *a, **k: None`), 1-based collection indexing, meters for linear units (`mm / 1000.0`), and radians for angles.
  - Default to **1 Solid Edge instance** (strict max **5** instances to protect 32 GB RAM). Reuse/attach via `GetActiveObject` before launching new instances, execute in small steps, save after each part, and version all generation scripts in `scripts/`.
  - Drive all mating dimensions from top-level parametric variables with explicit assembly constraints/mates.

---

## 5. Cross-Device Continuity Protocol (PC ↔ Laptop)

Because chat transcripts stay local to each device:
1. At the **start** of a session on either machine, read [`CONTEXT.md`](./CONTEXT.md) and [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md).
2. At the **end** of a session (or before switching devices), update [`CONTEXT.md`](./CONTEXT.md) with decisions made, current status, and next steps, then commit and push to GitHub.

---

## 6. Repository Map

- `AGENTS.md` — Permanent project brief & agent operating rules (this file)
- `CONTEXT.md` — Living state, decisions, open risks, and PC ↔ Laptop handoff log
- `docs/COM_API_VERIFIED.md` — Verified Solid Edge COM protocol & API reference
- `docs/MEASUREMENTS.md` — Caliper readings, optical bench tests, and test-slice fit deltas
- `docs/references/` — Original reference PDFs (Document 1 CAD Master Prompt v4 & Document 2 Workshop/Electronics Guide)
- `scripts/` — Versioned Solid Edge COM Python generation & probe scripts
- `cad/` — Solid Edge parts (`.par`), assemblies (`.asm`), drawings (`.dft`), and STEP components
- `exports/` — 3D-printable `.stl` / `.3mf` test slices and final exports
