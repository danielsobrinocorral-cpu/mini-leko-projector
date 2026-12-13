# CONTEXT.md — Project State & Cross-Device Handoff

> **Last updated:** 2026-12-13 (PC)
> **Current phase:** Phase 0 — Repository initialized. Ready for **Phase 1 (`/plan` Engineering Verification)**.
> **CAD geometry status:** None generated yet (per directive: verify engineering plan → align on trade-offs → collect bench measurements → test slices → final CAD).

---

## Progress Checklist

- [x] **Phase 0 — Setup & Context Sync:** Private GitHub repo created with reference PDFs, `docs/COM_API_VERIFIED.md`, `AGENTS.md`, `CONTEXT.md`, and `docs/MEASUREMENTS.md`.
- [ ] **Phase 1 — Engineering Plan Review (`/plan`):** Review optical, thermal, mechanical, and Solid Edge COM risks; verify 3D Part/Assembly COM methods beyond the Draft APIs currently documented in `docs/COM_API_VERIFIED.md`.
- [ ] **Phase 2 — Design Alignment:** Decide on aperture mechanism (high-blade STEP iris vs. precision circular aperture disks vs. both), rear flange interface (`4 × M3` vs. quarter-turn bayonet), tripod mount (`1/4"-20` nut pocket vs. Arca), and filament (`PETG` vs. `ASA`).
- [ ] **Phase 3 — Bench Measurements & Optical Tests ("Grill Me"):** Collect caliper measurements and empirical optical tests in small batches and log them in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md).
- [ ] **Phase 4 — Test-Slice-First Validation:** Generate and print 3–4 mm fit-check collars on Bambu Lab A1; record `±0.1 mm` deltas.
- [ ] **Phase 5 — Parametric Solid Edge Assembly & Final Prints:** Generate Modules 1, 2, 3A, 3B with parametric links and explicit assembly mates.

---

## Key Observations & Pre-Flagged Notes (From Initial Ingestion)

1. **`docs/COM_API_VERIFIED.md` scope note:** The verified API file copied from the user's Downloads (`COM_API_VERIFIED.md`, v226.00.01.04) thoroughly verifies `SolidEdge.Application` lifecycle, `DraftDocument`, `DrawingViews`, dimensions, and `.step` conversion via `OpenWithTemplate`, but **does not yet document 3D Part modeling (`Models.AddFiniteExtrudedProtrusion`, `Profiles`, `Variables`, etc.) or `AssemblyDocument` (`Occurrences`, `Relations3d`) COM calls**. Before writing 3D CAD generation scripts, we should run a small read-only probe script against Solid Edge and append verified 3D Part/Assembly signatures to `docs/COM_API_VERIFIED.md`.
2. **Minor editing artifact in Document 2 (Workshop PDF, pages 4–6):** Pages 1–4 specify the current **LM2577 (12 V) + NTC 10 kΩ + 3296Y 10k + IRLZ24N** fan controller (zero-crossover protoboard layout). However, at the bottom of page 4 through page 5 ("6. Mediciones en mesa..."), text from an older **LM35DZ + LM358** revision accidentally remained before the actual measurement table on page 6 ("5. Mediciones en mesa para pasar a Antigravity"). Use pages 1–4 for the NTC/IRLZ24N build and page 6 for the bench measurement checklist.
3. **Module 1 implicit in Architecture table:** Document 1 Section 3 lists Modules 2, 3A, and 3B in the table while Section 1/2 specifies the Reflecta Agomar 90 mm f/2.8 MC sliding focus tube (Module 1). Keep Module 1 explicitly modeled and mated to Module 2.

---

## Hardware & Design Decisions Log

| Decision | Options | Chosen | Date / Notes |
|---|---|---|---|
| Aperture mechanism | Commercial/STEP iris vs. circular aperture disks vs. both | *Pending alignment* | Sharp, perfectly round circles are top priority; no gobo/shutter slot |
| Universal rear flange | `4 × M3` bolt flange vs. quarter-turn bayonet (`0.25 mm` clearance) | *Pending alignment* | Must be fast, repeatable, rigid for COB → iT32 swap on tripod |
| Tripod mount | `1/4"-20` nut pocket vs. integrated Arca rail | *Pending alignment* | Placed near assembled center of mass |
| Filament | Matte black PETG vs. Matte black ASA | *Pending alignment* | No PLA (50–60 °C heatsink); walls ≥ 1.2 mm |
| Godox iT32 optical mode | Bare head vs. magnetic diffuser (or thin frosted disk) | *Pending bench test* | Test bare first (~20–40 mm behind condenser) for vertical clipping |

---

## Session Handoff Log

| Date | Machine | Summary of Work | Next Step |
|---|---|---|---|
| 2026-12-13 | PC | Initialized repo structure, imported both reference PDFs and `COM_API_VERIFIED.md`, wrote `AGENTS.md`, `CONTEXT.md`, `docs/MEASUREMENTS.md`, and `.agents/rules/`. | Open this repo in Antigravity on PC or laptop and start Phase 1 (`/plan` engineering review of the Mini Leko spec). |
