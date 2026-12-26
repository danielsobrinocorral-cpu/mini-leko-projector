# Modular DIY Theatrical Spot Projector (Mini Leko)

3D-printable (Bambu Lab A1, normal Black PETG) modular theatrical spot projector built around a **Reflecta Agomar 90 mm f/2.8 MC** lens, a permanently mounted **Ø 37.90 mm asymmetric biconvex condenser lens**, and a standardized universal rear flange supporting interchangeable rear light modules:
- **Milestone 1 (Active): Modules 1 + 2 (tool-free CW-locking 3-lug detent front bayonet [`Mod1A` Reflecta 90 mm + pre-caliper `Mod1C` Chinon 50 mm PK stub] + flush circular drop-in `SK23` all-metal iris `1.52–23.51 mm` [`1.80/5.20` asym] & reusable 3-piece twist-lock gobo holder `Cartridge B` accepting thin flat swappable `Ø 34.0 × 1.00 mm` PETG gobo discs + `Ø 37.90 mm` condenser + sculpted `1/4"-20` tripod hill) + self-contained Module 3A** (`12.4 W` LED COB [`Ø 9.3 mm` LES, locked **`40.0 mm`** gap!] + **uncut** Pentium III Slot 1 heatsink [`103.4/134.3 × 47.3 × 29.5 mm`, 4 brass pins] + recessed flush 50 mm 12 V NTC/IRLZ24N Source-Follower fan [`LM2577 = 15.3 V`, `LVP = 6.2 V`, fan shroud skipped] + switchless `88.0 mm` Open-Top Dorsal Tray & `4×M3` Flush Lid, **`13× M3 × Ø 4.5 mm`** mixed-length inserts, anti-rotation hex-socket M3 thumb knobs, `ZK-5KX`, `LM2577` `43×21×13`, bakelite perfboard `30×27×20`, vertical `NP-FZ100` chute w/ no-trim Fastons). **Rev 19 print-ready STLs & test slices:** [`cad/print_stls_rev19/`](./cad/print_stls_rev19/) via reproducible [`scripts/export_print_stls.py`](./scripts/export_print_stls.py).
- **Milestone 2 (Expansion — Deferred until COB works): Module 3B** (Godox iT32 flash via the universal rear flange)

CAD solids are generated parametrically using Google's Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d` / `CadQuery` on OpenCASCADE), exported as clean **`.step`** files (for optional manual fixes in **Solid Edge**) and **`.stl` / `.3mf`** meshes for 3D printing on the Bambu Lab A1. **Design for Assembly (DFA / real-world buildability, wiring, soldering & serviceability) is enforced as strictly co-equal with 3D printability (DFM).**

---

## Working Across PC & Laptop (Antigravity Context Sync)

Chat histories in Antigravity are stored locally per device, so **all persistent project context lives in this repository**:

| File | Purpose |
|---|---|
| [`AGENTS.md`](./AGENTS.md) | Permanent project specification, optical/mechanical rules, and Antigravity CAD plugin workflow (auto-loaded by Antigravity) |
| [`CONTEXT.md`](./CONTEXT.md) | Living progress tracker, open risks, decisions log, and session handoff notes |
| [`docs/ENGINEERING_PLAN.md`](./docs/ENGINEERING_PLAN.md) | Verified Phase 1 optical, thermal, electrical, mechanical, and DFM/DFA engineering review & risk mitigations |
| [`docs/AUDIT_REPORT.md`](./docs/AUDIT_REPORT.md) | Historical Rev 10 → Rev 11 zero-trust audit snapshot (banner links to Rev 16, Rev 17 & **Rev 19** full-repo/CAD zero-trust audits) |
| [`docs/BENCH_MEASUREMENT_GUIDE.md`](./docs/BENCH_MEASUREMENT_GUIDE.md) | Step-by-step caliper & optical bench measurement instructions + copy-paste reply template (Batch 1 at home & Batch 2 on arrival) |
| [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md) | Caliper readings, optical bench tests, and Bambu Lab A1 test-slice fit deltas |
| [`docs/Mini_Leko_BOM_Materials.xlsx`](./docs/Mini_Leko_BOM_Materials.xlsx) | Complete itemized Excel Bill of Materials (`BOM_Materials` + `Cost_Summary` with live formulas, Conectrol/Amazon EUR prices, build module mapping, status, and explicitly skipped items) |
| [`.agents/rules/cad-workflow.md`](./.agents/rules/cad-workflow.md) | Auto-loaded parametric CAD generation, B-Rep/DFM validation, and Solid Edge `.step` handoff rules |
| [`.agents/rules/auto-sync-docs.md`](./.agents/rules/auto-sync-docs.md) | Auto-loaded rule requiring Antigravity to update repo state files, commit, and push automatically after every substantive reply |
| [`docs/COM_API_VERIFIED.md`](./docs/COM_API_VERIFIED.md) | *(Archived / optional reference)* Legacy Solid Edge COM protocol notes — no longer used for 3D solid generation |
| [`docs/references/`](./docs/references/) | Original specification PDFs (CAD Master Prompt v4 & COB Workshop/Electronics Guide; note: v4 PDF Solid Edge COM section is superseded by the Antigravity `cad` plugin workflow) |

### Setup on your laptop / PC
1. Clone and open the repository in Antigravity:
   ```powershell
   git clone https://github.com/danielsobrinocorral-cpu/mini-leko-projector.git
   cd mini-leko-projector
   ```
2. Install / enable Google's **CAD and Simulation (`cad`)** plugin in Antigravity (`Customizations > Marketplace > CAD and Simulation`, or `agy plugin install cad`).

### Switching machines (Auto-Sync Enabled)
- **Automatic after every reply:** Antigravity automatically updates `CONTEXT.md` (and `docs/MEASUREMENTS.md` / specs when applicable), commits, and pushes after every substantive reply so you don't have to remember.
- **On the other machine:** Just run `git pull`, open a chat, and say *"Read `CONTEXT.md` and let's continue."*
