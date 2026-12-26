# Bench Measurement & Optical Test Guide — Mini Leko Projector (Milestone 1)

> **Purpose:** Step-by-step checklist of every caliper reading and optical bench test needed to convert our audit-verified **Rev 17 CAD (Reusable Twist-Lock `Cartridge B` for `Ø 34 × 1 mm` Gobos, Unified `13× M3 × Ø 4.5 mm`, Locked `40.0 mm` COB Gap, Switchless, Uncut Heatsink, No Fan Shroud)** into Bambu Lab A1-printable test slices & final parts.  
> **Progress (2026-12-26):** **Batch 1 + Batch 2 ALL COMPLETE & LOCKED!** Optics, `NP-FZ100`, `SK23` (`1.8/5.2`), reusable `Cartridge B` (`Ø 34 × 1 mm` gobos), `ZK-5KX`, uncut heatsink + 4 pins + COB offset (`Ø 9.3 mm` LES), **`40.0 mm` locked COB gap**, `LM2577` (`43×21×13`, `15.3 V`), bakelite perfboard (`30×27×20`), no-trim Fastons (`0.40×6.0×4.4`), `37 min / 45 °C` endurance & `LVP = 6.2 V`, and Reflecta `Ø 48×3` collar relief are ALL integrated in **Rev 17**. **Only remaining:** buy ferretería **`M3` screws (`11× M3×8`, `1× M3×12`, `1× M3×20`) + `1/4"-20` tripod hardware** & report head type / dimensions!  
> **Scope:** **Milestone 1 (`Modules 1 + 2 + 3A` COB Projector) ONLY.** *(Skip all Godox iT32 / Module 3B measurements until Milestone 1 is printed and working.)*

---

## General Measurement Rules (Fast & Accurate)

1. **Units:** Record all lengths in **millimeters (`mm`)** to `0.1 mm` (e.g., `42.4 mm`), angles in **degrees (`°`)**.
2. **2–3 Readings Averaged:** On cylinders/lenses (`Reflecta 90 mm`, `Ø 37.90 mm` condenser, `SK23`), rotate the part ~60° and take 2–3 readings across different axes so we catch any ovality or taper.
3. **Never Guess Optical Distances:** Optical focus distances (`Reflecta` focal plane, condenser focal length, `COB → condenser` spacing) MUST come from the quick white-card bench tests below — do not estimate from ruler guesses.
4. **Photos Only When Needed:** Only take an orthographic photo *(camera ~1.5 m away, zoomed in, perpendicular to the part, with a mm ruler flat beside it)* if a part has an unusual contour, irregular mounting holes, or tricky button/trimpot layout.
5. **When Done:** Fill in the **Quick Copy-Paste Reply Sheet** at the bottom of this file (or edit [`docs/MEASUREMENTS.md`](./MEASUREMENTS.md) directly) and send it back in chat — even partial Batch 1 numbers are enough to start printing the first 3–4 mm fit-check test slices!

---

## BATCH 1 — Parts You Already Have at Home *(Do First)*

### 1. Reflecta Agomar 90 mm f/2.8 MC Lens *(Module 1 — Permanent Mount)* ✅ COMPLETED (2026-12-16)

#### 1A. Caliper Dimensions
- **Barrel Outer Diameter (OD):** Measure at **3 spots** along the cylindrical body:
  - Near the **rear** end
  - At the **middle**
  - Near the **front** (just behind any front bezel lip)
  - *Note whether the barrel is smooth, tapered, or has raised helicoid guide ribs/grooves (measure OD over the ribs AND in the valley if present).*
- **Front Bezel / Rim Step (if wider than barrel):** Measure the front rim OD and its axial length (so our sleek permanent front retaining bezel seats cleanly against it).
- **Barrel Total Length:** End-to-end from the very rear barrel rim to the very front rim.
- **Rear Glass Protrusion / Recess:** Check whether the rear glass sits recessed inside the barrel (safe) or sticks out past the rear metal/plastic rim (tell me the recess depth in mm so our internal shoulder never touches glass!).

#### 1B. Optical Bench Test — Exact Focal-Plane Offsets *(5 Minutes, Ruler + White Card)*
> **Visual Diagram:** [`docs/photos/batch1/reflecta_focus_test_howto.png`](./photos/batch1/reflecta_focus_test_howto.png) *(Completed — verified readings logged in [`MEASUREMENTS.md`](./MEASUREMENTS.md))*

