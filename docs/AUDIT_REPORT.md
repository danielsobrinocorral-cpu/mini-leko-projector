# Independent Full Repository, Math & CAD Audit (2026-12-16) — ✅ Historical Rev 10 → Rev 11 Snapshot

> **Historical Snapshot Notice (2026-12-24):** This report documents the original **Rev 10 → Rev 11** zero-trust audit (2026-12-16/17). **Active CAD is now Rev 16**, which completed a **second full zero-trust audit** resolving **17 findings (5 CRITICAL, 5 HIGH, 3 MEDIUM, 4 LOW)** on top of Rev 15: locked **`40.0 mm`** COB → condenser gap (`cob_x_emit_mm = -60.0 mm`), `Ø 48.0 × 3.0 mm` Reflecta collar relief, `88.0 mm` canopy, unified **`13× M3 × Ø 4.5 mm`** mixed-length brass inserts (`11× M3×8`, `1× M3×12`, **`1× M3×20`** focus lock w/ real knob head pockets!), open wire paths across all 3 Module 3A transitions (`18/18` open probes), Phase-4 Faston slot-roof clearance (`1.25 mm` overhang → `0.0000 mm³` shifted), true `≤ 45.0°` support-free baffles (`0` `< 1.20 mm` PETG wall violations across all 12 printed parts), flush `3.0 mm` lid CBs (`Z_top = 88.0`), `LVP = 6.2 V`, updated Excel BOM & 5-page Workshop Guide PDF. See [`CONTEXT.md`](../CONTEXT.md) and [`ENGINEERING_PLAN.md`](./ENGINEERING_PLAN.md) for current Rev 16 specs.
>
> **Resolution Status (2026-12-17):** **100% of Rev 10 CAD defects (`C1–C7`, `M1–M3`) and cross-document/BOM discrepancies (§4) were fixed in Rev 11** and independently re-verified via OpenCASCADE `gemcad_check_step` (`34/34` valid closed solids, `0` interferences `0.0 mm³`, `0` floating parts, **zero `< 1.20 mm` wall violations across all 13 printed PETG parts**), kinematic sweeps, 2D BFS airflow + 123-ray light-leak checks, and formula audits. See **§5** below for exact before/after proof!
>
> **Original Scope (2026-12-16):** Zero-trust audit of every calculation, optical/electrical/thermal assumption, cross-document claim, Excel BOM formula, raw measurement photo, and **Rev 10** 3D CAD geometry ([`scripts/params_concept.py`](../scripts/params_concept.py), [`scripts/build_concept_mockup.py`](../scripts/build_concept_mockup.py), [`cad/CONCEPT_MOCKUP_milestone1_assembled.step`](../cad/CONCEPT_MOCKUP_milestone1_assembled.step)).  
> **Method:** Every equation was independently re-derived from raw measured inputs in Python (`numpy`/`scipy`, exact Snell ray-tracing, beam bending, OpenCASCADE B-Rep/kinematic/point-in-solid/DFM checks via `build123d` & `gemcad_check_step`). Nothing from prior docs was accepted on faith.

---

## 1. Executive Verdict

- **Static B-Rep Check:** Rev 10's `34/34` valid closed solids, `0.0 mm³` static overlap across `561` pairs, and `1` connected component are **verified true**.
- **However, static zero-overlap hid 7 critical functional/printable defects in Rev 10** that would prevent the physical projector from unlocking, focusing, actuating its iris, venting its COB chamber, accepting M3 fasteners, or printing cleanly on the Bambu Lab A1:
  1. **Cinema PL Ring (`Part 2E`) cannot unlock Module 3A** at `±45°` (`105.5 mm³` overlap), **loses captivity** at `60°`, and its **M3 lock knob collides** (`67.9 mm³` into Dorsal Tray at `-45°`; drops `2.5 mm` below the tripod pad at `+45°`) while its screw tip **floats `4.0 mm` in mid-air** `0.5 mm` behind Module 2!
  2. **`Mod3A_Part1` chevron light-trap vents are 100% sealed solid** (zero airflow path from COB chamber to outside — invalidating the `~+20–25 °C` vented chamber thermal assumption).
  3. **`Mod3A_Part3A` Dorsal Tray has all 4 Top-Lid M3 insert holes blown out into open cavities** (`5/12` to `9/12` perimeter solid) **plus a `0.20 mm` unprintable paper wall** between the `NP-FZ100` battery chute and PCB bay.
  4. **`SK23` lever extension sleeve jams at `±34°`** (`64°` usable sweep vs **`85.3°` required**): the `Ø 8 mm` knob hits the cartridge pinch arms at `±34°`, and the `Ø 3.8 mm` stem hits the `±44°` slot walls (`254.5 mm³` overlap at `±42.65°`).
  5. **`Mod2` condenser retainer M3 SHCS heads (`R_max = 25.95 mm`) collide with `Mod2`'s `R = 25.60 mm` bore wall (`-0.35 mm`)**, and both beveled cradle lips touch only the sharp `0.91 mm` glass edge corner (`+0.52 / +0.41 mm` gap at `r = 17.4 mm`).
  6. **`Mod1A ↔ Mod1B` focus clamp drops to `0.0/16 mm` grip at `dx = +12 mm` (`35 cm` macro focus)** and `2.0/16 mm` at full-OUT (clamping onto the `-0.35 mm` recessed relief zone), bore overlap drops to **`24.5 mm`** (`< 25 mm` spec), `Mod1A`'s flex relief punches a `2.4 × 34 mm` open light-leak slot into the bore, and `Mod1B` has only **2** macro baffles (not 3 or 4–5) plus a `0.40 mm` razor lip at `X = 48.0 mm`.
  7. **`Cartridge A` (`SK23`) print-pause encapsulation has `0.70 mm` walls (`< 1.2 mm` min)**, `±2.0 mm` overhanging outer trim preventing flat bed placement, zero axial relief over the exposed rotating `SK23` actuation ring/C-clip (high seizure risk), `0.76 mm` lever-sleeve wall, and **PETG detent insertion stress of `62.3 MPa`** (`2.97%` strain, above PETG `~50 MPa` yield).
