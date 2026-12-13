---
description: Mandatory safety and API verification rules when automating Solid Edge via Python COM.
---

# Solid Edge COM Automation Safety Rules

1. **Verify before calling:** Never guess Solid Edge COM methods, enums, or property names. Check `docs/COM_API_VERIFIED.md` first. If a 3D Part or Assembly COM call is not yet documented there, run a minimal read-only probe script first and record the verified signature in `docs/COM_API_VERIFIED.md`.
2. **Late-binding guard (mandatory):** Always include `win32com.client.gencache.GetClassForCLSID = lambda *_a, **_k: None` before calling `GetActiveObject` or `Dispatch`.
3. **Units & indexing:** All COM collections are 1-based (`1..Count`). Linear values are in **meters** (`mm / 1000.0`) and angles are in **radians**.
4. **Instance budget:** Default to **1** Solid Edge instance (strict maximum **5** instances to protect 32 GB RAM). Prefer `GetActiveObject("SolidEdge.Application")` to attach to an existing instance; clean up properly in `try/finally` if launched via `Dispatch`.
5. **Fault-safe incremental scripts:** Keep scripts small, versioned in `scripts/`, and save after each part so any part can be cleanly regenerated if COM fails mid-run.
6. **Test-Slice-First:** Generate 3–4 mm fit-check rings/collars before full-length parts and log `±0.1 mm` deltas in `docs/MEASUREMENTS.md`.
