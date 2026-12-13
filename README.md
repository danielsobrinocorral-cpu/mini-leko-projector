# Modular DIY Theatrical Spot Projector (Mini Leko)

3D-printable (Bambu Lab A1) modular theatrical spot projector built around a **Reflecta Agomar 90 mm f/2.8 MC** lens, a permanently mounted **Ø 37.5 mm asymmetric biconvex condenser lens**, and two interchangeable rear light modules:
- **Module 3A:** DIY 12.4 W LED COB + cut Pentium III Slot 1 heatsink + 50 mm 12 V thermally regulated fan
- **Module 3B:** Godox iT32 flash (bare or with magnetic diffuser, pending bench test)

CAD is generated parametrically in **Solid Edge** via Python COM automation.

---

## Working Across PC & Laptop (Antigravity Context Sync)

Chat histories in Antigravity are stored locally per device, so **all persistent project context lives in this repository**:

| File | Purpose |
|---|---|
| [`AGENTS.md`](./AGENTS.md) | Permanent project specification, optical/mechanical rules, and Solid Edge COM guidelines (auto-loaded by Antigravity) |
| [`CONTEXT.md`](./CONTEXT.md) | Living progress tracker, open risks, decisions log, and session handoff notes |
| [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md) | Caliper readings, optical bench tests, and Bambu Lab A1 test-slice fit deltas |
| [`docs/COM_API_VERIFIED.md`](./docs/COM_API_VERIFIED.md) | Verified Solid Edge COM protocol & API reference |
| [`docs/references/`](./docs/references/) | Original specification PDFs (CAD Master Prompt v4 & COB Workshop/Electronics Guide) |

### Setup on your laptop
```powershell
git clone https://github.com/danielsobrinocorral-cpu/mini-leko-projector.git
cd mini-leko-projector
```
Then open this folder as your workspace in Antigravity.

### Quick handoff habit when switching machines
1. Before leaving one machine, ask Antigravity: *"Update `CONTEXT.md` (and `docs/MEASUREMENTS.md` if needed), commit, and push."*
2. On the other machine: `git pull`, open a chat, and say *"Read `CONTEXT.md` and let's continue."*