- **Math & Physics Audit:** Core thin-lens, étendue, power-draw, optical-watt, battery polarity, and `55.93 €` Excel BOM arithmetic **check out**, but **4 physical assumptions need correction**: (a) `f/0.90` condenser has **`16.8 mm` spherical aberration** (best focus is `17.8 mm` behind rear vertex, not `28.6 mm`, and flipping causes marginal-ray TIR); (b) Reflecta sun reading (`~30 mm`) conflicts with the `35.8 mm` infinity fit by `5.8 mm` (risking `0.0 mm` inward defocus margin) + photo shows a `~1.5–2 mm` stepped collar under the knurled head; (c) `IRLZ24N + NTC` acts as a steep **`~3–6 °C` narrow-band thermostat**, not a gentle linear ramp; (d) fan shroud open area is **`59.6%`** (`68.2%` active annulus), not `>82%`, and true CoM sits **`15.5–26.2 mm` forward** of the `X = -16.2 mm` tripod screw.

---

## 2. Independent Math & Physics Re-Derivation Scorecard

### 2.1 Optical System — Reflecta Agomar 90 mm f/2.8 MC

| Claim / Formula | Doc Value | Re-Derived Value | Verdict |
|---|---|---|---|
| Entrance pupil `D = f / N` & area | `32.14 mm`, `8.1 cm²` | `32.143 mm`, `8.11 cm²` | **PASS** |
| Thin-lens `s_i` (`2.0 m / 1.0 m / 0.50 m / 0.35 m`) | `94.24 / 98.90 / 109.76 / 121.15 mm` | `94.24 / 98.90 / 109.76 / 121.15 mm` | **PASS** |
| Travel `2.0 m → 0.35 m` / `∞ → 0.35 m` | `26.91 mm` / `31.15 mm` | `26.91 mm` / `31.15 mm` | **PASS** |
| Min total conjugate `4f` (`1:1`) | `360 mm` (`s_o = s_i = 180 mm`) | `360.0 mm` | **PASS** |
| Max `SK23` (`Ø 23.51 mm`) spot Ø (`0.35 / 0.50 / 1.0 / 2.0 m`) | `6.8 / 10.7 / 23.8 / 49.9 cm` | `6.8 / 10.7 / 23.8 / 49.9 cm` | **PASS** *(note `ENGINEERING_PLAN.md` §2.2 still lists old `Ø 23.0 mm` spots `6.6–48.8 cm`)* |
| Bench focus fit (`2.0 m = 40`, `0.5 m = 55`, `0.35 m = 60 mm`) | `δ_H ≈ 30 mm → D_∞ ≈ 35.8 mm`, `~6 mm` inward margin to `30 mm` | With `a = 30 mm`: predicts `D(0.5) = 54.23` (`-0.77 mm`), `D(0.35) = 63.76` (**`+3.76 mm` error!**). Free-`a` fit at `f = 90` yields unphysical `a = 78.1 mm`, `D_∞ = 36.8 mm`. **Conflicts with sun-to-card `~30 mm` reading by `5.8–6.8 mm`!** | **WARN — RE-VERIFY `D_∞`** *(if true `D_∞ ≈ 30 mm`, inward defocus margin = **`0.0 mm`**!)* |
| Reflecta smooth `Ø 42.25 mm` barrel length | `67.5 mm` (`83.0 - 15.5`) | Raw photo [`reflecta_90mm_side_ortho_ruler.jpg`](./photos/batch1/reflecta_90mm_side_ortho_ruler.jpg) clearly shows a **`~1.5–2.0 mm` wider stepped collar** immediately under the `15.5 mm` knurled head → smooth `Ø 42.25 mm` length is likely **`~65.5 mm`**, not `67.5 mm`! | **WARN — CALIPER STEPPED COLLAR** |

