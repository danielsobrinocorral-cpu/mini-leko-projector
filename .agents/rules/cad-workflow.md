---
description: Mandatory CAD generation, B-Rep/DFM validation, and Solid Edge STEP handoff rules using Google's Antigravity CAD plugin.
---

# Antigravity CAD Plugin & Solid Edge Handoff Rules

1. **Primary CAD engine:** Generate all 3D parametric B-Rep solids using Google's official Antigravity **CAD and Simulation (`cad`)** plugin (`gemcad-opensource` adapter — `Build123d` or `CadQuery` on OpenCASCADE `OCP`). Do **not** automate Solid Edge via Python COM for 3D solid modeling.
2. **Real-kernel verification & Mandatory DFA (Buildability = Printability):** Run `os_cad_capabilities_audit()` before the first CAD build. Validate every solid with `BRepCheck_Analyzer` / watertightness (`boundary_half_edges == 0`), additive DFM checks (wall thickness ≥ 1.2 mm for PETG, print orientation, mating clearances), **Design for Assembly (DFA / Buildability)** checks (verified physical insertion/extraction paths for all optics/heatsink/fan/electronics, removable bolted service lids, accessible DIY battery spade bulkheads, screwdriver clearance for `ZK-5KX` terminals & trimpots, zero "ship-in-a-bottle" trapped parts), and interactive 3D viewport inspection (assembled + cutaway + assembly-order exploded view).
3. **Single parametric source of truth:** Keep all dimensions in **millimeters** inside a shared parametric module (`scripts/params_concept.py` during Concept Mockup, promoted to `scripts/params.py` in Phase 5) synced with `docs/MEASUREMENTS.md`. Never fabricate or hardcode unverified bench dimensions.
4. **Clean Solid Edge `.step` handoff:** Construct additive base geometry first, cuts/bores next, and fillets/chamfers last so topology stays clean. Export healed `.step` solids/assemblies to `cad/` so the user can import them cleanly into **Solid Edge** for manual fixes, Synchronous Technology edits, or native drawings if needed.
5. **Versioned incremental scripts:** Persist modular per-part and assembly generation scripts in `scripts/` so any module can be cleanly regenerated after measurement or fit-delta updates.
6. **Test-Slice-First:** Generate 3–4 mm fit-check collars (`.stl`/`.3mf` in `exports/` plus `.step` in `cad/`) before full-length parts and log `±0.1 mm` deltas in `docs/MEASUREMENTS.md`.
