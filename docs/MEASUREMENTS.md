# Bench Measurements, Optical Tests & Fit Deltas

> **Rule:** Never assume unverified dimensions or optical parameters.
> Take 2–3 caliper readings per dimension and average them. Reserve orthographic photos (Sony a6600 + 105 mm lens at 1.5–2.0 m perpendicular with ruler in plane) only for irregular contours or port/button layouts.
> Confirmed values here (in **mm**) drive the shared parametric configuration (`scripts/params.py`) used by Google's Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d` / `CadQuery`) to export `.step` solids (for optional manual fixes in Solid Edge) and `.stl` / `.3mf` print meshes.

---

## 1. Reflecta Agomar 90 mm f/2.8 MC (Module 1)

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Barrel outer diameter (OD) | `TBD` | Caliper at front, middle, rear (check for taper/ribs) |
| Barrel total length | `TBD` | End-to-end barrel length |
| Barrel retaining/guide features | `TBD` | Grooves, helicoid ribs, flange lip if any |
| Empirical flange-to-focal-plane distance at ∞ | `TBD` | Focus distant object (~∞) on white card; measure rear barrel face to card |
| Empirical distance at ~2.0 m throw | `TBD` | Rear barrel face to aperture plane at 2.0 m focus |
| Empirical distance at ~0.35–0.50 m throw | `TBD` | Rear barrel face to aperture plane at min working distance |
| Derived sliding focus travel required | `TBD` | Add margin for soft-halo defocus |

---

## 2. Shared Condenser Lens — Ø 37.5 mm Asymmetric Biconvex (Module 2)

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Exact outer diameter (OD) | `TBD` | Caliper across 2–3 axes |
| Edge thickness | `TBD` | Caliper at rim |
| Center thickness | `TBD` | Caliper / depth gauge at apex |
| Empirical focal length (`f`) | `TBD` | Focus distant window/lamp onto white wall; measure lens center to wall |
| Orientation verified | `TBD` | Flatter side toward light source, more curved side toward aperture (verify on bench) |
| Condenser-to-aperture axial offset | `TBD` | Empirical spacing behind aperture plane |

---

## 3. Aperture / Iris Mechanism (Module 2)

| Parameter | Value (mm) | Notes |
|---|---|---|
| Selected mechanism | `TBD` | Commercial/STEP iris vs. circular aperture disks vs. both |
| Max clear aperture diameter | `TBD` | Target max spot size without vignetting |
| Iris outer diameter & thickness (if iris) | `TBD` | Include actuation lever geometry & travel arc |

---

## 4. DIY 12.4 W LED COB + Cut Pentium III Heatsink (Module 3A)

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Cut heatsink aluminum block (`W × L × H`) | `TBD` | Measure after cutting wings flush to ~50×50 mm |
| Total height with 50 mm fan mounted | `TBD` | Including fan screw heads / wire exit |
| Fin orientation & air exit channel clearance | `TBD` | Both fin-channel exits + rear fan intake must be 100% unobstructed |
| COB emission surface height above heatsink base | `TBD` | COB is `13.5 × 13.5 × 1.7 mm` + thermal adhesive |
| Optimal COB → condenser distance | `TBD` | Bench test with COB powered behind condenser (flatter face toward COB) until iris fills uniformly without hotspots |
| Wire routing & NTC cable exit side | `TBD` | Note side/clearance for COB + NTC + fan leads |
| Electronics housing plan (ZK-5KX, LM2577, fan PCB, battery) | `TBD` | Mounted on projector vs. tethered battery/driver pack |

---

## 5. Godox iT32 Flash (Module 3B)

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Optical bench test result (bare vs. diffuser) | `TBD` | Test bare first at ~20–40 mm behind condenser with iris wide open; check vertical clipping (~21 mm Fresnel window) & ring hotspots |
| Optimal iT32 → condenser distance | `TBD` | Distance giving uniform aperture fill |
| Head dimensions in chosen config (`W × H × D`) | `TBD` | Bare or with magnetic diffuser installed |
| Fresnel bezel recess & lip | `TBD` | Adapter must grip outer housing only, never touching Fresnel glass |
| Tilt-hinge & rear control/port clearances | `TBD` | Rear stays open for controls, screen, USB-C/sync ports, X5 trigger |
| Empirical flash exposure test (`f/` @ ISO, distance) | `TBD` | Verify target `f/11–f/16` at ISO 100–400 at 35 cm – 2.0 m |

---

## 6. Test-Slice Fit Deltas (Bambu Lab A1 — PETG/ASA)

| Test Slice (3–4 mm thick) | Nominal CAD (mm) | Material / Nozzle | Fit Result & Delta (`±0.1 mm`) | Approved? |
|---|---|---|---|---|
| 1. Reflecta 90 mm barrel collar | `TBD` | `TBD` | `TBD` | [ ] |
| 2. Ø 37.5 mm condenser seat ring | `TBD` | `TBD` | `TBD` | [ ] |
| 3. Post-cut heatsink pocket slice | `TBD` | `TBD` | `TBD` | [ ] |
| 4. Godox iT32 head collar | `TBD` | `TBD` | `TBD` | [ ] |
| 5. Sliding focus tube interface | `TBD` | `TBD` | `TBD` | [ ] |