### 2.2 Shared Asymmetric Biconvex Condenser (`Ø 37.90 mm`, `t = 13.00 mm`)

| Claim / Formula | Doc Value | Re-Derived Value (`n = 1.52`, exact Snell ray trace) | Verdict |
|---|---|---|---|
| Surface sags (`R1 = 28.1`, `R2 = 40.1`, `r = 18.95`) | `7.33 mm` / `4.77 mm` (`sum + 0.91 = 13.01 mm`) | `7.35 mm` / `4.76 mm` (`sum + 0.91 = 13.02 mm`) | **PASS** |
| Thick-lens paraxial `EFL` / `BFL` | `33.8 mm` (`MEASUREMENTS.md`) vs `34.0 mm` (`ENGINEERING_PLAN.md`); `BFL = 28.3 mm` | **`EFL = 33.99 mm`**, **`BFL (behind rear flat vertex) = 28.61 mm`**, `f/# = 0.90` | **MINOR DRIFT (`0.2–0.3 mm`)** |
| Real spherical aberration (`h = 1 → 17.4 mm`) | Not calculated | Paraxial `28.58 mm` → `h = 11`: `24.12 mm` → `h = 17.4`: **`11.82 mm`** (**`16.79 mm` LSA!**). Min-RMS best focus = **`17.84 mm` behind rear vertex** (`23.06 mm` from rim center — explains `23–28 mm` sun bench test!). | **CRITICAL INSIGHT** |
| Flipped orientation (`flat → SK23`) | "More spherical aberration" | Marginal rays at `h = 17.4 mm` suffer **Total Internal Reflection (TIR)**; best focus drops to `15.46 mm` (`3.09 mm` RMS blur). | **STRONGER CONFIRMATION** |
| `COB → Condenser` spacing (`27.0 mm` placeholder) | "`27.0 mm` matches `28.3 mm` BFL" | `27 mm` is near *paraxial collimated* focus → paraxial gate edge irradiance drops to **`57%` at `2.0 m`** (`69%` at `0.35 m`). True Köhler (imaging COB into Reflecta pupil) requires COB **`~46–50 mm` from condenser principal plane (`~40–45 mm` from rear vertex)**, filling `46–50%` of pupil area at `2.0 m` (`87–96%` at `0.35 m`). | **BENCH-TEST MANDATORY (`20–45 mm`)** |

### 2.3 Photometric Étendue, Lumens, Lux & Video Exposure

| Throw (`s_o`) | Étendue Ceiling (`LES = 11.0 / 10.5 / 9.0 mm`) | Re-Derived Output (`1200–1610 lm`, `T_g=0.88`, `T_c=0.80`, `LES=11`) | Re-Derived Illuminance (`lux`) | `1/50 s` Exposure (`C=250`, ISO 100 / 400) | Verdict vs. `ENGINEERING_PLAN.md` §2.4 |
|---|---|---|---|---|---|
| **`0.35 m`** | `7.9%` / `8.7%` / `11.8%` | `67 – 90 lm` | `18,400 – 24,700 lux` | `f/12.1–14.1` / `f/24.3–28.1` | **PASS** (doc `66–89 lm`, `18–24.5k lux`, `f/13 / f/25`) |
| **`0.50 m`** | `9.6%` / `10.5%` / `14.3%` | `81 – 109 lm` | `9,000 – 12,100 lux` | `f/8.5–9.8` / `f/17.0–19.6` | **PASS** (doc `80–107 lm`, `8.9–11.9k lux`, `f/9 / f/18`) |
| **`1.0 m`** | `11.8%` / `12.9%` / `17.6%` | `99 – 133 lm` | `2,240 – 3,000 lux` | `f/4.2–4.9` / `f/8.5–9.8` | **PASS** (doc `98–131 lm`, `2.2–3.0k lux`, `f/4.6 / f/9`) |
| **`2.0 m`** | `12.9%` / `14.2%` / `19.3%` | `109 – 146 lm` | `558 – 748 lux` | `f/2.1–2.4` / `f/4.2–4.9` | **PASS** (doc `107–144 lm`, `550–740 lux`, `f/2.3 / f/4.5`) |

