# Bench Measurement & Optical Test Guide — Mini Leko Projector (Milestone 1)

> **Purpose:** Step-by-step checklist of every caliper reading and optical bench test needed to convert our audit-verified **Rev 11 Concept Mockup** into exact, Bambu Lab A1-printable CAD parts and test slices.  
> **Progress (2026-12-17):** **5 of 8 hardware groups COMPLETED & VERIFIED** (`Reflecta 90 mm` — *plus quick `D_∞` skyline & stepped-collar re-check recommended*, `Ø 37.90 mm Condenser`, `NP-FZ100`, `SK23`, `ZK-5KX`). Remaining: Batch 1 Item #4 (fasteners/switch) + Batch 2 Items #6–7 (cut heatsink/fan/COB `20–45 mm` bench sweep, `LM2577`, soldered `NTC` PCB).  
> **Scope:** **Milestone 1 (`Modules 1 + 2 + 3A` COB Projector) ONLY.** *(Skip all Godox iT32 / Module 3B measurements until Milestone 1 is printed and working.)*

---

## General Measurement Rules (Fast & Accurate)

1. **Units:** Record all lengths in **millimeters (`mm`)** to `0.1 mm` (e.g., `42.4 mm`), angles in **degrees (`°`)**.
2. **2–3 Readings Averaged:** On cylinders/lenses (`Reflecta 90 mm`, `Ø 37.5 mm` condenser, `SK23`), rotate the part ~60° and take 2–3 readings across different axes so we catch any ovality or taper.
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

### 3. Sony `NP-FZ100` Battery & DIY Metal Spade Contacts *(Module 3A — Vertical Top-Drop-In Chute)* ✅ BATTERY VERIFIED (2026-12-16; DIY Blade Stock Pending)
> **Visual How-To Diagram:** [`docs/photos/batch1/npfz100_measurement_howto.png`](./photos/batch1/npfz100_measurement_howto.png)

Remember our locked layout: the `NP-FZ100` drops **vertically straight down from the top** (long `51.6 mm` side pointing UP, pins at the bottom, ~1/4 sticking out the top for instant grabbing). **Verified polarity lock** (looking straight DOWN into the vertical chute with the **flat belly wall closest to you** & **beveled wall away**): **LEFT = `(−)`**, **RIGHT = `(+)`** (`5.0 mm` C-to-C, `1.4 mm` from flat belly). Always verify with a multimeter before powering `ZK-5KX`!

