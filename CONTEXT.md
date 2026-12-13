# CONTEXT.md — Project State & Cross-Device Handoff

> **Last updated:** 2026-12-13 (Completed Phase 1 `/plan` Engineering Verification; awaiting Phase 2 Design Alignment)
> **Current phase:** Phase 2 — Design Alignment (Phase 1 Engineering Verification complete — see [`docs/ENGINEERING_PLAN.md`](./docs/ENGINEERING_PLAN.md)).
> **CAD geometry status:** None generated yet (per directive: verify engineering plan → align on trade-offs → collect bench measurements → test slices → final CAD).

---

## Progress Checklist

- [x] **Phase 0 — Setup & Context Sync:** Private GitHub repo created with reference PDFs, `AGENTS.md`, `CONTEXT.md`, `docs/MEASUREMENTS.md`, `.agents/rules/cad-workflow.md`, and `.agents/rules/auto-sync-docs.md`; CAD pipeline set to Google's Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d`/`CadQuery` → `.step`/`.stl`/`.3mf`) with optional manual fixes in Solid Edge, and automatic per-reply doc/Git sync enabled.
- [x] **Phase 1 — Engineering Plan Review (`/plan`):** Completed optical, thermal/electrical, mechanical, and DFM risk review in [`docs/ENGINEERING_PLAN.md`](./docs/ENGINEERING_PLAN.md) *(note: connect the Antigravity `cad` plugin and run `os_cad_capabilities_audit()` before Phase 4 CAD generation)*.
- [ ] **Phase 2 — Design Alignment:** Decide on aperture mechanism (high-blade STEP iris vs. precision circular aperture disks vs. both), rear flange interface (`4 × M3` vs. quarter-turn bayonet), tripod mount (`1/4"-20` nut pocket vs. Arca), and filament (`PETG` vs. `ASA`).
- [ ] **Phase 3 — Bench Measurements & Optical Tests ("Grill Me"):** Collect caliper measurements and empirical optical tests in small batches and log them in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md).
- [ ] **Phase 4 — Test-Slice-First Validation:** Generate and print 3–4 mm fit-check collars on Bambu Lab A1 (exported via the Antigravity `cad` plugin); record `±0.1 mm` deltas.
- [ ] **Phase 5 — Parametric CAD Assembly, STEP Handoff & Final Prints:** Generate Modules 1, 2, 3A, 3B via the Antigravity `cad` plugin (`Build123d`/`CadQuery`) with shared parametric dimensions, B-Rep/DFM/interference checks, clean `.step` exports (for optional manual fixes in Solid Edge), and `.stl`/`.3mf` print exports.

---

## Key Observations & Pre-Flagged Notes (From Initial Ingestion)

1. **CAD Tooling Decision (Supersedes v4 PDF Solid Edge COM directive):** On 2026-12-13, the user decided to generate all 3D parametric solids using Google's official Antigravity **CAD and Simulation (`cad`)** plugin (`gemcad-opensource` adapter — `Build123d` / `CadQuery` on OpenCASCADE `OCP`) for cleaner, higher-quality B-Rep geometry, automated `BRepCheck_Analyzer`/watertightness/DFM/clearance checks, and interactive 3D viewport inspection. Exported `.step` files in `cad/` serve as the clean handoff for any manual fixes the user wants to make in **Solid Edge**. [`docs/COM_API_VERIFIED.md`](./docs/COM_API_VERIFIED.md) is archived as an optional reference only (not used for 3D solid generation).
2. **Minor editing artifact in Document 2 (Workshop PDF, pages 4–6):** Pages 1–4 specify the current **LM2577 (12 V) + NTC 10 kΩ + 3296Y 10k + IRLZ24N** fan controller (zero-crossover protoboard layout). However, at the bottom of page 4 through page 5 ("6. Mediciones en mesa..."), text from an older **LM35DZ + LM358** revision accidentally remained before the actual measurement table on page 6 ("5. Mediciones en mesa para pasar a Antigravity"). Use pages 1–4 for the NTC/IRLZ24N build and page 6 for the bench measurement checklist.
3. **Module 1 implicit in Architecture table:** Document 1 Section 3 lists Modules 2, 3A, and 3B in the table while Section 1/2 specifies the Reflecta Agomar 90 mm f/2.8 MC sliding focus tube (Module 1). Keep Module 1 explicitly modeled and mated to Module 2.
4. **Parts in transit (as of 2026-12-13):** User is still waiting on the **LM2577 boost**, **IRLZ24N MOSFET**, **3296Y 10k trimmer**, **Pentium III Slot 1 heatsink**, and **Hosyond ZK-5KX** module. Everything for **Modules 1, 2, and 3B** (Reflecta 90 mm lens, Ø 37.5 mm condenser, Godox iT32) plus `/plan` review, design alignment, optical bench tests (lens/condenser/iT32), and 4 of 5 test-slice collars can proceed immediately; only the **Module 3A** heatsink pocket and powered COB bench test are blocked until arrival.
5. **Phase 1 Engineering Findings (2026-12-13 — see [`docs/ENGINEERING_PLAN.md`](./docs/ENGINEERING_PLAN.md)):**
   - **Conjugate physics & stroke:** Because $4f = 360\text{ mm}$ is the physical minimum aperture-to-subject conjugate sum for $f = 90\text{ mm}$, the `35 cm – 2.0 m` range must be **lens-to-subject throw ($s_o$)** (`~40–45 mm` sliding travel with `≥ 25–30 mm` telescopic overlap and non-marring lock to prevent barrel droop).
   - **Aperture & condenser spacing:** Do not stack an iris and a disk slot in series (`10–14 mm` axial penalty); either use knife-edge Waterhouse disks (`< 2 mm` from condenser) or a swappable same-datum cartridge pocket (`Ø 35.0–35.5 mm` condenser clear aperture).
   - **Thermal & electronics safety:** Verified `IRLZ24N` ($V_{GS(\text{max})} = \pm 16\text{ V}$) is safe on the pre-calibrated `12.0 V` `LM2577` + `10 kΩ NTC` + `3296Y` divider (`~0.48 W` worst-case MOSFET dissipation). Use air-gapped corner heatsink ribs, angled chevron light-trap vents, and continuous quiet idle fan spin to prevent PETG creep and stray light spill.