> **Critical Caveats:** (1) COB **LES diameter is unmeasured** (`13.5 mm` is ceramic package); ceiling scales as `1 / LES²`. (2) `T_cond = 0.80` assumes clean Köhler coupling — with `16.8 mm` spherical aberration and `46–50%` Köhler pupil fill at `2.0 m`, real output at `2.0 m` may be **20–40% lower** unless LES is `< 10 mm`.

### 2.4 Electrical, Battery & Thermal Calculations

| Claim / Calculation | Doc Value | Re-Derived Value | Verdict |
|---|---|---|---|
| `NTC 10 kΩ + 3296Y (2 kΩ)` divider (`12.0 V`) | `2.0 V @ 25 °C`, `~4.8 V @ 55 °C` (`NTC ≈ 3.0 kΩ`) | `B = 3950 K`: `2.00 V @ 25 °C`, `4.82 V @ 55 °C` (`2,978 Ω`). (`B = 3435 K`: `4.37 V`, `3,488 Ω`). | **PASS** |
| Fan ramp smoothness (`IRLZ24N`) | "Saturates the fan smoothly to full speed" | Divider slope is `41–74 mV/K`, while `IRLZ24N` high `g_fs` sweeps `0.06–0.15 A` over `~0.2–0.4 V` `V_GS` → **full idle-to-max transition spans only `~3–6 °C`** (+ negative `V_th` tempco `-4..-6 mV/K`). Acts as a **steep narrow-band thermostat**, not a wide linear ramp. | **WARN — SENSITIVE TUNING** |
| Worst-case `IRLZ24N` linear heat | `~0.48 W` (`~+30 °C` rise) | Resistive fan (`0.06–0.15 A`): `P_max = V²/(4R) = 0.18–0.45 W` (`+11..+28 °C` @ `62 °C/W`). Doc `0.48 W` = `4 V × 0.12 A` conservative bound. Safe bare TO-220. | **PASS** |
| `ZK-5KX` boost ratio & battery draw (`12.6 W` COB) | `18.3 W`, `2.54 A @ 7.2 V`, `2.77 A @ 6.6 V`, `50–55 min` (PDF/BOM still say `14.5–15.2 W`, `58–62 min`) | Boost ratio `4.23×` (`8.4 V`) to **`5.38×`** (`6.6 V`). `18.3 W` arithmetic (`2.54 / 2.77 A`) is exact; `16.4 Wh / 18.3 W = 53.8 min` (100% nameplate). At realistic `90%` usable energy before `6.6 V` under `~2.5 A` load: **`48–54 min`** (`80–85%` `ZK-5KX` eff). `5 A` switch has `1.8×` margin. | **PASS (`ENGINEERING_PLAN`), STALE IN PDF & BOM** |
| Optical-watt & COB chamber thermal budget | `3.9–5.0 W` opt, `7.6–8.7 W` heatsink, `23–29%` (`1.0–1.2 W`) into condenser, `3.0–3.8 W` on `75 cm²` (`40–50 mW/cm²`, `~+20–25 °C` *with chevron vents*) | `1200–1610 lm / (300–330 lm/W)` = `3.64–5.37 W` opt → `7.0–9.0 W` heatsink. Lambertian fraction `sin²(atan(17.4 / 27..31.8))` = **`23.1–29.3%`**. Flux `40–51 mW/cm²`. **HOWEVER, CAD chevron vents are 100% SEALED SOLID** → `~+20–25 °C` vented assumption is **INVALID in Rev 10!** | **MATH PASS / CAD INVALIDATES VENTING** |
| `NP-FZ100` polarity (`npfz100_belly_face_ortho_ruler.jpg`) | Looking down chute (flat belly `-X` near you, bevels `+X` away): LEFT (`+Y`) = `(-)`, RIGHT (`-Y`) = `(+)` | Verified directly from raw belly photo (`+` left, `-` right with pins UP) via `180°` X-axis flip → pins DOWN puts `(+)` on RIGHT (`-Y`) and `(-)` on LEFT (`+Y`). Matches `build_concept_mockup.py` lines 1124–1125! | **PASS (PHOTO-VERIFIED)** |
| Excel BOM arithmetic (`Mini_Leko_BOM_Materials.xlsx`) | `55.93 €` (`35.93 €` Conectrol/Amazon + `20.00 €` `SK23`), live formulas | `20 + 5.20 + 5.99 + 17.99 + 5.00 + 1.30 + 0.45 = 55.93 €`. All `=E*G`, `SUM`, `COUNTIF`, `SUMIF` verified exact. **Stale counts:** `15` M3 inserts/screws (Rev 10 needs **`17`** + spares!), `0.35 kg` PETG (Rev 10 is `466.7 cm³` = `385 g` @ 65% fill + Cartridge B + test slices → **`~0.45–0.50 kg`**!). | **MATH PASS / COUNTS STALE** |