We need the real physical distance from the **rear face of the Reflecta barrel** to a razor-sharp focused image (this sets the exact length of Module 1 and our sliding focus stroke!).

- **Test 1 — Infinity (`∞`) Reference:**
  1. Point the front of the Reflecta lens out a bright window at a distant building/trees (> 20 m away) in a dimly lit room.
  2. Hold a white index card behind the lens and slide it back/forth until the distant scene is **razor-sharp** on the card.
  3. Measure with a ruler/caliper depth rod from the **rear edge of the Reflecta barrel** straight to the **white card** (`D_inf` in mm).
- **Test 2 — Long Throw (`~2.0 m`):**
  1. Place a small bright desk lamp or phone flashlight (with a piece of tape/sharp edge across it) exactly **`2.0 m` (`200 cm`)** in front of the **front of the Reflecta lens**.
  2. Focus its image razor-sharp onto the white card behind the lens.
  3. Measure from the **rear edge of the Reflecta barrel** to the **white card** (`D_2m` in mm).
- **Test 3 — Close / Macro Throw (`35 cm` and/or `50 cm`):**
  1. Move the phone flashlight/lamp to **`50 cm`** in front of the front of the Reflecta lens, focus sharply on the card, and measure **rear barrel face → card** (`D_50cm`).
  2. Repeat at **`35 cm`** in front of the front of the lens (`D_35cm`). *(Check that you get a sharp image; expect ~`27–31 mm` farther back than `D_inf`!)*

---

### 2. Shared Condenser Lens — Ø 37.90 mm (Nominal 37.5 mm) Asymmetric Biconvex *(Module 2)* ✅ COMPLETED (2026-12-16)
> **Visual How-To Diagram:** [`docs/photos/batch1/condenser_measurement_howto.png`](./photos/batch1/condenser_measurement_howto.png)

