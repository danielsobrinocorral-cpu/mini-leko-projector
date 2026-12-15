# Engineering Plan & Phase 1/2 Architecture Verification

> **Date:** 2026-12-13  
> **Phase:** Phase 1 & Phase 2 Complete — Aligned Architecture Locked (Milestone 1: Modules 1 + 2 + 3A; Module 3B Deferred)  
> **CAD Status:** No CAD geometry generated yet (per `AGENTS.md` Strict Execution Sequence)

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

### 2.2 Shared Condenser (`Ø 37.5 mm` Asymmetric Biconvex) & Aperture Mechanism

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

---

## 3. Thermal & Electrical Verification (Module 3A)

### 3.1 Electronics Sanity Check (Workshop Guide Pages 1–4)

- **Fan Thermal Controller (`LM2577` + `10 kΩ NTC` + `3296Y 10k` + `IRLZ24N` + `1N4007` + `100 µF / 50 V`):**  
  - Verified against Infineon `IRLZ24N` datasheet ratings: absolute maximum gate-source rating is **`V_GS(max) = ±16 V`** with logic-level threshold **`V_GS(th) = 1.0–2.0 V`**.  
  - Driving the `10 kΩ NTC + 3296Y 10k` voltage divider from the **`12.0 V` pre-calibrated `LM2577`** rail guarantees $V_{GS} \le 12.0\text{ V}$ (safe `4 V` margin below `±16 V`). At `R_trim ≈ 2 kΩ`, $V_{GS} \approx 2.0\text{ V}$ at `25 °C` (idle/threshold) and rises to `~4.8 V` at `55 °C` (`NTC ≈ 3.0 kΩ`), saturating the fan smoothly to full speed.  
  - Worst-case linear-region MOSFET dissipation on a `12 V / ~0.12 A` 50 mm fan is **`~0.48 W`** (`~+30 °C` rise on a bare TO-220 package without a separate heatsink).  
  - **Mandatory Bench Precaution:** Always calibrate `LM2577` to **`12.0 V` unloaded** before soldering to the MOSFET board (Workshop Guide Paso 1) so an out-of-box high boost voltage cannot exceed `V_GS(max) = ±16 V`.
- **`ZK-5KX` CC/CV Limit (`35.5–36.0 V`, `0.34–0.36 A`) vs. COB `32.2–37.4 V` Spec:**  
  If the cold COB forward voltage sits slightly above `36.0 V`, the `ZK-5KX` safely enters `36.0 V` CV mode (`~0.30 A`) on cold start and transitions smoothly into `0.35 A` CC as the die warms and $V_f$ drops.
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

- **Risk T2 — Rear Cantilever Mass & Tripod Shake During `3A ↔ 3B` Swaps:**  
  Mounting the `NP-FZ100` battery, `ZK-5KX` (with LCD/buttons), `LM2577`, and fan protoboard directly onto Module 3A adds `~180–200 g` of rear cantilever mass and causes button adjustments or `3A → 3B` swaps to bump tripod framing.  
  *Mitigation (Phase 2 Decision):* Keep Module 3A a lightweight COB/heatsink/fan head and house the battery and driver electronics in a **tethered tripod-leg pack** connected via a strain-relieved umbilical cable.

---

## 4. Mechanical, Alignment & DFM Verification (Bambu Lab A1 + Antigravity `cad` Plugin)

- **Risk M1 — Rear Flange Swap Speed, Light-Tightness & Rigidity (`Module 2 ↔ 3A/3B`):**  
  `4 × M3` screws are slow to swap in the dark and bump tripod aim, whereas a standalone `0.25 mm`-clearance printed bayonet wears over cycles and wobbles under Module 3B's iT32 overhang.  
  *Mitigation (Phase 2 Decision):* Use a **hybrid concentric spigot (`3–4 mm` deep light-tight pilot) + keyed quarter-turn wedge-ramp bayonet + single captive M3 thumb-screw lock** for tool-free, zero-play repeatability when swapping from COB modeling to the iT32 flash.

- **Risk M2 — Center-of-Mass Shift & Tripod Yaw Twist:**  
  Focusing down to `35 cm` shifts Module 1 forward by `+31 mm`, and swapping between Module 3A and Module 3B shifts rear CoM. A single `1/4"-20` socket can twist under bayonet rotation torque.  
  *Mitigation (Phase 2 Decision):* Integrate a **`38 mm` Arca-Swiss dovetail foot (`55–65 mm` long)** under Module 2's balanced CoM zone with a **captured `1/4"-20` nut / heat-set insert pocket** in its center.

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
  The Antigravity `cad` plugin (`gemcad-opensource` — `Build123d` / `CadQuery` on OpenCASCADE `OCP 7.9.3.1.1`) is installed in `/opt/antigravity/plugins/cad`. Ensure the plugin is connected before Phase 4 so `os_cad_capabilities_audit()`, `BRepCheck_Analyzer` / watertightness (`boundary_half_edges == 0`), additive DFM checks, assembly interference/section checks, clean `.step` handoff (`cad/`), and `.stl`/`.3mf` exports (`exports/`) run on the live OpenCASCADE kernel.