---

## 3. Critical CAD & Mechanical Defects Caught in Rev 10 (`CONCEPT_MOCKUP_milestone1_assembled.step`)

| # | Severity | Part(s) | Verified Geometric / Kinematic Defect | Required Fix for Rev 11 |
|---|---|---|---|---|
| **C1** | **CRITICAL** | `Mod2_Part2E` (PL Ring), `Mod2`, `Mod3A_Part1`, `Mod3A_Part3A` | **Cinema PL Breech-Lock fails all 3 functions:** (a) Module 3A ears (`47°` @ `0°/120°/240°`) & PL rear lugs (`51°` @ `0°/120°/240°`) still collide by **`105.5 mm³` at `±45°`** (`4.3 mm³` even at `±60°`!); (b) rotating to `60°` drops front thrust-lug captivity from `544.5 → 17.6 mm³` (ring falls off when unlocking!); (c) M3 lock knob hits Dorsal Tray at `-45°` (**`67.9 mm³`**), drops to `Z = -44.5 mm` at `+45°` (`2.5 mm` below tripod pad!), and its screw tip stops at `Y = -36.5, X = -30.5` — **`4.0 mm` radial air gap** outside Mod 2's `R = 32.5` journal & **`0.5 mm` behind** Mod 2's `X = -30.0` rear face! | Narrow ears & rear lugs to `30°` with `50°` cutouts so `40–45°` clears cleanly (`0 mm³`); decouple front captivity (bolt-on retaining collar or phased `90°` assembly angle with hard `45°` stop pin); move M3 lock into a fixed radial boss on Mod 2 (or limit swing to `+0°..+35°` with screw engaging a real flat on Mod 2 at `X = -27.5`, `R = 32.5`). |
| **C2** | **CRITICAL** | `Mod3A_Part1` (Heatsink Cage) | **Chevron light-trap vents are 100% SEALED SOLID:** BFS point-in-solid grid at `Z = 0` proves a solid `1.5–2.0 mm` PETG wall at `Y = 34.0` completely blocks inner and outer chevron legs, and `X = -41.5` never breaches the `R = 21.0` inner COB wall (`Y = 21..24` solid). | Overlap inner and outer angled cuts into an open intermediate labyrinth plenum (`Y = 27..35`) and ensure inner leg breaks cleanly into `R = 21.0` while verifying `0` straight line-of-sight rays from COB LES. |
| **C3** | **CRITICAL** | `Mod3A_Part3A` (Dorsal Tray) | **All 4 Top-Lid M3 insert holes blow out into interior cavities** (`(-85, ±39, 80.75)` only `5/12` ring points solid — >50% open into `ZK-5KX` bay; `(+27.5, ±39, 71.5)` `8/12–9/12` solid). **Plus `0.20 mm` paper-thin divider wall** between `NP-FZ100` chute (`Y = -1.00`) and PCB bay (`Y = -0.80`) — unprintable on `0.4 mm` nozzle! | Add `8 × 8 mm` inward corner insert bosses at all 4 lid screw points (keeping `≥ 1.6 mm` wall around every `Ø 4.6 mm` insert) and widen the chute-to-PCB divider to **`≥ 1.8–2.0 mm`** (shift PCB bay to `Y ≥ +1.0 mm` or widen canopy `+2 mm`). |
| **C4** | **CRITICAL** | `Mod2_CartridgeA`, `Mod2_SK23_Lever_Extension` | **Iris lever jams at `±34°` (`64°` usable vs `85.3°` required!):** `Ø 8.0 mm` outer knob hits pinch-release arms (`Z = ±26.6..27.9`) at `±34°`, and `Ø 3.8 mm` stem hits the `±44°` slot walls (**`254.5 mm³`** at `±42.65°`) because the slot ignores `±5.3°` stem-radius allowance (`arcsin(1.9 / 20.5)`). Lever sleeve wall is also **`0.76 mm`** (`< 1.2 mm`). | Widen arc slot to **`±51°` (`102°`)** (clearing `±42.65°` + `±5.3°` stem + `3°` margin), move/recess pinch tabs or lower lever knob clearance, and thicken sleeve stem to `Ø 4.7 mm` (`1.2 mm` wall) inside a `5.4 mm` axial slot (or use a longer M2/M2.5 steel screw). |
| **C5** | **CRITICAL** | `Mod2_Condenser_Retainer`, `Mod2` | **M3 SHCS heads (`Ø 5.5 mm`, `R_max = 25.95 mm`) collide with `Mod2` retainer bore (`R = 25.60 mm`, `-0.35 mm`)!** Also, both front & rear beveled lips touch ONLY the `0.91 mm` glass corner (`r = 18.95`) with `+0.52 / +0.41 mm` axial gaps at `r = 17.4` instead of seating tangentially on the glass domes. | Expand `Mod2` retainer bore & ring OD to `Ø 53.6 mm` (`R = 26.8 mm` → `+0.85 mm` screw-head clearance), or recess counterbores/use M2.5; match bevel angles to true surface tangents (`~39°` front, `~27°` rear) contacting at `r ≈ 17.8–18.2 mm`. |
| **C6** | **CRITICAL** | `Mod1A`, `Mod1B` | **Focus clamp loses grip across half the stroke:** `Mod1A` clamp (`X = 66..82`) has **`0.0/16 mm` grip on `r = 27` lands at `dx = +12 mm` (`35 cm` macro)** and `2.0/16 mm` at full-OUT (`dx = +24 mm`), clamping onto the `-0.35 mm` relief zone! Bore overlap drops to **`24.5 mm`** (`< 25 mm` spec). `Mod1A` flex relief (`X = 64..66.4`, `Y = ±17`) cuts a **wide-open `2.4 × 34 mm` light-leak slot** through the barrel. `Mod1B` has only **2** macro baffles (not 3 or 4–5) and a **`0.40 mm` thin wall** at `X = 48.0`. | Remove the mid-tube `-0.35 mm` relief on `Mod1B` (keep continuous `r = 27.0 mm` sliding OD along `X = 33.5..104.0` → **`16/16 mm` grip everywhere!**), extend `Mod1A` forward `+2 mm` (`X = 84`) for `26.5 mm` overlap, seal the split-collar behind an internal stepped baffle/liner (or use a non-slotted tangential brass-tipped shoe screw), add 2 more baffles, and thicken `X = 48.0` stop to `≥ 1.6 mm`. |
| **C7** | **CRITICAL** | `Mod2_CartridgeA` (Print-Pause & Detents) | **4 printability/reliability traps:** (a) Front/rear walls over `SK23` are **`0.70 mm`** (`< 1.2 mm`); (b) `12.4 mm` outer curved trim (`X = -6.2..+6.2`) overhangs `2.0 mm` on BOTH faces of `8.4 mm` body, preventing flat bed placement for print-pause; (c) `0.0 mm` axial pocket over exposed `SK23` rotating ring/C-clip risks **fusing/seizing the iris**; (d) `0.75 mm` detent bump generates **`62.3 MPa` (`2.97%` strain)** on insertion snap-over (exceeds PETG `~50 MPa` yield!). | Make Cartridge A `9.6 mm` thick (`1.2 mm` front/rear walls) with a `0.4 mm` axial clearance step over `SK23`'s rotating ring (clamping only the stationary outer perimeter), make one face of outer trim flush for flat bed printing (or switch to 2-piece bolted cartridge!), and reduce detent bump to `0.45 mm` + thin arm to `1.8 mm` total (`< 25 MPa`). |
| **M1** | **MEDIUM** | `Mod3A_Part2` (Fan Shroud) | **Open area is `59.6%` (`68.2%` active annulus)**, NOT `>82%` as documented. | Thin spokes (`1.8 → 1.2 mm`) & reduce from 6 to 4 radial spokes + 1 outer ring (`~76–80%` open) or update docs to realistic `~65–75%`. |
| **M2** | **MEDIUM** | Assembly CoM & Tripod Pad | **True CoM is `X = +3.9 mm` (`-0.7` to `+10.0 mm` over stroke)** (`~962 g` @ 65% fill) — **`15.5–26.2 mm` forward** of the `X = -16.2 mm` tripod screw (not "dead-on"), and flat pad is `14.3 × 23.0 mm` (not `18.5 × 23.0 mm`). | Acceptable (`~0.25 N·m` forward torque on a tripod head), or shift tripod hill forward slightly (`X = -14 mm`) / update docs truthfully. |
| **M3** | **MEDIUM** | `Mod1A/1B/2/2E/3A` Overhangs | Even printed vertically (`X` = Z), `Part 2E` has dual opposite-facing undercut hooks (`X = -27.2..-25` & `-36..-33.2`), `Mod3A_Part1` has 90° heatsink-cage ledges, and `Mod3A_Part3A` has a curved `R = 39.5` belly + stepped floor requiring supports. | Add `45°` print-friendly chamfers where possible and document explicit support zones before Phase 4 slicing. |

