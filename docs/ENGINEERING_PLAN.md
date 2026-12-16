# Engineering Plan & Phase 1/2 Architecture Verification

> **Date:** 2026-12-13 *(Full Engineering & Photometric Audit updated 2026-12-16)*  
> **Phase:** Phase 3 Bench Measurements & Optical Tests (Milestone 1: Modules 1 + 2 + 3A; Module 3B Deferred)  
> **CAD Status:** Hybrid Real (Batch 1 + `SK23` + `ZK-5KX`) + Placeholder Concept Mockup **Rev 9e** (`cad/CONCEPT_MOCKUP_milestone1_{assembled,cutaway,exploded}.step`; nominal `0.00 mm` tolerances; no final print exports yet)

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

- **Risk O3 — Condenser Clear Aperture & Vignetting Limit:**  
  A `1.0–1.25 mm` radial retaining lip on the `Ø 37.5 mm` condenser leaves **`Ø 35.0–35.5 mm` clear optical diameter**, which limits the maximum unvignetted focal-plane aperture to **`~Ø 26–32 mm`** (exact usable limit to be confirmed on the bench). Placing the flatter condenser face toward the shorter source conjugate (COB / iT32) and the more curved face toward the aperture / projection lens minimizes spherical aberration when $d_{\text{source}} < d_{\text{pupil}}$.  
  *Mitigation:* Seat the condenser permanently in Module 2 with the flatter face rearward by default, and flip-check both orientations during Phase 3 bench testing to confirm minimal edge chromatic fringing and uniform illumination.

- **Risk O4 — Aperture Mechanism (Polygonal Artifacts vs. Axial Stackup Trap & 3D-Printed Iris Feasibility):**  
  - Standard 12–18 blade COTS mechanical irises exhibit visible polygonal chord facets when stopped down (`< Ø 8–10 mm`) under razor-sharp focus and introduce `~0.8–1.5 mm` of blade-stack axial thickness (plus `~5–8 mm` housing depth).  
  - Precision circular **Waterhouse stop disks** with a `45°` knife-edge bevel leaving a `0.2–0.3 mm` land on the focal-datum side produce 100% geometrically round spots down to `Ø 1–2 mm` while allowing a `< 2 mm` condenser-to-aperture axial gap.  
  - **Axial Stackup Trap to Avoid:** Permanently stacking a mechanical iris (`5–8 mm`) *and* a disk slot (`3–4 mm`) *in series* pushes the condenser `10–14 mm` behind the focal plane, causing severe light loss and edge vignetting.  
  - **3D-Printed Focal-Plane Iris Feasibility Verdict (Rejected):** Unlike out-of-focus camera lenses, an FFF plastic iris at the Leko focal plane fails on three counts: (1) thin `~0.6 mm` black PETG blades stopped down intercept `~3–4 W` of concentrated beam with no metallic heat sink, reaching `75–95 °C` and warping/binding; (2) overlapping printable blades stack `~2.5–5 mm` deep along `Z`, blurring one side of the projected circle while Z-gaps leak starburst slits; and (3) `~2 mm` printable pivot pins restrict a `Ø 35 mm` iris to `~6–12` blades with noticeable polygon edges.  
  - **Chosen `SK23` All-Metal Iris Verification (`Ø 1.5–23.0 mm`, `~Ø 37 mm` OD, 12–14 steel blades):** Zero surface lux / `f/` loss (it acts as a focal-plane field stop, not a pupil stop), reduced condenser-edge chromatic fringing inside `Ø 23 mm`, easier bare `iT32` vertical fill in future Milestone 2, and projected spot diameters of **`6.6 cm @ 35 cm`**, **`10.5 cm @ 50 cm`**, **`23.3 cm @ 1.0 m`**, and **`48.8 cm @ 2.0 m`** with the `90 mm` lens. Mounted permanently in Module 2.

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