#### 2A. Caliper Dimensions
- **Exact Outer Diameter (OD):** Average of 2–3 axes around the rim.
- **Edge (Rim) Thickness:** Pinch gently on the flat cylindrical edge ONLY (use plastic jaws or light pressure so you don't scratch glass).
- **Center (Apex-to-Apex) Thickness:** Gently close caliper jaws across the center curved peaks of the glass.
- **Identify Flatter vs. More Curved Face:** Look at the lens edge-on against a flat surface or compare reflections of a ceiling light on both faces (the **flatter face** shows a slightly **larger** reflection; the **steeper/more curved face** shows a **smaller** reflection). Note that we mount the **flatter face rearward (toward COB)** and **more curved face forward (toward `SK23` iris)**.

#### 2B. Optical Bench Test — Empirical Condenser Focal Length (`f_cond`) *(2 Minutes)*
1. Hold the condenser facing a bright window (distant scene > 10 m away) with the **flatter face toward the card** (and double-check flipped).
2. Slide a white card behind the condenser until the window frame/trees focus sharply on the card.
3. Measure from the **center of the condenser rim** to the **white card** (`f_cond` in mm). *(We need this to place the COB at the right distance behind the condenser later!)*

---

### 3. Sony `NP-FZ100` Battery & DIY Metal Spade Contacts *(Module 3A — Vertical Top-Drop-In Chute)* ✅ 100% VERIFIED (Battery 2026-12-16; No-Trim Faston `0.40×6.0×4.40 mm` 2026-12-23)
> **Visual How-To Diagram:** [`docs/photos/batch1/npfz100_measurement_howto.png`](./photos/batch1/npfz100_measurement_howto.png)

Remember our locked layout: the `NP-FZ100` drops **vertically straight down from the top** (long `51.6 mm` side pointing UP, pins at the bottom, ~1/4 sticking out the top for instant grabbing). **Verified polarity lock** (looking straight DOWN into the vertical chute with the **flat belly wall closest to you** & **beveled wall away**): **LEFT = `(−)`**, **RIGHT = `(+)`** (`5.0 mm` C-to-C, `1.4 mm` from flat belly). Always verify with a multimeter before powering `ZK-5KX`!

- **Battery Outer Body (`Width × Thickness × Length`):** Verify your actual battery with calipers (including any molded side rib/step or label thickness so the snug drop-in chute glides cleanly without jamming!).
- **Terminal End Face (`(+)` and `(−)` Contact Slots):**
  Looking straight DOWN into the vertical chute (or straight at the bottom contact end) with the **flat belly wall closest to you** and the **beveled wall away from you**: **`(−)` is on the LEFT** and **`(+)` is on the RIGHT** (note which side has the angled/chamfered corner or step so we key the chute to prevent backwards insertion!):
  1. **Slot Centerline Offset from Front/Back Edge** (distance from the battery's flat side wall to the centerline of the slots).
  2. **Distance of `(+)` Slot Center from Left Edge** and **`(−)` Slot Center from Left Edge** (or center-to-center spacing between `(+)` and `(−)`!).
  3. **Individual Slot Width** and **Slot Length (along thickness)**, plus **Depth from bottom plastic face down to the internal metal contact tabs** (use the caliper depth tail!).
- **DIY Metal Spade / Brass Contact Strips:**
  - Measure the **Width** and **Thickness** of the metal spade terminals / brass blades you plan to slide into the chute floor, plus their **exposed blade height** (so they reach cleanly inside the battery slots without bottoming out the battery!).

---

### 4. Fasteners & `1/4"-20` Tripod Hardware *(Unified `13× M3 × Ø 4.5 mm` Locked in Rev 15/16!)*

- **Brass Heat-Set Inserts:** ✅ **VERIFIED (2026-12-17 / Switched 2026-12-24)** from kit photo ([`brass_inserts_m2_m4_kit.jpg`](./photos/batch1/brass_inserts_m2_m4_kit.jpg)): pull randomly (~3 pcs/bin) from the 4 **`Ø 4.5 mm`** bins (`M3×3/4/5/6 × Ø 4.5 mm`, 80 pcs total; Phase-4 PETG pilot **`Ø 4.15 mm`**; PL lock takes `3/4/5 mm`).
- **Ferretería `M3` Screws (`NOT BOUGHT YET`):** **`11× M3 × 8 mm`** (+ spares), **`1× M3 × 12 mm`** (PL lock), **`1× M3 × 20 mm`** (Focus lock — upgraded from `16 mm` in Rev 16!). Both `DIN 912` Allen (`Ø 5.5 × 3.0`) and `DIN 7985` Phillips (`Ø 5.6–6.0 × 2.4`) fit the flush `Ø 6.2 × 3.0 mm` counterbores & knob pockets. Report which head type you buy!
- **`1/4"-20` Tripod Hardware (`NOT BOUGHT YET`):** Pick a **`3/8"-16 to 1/4"-20` brass reducer bushing** OR a **`1/4"-20` steel hex nut**, and caliper OD / Across-Flats × Height.

---

## BATCH 2 — Delivered & Verified Hardware *(100% Complete — 2026-12-24!)*

### 5. All-Metal `SK23` Mechanical Iris (`Ø 1.52–23.51 mm`) *(Module 2 — 1-Piece Print-Pause Cartridge)* ✅ 100% COMPLETED (2026-12-22 — `1.8 mm` shallow blade side toward condenser; lever pin on deep `5.2 mm` side!)
> **Visual How-To Diagram:** [`docs/photos/batch2/sk23_measurement_howto.png`](./photos/batch2/sk23_measurement_howto.png) *(Arrived 2026-12-16!)*

- **Exact Outer Diameter (OD):** Average of 2–3 axes (nominal `~37.0 mm`).
- **Body Axial Thickness:** Caliper front face to rear face (nominal `~7.0 mm`; note if either side has a raised step/lip).
- **Blade-Plane Axial Offset:** Measure from the **front face** of the `SK23` down to the steel iris blades (use caliper depth tail — this sets exact `X = 0.0`!).
- **Actuation Lever Geometry (CRITICAL for our Print-Pause Flush Circular Cartridge!):**
  - **Pin Diameter** (and check: **does the pin unscrew** or is it permanently riveted? *Huge help to know for Bambu A1 print-pause clearance!*)
  - **Radial Overhang:** How far the pin/handle sticks out past the `SK23` outer rim (`mm`).
  - **Axial Position of Pin:** Distance from the front face of the `SK23` to the center of the lever pin.
  - **Full Open-to-Closed Sweep Angle (`°`):** Place the `SK23` on a piece of paper, trace its outer circle, mark the lever position at **fully open (`23 mm`)** and **fully closed (`1.5 mm`)**, and measure the angle between the two marks with a protractor (or send a top-down photo!).

---

### 6. Uncut Pentium III Heatsink + 4 Brass Pins + 50 mm Fan + 12.4 W COB *(Module 3A — 100% VERIFIED & LOCKED `40.0 mm`!)*

#### 6A. Caliper Dimensions *(✅ COMPLETED 2026-12-21 — Uncut, Rear Fan Shroud SKIPPED!)*
- **Uncut Heatsink:** `60.9 mm` center walls (`56.4 mm` fan pocket) | `103.4 mm` finned wings | `134.3 mm` tabs × **`47.3 mm` tall** × **`29.5 mm` deep** (`4.0 mm` baseplate). Fin channels run **vertical (`±Z`)** under the fan + angled `±Y` wings.
- **50 mm Fan:** Sits **`0.9 mm` recessed flush** inside the `29.5 mm` walls on `18.6 mm` center fin tops. **Rear fan safety shroud SKIPPED** (no `2+2` fan-screw shroud check needed).
- **4 Brass Pins & Glued COB:** `4× Ø 2.40 × 15.3 mm` @ `48.00 × 33.90 mm` C2C (`50.4 × 36.3 mm` outer); glued `Ø 9.3 mm` LES offset **`-0.25 mm Y / -1.68 mm Z`** (compensated in Module 3A Rev 13b).
- **NTC Placement:** Center fin-valley floor directly under fan hub (`STARS-922` windbreak).

#### 6B. Optical Bench Test — Optimal `COB → Condenser` Distance & Brightness/Thermal Gate *(✅ COMPLETED & LOCKED `40.0 mm` — 2026-12-24!)*
*Do this AFTER the COB is mounted on the heatsink + fan (program **`ZK-5KX` `LVP = 6.2 V`** for battery longevity or `6.0 V` max runtime — verified `37 min` / `45 °C` max no-fan on 2026-12-22!)*:
1. Place the verified **`Ø 37.90 mm` condenser** (flatter face toward COB) right behind the **`SK23` iris** (wide open at `23.5 mm`, ~`1–2 mm` gap) and hold the **Reflecta 90 mm lens** ~`95–100 mm` in front of the `SK23` projecting onto a white wall `~1.0 m` away.
2. Start at low current (`~0.15 A`) to align, then test at full **`0.35 A`** (`12.6 W`) while sliding the **COB** between **`~20 mm` and `~45 mm`** behind the condenser (`~27 mm` collimated vs. `~40–45 mm` Köhler):
   - Too close/far = dim edges, dark center, or yellow/blue color rings around the border.
   - Sweet spot = **brightest, completely even circular spot** from center to edge with clean borders!
3. **Brightness & Thermal Reality Check:** Verify whether the full-power `0.35 A` spot brightness at `0.5 m`, `1.0 m`, and `2.0 m` meets your lighting expectations, and check heatsink temperature after 5–10 min.
4. Measure from the **yellow COB emitter face** to the **rear rim (or rear center apex) of the condenser** (`D_cob_cond` in mm — tell me whether you measured to the rim or the curved apex!).

---

### 7. Module 3A Driver Electronics *(Hosyond `ZK-5KX`, `LM2577`, Hand-Soldered Bakelite Perfboard)* ✅ 100% VERIFIED (2026-12-23)

- **Hosyond `ZK-5KX`:** ✅ `79.1 × 42.7 × 2.3 mm` bezel, `71.45 × 38.85 mm` cutout, `46.3 mm` depth, `LVP = 6.2 V`.
- **`LM2577` Step-Up PCB:** ✅ **`43.0 × 21.0 × 13.0 mm`**, calibrated **`15.3 V`**.
- **Hand-Soldered Bakelite Perfboard:** ✅ **`30.0 × 27.0 × 20.0 mm`** (no lid trimmer access hole needed per user).

---

## Quick Copy-Paste Reply Sheet *(Only Remaining Items!)*

```text
=== REMAINING HARDWARE (BEFORE PHASE 4 TEST SLICES) ===
- M3 screws bought (DIN 912 Allen or DIN 7985 Phillips): 11x M3x8 (+ spares), 1x M3x12, 1x M3x20 -> head type / OD x H: ___
- 1/4"-20 tripod hardware (bushing or hex nut) & OD/AF x H: ___ | ___ x ___ mm
```