---

## 4. Cross-Document Contradictions & Stale Numbers to Sync

1. **`docs/ENGINEERING_PLAN.md`:**
   - §2.2 line 49 still lists old `Ø 23.0 mm` spot sizes (`6.6 / 10.5 / 23.3 / 48.8 cm`) and `12–14 steel blades` (verified: `23.51 mm`, `12` blades, `6.8 / 10.7 / 23.8 / 49.9 cm`).
   - §3.1 line 90 & §3.2 line 107 still recommend adding `KSD9700`, contradicting §5 item 6 and §6 item 5 (locked user decision to skip `KSD9700`).
   - §4 Risk M1 line 120 still describes the old `"quarter-turn wedge-ramp bayonet"` instead of the Cinema PL ring.
   - §4 Risk M2 line 124 still says `18.5 × 23.0 mm` tripod pad centered at `X = -20.0 mm` (actual Rev 10 flat pad is `14.3 × 23.0 mm` centered at `X = -16.2 mm`).
   - §6 items 1–4 mark the PL ring, condenser retainer, focus stroke grip, and Module 3A DFA as `"✅ FIXED IN REV 10"` — must be reopened until **C1–C7** are resolved in Rev 11.
2. **`docs/MEASUREMENTS.md` vs `docs/ENGINEERING_PLAN.md`:**
   - Condenser `EFL`: `33.8 mm` / `BFL 28.3 mm` in `MEASUREMENTS.md` vs `34.0 mm` in `ENGINEERING_PLAN.md` (exact `n = 1.52`: `EFL = 33.99 mm`, paraxial `BFL = 28.61 mm`, best-focus `17.84 mm`).
   - `MEASUREMENTS.md` line 93 still says `"hybrid rear bayonet flange"`.