- **Mandatory Bench Gate (Before Final Printing):** As soon as the COB + heatsink arrive, power the COB behind the `Ø 37.90 mm` condenser + `SK23` + Reflecta on the bench to confirm real spot brightness across `0.35–2.0 m`, optimal `COB → condenser` distance (`~27 mm` collimated vs. `~40–45 mm` Köhler), and chamber warmth before printing final modules.

---

## 3. Thermal & Electrical Verification (Module 3A)

### 3.1 Electronics Sanity Check (Workshop Guide Pages 1–4)

- **Fan Thermal Controller (`LM2577` + `10 kΩ NTC` + `3296Y 10k` + `IRLZ24N` + `1N4007` + `100 µF / 50 V`):**  
  - Verified against Infineon `IRLZ24N` datasheet ratings: absolute maximum gate-source rating is **`V_GS(max) = ±16 V`** with logic-level threshold **`V_GS(th) = 1.0–2.0 V`**.  
  - Driving the `10 kΩ NTC + 3296Y 10k` voltage divider from the **`12.0 V` pre-calibrated `LM2577`** rail guarantees $V_{GS} \le 12.0\text{ V}$ (safe `4 V` margin below `±16 V`). At `R_trim ≈ 2 kΩ`, $V_{GS} \approx 2.0\text{ V}$ at `25 °C` (idle/threshold) and rises to `~4.8 V` at `55 °C` (`NTC ≈ 3.0 kΩ`), saturating the fan smoothly to full speed.  
  - Worst-case linear-region MOSFET dissipation on a `12 V / ~0.12 A` 50 mm fan is **`~0.48 W`** (`~+30 °C` rise on a bare TO-220 package without a separate heatsink).  
  - **Mandatory Bench Precautions:**
    1. Always calibrate `LM2577` to **`12.0 V` unloaded** before soldering to the MOSFET board (Workshop Guide Paso 1) so an out-of-box high boost voltage cannot exceed `V_GS(max) = ±16 V`.
    2. **Fail-Unsafe NTC Open-Circuit Warning (Added 2026-12-16):** In the `12 V → NTC 10k → Gate → 3296Y → GND` divider, a broken/disconnected NTC wire drops $V_{GS} \to 0\text{ V}$ and **shuts the 50 mm fan OFF** while the COB continues drawing `12.6 W`. Re-adding a **`65 °C` or `70 °C` Normally-Closed (NC) `KSD9700`** bimetal thermal fuse on the heatsink (in series with `ZK-5KX IN+`) is strongly recommended to prevent PETG softening (`68–72 °C` HDT) on fan stall or NTC failure.
- **`ZK-5KX` CC/CV Limit (`35.5–36.0 V`, `0.34–0.36 A`) & Mandatory Battery `LVP` Protection:**
  - If the cold COB forward voltage sits slightly above `36.0 V`, the `ZK-5KX` safely enters `36.0 V` CV mode (`~0.30 A`) on cold start and transitions smoothly into `0.35 A` CC as the die warms and $V_f$ drops.
  - **MANDATORY `NP-FZ100` Low-Voltage Protection (Added 2026-12-16):** Program `ZK-5KX` built-in **`LVP = 6.2–6.4 V`** before running on battery so the buck-boost cannot over-discharge the 2S Li-Ion `NP-FZ100` below `3.1–3.2 V/cell`.
  - **Realistic Battery Current & Runtime:** At `12.6 W` COB (`~82%` boost efficiency at `6.4–7.2 V → 36 V` → `15.4 W` input) + `LM2577`/fan (`~2.1 W`) + `ZK-5KX` control/fan (`~0.8 W`), total draw is **`~18.3 W`** → **`2.54 A` at `7.2 V`** and **`2.86 A` at `6.4 V`** (realistic 100% runtime on `16.4 Wh` `NP-FZ100` ≈ **`50–55 min`**). Use a **`≥ 5 A` DC-rated** main power switch (rather than a borderline `3 A` switch) and consider a `5 A` inline fuse at the battery `(+)` lead.
