# Engineering Plan & Phase 1/2 Architecture Verification

> **Date:** 2026-12-13 *(Synced to **Rev 13b** on 2026-12-21 — see [`AUDIT_REPORT.md`](./AUDIT_REPORT.md) for historical Rev 10→11 snapshot)*  
> **Phase:** Phase 3 Bench Measurements & Optical Tests (Milestone 1: Modules 1 + 2 + 3A; Module 3B Deferred)  
> **CAD Status:** Hybrid Real (Batch 1 + `SK23` + `ZK-5KX` + **Uncut Pentium III Heatsink / 4 Brass Pins / COB Offset / `Ø 9.3 mm` LES** + `M2/M4` Inserts) + Placeholder Concept Mockup **Rev 13b (Zero-`M3`, Switchless, No Fan Shroud, Bakelite Perfboard)** (`cad/CONCEPT_MOCKUP_milestone1_{assembled,cutaway,exploded}.step`; `11× M2×4×3.2` + `2× M4 [6×6 & 4×6]`; all 9 active `tol_*` knobs wired at nominal `0.00 mm` until Phase 4; no final print exports yet)

---

## 1. Executive Verdict

The 4-module architecture—**Module 1** (Front Sliding Optical Tube for the Reflecta Agomar 90 mm f/2.8 MC), **Module 2** (Central Aperture Hub + Permanent `Ø 37.90 mm` Condenser + Universal Rear Flange), **Module 3A** (`12.4 W` DIY COB Head), and **Module 3B** (Godox iT32 Flash Head)—is **sound and manufacturable on the Bambu Lab A1**, subject to the optical (`O1–O6`), thermal/electrical (`T1–T2`), and mechanical/DFM (`M1–M3`) risks and design refinements documented below.

All unverified dimensions and optical parameters remain explicitly `TBD` / parametric in [`docs/MEASUREMENTS.md`](./MEASUREMENTS.md) pending Phase 3 bench tests and caliper readings.

---

## 2. Optical Verification & Flagged Risks

### 2.1 Conjugate Physics & Focus Travel (`Reflecta Agomar 90 mm f/2.8 MC`, Entrance Pupil `Ø 32.14 mm`, `8.1 cm²`)