---

## 5. Locked-In Phase 2 Design Specifications (`/grill-me` 2026-12-13)

1. **Milestone Phasing:** Build **Milestone 1 (`Module 1 + Module 2 + Module 3A` COB projector)** first. **Defer all `Module 3B` / Godox iT32 measurements, test slices, and CAD to Milestone 2** once the COB setup works, while keeping Module 2's standardized universal rear flange ready for expansion modules.
2. **Aperture Mechanism (`Module 2`):** Buy and **permanently mount an all-metal `SK23` mechanical iris (`Ø 1.5–23.0 mm` aperture, nominal `~Ø 37.0 mm` OD, 12–14 steel blades, side lever)** directly in front of the permanent `Ø 37.5 mm` condenser (no removable cartridge bay; zero surface lux / `f/` loss; max spot sizes: `6.6 cm @ 35 cm`, `10.5 cm @ 50 cm`, `23.3 cm @ 1.0 m`, `48.8 cm @ 2.0 m`). Exact `SK23` caliper dimensions & lever slot arc remain `TBD` until arrival.
3. **Universal Rear Flange (`Module 2 ↔ Module 3A` & Future Modules):** **Hybrid concentric light-trap spigot (`3–4 mm` pilot) + keyed quarter-turn wedge-ramp bayonet + 1 captive M3 thumb-screw lock** (into a brass M3 heat-set insert), sized robustly (`≥ 2.4–3.0 mm` walls, wide lugs) for the self-contained Module 3A mass.
4. **Tripod Mount (`Module 2`):** **`1/4"-20` tripod screw pocket only (no Arca-Swiss rail)** in a wide flat anti-twist base pad positioned near the assembled CoM. Keep the pocket hardware type (`3/8"-16 to 1/4"-20` camera reducer bushing vs. `1/4"-20` steel hex nut) **parametric / `TBD`** until the spare photo hardware box is checked.
5. **Fasteners & Threads:** **Brass `M3` heat-set inserts** for all M3 lock/clamp/retainer threads (exact `OD × length` `TBD` pending caliper check) + 3D-printed knurled thumb knobs pressed onto M3 socket-head screws, plus the parametric `1/4"-20` bushing or hex nut.
6. **Filament & Thermal Strategy (`Bambu Lab A1`):** **Normal (standard, non-matte) Black PETG** for all parts (zero extra filament purchase). **Skip the optional `KSD9700 80 °C` bimetal cutoff switch**; rely on the active **`10 kΩ` NTC + `3296Y 10k` + `IRLZ24N` + `LM2577` (`12.0 V`) fan controller** set to a **continuous quiet idle spin**, paired with **air-gapped corner heatsink locator ribs (`1.5–2.0 mm` air gap)** and **angled chevron light-trap louvers** on the COB chamber.
7. **Module 1 Anti-Glare, Focus Action & Lens Clamping:**
   - Compensate for normal Black PETG's surface sheen at €0 extra cost by modeling **`4–5` macro `45°` knife-edge circular baffles + camera-lens `45°` V-groove micro-ribs directly in CAD** (leaving inner clearance safe for an optional Bambu Studio `Fuzzy Skin` cylinder modifier on the inner optical cavity while keeping all sliding/lens/insert bores 100% smooth).
   - **Push-pull keyed sliding focus tube** (`~40–45 mm` stroke, `≥ 25–30 mm` telescopic overlap) + **non-marring split-collar M3 thumb-screw locks** (using brass M3 inserts) for both focus locking and clamping the Reflecta 90 mm barrel.
8. **Module 3A Electronics & Battery Packaging:** **Self-contained all-in-one on Module 3A** (no umbilical cable): mounts `ZK-5KX`, `LM2577`, NTC fan protoboard, **main power switch cutout**, and an **integrated 3D-printed slide-in Sony `NP-FZ100` battery slot (using DIY metal spade/wire contacts)** — **skip** any `12 V USB-C PD` / DC jack port. All electronics sit on an offset saddle/frame along the closed heatsink sides so **both fin-channel air exits and the rear 50 mm fan intake stay 100% unobstructed**.