- **Optical-Watt Thermal Budget Inside COB Chamber (Added 2026-12-16):**
  - Of `12.6 W` electrical power, **`~7.6–8.7 W`** conducts rearward into the aluminum heatsink; only **`~3.9–5.0 W`** leaves the front as visible light (`~320 lm/W_opt`). At `27 mm`, `~23–29%` (`~1.0–1.2 W`) enters the condenser (hitting steel `SK23` blades when stopped down), while `~3.0–3.8 W` strikes `~75 cm²` of vented black PETG chamber (`40–50 mW/cm²` — less than half of noon sunlight, `~+20–25 °C` rise above ambient with chevron vents). Safe under active fan cooling, but unsafe if the fan stalls without a `65–70 °C` thermal cutoff.
- **Workshop Guide Editing Note:** Ignore the leftover `LM35DZ + LM358` text at the bottom of page 4 through page 5 in Document 2; follow pages 1–4 for the `NTC + IRLZ24N` build and page 6 for the measurement checklist.

### 3.2 Thermal & Mechanical Packaging Risks

- **Risk T1 — PETG Heat Deflection (`~68–72 °C` HDT) vs. Open-Bed Bambu Lab A1 ASA Warping:**  
  The COB rejects `~8.5–9 W` of real heat into the cut `~50 × 50 × 25 mm` Pentium III heatsink. If the fan sits stalled (`0 RPM`) or vents into a restricted cavity, aluminum temperatures can reach `65–75 °C` (near the optional `80 °C` `KSD9700` thermal cutoff), softening stressed PETG walls. Conversely, tall cylindrical/box parts printed in ASA risk warping or layer splitting on an unenclosed Bambu Lab A1.  
  *Mitigation:*  
  1. Grip the cut heatsink via **air-gapped corner/edge locator ribs (`1.5–2.0 mm` radial air gap)** clamping toward the cooler fin side, leaving **both fin-channel air exits and the rear 50 mm fan intake 100% unobstructed**.  
  2. Vent the forward COB chamber via **angled chevron light-trap louvers** that exhaust warm air without leaking `1610 lm` stray light into the studio.  
  3. Tune the `3296Y` trimmer for a **continuous quiet idle spin** at `25 °C` (never `0 RPM` stall).  
  4. Include the optional `KSD9700 80 °C NC` thermal cutoff on `ZK-5KX IN+`.  
  5. Align with the user in Phase 2 on **Matte Black PETG / PETG-CF** vs. **ASA**.

- **Risk T2 — Rear Cantilever Mass & Tripod Balance (Updated Rev 4–9e):**  
  Mounting the `NP-FZ100` battery, `ZK-5KX`, `LM2577`, and fan protoboard directly onto Module 3A adds `~180–200 g`.  
  *Mitigation (Locked Self-Contained Dorsal Canopy):* Keep electronics self-contained on Module 3A (no umbilical cable), but shift the `NP-FZ100` + `LM2577` + `NTC` PCBs **forward over Module 2** inside a compact `85.4 mm` wide Open-Top Dorsal Canopy aligned flush with the rear `50 mm` fan shroud (`X = -94.0 mm`), balancing the assembled CoM directly over the `1/4"-20` tripod pocket.

---

## 4. Mechanical, Alignment & DFM Verification (Bambu Lab A1 + Antigravity `cad` Plugin)

- **Risk M1 — Rear Flange Swap Speed, Light-Tightness & Rigidity (`Module 2 ↔ 3A/3B`):**  
  `4 × M3` screws are slow to swap in the dark and bump tripod aim, whereas a standalone `0.25 mm`-clearance printed bayonet wears over cycles and wobbles under Module 3B's iT32 overhang.  
  *Mitigation (Phase 2 Decision):* Use a **hybrid concentric spigot (`3–4 mm` deep light-tight pilot) + keyed quarter-turn wedge-ramp bayonet + single captive M3 thumb-screw lock** for tool-free, zero-play repeatability when swapping from COB modeling to the iT32 flash.