Applying the thin-lens equation $s_i = \frac{f \cdot s_o}{s_o - f}$ with nominal focal length $f = 90\text{ mm}$ (measured from the lens rear principal plane $H'$ to the aperture plane):

| Object Throw ($s_o$, front principal plane $H$ to target) | Image Conjugate ($s_i$, $H'$ to aperture plane) | Extension Delta ($\Delta = s_i - 90\text{ mm}$) | Approximate Magnification ($M = s_o / s_i$) |
|---|---|---|---|
| $\infty$ | `90.00 mm` | `0.00 mm` | — |
| `2000 mm` (`2.0 m`) | `94.24 mm` | `+4.24 mm` | `~21.2×` |
| `500 mm` (`0.50 m`) | `109.76 mm` | `+19.76 mm` | `~4.56×` |
| `350 mm` (`0.35 m`) | `121.15 mm` | `+31.15 mm` | `~2.89×` |

- **Risk O1 — Minimum Total Conjugate Distance ($4f = 360\text{ mm}$):**  
  For $f = 90\text{ mm}$, the theoretical minimum total aperture-to-subject distance for a real focused image is $4f = 360\text{ mm}$ (at $1:1$ magnification, $s_o = s_i = 180\text{ mm}$).  
  *Mitigation:* Define the `35 cm – 2.0 m` operating range strictly as **lens-to-subject throw ($s_o$)** (yielding $M \approx 2.89\times$ at `35 cm` and $M \approx 21.2\times$ at `2.0 m`), not total projector-back-to-subject distance. Empirical focal-plane offsets from the rear barrel face will be measured in Phase 3.

- **Risk O2 — Required Sliding Focus Stroke (`~40–45 mm`) & Telescopic Droop:**  
  Focusing from `2.0 m` down to `35 cm` requires `26.91 mm` of travel (`31.15 mm` relative to $\infty$). Adding `±5–10 mm` for deliberate soft-halo defocus requires **`~40–45 mm` of linear sliding travel**. At full macro extension, insufficient tube overlap lets the heavy glass Reflecta barrel sag and decenter off the optical axis.  
  *Mitigation:* Design Module 1 with **`≥ 25–30 mm` minimum telescopic bearing overlap** at maximum extension, supported by a continuous `r = 27.0 mm` sliding land (`XY` fit dialed via Test Slice #4), an anti-rotation keyway, and a non-marring split-collar `M4` thumb-screw focus lock.

### 2.2 Shared Condenser (`Ø 37.90 mm` Verified Asymmetric Biconvex) & Aperture Mechanism

- **Risk O3 — Condenser Clear Aperture, `f/0.90` Spherical Aberration & Orientation Lock:**  
  A `1.55 mm` radial beveled cradle on the verified `Ø 37.90 mm` condenser leaves **`Ø 34.80 mm` clear optical diameter**. Exact thick-lens calculation ($n = 1.52$, $R_1 = 28.16\text{ mm}$, $R_2 = -40.06\text{ mm}$, $t = 13.00\text{ mm}$) gives **`EFL = 33.99 mm` (`f/0.90`)** and paraxial **`BFL = 28.61 mm`** behind the rear flat vertex. Exact Snell ray-tracing reveals **`16.8 mm` longitudinal spherical aberration** (min-RMS best focus = **`17.84 mm`** behind rear vertex / `23.06 mm` from rim center, matching the `23–28 mm` sun bench test), and proves that **flipping the lens (`flat → SK23`) causes marginal-ray Total Internal Reflection (TIR)** at $h = 17.4\text{ mm}$!  
  *Mitigation:* Seat the condenser permanently in Module 2 with the **flatter face (`R = 40.06 mm`) rearward toward COB** and **steeper face (`R = 28.16 mm`) forward toward `SK23`** using true tangential spherical-dome cradle bevels (`39.7°` front, `26.7°` rear, contacting at `r = 18.0 mm`). Bench-sweep `COB → condenser` across **`20–45 mm`** (collimated vs. Köhler) before printing Module 3A.

- **Risk O4 — Aperture Mechanism (Polygonal Artifacts vs. Axial Stackup Trap & 3D-Printed Iris Feasibility):**  
  - Standard 12–18 blade COTS mechanical irises exhibit visible polygonal chord facets when stopped down (`< Ø 8–10 mm`) under razor-sharp focus and introduce `~0.8–1.5 mm` of blade-stack axial thickness (plus `~5–8 mm` housing depth).  
  - Precision circular **Waterhouse stop disks** with a `45°` knife-edge bevel leaving a `0.2–0.3 mm` land on the focal-datum side produce 100% geometrically round spots down to `Ø 1–2 mm` while allowing a `< 2 mm` condenser-to-aperture axial gap.  
  - **Axial Stackup Trap to Avoid:** Permanently stacking a mechanical iris (`5–8 mm`) *and* a disk slot (`3–4 mm`) *in series* pushes the condenser `10–14 mm` behind the focal plane, causing severe light loss and edge vignetting.  
  - **3D-Printed Focal-Plane Iris Feasibility Verdict (Rejected):** Unlike out-of-focus camera lenses, an FFF plastic iris at the Leko focal plane fails on three counts: (1) thin `~0.6 mm` black PETG blades stopped down intercept `~3–4 W` of concentrated beam with no metallic heat sink, reaching `75–95 °C` and warping/binding; (2) overlapping printable blades stack `~2.5–5 mm` deep along `Z`, blurring one side of the projected circle while Z-gaps leak starburst slits; and (3) `~2 mm` printable pivot pins restrict a `Ø 35 mm` iris to `~6–12` blades with noticeable polygon edges.  
  - **Chosen `SK23` All-Metal Iris Verification (`Ø 1.52–23.51 mm` verified, `Ø 37.05 × 7.0 mm`, `12` steel blades, `85.3°` sweep, blades `1.80 mm` from shallow face / `5.20 mm` from deep lever side — verified 2026-12-22):** Mount **shallow `1.80 mm` face toward condenser** so steel blades sit maximally close to the condenser while the lever pin sits forward on the `5.20 mm` side. Zero surface lux / `f/` loss (it acts as a focal-plane field stop, not a pupil stop), reduced condenser-edge chromatic fringing inside `Ø 23.51 mm`, easier bare `iT32` vertical fill in future Milestone 2, and projected spot diameters of **`6.8 cm @ 35 cm`**, **`10.7 cm @ 50 cm`**, **`23.8 cm @ 1.0 m`**, and **`49.9 cm @ 2.0 m`** with the `90 mm` lens. Encapsulated inside flush circular `Cartridge A` (`10.4 mm` thick, `1.70 mm` walls, `0.40 mm` rotating-ring clearance relief, `104°` arc slot — update axial blade/lever offset for asymmetric `1.8/5.2 mm` geometry in next CAD rev!).
  - **3D-Printed Gobo Thermal & Nozzle Spec (Verified 2026-12-22/23):** User owns a **`0.2 mm` nozzle** (`>= 0.38–0.44 mm` features) and **Light Grey PETG**. At `12.4 W` (`~1.4–2.0 W` optical across `Ø 24 mm`, `~0.35–0.52 W/cm²`), **pure Black PETG** (`α ≈ 0.95`) reaches `~139–175 °C` and warps/sags; **Light Grey PETG** (`α ≈ 0.45`, opaque at `1.0 mm`) stays `~59–70 °C` at 50% and `~72–88 °C` on open ribs at 100%; **white/silver COB-side backing** drops full-power temp to `~60–72 °C` (safe in PETG).

### 2.3 Front-Tube Stray Light & Godox iT32 Optical Parity

- **Risk O5 — Grazing-Angle FFF Sheen & Sliding Seam Light Leaks:**  
  Even matte black filament reflects grazing rays along horizontal FFF layer lines, reducing projected spot contrast, and any unbaffled slot or sliding seam leaks light.  
  *Mitigation:* Include `3–4` internal `45°` knife-edge circular baffle rings inside Module 1 sized just outside the limiting ray cone, an optional `0.5–0.8 mm` wall recess for adhesive black velvet/flocking lining between the aperture and Reflecta lens, and stepped labyrinth light traps at all sliding/module seams.

- **Risk O6 — COB ↔ iT32 Beam Cone Mismatch & Fresnel Glass Clearance:**  
  The bare Godox iT32 Fresnel window is narrow vertically (`~21 mm`), risking top/bottom aperture clipping or Fresnel-ring hotspots across `~20–40 mm` behind the condenser. Removing the magnetic diffuser gains `~0.7–1.3` stops if vertical fill is uniform.  
  *Mitigation:* Bench-test bare iT32 first in Phase 3 across `~20–40 mm` behind the condenser for full-aperture uniformity, edge-sharpness parity with the COB modeling view, and real `f/` exposure (`f/11–f/16` at ISO 100–400). Module 3B will grip only the outer head housing with a positive mechanical stop **`≥ 1.5–2.0 mm` clear of the Fresnel face**, leaving clearance for the lower modeling LED, tilt hinge, rear screen/controls, USB-C/sync ports, and X5 trigger.

### 2.4 Photometric Lumen & Lux Budget (Étendue Audit — Updated 2026-12-21 for Verified `Ø 9.3 mm` LES!)

A first-principles étendue audit ($G_{\text{sys}} / G_{\text{COB}}$) using our **verified** optics (`Ø 23.51 mm` `SK23` max aperture, `Ø 32.14 mm` Reflecta entrance pupil at $s_i = 94.2\text{–}121.2\text{ mm}$, **verified `Ø 9.3 mm` Lambertian COB LES**) establishes a hard physical throughput ceiling that **no condenser adjustment can bypass**:

- **Étendue ceiling:** **`18.1%`** at `2.0 m` ($s_i = 94.2\text{ mm}$) down to **`11.0%`** at `0.35 m` ($s_i = 121.2\text{ mm}$) — **~40% higher** than the pre-measurement `Ø 10.5–11.0 mm` estimate!
- **Realistic screen output** (`T_g = 0.88` Fresnel × `T_c = 0.80` condenser coupling = `70.4%`, spanning `1,200 lm` conservative hot/generic COB up to `1,610 lm` datasheet rating): **`~93–205 lm`**.
- **Lumens vs. Lux Reality Check** (normal lit room ambient ≈ `300–500 lux`):

| Throw ($s_o$) | Max `SK23` Spot Ø | Étendue Ceil. | Realistic Output | Spot Illuminance (`lux`) | Video `1/50s` (`ISO 100` / `ISO 400`) | Practical Verdict vs. Lit Room |
|---|---|---|---|---|---|---|
| **`0.35 m`** | `6.8 cm` | `11.0%` | `93 – 125 lm` | **`25,800 – 34,600 lux`** | `f/14–17` / `f/29–33` | **65–85× room light** — razor-sharp punch even under full room lights |
| **`0.50 m`** | `10.7 cm` | `13.4%` | `113 – 152 lm` | **`12,600 – 16,900 lux`** | `f/10–12` / `f/20–23` | **30–40× room light** — strong tabletop / product spot |
| **`1.0 m`** | `23.8 cm` | `16.4%` | `139 – 186 lm` | **`3,130 – 4,200 lux`** | `f/5.0–5.8` / `f/10–12` | **8–10× room light** — clearly visible accent/portrait spot indoors |
| **`2.0 m`** | `49.9 cm` | `18.1%` | `153 – 205 lm` | **`780 – 1,050 lux`** | `f/2.5–2.9` / `f/5.0–5.8` | **~2–2.5× room light** — usable in dimmed/studio lighting (brighter flash via Milestone 2 **Godox iT32**) |

- **Mandatory Bench Gate (Before Final Printing):** Although `Ø 9.3 mm` LES is now verified (`~40%` more theoretical throughput than before), `16.8 mm` condenser spherical aberration + Köhler pupil fill can still reduce real `2.0 m` output `20–40%` below the idealized table. Run the COB behind the `Ø 37.90 mm` condenser + `SK23` + Reflecta on the bench (using Red bullet connectors!) to lock the optimal `COB → condenser` distance (`~20–45 mm`; Rev 13b placeholder = **`31.0 mm`** so uncut `15.3 mm` brass pins clear the PL ring by `1.40 mm` solid PETG wall) and verify brightness & heatsink temp before printing final modules.

---

## 3. Thermal & Electrical Verification (Module 3A)

### 3.1 Electronics Sanity Check (Workshop Guide Pages 1–4)

- **Fan Thermal Controller (`LM2577` @ **`15.3 V`** + `10 kΩ NTC` + `3296Y 10k` + `IRLZ24N` Source Follower + `1N4007` + `100 µF / 50 V` on Hand-Soldered Bakelite Perfboard) — VERIFIED ON BENCH 2026-12-21:**  
  - **Source-Follower Upgrade (Zero Extra Parts, Zero Crossovers!):** Rewired `IRLZ24N` into a **unity-gain Source Follower** (`Drain = +15.3 V`, `Gate = NTC/3296Y divider`, `Source → Fan+ / 1N4007 cathode / 100 µF (+)` → `GND`).  
  - Because $V_{\text{fan}} \approx V_G - 1.9\text{ V}$ with `100%` negative feedback, **`LM2577 = 15.3 V`** (`3296Y ≈ 10 kΩ`, verified starting the real 50 mm fan reliably from cold!) produces a **smooth `~45 °C` ramp**: `~5.75 V` @ `25 °C` (reliable cold spin) → `~8.1 V` @ `40 °C` → `~9.9 V` @ `55 °C` → `~11.1 V` @ `70 °C`, while automatically capping shorted-NTC fault at `~13.4 V` and holding $V_{GS} \approx 1.7\text{–}2.1\text{ V}$ (far below `V_GS(max) = ±16 V`)!  
  - Worst-case MOSFET dissipation at `V_fan = 7.65 V` on a `12 V / 0.15 A` (`80 Ω`) fan is **`0.73 W`** (`+45 °C` on bare `TO-220` at `62 °C/W`, `>95 °C` margin to `T_J,max = 175 °C`). **Note:** the `TO-220` metal tab is electrically connected to `Drain (+15.3 V)` — mount vertically in air clear of `GND` and aluminum!  
  - **NTC Placement (Locked 2026-12-21):** Glued flat on the **center fin-valley floor directly under the fan's solid motor hub** (encapsulated in `STARS-922` thermal plaster windbreak) — zero COB light pickup, `< 1 °C` behind COB base, shielded from direct airflow.
  - **Mandatory Bench Precautions:**
    1. Keep `LM2577` calibrated to **`15.3 V`** (`GND` common with `IN−`/`OUT−`, verified on user's hand-soldered cut `~18×12` bakelite perfboard; EasyEDA custom PCB cancelled).
    2. **Fail-Unsafe NTC Open-Circuit Risk (Acknowledged — `KSD9700` Locked Skipped per User):** A broken NTC wire drops $V_G \to 0\text{ V}$ and stops the fan. Mitigate by strain-relieving NTC leads through the top wire chase, verifying continuous idle spin before every session, and operating strictly under supervision.
- **`ZK-5KX` CC/CV Limit (`35.5–36.0 V`, `0.34–0.36 A`) & Mandatory Battery `LVP` Protection:**
  - If the cold COB forward voltage sits slightly above `36.0 V`, the `ZK-5KX` safely enters `36.0 V` CV mode (`~0.30 A`) on cold start and transitions smoothly into `0.35 A` CC as the die warms and $V_f$ drops.
  - **MANDATORY `NP-FZ100` Low-Voltage Protection (Bench-Calibrated 2026-12-22):** Real full-load (`12.4 W` COB) measurement confirmed **`8.06 V` open → `7.55 V` at battery tabs (`0.51 V` internal sag) / `7.35 V` at `ZK-5KX` (`0.20 V` wire drop)**. Because of this `0.71 V` load drop, **`LVP = 6.6 V`** trips prematurely; program **`LVP = 6.2 V`** (recommended longevity — verified **`37 min`** full-power runtime, resting voltage rebounds safely to **`7.03 V`**, battery barely warm) or **`LVP = 6.0 V`** for maximum safe runtime.
  - **Bench Thermal Endurance Result (2026-12-22):** A full **37-minute `12.4 W` run with the 50 mm fan completely disconnected** peaked at only **`45 °C` measured** (`55 °C` conservative) on the uncut Pentium III heatsink and `61 °C` on `ZK-5KX` (internal 30 mm fan kicked in automatically), confirming huge passive + active PETG thermal margin! **Main power switch omitted per user decision (2026-12-17):**
    1. Set `ZK-5KX` power-on output default to **`OFF`** and toggle the COB ON/OFF via the rear **`SW`** button (leaving the 50 mm fan spinning for heatsink cooldown).
    2. **Always press `SW` OFF *before* pulling the `NP-FZ100` out** of the vertical top chute (drops load from `~2.5 A` to `~0.1 A`, preventing contact-blade micro-arcing).
    3. **Never leave the `NP-FZ100` seated in storage** (`ZK-5KX` standby + `LM2577`/fan draw `~105–190 mA` continuously, which would over-discharge the battery in `~12–18 h`; popping the proud battery out guarantees true `0.00 mA` isolation).
- **Optical-Watt Thermal Budget Inside COB Chamber (Added 2026-12-16):**
  - Of `12.6 W` electrical power, **`~7.6–8.7 W`** conducts rearward into the aluminum heatsink; only **`~3.9–5.0 W`** leaves the front as visible light (`~320 lm/W_opt`). At Rev 13b's **`31.0 mm`** placeholder gap, **`~24.0%`** (`~0.9–1.2 W`) enters the `r = 17.4 mm` condenser (`25.2%` at `30.0 mm`, `29.3%` at `27.0 mm`), while `~3.0–3.8 W` strikes `~75 cm²` of vented black PETG chamber (`40–50 mW/cm²`, `~+20–25 °C` rise above ambient with chevron vents). Safe under active fan cooling + supervised operation (`KSD9700` skipped per user).
- **Workshop Guide Updated (2026-12-21):** [`docs/references/Guía de Montaje Físico, Cableado y Mediciones — Módulo COB 12,4 W.pdf`](./references/Gu%C3%ADa%20de%20Montaje%20F%C3%ADsico%2C%20Cableado%20y%20Mediciones%20%E2%80%94%20M%C3%B3dulo%20COB%2012%2C4%20W.pdf) rebuilt via [`scripts/generate_workshop_guide_pdf.py`](../scripts/generate_workshop_guide_pdf.py) with Rev 13b specs (`LM2577 = 15.3 V`, NTC in center fin-valley floor, uncut heatsink, rear fan shroud skipped, switchless, `LVP = 6.6 V`, zero `LM35DZ/LM358` artifacts!).

### 3.2 Thermal & Mechanical Packaging Risks

- **Risk T1 — PETG Heat Deflection (`~68–72 °C` HDT) vs. Open-Bed Bambu Lab A1 ASA Warping:**  
  The COB rejects `~8.5–9 W` of real heat into the **uncut** Pentium III heatsink (`60.9 mm` center / `103.4 mm` finned wings / `134.3 mm` tabs × `47.3 × 29.5 mm`, `4.0 mm` baseplate). If the fan sits stalled (`0 RPM`) or vents into a restricted cavity, aluminum temperatures can climb toward PETG softening limits (`KSD9700` skipped per user). Conversely, tall cylindrical/box parts printed in ASA risk warping or layer splitting on an unenclosed Bambu Lab A1.  
  *Mitigation:*  
  1. Mount the uncut heatsink directly on its **4 factory brass retention pins (`Ø 2.40 × 15.3 mm` @ `48.0 × 33.9 mm` C2C)** with **`1.5 mm` air-gap thermal standoffs**, leaving **vertical `±Z` center fin exhausts (`+4.7 mm` clear under gantry), angled `±Y` wings, bottom `-Z`, and the open rear 50 mm fan intake 100% unobstructed**.  
  2. Vent the forward COB chamber via **true open 2-bounce V-chevron light-trap louvers (`102 mm²` total open area, verified `OPEN` via BFS & `0/155` straight-line light leaks in Rev 13b)** that exhaust warm air without leaking stray light into the studio.  
  3. Tune the `3296Y` trimmer + `15.3 V` `LM2577` for **reliable continuous cold-start spin** at `25 °C` (never `0 RPM` stall).  
  4. **Locked Phase 2/Rev 13b Decision:** Normal **Black PETG** (`KSD9700` & rear fan shroud skipped per user — rely on active NTC continuous spin, open-airflow gantry mount, open `102 mm²` V-chevron vents, `1.5 mm` standoffs, and operator supervision).

- **Risk T2 — Rear Cantilever Mass & Tripod Balance (Updated Rev 13b):**  
  Mounting the `NP-FZ100` battery, `ZK-5KX`, `LM2577`, and fan perfboard directly onto Module 3A adds `~180–200 g`.  
  *Mitigation (Locked Self-Contained Dorsal Canopy — Rev 13b):* Keep electronics self-contained on Module 3A (no umbilical cable), shifting the `NP-FZ100` + `LM2577` + `NTC` bakelite perfboard **forward over Module 2** inside a compact `87.0 mm` wide Open-Top Dorsal Canopy aligned flush at `X = -95.0 mm` (no fan shroud), keeping CoM safely over the tripod head.

---

## 4. Mechanical, Alignment & DFM Verification (Bambu Lab A1 + Antigravity `cad` Plugin)

- **Risk M1 — Rear Flange Swap Speed, Light-Tightness & Rigidity (`Module 2 ↔ 3A/3B`):**  
  `4 × M3` screws are slow to swap in the dark and bump tripod aim, whereas a standalone `0.25 mm`-clearance printed bayonet wears over cycles and wobbles under Module 3B's iT32 overhang.  
  *Mitigation (Rev 13b Cinema PL Breech-Lock):* Use a **`0°`-twist Cinema PL / Canon FD-style captive rotating breech-lock ring (`Part 2E`, `Ø 77 mm`)** over a `Ø 54.4 × 4.0 mm` keyed concentric spigot: Module 3A (and future Module 3B) slides straight in with `0°` rotation; turning ONLY the collar **`+40°..+45°`** unlocks Module 3A (`0.0 mm³` overlap) while keeping `Part 2E` **100% captive** on Module 2 (`20–25°×3` thrust-lug overlap; service removal only at `+72°`), locked at `0°` by a compact **`Ø 12 × 7 mm` `M4`** thumb screw (`M4 × 4 × Ø 6.0 mm` insert) pressing directly onto Module 2's `R = 35.2 mm` thrust lug at `X = -29.4 mm`.

- **Risk M2 — Center-of-Mass Shift & Tripod Yaw Twist (Updated Rev 13b):**  
  Focusing down to `35 cm` shifts Module 1 forward by `+31 mm`, and swapping between Module 3A and Module 3B shifts rear CoM.  
  *Mitigation (Locked Decision):* Omit the Arca-Swiss rail per user choice and integrate a **sculpted `1/4"-20` tripod hill** (`14.3 × 23.0 mm` flat anti-twist base pad centered at `X = -16.2 mm`, strictly between the `X = 0` cartridge slot and the `X = -25.0 mm` PL ring) housing a parametric `1/4"-20` bushing or hex nut.

- **Risk M3 — FFF Print Orientation, Wall Thickness & Glass Condenser Retention:**  
  Printing horizontal tubes produces stair-stepped ovality in the vertical axis, causing uneven sliding friction and oval retaining seats.  
  *Mitigation:*  
  - Orient optical barrels, aperture hub, and rear adapters vertically (`Z` = optical axis) on the Bambu Lab A1 for `±0.05 mm` `XY` circularity without internal supports.  
  - Keep structural walls **`≥ 1.6–2.4 mm`** (`≥ 1.2 mm` minimum everywhere) and internal overhangs `≤ 45°`.  
  - Retain the **`Ø 37.90 mm`** condenser from the rear with a **`3 × M2 × 8 mm`** bolted retaining ring (`M2 × 4 × Ø 3.2 mm` inserts, `R = 23.2 mm` bolt circle, `+2.65 mm` solid PETG wall to glass bore, tangential `39.7° / 26.7°` dome bevels).  
  - Execute the **Test-Slice-First Workflow (`3–4 mm` collars)** for all 5 interfaces before generating final full-length modules.

- **Risk M4 — Design for Assembly (DFA / Buildability) vs. Aesthetics (Added 2026-12-15):**  
  *Lesson learned from Concept Mockup Rev 4:* A sleek, sealed monolithic electronics canopy looks clean on screen, but makes it physically impossible to solder/mount DIY `NP-FZ100` spade contacts, tighten `ZK-5KX` rear screw terminals, route COB/NTC/fan cables, calibrate `LM2577`/`3296Y` trimpots, or insert the heatsink/50 mm fan and `SK23` iris ("ship-in-a-bottle" traps). **Being buildable and serviceable is strictly co-equal with being 3D-printable.**  
  *Mandatory Mitigations (Active in Rev 13b):*  
  1. **Open-Top Dorsal Electronics Tray + Removable `4×M2` Top Canopy Lid:** Keep the rear `ZK-5KX` snap-in bezel frame solid/uncut while the entire top lid lifts off for 100% overhead access to `ZK-5KX` rear screw terminals, `10.7 mm` cooling plenum, wire chimney, and an **open-top accessible slotted DIY `NP-FZ100` spade-contact bulkhead** (switchless — solid unbroken `+Y` outer wall).  
  2. **Open-Airflow 4-Brass-Pin Heatsink Mount (Rear Fan Shroud Skipped):** The uncut heatsink (`COB + 4 brass pins + recessed 50 mm fan`) plugs straight in from `-X` into 4 precision `Ø 2.40 × 15.3 mm` sockets (`1.40 mm` closed PETG front wall to PL ring) under twin overhead gantry rails (`+4.7 mm` clear above vertical fins), keeping fin exhausts, angled wings, and rear fan intake 100% open.  
  3. **Side-by-Side Vertical Slide-In PCB Card-Guide Rails:** Never stack bare PCBs blindly on top of each other; stand `LM2577` and the hand-soldered cut `~18×12` bakelite perfboard vertically side-by-side in molded card-guide rails with both trimpots accessible from above.  
  4. **1-Piece Print-Pause Encapsulated `SK23` Flush Circular Cartridge (Rev 11–13b Hardened):** Print `10.4 mm` thick Cartridge A flat on its flush `-X` bed face (`1.70 mm` walls `> 1.2 mm` min) with a **Bambu Lab A1 `Pause at Layer`** right above the `7.0 mm` `SK23` pocket, featuring a **`0.40 mm` axial clearance relief** over the exposed rotating ring/C-clip so PETG never fuses or seizes the iris, plus a `104°` (`±52°`) arc slot & `Ø 4.8 mm` thick-walled extension sleeve (`1.26 mm` wall) and low-stress `8.9 MPa` (`0.45 mm` bump) PETG detent arms!  
  5. **Vertical Top-Drop-In `NP-FZ100` Chute:** Orient the Sony `NP-FZ100` vertically (long **`51.6 mm`** axis pointing up, bottom terminal slots seating onto open-top-serviceable bottom-floor DIY metal spade contacts, ~70–75% snugly enclosed inside the tray+lid chute with **~1/4 proud out the top** for fast camera-style 1-second swaps). Exact internal PCB/trimpot cutout locations remain deferred until real boards are calipered in Phase 3.

- **Antigravity `cad` Plugin Readiness:**  
  The Antigravity `cad` plugin (`gemcad-opensource` — `Build123d 0.12.0` / OpenCASCADE `OCP 7.9.3.1.1`) is active inside GemCAD's isolated Windows venv (`C:\Users\danie\.gemini\antigravity\plugin_data\cad\venv`), running `os_cad_capabilities_audit()`, `gemcad_check_step`, B-Rep/DFM/interference checks, clean `.step` handoff (`cad/`), and interactive 3D viewport inspection.

---

## 5. Locked-In Design Specifications (Phase 2 + Rev 13b Verified)

1. **Milestone Phasing:** Build **Milestone 1 (`Module 1 + Module 2 + Module 3A` COB projector)** first. **Defer all `Module 3B` / Godox iT32 measurements, test slices, and CAD to Milestone 2** once the COB setup works, while keeping Module 2's standardized Cinema PL universal rear flange ready for expansion modules.
2. **Aperture Mechanism & Shared Condenser (`Module 2`):** **Flush circular drop-in pinch-and-pull labyrinth cartridge bay** at `X = 0.0 mm` (`R = 34.0 mm` flush cylinder, zero rectangular protrusion): **Cartridge A** (`10.4 mm` thick, `1.70 mm` walls, flush `-X` flat bed face, `0.40 mm` rotating-ring relief, `8.9 MPa` detent arms) houses the verified all-metal **`SK23` iris** (`Ø 37.05 × 7.0 mm`, `1.52–23.51 mm` aperture, `12` blades, `85.3°` sweep w/ `104°` radial slot & `Ø 4.8 mm` slip-on printed lever extension sleeve clearing full `±42.65°` sweep); **Cartridge B** accepts 3D-printed custom gobos. Directly behind it sits the verified **`Ø 37.90 × 13.01 mm` asymmetric biconvex condenser** (`R_flat = 40.06 mm` rearward, `R_steep = 28.16 mm` forward, `EFL = 33.99 mm`, paraxial `BFL = 28.61 mm`, best focus `17.84 mm`) clamped zero-rattle by true tangential dome bevels (`39.7°` front, `26.7°` rear @ `r = 18.0 mm`) & a `Ø 53.6 mm` bolted retainer (`R = 23.2 mm` bolt circle, **`+1.70 mm` `M2` SHCS head clearance**, `0.80 mm` bolt take-up gap).
3. **Universal Rear Flange (`Module 2 ↔ Module 3A` & Future Modules):** **0°-twist Cinema PL / Canon FD-style captive rotating breech-lock ring** (`Part 2E`, `Ø 77 mm`, `X = -36..-25 mm`, `+1.0 mm` clear of `R = 39.5` canopy belly) over a `Ø 54.4 × 4.0 mm` keyed concentric spigot (`+40°..+45°` unlock w/ `0.0 mm³` overlap & `20–25°×3` thrust-lug captivity; `+72°` service removal) + compact **`Ø 12 × 7 mm` `M4`** lock at `X = -29.4 mm` physically clamping Module 2's thrust lug (clears both Dorsal Tray and Tripod pad across `0°..+45°`).
4. **Tripod Mount (`Module 2`):** **`1/4"-20` tripod screw pocket only (no Arca-Swiss rail)** inside a sculpted cinema tripod hill (`14.3 × 23.0 mm` flat pad, `X = -24.5..-6.5 mm`, centered at `X = -16.2 mm` — strictly behind the cartridge slot & ahead of the rotating PL ring). Pocket hardware type (`3/8"-16 to 1/4"-20` bushing vs. `1/4"-20` hex nut) remains parametric/`TBD`.
5. **Fasteners & Threads (Zero-`M3` Combo — Rev 13b):** Verified **`11× M2 × 4.0 × Ø 3.2 mm`** brass heat-set inserts active (condenser `3`, tray-to-cage `4`, canopy lid `4`; rear fan shroud skipped; Phase 4 PETG pilot hole **`Ø 2.90 × 5.0 mm`**) + **`2× M4`** brass inserts (**`M4 × 6 × Ø 6.0 mm`** focus lock, **`M4 × 4 × Ø 6.0 mm`** PL ring lock; Phase 4 PETG pilot **`Ø 5.60 × 7.0 / 5.0 mm`**) with printed knurled thumb knobs on `M4` SHCS. **Zero `M3` inserts consumed.**
6. **Filament & Thermal Strategy (`Bambu Lab A1`):** **Normal Black PETG**, active **`10 kΩ` NTC (in center fin-valley floor directly under fan hub w/ `STARS-922` windbreak) + `3296Y 10k` + `IRLZ24N` + `LM2577` (`15.3 V`)** Source-Follower continuous spin (`KSD9700` & rear fan shroud skipped per user), **uncut vertical-`±Z`-fin heatsink (`103.4/134.3 × 47.3 × 29.5 mm`) on 4 factory brass pins** (`1.5 mm` thermal standoffs, `1.40 mm` closed front wall to PL ring, recessed flush `50 mm` fan), and verified-open `102 mm²` 2-bounce V-chevron light-trap vents (`0/155` straight-ray leaks).
7. **Module 1 Anti-Glare, Focus Action & Permanent Reflecta Mount:**
   - **Permanent Reflecta 90 mm mount:** Smooth circular `Ø 42.25 mm` bore seating flush behind the factory `Ø 62.0 × 15.5 mm` knurled front head (caliper the `~1.5–2.0 mm` stepped collar beneath the head before final print).
   - **Single focus lock:** Push-pull keyed sliding tube (`42.0 mm` locked stroke covering `30–72 mm` rear-rim-to-`SK23`, continuous `r = 27.0 mm` sliding OD for **`16/16 mm` full clamp grip everywhere**, **`26.5 mm` full-OUT bore overlap**) with **ONE** top light-tight split-collar **`M4`** thumb-screw clamp (external-only flex groove leaving `1.5 mm` inner light barrier), **`4` true `45°` macro baffles** (`Mod2` + `3× Mod1B`, all `≥ +1.8 mm` clear of optical ray cone) + `45°` V-groove micro-ribs + solid `2.40 mm` rear lens stop.
8. **Module 3A Electronics & Battery Packaging:** **Self-contained switchless `87.0 mm` wide Open-Top Dorsal Chassis Tray + Removable `4×M2` Top Canopy Lid** (solid unbroken `+Y` outer wall, 4 solid `45°`-chamfered corner bosses with `12/12` PETG perimeter around all lid inserts + `2.20 mm` battery-to-PCB divider wall) housing verified `ZK-5KX` (`71.45 × 38.85 × 46.3 mm` cutout, `3.2 mm` snap-clip wall, `6.0 mm` bottom wire corridor, `LVP = 6.6 V`, power-on default `OFF`), `LM2577` (`15.3 V`), **hand-soldered cut `~18×12` bakelite perfboard** (EasyEDA PCB cancelled), and a **vertical top-drop-in reverse-polarity-proof beveled Sony `NP-FZ100` chute** (`~48–55 min` realistic runtime, ~1/4 proud to grab for 1-second `0.00 mA` power-off, melt-in thin floor contact blades at `5.0 mm` C-to-C, photo-verified polarity).

---

## 6. Independent Audit Resolution Log (`Rev 11` → `Rev 13b`)

Historical Rev 10 → Rev 11 audit (`C1–C7`, `M1–M3`) is archived in [`docs/AUDIT_REPORT.md`](./AUDIT_REPORT.md). **Additional Rev 13b fixes completed 2026-12-21:**
- **All 9 active `tol_*` knobs wired** into `build_concept_mockup.py` (`133/133` `ConceptParams` fields actively used, `0` unused).
- **Blind-hole floor hardening:** `Mod3A_Part1` brass-pin socket closed front wall thickened **`0.40 → 1.40 mm`** (`cob_x_emit_mm = -51.0 mm`); rear Dorsal-Tray `M2` boss bottom floor thickened **`0.50 → 1.30 mm`** (`+0.32 mm` clear above fan during `-X` extraction).
- **Perfboard revert:** Cancelled EasyEDA `24×23.75 mm` PCB slot reverted to hand-soldered bakelite perfboard placeholder (`48×15×30 mm`).
- **Optical math synced:** §2.4 étendue/lumen/lux table recalculated for verified **`Ø 9.3 mm` LES (`+40%`: `11.0–18.1%`, `~93–205 lm`)**.