---

## Hardware & Design Decisions Log

| Decision | Options | Chosen | Date / Notes |
|---|---|---|---|
| CAD generation pipeline | Antigravity `cad` plugin (`Build123d`/`CadQuery` → `.step`/`.stl`/`.3mf`) + manual Solid Edge fixes vs. Solid Edge Python COM automation | **Antigravity `cad` plugin + manual Solid Edge fixes if needed** | 2026-12-13 — Better B-Rep solid quality, real-kernel B-Rep/DFM/interference checks, clean `.step` handoff to Solid Edge; supersedes v4 PDF COM requirement |
| Repo state & Git sync | Manual end-of-session sync vs. automatic per-reply update/commit/push | **Automatic per-reply update, commit & push** | 2026-12-13 — Enforced via `.agents/rules/auto-sync-docs.md` and `AGENTS.md` so PC ↔ Laptop stays synced even if user forgets |
| Aperture mechanism | Commercial/STEP iris vs. circular aperture disks vs. both | *Pending alignment* | Sharp, perfectly round circles are top priority; no gobo/shutter slot |
| Universal rear flange | `4 × M3` bolt flange vs. quarter-turn bayonet (`0.25 mm` clearance) | *Pending alignment* | Must be fast, repeatable, rigid for COB → iT32 swap on tripod |
| Tripod mount | `1/4"-20` nut pocket vs. integrated Arca rail | *Pending alignment* | Placed near assembled center of mass |
| Filament | Matte black PETG vs. Matte black ASA | *Pending alignment* | No PLA (50–60 °C heatsink); walls ≥ 1.2 mm |
| Module 3A electronics packaging | Tethered tripod-leg driver/battery box vs. on-body mount | *Pending alignment* | Tethered pack minimizes rear cantilever & tripod bump during 3A → 3B swap |
| Godox iT32 optical mode | Bare head vs. magnetic diffuser (or thin frosted disk) | *Pending bench test* | Test bare first (~20–40 mm behind condenser) for vertical clipping |

---

## Session Handoff Log

| Date | Machine | Summary of Work | Next Step |
|---|---|---|---|
| 2026-12-13 | PC | Initialized repo structure, imported both reference PDFs and `COM_API_VERIFIED.md`, wrote `AGENTS.md`, `CONTEXT.md`, `docs/MEASUREMENTS.md`, and `.agents/rules/`. | Switch CAD workflow or start Phase 1 (`/plan` engineering review). |
| 2026-12-13 | Cloud / Sync | Updated all project docs and rules (`AGENTS.md`, `CONTEXT.md`, `README.md`, `docs/MEASUREMENTS.md`, `.agents/rules/cad-workflow.md`, archived `docs/COM_API_VERIFIED.md`) to use Google's Antigravity `cad` plugin (`Build123d`/`CadQuery` → `.step`/`.stl`/`.3mf`) for solid generation with manual Solid Edge fixes if needed. | Add automatic per-reply sync rule or start Phase 1 (`/plan`). |
| 2026-12-13 | Cloud / Sync | Added auto-loaded [`.agents/rules/auto-sync-docs.md`](./.agents/rules/auto-sync-docs.md) and updated `AGENTS.md`, `README.md`, and `CONTEXT.md` so Antigravity automatically updates affected repo files, commits, and pushes after every substantive reply. | Review available parallel tasks while waiting on COB electronics/heatsink parts. |
| 2026-12-13 | Cloud / Sync | Logged parts in transit (`LM2577`, `IRLZ24N`, `3296Y 10k` trimmer, Pentium III heatsink, `ZK-5KX`) in `CONTEXT.md` and outlined unblocked tasks (Phase 1 `/plan`, Phase 2 alignment, optical/caliper measurements for Modules 1/2/3B, and 4 of 5 test slices). | User picks which unblocked step to tackle first (recommended: Phase 1 `/plan` review). |
| 2026-12-13 | Cloud / Sync | Completed Phase 1 (`/plan` Engineering Verification) across optics, thermal/electrical, mechanical, and DFM domains; saved full report to [`docs/ENGINEERING_PLAN.md`](./docs/ENGINEERING_PLAN.md) and presented 5 Phase 2 design trade-off questions for user alignment. | User aligns on the 5 Phase 2 choices (aperture mechanism, rear flange, tripod mount, filament, and Module 3A electronics packaging) before starting Phase 3 bench measurements. |