- **Risk M2 — Center-of-Mass Shift & Tripod Yaw Twist (Updated Phase 2 / Rev 9e):**  
  Focusing down to `35 cm` shifts Module 1 forward by `+31 mm`, and swapping between Module 3A and Module 3B shifts rear CoM.  
  *Mitigation (Locked Decision):* Omit the Arca-Swiss rail per user choice and integrate a **sculpted `1/4"-20` tripod hill** (`18.5 × 23.0 mm` flat anti-twist base pad centered at `X = -20.0 mm`, strictly behind the `X = 0` cartridge slot) housing a parametric `1/4"-20` bushing or hex nut.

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
  1. **Open-Top Dorsal Electronics Tray + Removable 4×M3 Top Canopy Lid:** Keep the rear `ZK-5KX` snap-in bezel frame solid/uncut while the entire top lid lifts off for 100% overhead access to `ZK-5KX` rear screw terminals, `11 mm` cooling plenum, rocker switch terminals, wire chimney, and an **open-top accessible slotted DIY `NP-FZ100` spade-contact bulkhead**; include `Ø 4.5 mm` screwdriver calibration ports in the lid directly over both trimpots.  
  2. **Open-Rear Heatsink Cage + Bolt-On 4×M3 Rear Fan Safety Shroud Plate:** Keep the rear of Module 3A's heatsink cage open during assembly so the pre-wired `COB + Cut Heatsink + 50 mm Fan` slide straight in from `-X`, then bolt on the >82%-open concentric-ring fan safety shroud (`4 × M3` into rear cage brass inserts) to positively capture the fan and protect the blades.  
  3. **Side-by-Side Vertical Slide-In PCB Card-Guide Rails:** Never stack bare PCBs blindly on top of each other; stand `LM2577` and `NTC/IRLZ24N` vertically side-by-side in molded card-guide rails with both trimpots facing straight up (`+Z`) and air/finger clearance between them.  
  4. **1-Piece Print-Pause Encapsulated `SK23` Flush Circular Cartridge:** Print Cartridge A flat with a **Bambu Lab A1 `Pause at Layer`** right above the `7.0 mm` `SK23` pocket to drop the metal iris permanently inside and print the top retaining lip cleanly over it — zero rattle, zero extra parts, 100% flush `R = 34 mm` cylinder!  
  5. **Vertical Top-Drop-In `NP-FZ100` Chute:** Orient the Sony `NP-FZ100` vertically (long `51.7 mm` axis pointing up, bottom terminal slots seating onto open-top-serviceable bottom-floor DIY metal spade contacts, ~70–75% snugly enclosed inside the tray+lid chute with **~1/4 proud out the top** for fast camera-style 1-second swaps). Exact internal PCB/trimpot cutout locations remain deferred until real boards are calipered in Phase 3.

- **Antigravity `cad` Plugin Readiness:**  
  The Antigravity `cad` plugin (`gemcad-opensource` — `Build123d 0.12.0` / OpenCASCADE `OCP 7.9.3.1.1`) is active inside GemCAD's isolated Windows venv (`C:\Users\danie\.gemini\antigravity\plugin_data\cad\venv`), running `os_cad_capabilities_audit()`, `gemcad_check_step`, B-Rep/DFM/interference checks, clean `.step` handoff (`cad/`), and interactive 3D viewport inspection.

---

## 5. Locked-In Design Specifications (Phase 2 + Concept Rev 4–9e)