3. **`docs/Mini_Leko_BOM_Materials.xlsx`:**
   - `SK23` (`R6`) and `ZK-5KX` (`R9`) still say `"Ordered / In Transit"` with old generic specs (`75 × 39 mm` cutout, `12–14` blades).
   - `M3` inserts/screws (`R20–21`) list `15 pcs` (Rev 10 needs **`17`** + spares → `20 pcs`).
   - Filament (`R23`) estimates `0.35 kg` (realistic Rev 10 + test slices = **`~0.45–0.50 kg`**).
   - `NP-FZ100` (`R17`) still says `~58–62 min` (realistic = `~48–55 min`).
   - `R20/28/29` still say `"bayonet"`.
4. **`AGENTS.md` / `CONTEXT.md` / `scripts/params_concept.py`:**
   - `AGENTS.md` line 43 says `4–5` macro baffles; `build_concept_mockup.py` docstring says `3x`; actual CAD has **`2`**.
   - `params_concept.py` line 116 says `26 mm` overlap at full-OUT; actual Rev 10 overlap is **`24.5 mm`**.
   - `params_concept.py` line 21 says vents at `X = -68..-52 mm`; `build_concept_mockup.py` line 806–807 puts them at `X = -74..-54 mm`.
   - `CONTEXT.md` lines 3, 62–83 state `>82%` shroud open area, CoM dead-on tripod screw, and all 4 audit fixes complete — needs update to reflect this independent audit.

---

## 5. Rev 11 Verified Resolution Scorecard (2026-12-17)

Every finding in §§3–4 was fixed in [`scripts/params_concept.py`](../scripts/params_concept.py), [`scripts/build_concept_mockup.py`](../scripts/build_concept_mockup.py), [`cad/CONCEPT_MOCKUP_milestone1_{assembled,cutaway,exploded}.step`](../cad/CONCEPT_MOCKUP_milestone1_assembled.step), [`docs/ENGINEERING_PLAN.md`](./ENGINEERING_PLAN.md), [`docs/MEASUREMENTS.md`](./MEASUREMENTS.md), [`docs/BENCH_MEASUREMENT_GUIDE.md`](./BENCH_MEASUREMENT_GUIDE.md), [`docs/Mini_Leko_BOM_Materials.xlsx`](./Mini_Leko_BOM_Materials.xlsx), [`AGENTS.md`](../AGENTS.md), and [`CONTEXT.md`](../CONTEXT.md), and independently re-verified:

| Audit ID | Rev 10 Failure | Rev 11 Independently Verified Result | Status |
|---|---|---|---|
| **Static B-Rep & DFM** | `34/34` valid, `0` overlaps, but 5 PETG parts `< 1.2 mm` wall (`0.20–1.09 mm`) | **`34/34` valid closed solids, `0` overlaps (`0.0 mm³`), `1` connected component, ZERO `< 1.20 mm` wall violations across all 13 printed PETG parts!** | **✅ VERIFIED** |
| **C1 — Cinema PL Ring** | `105.5 mm³` unlock block @ `±45°`; captivity drops to `17.6 mm³` @ `60°`; M3 knob hits Tray (`67.9 mm³`) / tripod (`-44.5 mm`) & floats `4 mm` in air | **`0.00 mm³` unlock @ `+40°/+45°`** (`263.2 / 210.6 mm³` captivity preserved!); **`0.00 mm³` service removal @ `+72°`**; **`0.00 mm³` Tray & Tripod clearance (`Z >= -39.2 mm` vs `-42.0 mm`)**; M3 screw tip clamps Mod 2 thrust lug directly at `X = -28.6, Y = -35.2 mm`! | **✅ VERIFIED** |
| **C2 — COB Chevron Vents** | 100% sealed solid (`Y = 34` wall + `Y = 21..24` blockage) | **`102 mm²` 2-bounce V-chevron channels:** 2D point-in-solid BFS (`Y = 19 → 40`) = **`OPEN!`**, straight-ray light-leak check = **`0/123 rays`**! | **✅ VERIFIED** |
| **C3 — Dorsal Tray Bosses & Wall** | All 4 lid inserts blown out (`5/12–9/12` solid); `0.20 mm` battery divider | **`12/12` solid PETG ring points around ALL 4 Top-Lid M3 inserts** (`45°` support-free corner bosses, `1.45–1.95 mm` walls) + **`2.20 mm` battery-to-PCB divider** (`87.0 mm` canopy)! | **✅ VERIFIED** |
| **C4 & C7 — Cartridge A & `SK23` Sweep** | Lever jams @ `±34°` (`254.5 mm³` @ `±42.65°`); `0.70 mm` walls; overhanging bed trim; rotating-ring seize risk; `0.76 mm` sleeve; `62.3 MPa` detent stress | **`0.000 mm³` interference across full `-44°..+44°` sweep!** `10.4 mm` cartridge (`1.70 mm` walls), **100% flush `-X` flat bed face (`X = -5.20`)**, `0.40 mm` rotating-ring clearance relief, `Ø 4.8 mm` sleeve (`1.26 mm` wall), **`8.9 MPa` (`5.6×` FoS)** low-stress `0.45 mm` PETG detent arms! | **✅ VERIFIED** |
| **C5 — Condenser Retainer & Bevels** | M3 SHCS heads hit bore (`-0.35 mm`); sharp corner-only glass contact | `Ø 53.6 mm` retainer / `Ø 54.4 mm` spigot = **`+0.85 mm` M3 SHCS head clearance** & **`+0.40 mm` extraction clearance**; true tangential dome bevels (`39.7°` front, `26.7°` rear @ `r = 18.0 mm`)! | **✅ VERIFIED** |
| **C6 — Focus Clamp, Overlap & Baffles** | `0/16 mm` grip @ `35 cm` macro; `24.5 mm` overlap; open `2.4×34 mm` light-leak slot; only `2` baffles; `0.40 mm` stop lip | **`16.0/16.0 mm` continuous clamp grip across ENTIRE `42 mm` stroke**, **`26.5 mm` full-OUT overlap**, external-only light-tight flex groove (`1.5 mm` inner barrier), **`4` true `45°` macro baffles**, `2.4 mm` solid lens stop! | **✅ VERIFIED** |
| **M1 — Fan Shroud Open Area** | `59.6%` open (claimed `>82%`) | Streamlined 4-spoke + 1-ring finger-safe grille = **`82.2%` full bore / `84.9%` active blade annulus open!** | **✅ VERIFIED** |
| **M2 / M3 / §4 — Docs & BOM Sync** | Stale BOM (`15` inserts, `0.35 kg`, `SK23`/`ZK-5KX` in transit), stale `ENGINEERING_PLAN.md`, `MEASUREMENTS.md`, `AGENTS.md`, `CONTEXT.md` | All docs & `Mini_Leko_BOM_Materials.xlsx` synced (`20` M3 inserts/screws, `0.48 kg` PETG, `SK23`/`ZK-5KX` marked arrived, exact `33.99 mm` EFL / `16.8 mm` LSA, honest CoM & `14.3×23 mm` pad, `55.93 €` intact)! | **✅ VERIFIED** |

> **Remaining Physical Bench Gates (User Action Only — Updated 2026-12-17 Switchless Rev 11b):**
> 1. Optional 10-second caliper check on the `~1.5–2.0 mm` stepped collar directly under Reflecta's `Ø 62 mm` knurled head (`D_∞` skyline re-check skipped — `40 mm @ 2.0 m` already leaves `10 mm` inward headroom to `30.0 mm`!).
> 2. Batch 1 calipers on `M3` inserts/SHCS, `1/4"-20` hardware, and thin brass blade stock *(main power switch omitted — `33/33` valid closed solids!)*.
> 3. Mandatory Batch 2 bench sweep (`20–45 mm` `COB → condenser`) + real brightness/thermal check once Conectrol parts arrive!