- **Battery Outer Body (`Width × Thickness × Length`):** Verify your actual battery with calipers (including any molded side rib/step or label thickness so the snug drop-in chute glides cleanly without jamming!).
- **Terminal End Face (`(+)` and `(−)` Contact Slots):**
  Hold the battery looking straight at the bottom contact end, with the **`(+)` slot on the left** and **`(−)` slot on the right** (note which side has the angled/chamfered corner or step so we key the chute to prevent backwards insertion!):
  1. **Slot Centerline Offset from Front/Back Edge** (distance from the battery's flat side wall to the centerline of the slots).
  2. **Distance of `(+)` Slot Center from Left Edge** and **`(−)` Slot Center from Left Edge** (or center-to-center spacing between `(+)` and `(−)`!).
  3. **Individual Slot Width** and **Slot Length (along thickness)**, plus **Depth from bottom plastic face down to the internal metal contact tabs** (use the caliper depth tail!).
- **DIY Metal Spade / Brass Contact Strips:**
  - Measure the **Width** and **Thickness** of the metal spade terminals / brass blades you plan to slide into the chute floor, plus their **exposed blade height** (so they reach cleanly inside the battery slots without bottoming out the battery!).

---

### 4. Fasteners, `1/4"-20` Tripod Hardware & Main Power Switch *(Modules 1, 2, 3A)*

- **Brass `M3` Heat-Set Inserts:**
  - **Outer Knurl Diameter (OD)**
  - **Unknurled Pilot Nose OD** *(if it has a smaller smooth tip at the bottom)*
  - **Total Length**
- **`M3` Socket-Head Cap Screws (SHCS):**
  - **Head OD** and **Head Height** *(for press-fit printed thumb knobs & lid counterbores)*
  - **Available Threaded Lengths** you have on hand (e.g., `8 mm`, `10 mm`, `12 mm`, `16 mm`, `20 mm`).
- **`1/4"-20` Tripod Hardware (From Your Spare Photo Hardware Box):**
  - Tell me **which part** you're using: a **`3/8"-16 to 1/4"-20` brass reducer bushing** OR a **`1/4"-20` steel hex nut** (or heat-set insert).
  - Caliper its **Outer Diameter** *(or **Across-Flats width** if hex nut)* and **Total Height/Length**.
- **Main Power Switch (`5 A` confirmed owned — Rocker or Toggle):**
  - **Type:** Rectangular snap-in rocker OR round threaded toggle.
  - **Panel Cutout Size:** Body width × height behind the bezel *(or thread OD if round toggle)*.
  - **Outer Bezel Size** (`W × H` or `OD`).
  - **Total Rear Depth Behind Bezel** *(INCLUDING the bottom solder/spade terminals + ~6 mm bend allowance for wires!)*.

---

## BATCH 2 — Parts Arriving in Transit *(Measure Upon Delivery)*

### 5. All-Metal `SK23` Mechanical Iris (`Ø 1.52–23.51 mm`) *(Module 2 — 1-Piece Print-Pause Cartridge)* ✅ COMPLETED (2026-12-16; Optional Blade-Plane Depth Check Pending)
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

### 6. Post-Cut Pentium III Heatsink + 50 mm Fan + 12.4 W COB *(Module 3A)*

#### 6A. Caliper Dimensions *(After Cutting Heatsink Wings Flush)*
- **Cut Heatsink Block (`Width × Height × Total Depth`):** Measure all 3 outer axes after cutting to `~50 × 50 × 25 mm`.
- **Base Plate Thickness:** Thickness of the solid aluminum base under the fins.
- **Fin Direction & Channel Clearances:** Confirm fin orientation (for our Rev 6 **horizontal fins**, air exits left & right `±Y`) and note if there is any step/notch on the base face where the Pentium III clip used to sit.
- **50 mm 12 V Fan:** Exact outer square size (`~50 × 50 mm`), **thickness** (`10 mm`, `15 mm`, or `20 mm`?), **mounting hole spacing** (center-to-center), and **wire exit corner**.
- **COB Height Above Heatsink Base:** Once bonded with thermal adhesive, measure total height from the **rear of the heatsink fins** to the **yellow COB emitter face** (or confirm `heatsink_depth + 1.7 mm + ~0.3 mm adhesive`).

#### 6B. Optical Bench Test — Optimal `COB → Condenser` Distance & Brightness/Thermal Gate *(5 Minutes — MANDATORY BEFORE PRINTING!)*
*Do this AFTER the COB is mounted on the heatsink + fan (and program **`ZK-5KX` `LVP = 6.6 V`** first if running on `NP-FZ100`!)*:
1. Place the verified **`Ø 37.90 mm` condenser** (flatter face toward COB) right behind the **`SK23` iris** (wide open at `23.5 mm`, ~`1–2 mm` gap) and hold the **Reflecta 90 mm lens** ~`95–100 mm` in front of the `SK23` projecting onto a white wall `~1.0 m` away.
2. Start at low current (`~0.15 A`) to align, then test at full **`0.35 A`** (`12.6 W`) while sliding the **COB** between **`~20 mm` and `~45 mm`** behind the condenser (`~27 mm` collimated vs. `~40–45 mm` Köhler):
   - Too close/far = dim edges, dark center, or yellow/blue color rings around the border.
   - Sweet spot = **brightest, completely even circular spot** from center to edge with clean borders!
3. **Brightness & Thermal Reality Check:** Verify whether the full-power `0.35 A` spot brightness at `0.5 m`, `1.0 m`, and `2.0 m` meets your lighting expectations, and check heatsink temperature after 5–10 min.
4. Measure from the **yellow COB emitter face** to the **rear rim (or rear center apex) of the condenser** (`D_cob_cond` in mm — tell me whether you measured to the rim or the curved apex!).

---

### 7. Module 3A Driver Electronics *(Hosyond `ZK-5KX`, `LM2577`, Trimmed `NTC + IRLZ24N` PCB)*

*(We will position the exact PCB card guides and Top Lid trimpot calibration holes from these numbers!)*

- **Hosyond `ZK-5KX` Buck-Boost Module:** ✅ COMPLETED (2026-12-16 — Visual How-To Diagram: [`docs/photos/batch2/zk5kx_measurement_howto.png`](./photos/batch2/zk5kx_measurement_howto.png); verified `79.1 × 42.7 × 2.3 mm` bezel, `71.45 × 38.85 mm` cutout, `46.3 mm` depth to top `30×30 mm` mini fan, **blue bottom-exit 4-pin screw terminal block**).
- **`LM2577` Step-Up PCB:**
  - **Board Footprint (`L × W`)** and **Max Component Height** (inductor/cap/trimpot height from bottom of solder pins to tallest part).
  - **Mounting Hole Spacing** (if present) and **Trimpot Screw Position** (`X, Y` from one corner + which way the brass screw faces!).
- **Finished Trimmed `NTC + IRLZ24N` Fan Controller Protoboard *(After Soldering)*:**
  - **Trimmed Perfboard Size (`L × W`)** and **Max Component Height** (including the `100 µF / 50 V` capacitor, `TO-220 IRLZ24N` MOSFET height, and bottom solder-pin protrusion).
  - **`3296Y 10k` Trimpot Screw Position** (`X, Y` from one corner + which way the adjustment screw faces!).

---

## Quick Copy-Paste Reply Sheet

When you have readings ready (even just Batch 1!), copy this block, fill in what you measured, and paste it into chat:

```text
=== BATCH 1 (AT HOME) ===
Reflecta 90mm:
- Barrel OD (rear / mid / front): ___ / ___ / ___ mm (ribs/grooves?: ___)
- Front bezel OD x len: ___ x ___ mm
- Barrel total length: ___ mm (rear glass recess: ___ mm)
- Focus test (rear barrel face -> card): inf = ___ mm | 2.0m = ___ mm | 50cm = ___ mm | 35cm = ___ mm

Condenser (Ø 37.5 mm):
- Exact OD: ___ mm | Edge thick: ___ mm | Center thick: ___ mm
- Empirical focal length (center -> card): ___ mm

Sony NP-FZ100 & DIY Spades:
- Battery W x Thick x L: ___ x ___ x ___ mm
- (+) and (-) slot offsets from edges & center-to-center: ___ mm | slot W x L x depth: ___ x ___ x ___ mm
- Keying chamfer/step side note: ___
- DIY spade blade W x thick x exposed length: ___ x ___ x ___ mm

Fasteners & Switch:
- Brass M3 insert (knurl OD x pilot OD x len): ___ x ___ x ___ mm
- M3 SHCS (head OD x head H | available lengths): ___ x ___ mm | ___
- 1/4"-20 hardware type (bushing or hex nut) & OD/AF x H: ___ | ___ x ___ mm
- Main power switch (type, cutout W x H, bezel, rear depth w/ terminals): ___

=== BATCH 2 (ON ARRIVAL — LEAVE BLANK UNTIL DELIVERED) ===
SK23 Iris:
- OD x thickness: ___ x ___ mm | front face to blades: ___ mm
- Lever pin dia / overhang / axial offset / removable?: ___ mm / ___ mm / ___ mm / ___
- Full sweep angle (open -> closed): ___ deg

Cut Heatsink + 50 mm Fan + COB:
- Cut heatsink W x H x D (base thick): ___ x ___ x ___ mm (___ mm)
- 50 mm fan size x thick (hole spacing): ___ x ___ x ___ mm (___ mm)
- Optimal COB emitter -> condenser (rim or apex?): ___ mm (measured to ___)

Module 3A Electronics:
- ZK-5KX bezel (W x H) / cutout (W x H) / rear depth incl. terminals: ___ / ___ / ___ mm
- LM2577 L x W x H (+ trimpot pos): ___ x ___ x ___ mm (___)
- Trimmed NTC/IRLZ24N PCB L x W x H (+ 3296Y pos): ___ x ___ x ___ mm (___)
```