1. **Milestone Phasing:** Build **Milestone 1 (`Module 1 + Module 2 + Module 3A` COB projector)** first. **Defer all `Module 3B` / Godox iT32 measurements, test slices, and CAD to Milestone 2** once the COB setup works, while keeping Module 2's standardized universal rear flange ready for expansion modules.
2. **Aperture Mechanism & Shared Condenser (`Module 2`):** **Flush circular drop-in pinch-and-pull labyrinth cartridge bay** at `X = 0.0 mm` (`R = 34.0 mm` flush cylinder, zero rectangular protrusion): **Cartridge A** houses the verified all-metal **`SK23` iris** (`Ø 37.05 × 7.0 mm`, `1.52–23.51 mm` aperture, `85.3°` sweep w/ `88°` radial slot & slip-on printed lever extension sleeve) via 1-piece Bambu A1 print-pause encapsulation; **Cartridge B** accepts 3D-printed custom gobos. Directly behind it sits the verified **`Ø 37.90 × 13.01 mm` asymmetric biconvex condenser** (`R_flat = 40.1 mm` rearward, `R_steep = 28.1 mm` forward, `EFL ≈ 34.0 mm`) clamped zero-rattle with beveled cradle lips (`0.80 mm` bolt take-up gap).
3. **Universal Rear Flange (`Module 2 ↔ Module 3A` & Future Modules):** Concentric light-trap spigot (`3–4 mm` pilot) + universal locking interface *(see Section 6 Audit Item #1 — quarter-turn twist bayonet collides with forward Dorsal Canopy overhang; proposed upgrade to `0°`-twist PL-style rotating breech-lock ring or straight-in 2×M3 flange)*.
4. **Tripod Mount (`Module 2`):** **`1/4"-20` tripod screw pocket only (no Arca-Swiss rail)** inside a sculpted cinema tripod hill (`X = -36.0..-6.5 mm`, centered at `X = -20.0 mm` behind the cartridge slot). Pocket hardware type (`3/8"-16 to 1/4"-20` bushing vs. `1/4"-20` hex nut) remains parametric/`TBD`.
5. **Fasteners & Threads:** **Brass `M3` heat-set inserts** for all M3 lock/clamp/retainer/lid threads (exact `OD × length` `TBD` in Batch 1) + 3D-printed knurled thumb knobs on M3 SHCS.
6. **Filament & Thermal Strategy (`Bambu Lab A1`):** **Normal Black PETG** for all parts, active **`10 kΩ` NTC (bonded on COB-side baseplate, routed up top wire chase with 0% light loss) + `3296Y 10k` + `IRLZ24N` + `LM2577` (`12.0 V`)** continuous quiet idle spin, air-gapped corner heatsink ribs (`1.8 mm` gap), horizontal fins (`±Y` 100% open), bolt-on `4×M3` rear fan safety shroud, and angled chevron light-trap louvers. *(See Section 6 Audit Item #5 on re-adding a `65–70 °C NC KSD9700` thermal cutoff.)*
7. **Module 1 Anti-Glare, Focus Action & Permanent Reflecta Mount:**
   - **Permanent Reflecta 90 mm mount:** Smooth circular `Ø 42.25 mm` bore seating flush behind the factory `Ø 62.0 × 15.5 mm` knurled front head (no front split-collar ears or redundant front bezel).
   - **Single focus lock:** Push-pull keyed sliding tube (`42.0 mm` locked stroke covering `30–72 mm` rear-rim-to-`SK23`) with **ONE** top non-marring split-collar M3 thumb-screw clamp on Module 1A, plus CAD `45°` macro baffles and `45°` V-groove micro-ribs (verified `≥ +2.0 mm` clear of optical ray cone across entire stroke).
8. **Module 3A Electronics & Battery Packaging:** **Self-contained all-in-one Open-Top Dorsal Chassis Tray + Removable `4×M3` Top Canopy Lid** housing verified `ZK-5KX` (`71.45 × 38.85 × 46.3 mm` cutout, `3.2 mm` snap-clip wall, `6.0 mm` bottom wire corridor), `LM2577`, `NTC/IRLZ24N` PCB, main power switch, and a **vertical top-drop-in reverse-polarity-proof beveled Sony `NP-FZ100` chute** (~1/4 proud to grab, melt-in thin floor contact blades at `5.0 mm` C-to-C).

---

## 6. Deep Repository & CAD Audit Findings (2026-12-16 — Pending User Alignment for Rev 10)

A full code, optical, thermal, electrical, and mechanical audit of Rev 9e identified **5 real physical issues** to resolve before Phase 4 test slices:

1. **Bayonet Twist Collision (CRITICAL — Module 3A vs. Module 2):** Because Module 3A's Dorsal Canopy overhangs forward (`X = -36.5..+32.0 mm`, `R = 39.5 mm` belly), twisting Module 3A `90°` to lock/unlock the rear bayonet crashes into Module 2's bayonet lock knob (`+11.0 mm`), cartridge pinch tabs (`+7.4 mm`), `SK23` lever tip (`+4.5 mm`), and tripod hill (`+2.5 mm`).  
   *Proposed Solution:* Replace whole-module twist with a **`0°`-twist Cinema PL / Canon FD-style captive rotating breech-lock ring** on Module 2 (or a keyed straight-in spigot + `2×` captive M3 thumb screws).
2. **Condenser Retainer M3 Insert Blowout (CRITICAL — Module 2):** The `3×M3` bolt circle (`R = 21.2 mm`) places `Ø 4.6 mm` brass inserts at `R_inner = 18.90 mm` — **`-0.05 mm` inside** the `R = 18.95 mm` glass condenser bore, and the pilot holes were not yet cut in Module 2.  
   *Proposed Solution:* Move bolt circle out to **`R = 23.2 mm`** (`retainer OD = Ø 51.0 mm`, leaving `+1.95 mm` solid PETG wall around the glass) and cut the 3 matching M3 insert pockets into Module 2.
3. **Sliding Focus Stroke Full-IN Collisions (CRITICAL — Module 1A ↔ 1B):** At full-IN (`30 mm`, `-18 mm` travel), Module 1B's keyway crashes `8.0 mm` into Module 1A's key rib (`X = 76 mm`), Module 1B's rear hits Module 2's spigot (`-1.0 mm`), and Module 1A's clamp grips only `2 / 16 mm` of Module 1B's `r = 27 mm` land.  
   *Proposed Solution:* Extend Module 1B's `r = 27 mm` bearing land & keyway forward to `X = 104 mm`, shorten Module 1A's key rib (`X = 34..64 mm`), and start Module 1B at `X = 33.5 mm`.
4. **Module 3A DFA/Cooling Details (MODERATE):** (a) Dorsal Tray & Heatsink Cage currently lack `4×M3` mounting bolts/inserts joining them at `Z = 35 mm`; (b) several `ZK-5KX` bottom vents (`X = -44 mm`) sit blocked directly above `cob_cage` top pads/chimney; (c) PCB card guides are `13 mm` wide troughs instead of `~2.0 mm` vertical edge grooves (to be finalized once real `LM2577`/`NTC` PCBs are measured).  
   *Proposed Solution:* Add `4×M3` tray-to-cage tie-down bolts/inserts, move `ZK-5KX` bottom vents to clear open air (`X = -56..-76 mm` / side walls), and switch PCB slots to `2.0 mm` edge grooves when Batch 2 boards arrive.
5. **Thermal & Electrical Safety Hardening (IMPORTANT):** (a) Re-add a **`65–70 °C NC KSD9700`** thermal fuse on the heatsink (`ZK-5KX IN+`) to eliminate the fail-unsafe NTC open-circuit/fan-stall meltdown risk; (b) enforce **`ZK-5KX LVP = 6.2–6.4 V`** for `NP-FZ100` battery safety; (c) upgrade main power switch spec from `≥ 3 A` to **`≥ 5 A` DC** (plus optional `5 A` inline fuse) for `2.86 A` empty-battery draw.
