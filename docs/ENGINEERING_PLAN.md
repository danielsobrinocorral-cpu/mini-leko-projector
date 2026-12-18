# Engineering Plan & Phase 1/2 Architecture Verification

> **Date:** 2026-12-13 *(Full Audit & Rev 11 Resolution updated 2026-12-17 — see [`AUDIT_REPORT.md`](./AUDIT_REPORT.md))*  
> **Phase:** Phase 3 Bench Measurements & Optical Tests (Milestone 1: Modules 1 + 2 + 3A; Module 3B Deferred)  
> **CAD Status:** Hybrid Real (Batch 1 + `SK23` + `ZK-5KX` + `M2/M4` Inserts) + Placeholder Concept Mockup **Rev 12 (Zero-`M3` Fasteners + Switchless)** (`cad/CONCEPT_MOCKUP_milestone1_{assembled,cutaway,exploded}.step`; **33/33 valid closed solids, 0 interferences `0.0 mm³`, 0 floating parts**, `15× M2×4×3.2` + `2× M4 [6×6 & 4×6]`, all audit blockers `C1–C7` & `M1–M3` verified resolved; nominal `0.00 mm` tolerances; no final print exports yet)

---

## 1. Executive Verdict

The 4-module architecture—**Module 1** (Front Sliding Optical Tube for the Reflecta Agomar 90 mm f/2.8 MC), **Module 2** (Central Aperture Hub + Permanent `Ø 37.5 mm` Condenser + Universal Rear Flange), **Module 3A** (`12.4 W` DIY COB Head), and **Module 3B** (Godox iT32 Flash Head)—is **sound and manufacturable on the Bambu Lab A1**, subject to the optical (`O1–O6`), thermal/electrical (`T1–T2`), and mechanical/DFM (`M1–M3`) risks and design refinements documented below.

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
  *Mitigation:* Design Module 1 with **`≥ 25–30 mm` minimum telescopic bearing overlap** at maximum extension, supported by two spaced, low-friction raised bearing lands (`XY` fit dialed via Test Slice #5), an anti-rotation keyway, and a non-marring split-collar / shoe M3 thumb-screw focus lock.

### 2.2 Shared Condenser (`Ø 37.90 mm` Verified Asymmetric Biconvex) & Aperture Mechanism

- **Risk O3 — Condenser Clear Aperture, `f/0.90` Spherical Aberration & Orientation Lock:**  
  A `1.55 mm` radial beveled cradle on the verified `Ø 37.90 mm` condenser leaves **`Ø 34.80 mm` clear optical diameter**. Exact thick-lens calculation ($n = 1.52$, $R_1 = 28.16\text{ mm}$, $R_2 = -40.06\text{ mm}$, $t = 13.00\text{ mm}$) gives **`EFL = 33.99 mm` (`f/0.90`)** and paraxial **`BFL = 28.61 mm`** behind the rear flat vertex. Exact Snell ray-tracing reveals **`16.8 mm` longitudinal spherical aberration** (min-RMS best focus = **`17.84 mm`** behind rear vertex / `23.06 mm` from rim center, matching the `23–28 mm` sun bench test), and proves that **flipping the lens (`flat → SK23`) causes marginal-ray Total Internal Reflection (TIR)** at $h = 17.4\text{ mm}$!  
  *Mitigation:* Seat the condenser permanently in Module 2 with the **flatter face (`R = 40.06 mm`) rearward toward COB** and **steeper face (`R = 28.16 mm`) forward toward `SK23`** using true tangential spherical-dome cradle bevels (`39.7°` front, `26.7°` rear, contacting at `r = 18.0 mm`). Bench-sweep `COB → condenser` across **`20–45 mm`** (collimated vs. Köhler) before printing Module 3A.

- **Risk O4 — Aperture Mechanism (Polygonal Artifacts vs. Axial Stackup Trap & 3D-Printed Iris Feasibility):**  
  - Standard 12–18 blade COTS mechanical irises exhibit visible polygonal chord facets when stopped down (`< Ø 8–10 mm`) under razor-sharp focus and introduce `~0.8–1.5 mm` of blade-stack axial thickness (plus `~5–8 mm` housing depth).  
  - Precision circular **Waterhouse stop disks** with a `45°` knife-edge bevel leaving a `0.2–0.3 mm` land on the focal-datum side produce 100% geometrically round spots down to `Ø 1–2 mm` while allowing a `< 2 mm` condenser-to-aperture axial gap.  
  - **Axial Stackup Trap to Avoid:** Permanently stacking a mechanical iris (`5–8 mm`) *and* a disk slot (`3–4 mm`) *in series* pushes the condenser `10–14 mm` behind the focal plane, causing severe light loss and edge vignetting.  
  - **3D-Printed Focal-Plane Iris Feasibility Verdict (Rejected):** Unlike out-of-focus camera lenses, an FFF plastic iris at the Leko focal plane fails on three counts: (1) thin `~0.6 mm` black PETG blades stopped down intercept `~3–4 W` of concentrated beam with no metallic heat sink, reaching `75–95 °C` and warping/binding; (2) overlapping printable blades stack `~2.5–5 mm` deep along `Z`, blurring one side of the projected circle while Z-gaps leak starburst slits; and (3) `~2 mm` printable pivot pins restrict a `Ø 35 mm` iris to `~6–12` blades with noticeable polygon edges.  
  - **Chosen `SK23` All-Metal Iris Verification (`Ø 1.52–23.51 mm` verified, `Ø 37.05 × 7.0 mm`, `12` steel blades, `85.3°` sweep):** Zero surface lux / `f/` loss (it acts as a focal-plane field stop, not a pupil stop), reduced condenser-edge chromatic fringing inside `Ø 23.51 mm`, easier bare `iT32` vertical fill in future Milestone 2, and projected spot diameters of **`6.8 cm @ 35 cm`**, **`10.7 cm @ 50 cm`**, **`23.8 cm @ 1.0 m`**, and **`49.9 cm @ 2.0 m`** with the `90 mm` lens. Encapsulated inside flush circular `Cartridge A` (`10.4 mm` thick, `1.70 mm` walls, `0.40 mm` rotating-ring clearance relief, `104°` arc slot).

### 2.3 Front-Tube Stray Light & Godox iT32 Optical Parity

- **Risk O5 — Grazing-Angle FFF Sheen & Sliding Seam Light Leaks:**  
  Even matte black filament reflects grazing rays along horizontal FFF layer lines, reducing projected spot contrast, and any unbaffled slot or sliding seam leaks light.  
  *Mitigation:* Include `3–4` internal `45°` knife-edge circular baffle rings inside Module 1 sized just outside the limiting ray cone, an optional `0.5–0.8 mm` wall recess for adhesive black velvet/flocking lining between the aperture and Reflecta lens, and stepped labyrinth light traps at all sliding/module seams.

- **Risk O6 — COB ↔ iT32 Beam Cone Mismatch & Fresnel Glass Clearance:**  
  The bare Godox iT32 Fresnel window is narrow vertically (`~21 mm`), risking top/bottom aperture clipping or Fresnel-ring hotspots across `~20–40 mm` behind the condenser. Removing the magnetic diffuser gains `~0.7–1.3` stops if vertical fill is uniform.  
  *Mitigation:* Bench-test bare iT32 first in Phase 3 across `~20–40 mm` behind the condenser for full-aperture uniformity, edge-sharpness parity with the COB modeling view, and real `f/` exposure (`f/11–f/16` at ISO 100–400). Module 3B will grip only the outer head housing with a positive mechanical stop **`≥ 1.5–2.0 mm` clear of the Fresnel face**, leaving clearance for the lower modeling LED, tilt hinge, rear screen/controls, USB-C/sync ports, and X5 trigger.

### 2.4 Photometric Lumen & Lux Budget (Étendue Audit — Added 2026-12-16)

A first-principles étendue audit ($G_{\text{sys}} / G_{\text{COB}}$) using our verified optics (`Ø 23.51 mm` `SK23` max aperture, `Ø 32.14 mm` Reflecta entrance pupil at $s_i = 94.2\text{–}121.2\text{ mm}$, `~Ø 10.5–11.0 mm` Lambertian COB emitter) establishes a hard physical throughput ceiling that **no condenser adjustment can bypass**:

- **Étendue ceiling:** **`12.7%`** at `2.0 m` ($s_i = 94.2\text{ mm}$) down to **`7.8%`** at `0.35 m` ($s_i = 121.2\text{ mm}$).
- **Realistic screen output** (after ~12% glass Fresnel reflections + ~20% condenser coupling/aberration losses, spanning `1,200 lm` conservative hot/generic COB up to `1,610 lm` datasheet rating): **`~66–144 lm`**.
- **Lumens vs. Lux Reality Check** (normal lit room ambient ≈ `300–500 lux`):

| Throw ($s_o$) | Max `SK23` Spot Ø | Realistic Output | Spot Illuminance (`lux`) | Video `1/50s` (`ISO 100` / `ISO 400`) | Practical Verdict vs. Lit Room |
|---|---|---|---|---|---|
| **`0.35 m`** | `6.8 cm` | `66 – 89 lm` | **`18,000 – 24,500 lux`** | `f/13` / `f/25` | **45–60× room light** — razor-sharp punch even under full room lights |
| **`0.50 m`** | `10.7 cm` | `80 – 107 lm` | **`8,900 – 11,900 lux`** | `f/9` / `f/18` | **20–30× room light** — strong tabletop / product spot |
| **`1.0 m`** | `23.8 cm` | `98 – 131 lm` | **`2,200 – 3,000 lux`** | `f/4.6` / `f/9` | **5–7× room light** — clearly visible accent/portrait spot indoors |
| **`2.0 m`** | `49.9 cm` | `107 – 144 lm` | **`550 – 740 lux`** | `f/2.3` / `f/4.5` | **~1.5× room light** — faint in a bright room; needs dimmed/studio lighting (or Milestone 2 **Godox iT32 flash**) |

- **Mandatory Bench Gate (Before Final Printing):** Note two physical caveats: (1) the COB **LES diameter is unmeasured** (`13.5 mm` is the ceramic package; throughput ceiling scales as `1 / LES²`), and (2) `16.8 mm` condenser spherical aberration + `46–50%` Köhler pupil fill at `2.0 m` can push real `2.0 m` output `20–40%` below the idealized table unless LES `< 10 mm`. As soon as the COB + heatsink arrive, power the COB behind the `Ø 37.90 mm` condenser + `SK23` + Reflecta on the bench to confirm real spot brightness across `0.35–2.0 m`, optimal `COB → condenser` distance (`~20–45 mm`), and chamber warmth before printing final modules.

---

## 3. Thermal & Electrical Verification (Module 3A)

### 3.1 Electronics Sanity Check (Workshop Guide Pages 1–4)

- **Fan Thermal Controller (`LM2577` @ `14.0 V` + `10 kΩ NTC` + `3296Y 10k` + `IRLZ24N` Source Follower + `1N4007` + `100 µF / 50 V`) — UPDATED 2026-12-18:**  
  - **Source-Follower Upgrade (Zero Extra Parts, Zero Crossovers!):** Rewired `IRLZ24N` from high-gain low-side common-source (which had a steep `~3–6 °C` narrow-band thermostat ramp) into a **unity-gain Source Follower** (`Drain = +14.0 V`, `Gate = NTC/3296Y divider`, `Source → Fan+ / 1N4007 cathode / 100 µF (+)` → `GND`).  
  - Because $V_{\text{fan}} \approx V_G - 1.7\text{ V}$ with `100%` negative feedback, `LM2577 = 14.0 V` (`3296Y ≈ 8–10 kΩ`) produces a **silky-smooth `~45 °C` ramp**: `~4.5–5.3 V` @ `25 °C` (inaudible idle) → `~6.7 V` @ `40 °C` → `~8.5–9.1 V` @ `55 °C` → `~9.8–10.3 V` @ `70 °C`, while automatically capping shorted-NTC fault at `~12.0 V` and holding $V_{GS} \approx 1.7\text{–}2.1\text{ V}$ (far below `V_GS(max) = ±16 V`)!  
  - Worst-case MOSFET dissipation at `V_fan = 7.0 V` on a `12 V / 0.15 A` (`80 Ω`) fan is **`0.61 W`** (`0.41 W` on a `0.10 A` fan; `+25` to `+38 °C` on bare `TO-220` at `62 °C/W`, `>100 °C` margin to `T_J,max = 175 °C`). **Note:** the `TO-220` metal tab is electrically connected to `Drain (+14.0 V)` — mount vertically in air clear of `GND` and aluminum!  
  - **Mandatory Bench Precautions:**
    1. Always calibrate `LM2577` to **`14.0 V` unloaded** (`14.0–14.5 V`) before soldering to the MOSFET board (Workshop Guide Paso 1).
    2. **Fail-Unsafe NTC Open-Circuit Risk (Acknowledged — `KSD9700` Locked Skipped per User):** A broken NTC wire drops $V_G \to 0\text{ V}$ and stops the fan. Mitigate by strain-relieving NTC leads through the top wire chase, verifying continuous idle spin before every session, and operating strictly under supervision.
- **`ZK-5KX` CC/CV Limit (`35.5–36.0 V`, `0.34–0.36 A`) & Mandatory Battery `LVP` Protection:**
  - If the cold COB forward voltage sits slightly above `36.0 V`, the `ZK-5KX` safely enters `36.0 V` CV mode (`~0.30 A`) on cold start and transitions smoothly into `0.35 A` CC as the die warms and $V_f$ drops.
  - **MANDATORY `NP-FZ100` Low-Voltage Protection (Locked 2026-12-16):** Program `ZK-5KX` built-in **`LVP = 6.6 V`** (`3.3 V/cell`) before running on battery so the buck-boost cannot over-discharge the 2S Li-Ion `NP-FZ100`.
  - **Realistic Battery Current, Runtime & Switchless Power-Off Protocol (Locked 2026-12-17):** At `12.6 W` COB (`5.38×` boost ratio at `6.6 V` LVP; `~80–85%` efficiency → `14.8–15.8 W` input) + `LM2577`/fan (`~1.2–2.1 W`) + `ZK-5KX` control/fan (`~0.3–0.8 W`), total draw is **`~16.3–18.3 W`** → up to **`2.54 A` at `7.2 V`** and **`2.77 A` at `6.6 V` LVP** (`53.8 min` on `16.4 Wh` nameplate / **`~48–54 min`** at realistic `90%` usable energy before `6.6 V` under load). **Main power switch omitted per user decision (2026-12-17):**
    1. Set `ZK-5KX` power-on output default to **`OFF`** and toggle the COB ON/OFF via the rear **`SW`** button (leaving the 50 mm fan spinning for heatsink cooldown).
    2. **Always press `SW` OFF *before* pulling the `NP-FZ100` out** of the vertical top chute (drops load from `~2.5 A` to `~0.1 A`, preventing contact-blade micro-arcing).
    3. **Never leave the `NP-FZ100` seated in storage** (`ZK-5KX` standby + `LM2577`/fan draw `~105–190 mA` continuously, which would over-discharge the battery in `~12–18 h`; popping the proud battery out guarantees true `0.00 mA` isolation).
- **Optical-Watt Thermal Budget Inside COB Chamber (Added 2026-12-16):**
  - Of `12.6 W` electrical power, **`~7.6–8.7 W`** conducts rearward into the aluminum heatsink; only **`~3.9–5.0 W`** leaves the front as visible light (`~320 lm/W_opt`). At `27 mm`, `~23–29%` (`~1.0–1.2 W`) enters the condenser (hitting steel `SK23` blades when stopped down), while `~3.0–3.8 W` strikes `~75 cm²` of vented black PETG chamber (`40–50 mW/cm²` — less than half of noon sunlight, `~+20–25 °C` rise above ambient with chevron vents). Safe under active fan cooling, but unsafe if the fan stalls without a `65–70 °C` thermal cutoff.
- **Workshop Guide Updated (2026-12-18):** [`docs/references/Guía de Montaje Físico, Cableado y Mediciones — Módulo COB 12,4 W.pdf`](./references/Gu%C3%ADa%20de%20Montaje%20F%C3%ADsico%2C%20Cableado%20y%20Mediciones%20%E2%80%94%20M%C3%B3dulo%20COB%2012%2C4%20W.pdf) was rebuilt from scratch via [`scripts/generate_workshop_guide_pdf.py`](../scripts/generate_workshop_guide_pdf.py) with new vector SVG Diagrams 1 & 2 (Source Follower @ `14.0 V`, zero crossovers, switchless, `LVP = 6.6 V`, measure-before-cutting heatsink, and clean 5-page layout with all old `LM35DZ/LM358` artifacts removed!).

### 3.2 Thermal & Mechanical Packaging Risks

- **Risk T1 — PETG Heat Deflection (`~68–72 °C` HDT) vs. Open-Bed Bambu Lab A1 ASA Warping:**  
  The COB rejects `~8.5–9 W` of real heat into the cut `~50 × 50 × 25 mm` Pentium III heatsink. If the fan sits stalled (`0 RPM`) or vents into a restricted cavity, aluminum temperatures can reach `65–75 °C` (near the optional `80 °C` `KSD9700` thermal cutoff), softening stressed PETG walls. Conversely, tall cylindrical/box parts printed in ASA risk warping or layer splitting on an unenclosed Bambu Lab A1.  
  *Mitigation:*  
  1. Grip the cut heatsink via **air-gapped corner/edge locator ribs (`1.5–2.0 mm` radial air gap)** clamping toward the cooler fin side, leaving **both fin-channel air exits and the rear 50 mm fan intake 100% unobstructed**.  
  2. Vent the forward COB chamber via **true open 2-bounce V-chevron light-trap louvers (`102 mm²` total open area, verified `OPEN` via BFS & `0/123` straight-line light leaks in Rev 11)** that exhaust warm air without leaking stray light into the studio.  
  3. Tune the `3296Y` trimmer for a **continuous quiet idle spin** at `25 °C` (never `0 RPM` stall).  
  4. **Locked Phase 2/Audit Decision:** Normal **Black PETG** (`KSD9700` skipped per user — rely on active NTC idle spin, `82.2%`-open rear fan shroud, open `102 mm²` V-chevron vents, air-gapped ribs, and operator supervision).

- **Risk T2 — Rear Cantilever Mass & Tripod Balance (Updated Rev 4–9e):**  
  Mounting the `NP-FZ100` battery, `ZK-5KX`, `LM2577`, and fan protoboard directly onto Module 3A adds `~180–200 g`.  
  *Mitigation (Locked Self-Contained Dorsal Canopy — Rev 11):* Keep electronics self-contained on Module 3A (no umbilical cable), shifting the `NP-FZ100` + `LM2577` + `NTC` PCBs **forward over Module 2** inside a compact `87.0 mm` wide Open-Top Dorsal Canopy aligned flush with the rear `50 mm` fan shroud (`X = -95.0 mm`), keeping total mass `~970 g` (`~393 g` PETG @ 65% fill) with realistic CoM `~15.5–26.2 mm` forward of the `X = -16.2 mm` tripod screw (`~0.25 N·m` forward torque, easily held by any tripod head).

---

## 4. Mechanical, Alignment & DFM Verification (Bambu Lab A1 + Antigravity `cad` Plugin)

- **Risk M1 — Rear Flange Swap Speed, Light-Tightness & Rigidity (`Module 2 ↔ 3A/3B`):**  
  `4 × M3` screws are slow to swap in the dark and bump tripod aim, whereas a standalone `0.25 mm`-clearance printed bayonet wears over cycles and wobbles under Module 3B's iT32 overhang.  
  *Mitigation (Rev 11 Cinema PL Breech-Lock):* Use a **`0°`-twist Cinema PL / Canon FD-style captive rotating breech-lock ring (`Part 2E`, `Ø 77 mm`)** over a `Ø 54.4 × 4.0 mm` keyed concentric spigot: Module 3A (and future Module 3B) slides straight in with `0°` rotation; turning ONLY the collar **`+40°..+45°`** unlocks Module 3A (`0.0 mm³` overlap) while keeping `Part 2E` **100% captive** on Module 2 (`20–25°×3` thrust-lug overlap; service removal only at `+72°`), locked at `0°` by a compact `Ø 11 × 7 mm` M3 thumb screw pressing directly onto Module 2's `R = 35.2 mm` thrust lug at `X = -28.6 mm`.

- **Risk M2 — Center-of-Mass Shift & Tripod Yaw Twist (Updated Rev 11):**  
  Focusing down to `35 cm` shifts Module 1 forward by `+31 mm`, and swapping between Module 3A and Module 3B shifts rear CoM.  
  *Mitigation (Locked Decision):* Omit the Arca-Swiss rail per user choice and integrate a **sculpted `1/4"-20` tripod hill** (`14.3 × 23.0 mm` flat anti-twist base pad centered at `X = -16.2 mm`, strictly between the `X = 0` cartridge slot and the `X = -25.0 mm` PL ring) housing a parametric `1/4"-20` bushing or hex nut. True realistic CoM sits at `X = +3.9 mm` (`-0.7` to `+10.0 mm` over stroke — `15.5–26.2 mm` forward of screw, `~0.25 N·m` torque).

- **Risk M3 — FFF Print Orientation, Wall Thickness & Glass Condenser Retention:**  
  Printing horizontal tubes produces stair-stepped ovality in the vertical axis, causing uneven sliding friction and oval retaining seats.  
  *Mitigation:*  
  - Orient optical barrels, aperture hub, and rear adapters vertically (`Z` = optical axis) on the Bambu Lab A1 for `±0.05 mm` `XY` circularity without internal supports.  
  - Keep structural walls **`≥ 1.6–2.4 mm`** (`≥ 1.2 mm` minimum everywhere) and internal overhangs `≤ 45°`.  
  - Retain the `Ø 37.5 mm` condenser from the rear with a **`3 × M2.5/M3` bolted retaining ring** (or coarse `1.5 mm`-pitch printed ring) and a thin compliant gasket/crush-rib seat so thermal cycling never stresses or cracks the glass.  
  - Execute the **Test-Slice-First Workflow (`3–4 mm` collars)** for all 5 interfaces before generating final full-length modules.

- **Risk M4 — Design for Assembly (DFA / Buildability) vs. Aesthetics (Added 2026-12-15):**  
  *Lesson learned from Concept Mockup Rev 4:* A sleek, sealed monolithic electronics canopy looks clean on screen, but makes it physically impossible to solder/mount DIY `NP-FZ100` spade contacts, tighten `ZK-5KX` rear screw terminals, route COB/NTC/fan cables, calibrate `LM2577`/`3296Y` trimpots, or insert the heatsink/50 mm fan and `SK23` iris ("ship-in-a-bottle" traps). **Being buildable and serviceable is strictly co-equal with being 3D-printable.**  
  *Mandatory Mitigations (Implemented in Concept Rev 5):*  
  1. **Open-Top Dorsal Electronics Tray + Removable 4×M3 Top Canopy Lid:** Keep the rear `ZK-5KX` snap-in bezel frame solid/uncut while the entire top lid lifts off for 100% overhead access to `ZK-5KX` rear screw terminals, `10.7 mm` cooling plenum, wire chimney, and an **open-top accessible slotted DIY `NP-FZ100` spade-contact bulkhead**; include `Ø 4.5 mm` screwdriver calibration ports in the lid directly over both trimpots (switchless — solid unbroken `+Y` outer wall).  
  2. **Open-Rear Heatsink Cage + Bolt-On 4×M3 Rear Fan Safety Shroud Plate:** Keep the rear of Module 3A's heatsink cage open during assembly so the pre-wired `COB + Cut Heatsink + 50 mm Fan` slide straight in from `-X`, then bolt on the >82%-open concentric-ring fan safety shroud (`4 × M3` into rear cage brass inserts) to positively capture the fan and protect the blades.  
  3. **Side-by-Side Vertical Slide-In PCB Card-Guide Rails:** Never stack bare PCBs blindly on top of each other; stand `LM2577` and `NTC/IRLZ24N` vertically side-by-side in molded card-guide rails with both trimpots facing straight up (`+Z`) and air/finger clearance between them.  
  4. **1-Piece Print-Pause Encapsulated `SK23` Flush Circular Cartridge (Rev 11 Hardened):** Print `10.4 mm` thick Cartridge A flat on its flush `-X` bed face (`1.70 mm` walls `> 1.2 mm` min) with a **Bambu Lab A1 `Pause at Layer`** right above the `7.0 mm` `SK23` pocket, featuring a **`0.40 mm` axial clearance relief** over the exposed rotating ring/C-clip so PETG never fuses or seizes the iris, plus a `104°` (`±52°`) arc slot & `Ø 4.8 mm` thick-walled extension sleeve (`1.26 mm` wall) and low-stress `8.9 MPa` (`0.45 mm` bump) PETG detent arms!  
  5. **Vertical Top-Drop-In `NP-FZ100` Chute:** Orient the Sony `NP-FZ100` vertically (long `51.7 mm` axis pointing up, bottom terminal slots seating onto open-top-serviceable bottom-floor DIY metal spade contacts, ~70–75% snugly enclosed inside the tray+lid chute with **~1/4 proud out the top** for fast camera-style 1-second swaps). Exact internal PCB/trimpot cutout locations remain deferred until real boards are calipered in Phase 3.

- **Antigravity `cad` Plugin Readiness:**  
  The Antigravity `cad` plugin (`gemcad-opensource` — `Build123d 0.12.0` / OpenCASCADE `OCP 7.9.3.1.1`) is active inside GemCAD's isolated Windows venv (`C:\Users\danie\.gemini\antigravity\plugin_data\cad\venv`), running `os_cad_capabilities_audit()`, `gemcad_check_step`, B-Rep/DFM/interference checks, clean `.step` handoff (`cad/`), and interactive 3D viewport inspection.

---

## 5. Locked-In Design Specifications (Phase 2 + Rev 11 Verified)

1. **Milestone Phasing:** Build **Milestone 1 (`Module 1 + Module 2 + Module 3A` COB projector)** first. **Defer all `Module 3B` / Godox iT32 measurements, test slices, and CAD to Milestone 2** once the COB setup works, while keeping Module 2's standardized Cinema PL universal rear flange ready for expansion modules.
2. **Aperture Mechanism & Shared Condenser (`Module 2`):** **Flush circular drop-in pinch-and-pull labyrinth cartridge bay** at `X = 0.0 mm` (`R = 34.0 mm` flush cylinder, zero rectangular protrusion): **Cartridge A** (`10.4 mm` thick, `1.70 mm` walls, flush `-X` flat bed face, `0.40 mm` rotating-ring relief, `8.9 MPa` detent arms) houses the verified all-metal **`SK23` iris** (`Ø 37.05 × 7.0 mm`, `1.52–23.51 mm` aperture, `12` blades, `85.3°` sweep w/ `104°` radial slot & `Ø 4.8 mm` slip-on printed lever extension sleeve clearing full `±42.65°` sweep); **Cartridge B** accepts 3D-printed custom gobos. Directly behind it sits the verified **`Ø 37.90 × 13.01 mm` asymmetric biconvex condenser** (`R_flat = 40.06 mm` rearward, `R_steep = 28.16 mm` forward, `EFL = 33.99 mm`, paraxial `BFL = 28.61 mm`, best focus `17.84 mm`) clamped zero-rattle by true tangential dome bevels (`39.7°` front, `26.7°` rear @ `r = 18.0 mm`) & a `Ø 53.6 mm` bolted retainer (`R = 23.2 mm` bolt circle, `+0.85 mm` M3 SHCS head clearance, `0.80 mm` bolt take-up gap).
3. **Universal Rear Flange (`Module 2 ↔ Module 3A` & Future Modules):** **0°-twist Cinema PL / Canon FD-style captive rotating breech-lock ring** (`Part 2E`, `Ø 77 mm`, `X = -36..-25 mm`, `+1.0 mm` clear of `R = 39.5` canopy belly) over a `Ø 54.4 × 4.0 mm` keyed concentric spigot (`+40°..+45°` unlock w/ `0.0 mm³` overlap & `20–25°×3` thrust-lug captivity; `+72°` service removal) + compact `Ø 11 × 7 mm` M3 lock at `X = -28.6 mm` physically clamping Module 2's thrust lug (clears both Dorsal Tray and Tripod pad across `0°..+45°`).
4. **Tripod Mount (`Module 2`):** **`1/4"-20` tripod screw pocket only (no Arca-Swiss rail)** inside a sculpted cinema tripod hill (`14.3 × 23.0 mm` flat pad, `X = -24.5..-6.5 mm`, centered at `X = -16.2 mm` — strictly behind the cartridge slot & ahead of the rotating PL ring). Pocket hardware type (`3/8"-16 to 1/4"-20` bushing vs. `1/4"-20` hex nut) remains parametric/`TBD`.
5. **Fasteners & Threads (Zero-`M3` Combo Locked 2026-12-17):** Verified **`15× M2 × 4.0 × Ø 3.2 mm`** brass heat-set inserts (condenser `3`, fan shroud `4`, tray-to-cage `4`, canopy lid `4`; Phase 4 PETG pilot hole **`Ø 2.90 × 5.0 mm`**) + **`2× M4`** brass inserts (**`M4 × 6 × Ø 6.0 mm`** focus lock, **`M4 × 4 × Ø 6.0 mm`** PL ring lock; Phase 4 PETG pilot **`Ø 5.60 × 7.0 / 5.0 mm`**) with printed knurled thumb knobs on `M4` SHCS. **Zero `M3` inserts consumed.**
6. **Filament & Thermal Strategy (`Bambu Lab A1`):** **Normal Black PETG** (`~474 cm³` = `~393 g` @ 65% fill + test slices ≈ `0.48 kg`), active **`10 kΩ` NTC (bonded on COB-side baseplate, routed up top wire chase with 0% light loss) + `3296Y 10k` + `IRLZ24N` + `LM2577` (`12.0 V`)** continuous quiet idle spin (`KSD9700` skipped per user — rely on active fan loop + operator supervision), air-gapped corner heatsink ribs (`1.8 mm` gap), horizontal fins (`±Y` 100% open), bolt-on `4×M3` rear fan safety shroud (`82.2%` bore / `84.9%` active blade annulus open), and verified-open `102 mm²` 2-bounce V-chevron light-trap vents (`0/123` straight-ray leaks).
7. **Module 1 Anti-Glare, Focus Action & Permanent Reflecta Mount:**
   - **Permanent Reflecta 90 mm mount:** Smooth circular `Ø 42.25 mm` bore seating flush behind the factory `Ø 62.0 × 15.5 mm` knurled front head (caliper the `~1.5–2.0 mm` stepped collar beneath the head & re-verify `D_∞` before final print).
   - **Single focus lock:** Push-pull keyed sliding tube (`42.0 mm` locked stroke covering `30–72 mm` rear-rim-to-`SK23`, continuous `r = 27.0 mm` sliding OD for **`16/16 mm` full clamp grip everywhere**, **`26.5 mm` full-OUT bore overlap**) with **ONE** top light-tight split-collar M3 thumb-screw clamp (external-only flex groove leaving `1.5 mm` inner light barrier), **`4` true `45°` macro baffles** (`Mod2` + `3× Mod1B`, all `≥ +1.8 mm` clear of optical ray cone) + `45°` V-groove micro-ribs + solid `2.4 mm` rear lens stop.
8. **Module 3A Electronics & Battery Packaging:** **Self-contained switchless `87.0 mm` wide Open-Top Dorsal Chassis Tray + Removable `4×M3` Top Canopy Lid** (solid unbroken `+Y` outer wall, 4 solid `45°`-chamfered corner bosses with `12/12` PETG perimeter around all lid inserts + `2.20 mm` battery-to-PCB divider wall) housing verified `ZK-5KX` (`71.45 × 38.85 × 46.3 mm` cutout, `3.2 mm` snap-clip wall, `6.0 mm` bottom wire corridor, `LVP = 6.6 V`, power-on default `OFF`), `LM2577`, `NTC/IRLZ24N` PCB, and a **vertical top-drop-in reverse-polarity-proof beveled Sony `NP-FZ100` chute** (`~48–55 min` realistic runtime, ~1/4 proud to grab for 1-second `0.00 mA` power-off, melt-in thin floor contact blades at `5.0 mm` C-to-C, photo-verified polarity).

---

## 6. Independent Audit & Rev 11 Resolution Log (2026-12-17 — ALL C1–C7 & M1–M3 VERIFIED!)

Full independent math, kinematic, BFS-airflow, stress, and DFM audit ([`docs/AUDIT_REPORT.md`](./AUDIT_REPORT.md)) uncovered 7 hidden Rev 10 defects (`C1–C7`) plus 3 medium issues (`M1–M3`). **All 10 are resolved and mathematically re-verified in Rev 11:**

1. **C1 — Cinema PL Ring Unlock / Captivity / M3 Lock → ✅ FIXED IN REV 11:** Rebuilt all lugs with exact circular sectors (`32°` Mod 3A ears, `36°` PL rear lugs w/ `84°` cutouts, `36°` phased PL front hooks vs `70°` Mod 2 thrust lugs) + compact `Ø 11 × 7 mm` M3 lock at `X = -28.6 mm`. Verified **`0.00 mm³`** unlock at `+40°/+45°`, **`210–263 mm³`** captivity preserved across `0°..+45°`, **`0.00 mm³`** service removal at `+72°`, **`0.00 mm³`** Dorsal Tray & Tripod clearance (`Z >= -39.2 mm` vs `-42.0 mm`), and direct clamping contact on Mod 2 at `Y = -35.2 mm`!
2. **C2 — Sealed COB Chevron Vents → ✅ FIXED IN REV 11:** Replaced disconnected blind grooves with true 2-bounce open V-chevron labyrinth channels (`102 mm²` total open area). Verified **`OPEN`** via 2D point-in-solid BFS (`Y = 19 → 40`) AND **`0/123` direct light leaks**!
3. **C3 — Dorsal Tray Blown-Out Top-Lid Inserts & `0.20 mm` Wall → ✅ FIXED IN REV 11:** Widened canopy to `87.0 mm`, added 4 solid `45°`-chamfered inward corner bosses (`12/12` solid PETG perimeter around all 4 M3 inserts, `1.45–1.95 mm` walls), and shifted PCB bay to `Y = +0.40..+40.30` creating a solid **`2.20 mm`** battery-to-PCB divider wall!
4. **C4 & C7 — `SK23` Lever Jam, `0.70 mm` Cartridge Walls, Flat Bed & `62 MPa` Detent Stress → ✅ FIXED IN REV 11:** Widened `Cartridge A` to `10.4 mm` (`1.70 mm` walls), made `-X` face 100% flush for flat bed print-pause, added **`0.40 mm` axial rotating-ring relief**, thickened lever sleeve to `Ø 4.8 mm` (`1.26 mm` wall), expanded arc slot to `104°` (`±52°`), relocated pinch pads to `Y = 14..23 / Z = ±29.6..33.2` (**`0.000 mm³` interference across `-44°..+44°`!**), and redesigned compliant PETG detent arms (`0.45 mm` bump, `L = 16 mm`, `h = 1.6 mm` → **`8.9 MPa` insertion stress, `5.6×` FoS**)!
5. **C5 — Condenser Retainer M3 Head Interference & Corner Contact → ✅ FIXED IN REV 11:** Expanded spigot to `Ø 54.4 mm` & retainer OD to `Ø 53.6 mm` (**`+0.85 mm`** M3 SHCS head clearance, **`+0.40 mm`** extraction clearance) and matched front (`39.7°`) & rear (`26.7°`) cradle bevels to exact spherical-dome tangents at `r = 18.0 mm`!
6. **C6 — Focus Clamp Grip Loss, Light-Leak Slot & Baffle Count → ✅ FIXED IN REV 11:** Removed `Mod1B` mid-tube relief for **`16.0/16.0 mm` full clamp grip across the entire `42 mm` stroke**, extended `Mod1A` to `X = 84.0 mm` (**`26.5 mm` full-OUT overlap**), switched flex relief to an external-only groove (`1.5 mm` unbroken inner light barrier), upgraded to **`4` true `45°` macro baffles**, and thickened `X = 48.0` lens stop to `2.4 mm`!
7. **M1–M3 — Fan Shroud Open Area, CoM Honesty & Support Chamfers → ✅ FIXED IN REV 11:** Streamlined rear fan shroud to 4 spokes + 1 finger-safe ring (**`82.2%`** full bore / **`84.9%`** active blade annulus open!), documented true CoM (`+15.5..+26.2 mm` forward of `X = -16.2 mm` tripod screw) and `14.3 × 23.0 mm` pad, and added `45°` support-free chamfers under all 4 tray corner bosses.
