# Bench Measurements, Optical Tests & Fit Deltas

> **How to take each reading:** Follow the step-by-step instructions and copy-paste reply sheet in [`docs/BENCH_MEASUREMENT_GUIDE.md`](./BENCH_MEASUREMENT_GUIDE.md).
> **Rule:** Never assume unverified dimensions or optical parameters.
> Take 2–3 caliper readings per dimension and average them. Reserve orthographic photos (Sony a6600 + 105 mm lens at 1.5–2.0 m perpendicular with ruler in plane) only for irregular contours or port/button layouts.
> Confirmed values here (in **mm**) drive the shared parametric configuration (`scripts/params.py`) used by Google's Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d` / `CadQuery`) to export `.step` solids (for optional manual fixes in Solid Edge) and `.stl` / `.3mf` print meshes.

---

## 1. Reflecta Agomar 90 mm f/2.8 MC (Module 1) *(Batch 1 — VERIFIED 2026-12-16)*

> **Reference photos:** [`reflecta_90mm_side_ortho_ruler.jpg`](./photos/batch1/reflecta_90mm_side_ortho_ruler.jpg), [`reflecta_90mm_front_ortho_ruler.jpg`](./photos/batch1/reflecta_90mm_front_ortho_ruler.jpg), [`reflecta_90mm_rear_oblique_grooves.jpg`](./photos/batch1/reflecta_90mm_rear_oblique_grooves.jpg), [`reflecta_90mm_bench_setup_2m_wide.jpg`](./photos/batch1/reflecta_90mm_bench_setup_2m_wide.jpg), [`reflecta_90mm_bench_setup_closeup_flipped_note.jpg`](./photos/batch1/reflecta_90mm_bench_setup_closeup_flipped_note.jpg), [`reflecta_focus_test_howto.png`](./photos/batch1/reflecta_focus_test_howto.png)

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Barrel outer diameter (OD) | **`42.2–42.3 mm`** *(nominal `42.25 mm`)* | Smooth `Ø 42.25 mm` rear cylinder (`~67.5 mm` long) with recessed helical focusing grooves (not raised ribs) |
| Front knurled rim (OD × length) | **`Ø 62.0 mm × 15.5 mm`** *(+ `Ø 48.0 × 3.0 mm` front collar relief added in Rev 15!)* | Large factory knurled front head serving as natural front push-pull grip; **Rev 15** adds a **`Ø 48.0 × 3.0 mm` front stepped-collar relief** (`X = 112.5..115.5`, `3.0 mm` solid wall to `r = 27.0` OD) in `Mod1B` so the unmeasured collar under the head fits cleanly without uncertainty |
| Barrel total length | **`~83.0 mm`** | End-to-end (narrow rear barrel rim to big front rim; verified via caliper & ortho ruler) |
| Barrel retaining/guide features | **Recessed helical focusing grooves (`~19.2 mm` pitch)** | Two recessed spiral tracks on lower `~30 mm` of `Ø 42.25 mm` barrel — slides cleanly into smooth bore and allows hidden axial lock/pin or light adhesive |
| Rear glass recess depth | **`~27.7 mm`** | Rear optical element recessed `~27.7 mm` inside narrow rear barrel rim (generous safe clearance for Module 1B rear seating shoulder) |
| Empirical flange-to-focal-plane distance at ∞ | **`~35.8 mm`** *(derived from `2.0 m`; sun reading `~30 mm` — re-check skipped)* | Right-way-around optical fit ($f = 90\text{ mm}$, $\delta_H \approx 30\text{ mm}$ → $D_\infty \approx 35.8\text{ mm}$); `40 mm @ 2.0 m` already leaves `10 mm` inward travel to `30.0 mm` (covers even `5 m` throw w/ iT32 flash!) + `32 mm` outward soft-halo defocus |
| Empirical distance at ~2.0 m throw | **`~40.0 mm`** | Right-way-around re-check (2026-12-16): big `Ø 62 mm` front facing lamp at `2.0 m` → narrow rear rim to sharp white card |
| Empirical distance at ~0.50 m throw | **`~55.0 mm`** | Right-way-around re-check (`+15 mm` vs `2.0 m`, matching thin-lens `+14.2 mm` to `< 1 mm`!) |
| Empirical distance at ~0.35 m throw | **`~60.0–64.0 mm`** *(bench reading `~60 mm`)* | Right-way-around re-check (`+20 mm` measured vs `+23.8 mm` thin-lens theoretical; well within handheld ruler tolerance) |
| Derived sliding focus travel required | **`42.0 mm` stroke (`30.0 mm` to `72.0 mm` rear-rim-to-`SK23`)** | Covers `∞` (`~35.8 mm`) + `~6 mm` inward soft-halo defocus (`30.0 mm`) through `35 cm` (`~60–64 mm`) + `~8–12 mm` outward defocus/macro (`72.0 mm`) |

---

## 2. Shared Condenser Lens — Ø 37.9 mm (Nominal 37.5 mm) Asymmetric Biconvex (Module 2) *(Batch 1 — 100% VERIFIED 2026-12-16)*

> **Reference photos & guide:** [`condenser_37p9mm_side_profile.jpg`](./photos/batch1/condenser_37p9mm_side_profile.jpg), [`condenser_measurement_howto.png`](./photos/batch1/condenser_measurement_howto.png)

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Exact outer diameter (OD) | **`37.9 mm`** *(everywhere around rim)* | Caliper verified `37.9 mm` across all axes (`+0.4 mm` larger than nominal `37.5 mm` listing — calibrated side-profile photo at `62.93 px/mm`!) |
| Edge thickness (ground rim band) | **`0.91 mm`** *(caliper `~1.0 mm`)* | Thin frosted cylindrical equatorial band (`0.91 mm` pixel-measured); Module 2 seat & retaining ring MUST use **true tangential spherical-dome cradle lips** (`39.7°` front / `26.7°` rear @ `r = 18.0 mm`) — never a sharp square step! |
| Center thickness | **`13.00 mm`** *(photo cross-check: `13.01 mm`!)* | Caliper `13.0 mm` agrees with OD-calibrated photo (`4.77 + 0.91 + 7.33 = 13.01 mm`) to **`0.01 mm`**! |
| Flatter face (rear → COB) | **Sag `4.77 mm` \| `R_flat = 40.1 mm`** *(RMS `0.036 mm`)* | Circle-fit directly on `DSC04683.JPG` (top face in photo); mounts **REARWARD facing the 12.4 W COB** |
| Steeper face (front → `SK23` iris) | **Sag `7.33 mm` \| `R_steep = 28.1 mm`** | Mounts **FORWARD facing the `SK23` iris**! **Critical clearance catch:** protrudes `7.33 mm` forward of the equatorial rim → Module 2 seat must sit **`~9.0–9.5 mm`** behind the `SK23` rear face so glass apex clears steel blades safely! |
| Empirical & derived focal length (`f`) | **`~23–28 mm` sun bench** *(exact $n=1.52$: **`EFL = 33.99 mm`**, paraxial **`BFL = 28.61 mm`**, min-RMS best focus **`17.84 mm`** behind rear vertex / `23.06 mm` from rim center)* | Extreme **`f/0.90`** thick singlet ($R_1 = 28.16$, $R_2 = -40.06$, $t = 13.00$) has **`16.8 mm` spherical aberration** (explaining `23–28 mm` rim-to-card bench test!) and **marginal-ray TIR if flipped**. Final COB spacing (`20–45 mm`) MUST be bench-tuned in Batch 2 |
| Orientation verified | **YES (2026-12-16)** | Flatter face (`sag 4.77 mm`, `R 40.1 mm`) rearward toward COB; steeper face (`sag 7.33 mm`, `R 28.1 mm`) forward toward `SK23` iris |
| Condenser-to-iris axial offset | **`≥ 1.5–2.0 mm` air gap from steeper dome apex to `SK23` rear** *(final datum once `SK23` blade offset is measured)* | Equatorial seat sits `~9.0–9.5 mm` behind `SK23` rear face (accounting for `7.33 mm` front dome sag) |

---

## 3. All-Metal `SK23` Mechanical Iris — Ø 1.5–23 mm (Module 2) *(Batch 2 — VERIFIED 2026-12-16!)*

> **Reference photos & guide:** [`sk23_closed_top_ortho_ruler.jpg`](./photos/batch2/sk23_closed_top_ortho_ruler.jpg), [`sk23_open_top_ortho_ruler.jpg`](./photos/batch2/sk23_open_top_ortho_ruler.jpg), [`sk23_measurement_howto.png`](./photos/batch2/sk23_measurement_howto.png)

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Selected mechanism | **All-metal `SK23` iris (`1.52–23.51 mm` verified; 12 steel blades, 1-piece print-pause cartridge)** | Removable threaded lever pin = **ZERO nozzle-crash risk** during Bambu A1 print-pause! |
| Exact outer diameter (OD) | **`37.05 mm`** *(caliper `37.0–37.1 mm`)* | Verified circular (`1560 × 1560 px` in closed photo) |
| Body axial thickness | **`7.0 mm`** | Caliper verified (`7.0 mm` total ring thickness) |
| Actuation lever geometry & travel arc | **Removable threaded pin (`Ø 2.28 mm`, `7.84 mm` overhang past rim); Exact sweep = `85.3°` (`±42.65°`)** | **Two HUGE catches from photos:** (1) **`85.3°` sweep** (`1.52 mm` → `23.51 mm`) + `Ø 4.8 mm` thick-walled printed extension stem (`1.26 mm` wall) requires a **`104°` (`±52°`)** curved arc slot in Cartridge A (verified `0.000 mm³` interference across `-44°..+44°` in Rev 11–13b!); (2) factory `7.84 mm` pin ends at `R = 26.4 mm` (inside `R = 34.0 mm` Mod 2 barrel) → slip-on printed thumb sleeve reaches `R = 42.5 mm` |
| Blade plane & pin axial offset | **`1.80 mm` from shallow face / `5.20 mm` from deep face (`7.0 mm` total); lever pin on deep `5.20 mm` side** *(VERIFIED 2026-12-22; implemented in **Rev 14** 2026-12-23!)* | **Orientation locked:** mount **shallow `1.80 mm` face rearward toward condenser** (`X_blade = -1.70 mm`, lever pin & extension sleeve shifted to `X = +1.50 mm` inside `11.2 mm` `Cartridge A` `X = -5.2..+6.0` with `1.70 mm` solid front & rear walls; verified `0.0000 mm³` across `-44°..+44°` sweep!). |

---

## 4. Self-Contained Module 3A — Cut Heatsink, 12.4 W COB, On-Board Electronics & Slide-In `NP-FZ100` Slot

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Electronics housing plan | `Self-contained switchless on Module 3A (ZK-5KX + LM2577 + NTC fan PCB + 3D-printed NP-FZ100 chute; NO main switch & NO 12V PD port; fin exits & fan intake 100% clear)` | Open-top **`88.0 mm`** dorsal tray (`+1.0 mm` in Rev 15 so rear `M3` bosses clear `ZK-5KX` `±35.725 mm`!) + `4×M3` flush-counterbored top lid; toggle COB via `ZK-5KX SW`, pull `NP-FZ100` out for `0.00 mA` off |
| Sony/Neewer `NP-FZ100` battery body (`W × T × L`) & contour | **`38.5 × 22.7 × 51.6 mm`** *(VERIFIED 2026-12-16)* | Caliper `L = 51.6 mm` + 4 ortho ruler photos ([`end`](./photos/batch1/npfz100_end_pins_ortho_ruler.jpg), [`side`](./photos/batch1/npfz100_side_profile_ortho_ruler.jpg), [`belly`](./photos/batch1/npfz100_belly_face_ortho_ruler.jpg), [`charger`](./photos/batch1/npfz100_charger_pins_ortho_ruler.jpg)): `SIDE` ruler `L = 51.58 mm`, `T = 22.61–22.73 mm` (`22.7 mm`), `W = 38.50 ± 0.10 mm`. Cross-section: flat top **`24.8 mm`** with symmetric **`6.1 × 6.1 mm` (`45°`)** upper back bevels, vertical sides `11.4 mm`, lower step **`5.1 mm`** above flat belly stepping inward **`4.2 mm`** per side to **`30.1 mm`** narrow belly (`~30.8 mm` over guide nubs) → chute contour is **100% reverse-polarity-proof**! |
| Sony/Neewer `NP-FZ100` `(+)` and `(−)` terminal slots & polarity | **`5.0 mm` C-to-C (`±2.50 mm` from center); `1.05 mm` slot W; `2.3 mm` contact depth; `1.4 mm` above belly** *(VERIFIED 2026-12-16)* | 3 active gold forks (`+`, `C`, `-`) at `2.50 mm` pitch dead-centered on battery width (`C = 0.0 mm`, `(+)` & `(-)` at `±2.50 mm`). Slot width **`1.05 mm`**, total slot depth along `L` **`4.9 mm`**, gold fork center **`2.3 mm`** deep from end face, vertical fork band **`0.8–2.0 mm`** above flat belly (center **`1.4 mm`**, pocket roof **`3.5 mm`**). **Polarity lock:** looking straight DOWN into vertical top-drop-in chute with **flat belly wall closest to you** & **beveled wall away**: **LEFT = `(−)`**, **RIGHT = `(+)`** |
| DIY contact blades (`Thickness × Width × Protrusion`) | **Faston `2.8 mm` brass tab: `0.40 mm` thick × `6.0 × 4.4 mm` open flat — NO-TRIM melt-in implemented in Rev 14 (2026-12-23)!** | **Heat-shrink on underside barrels already done per user.** Verified against `NP-FZ100` `L`-shaped open belly slots: `0.40 mm` thick fits `1.05 mm` slot (`0.65 mm` clear); mounted `6.0 mm` vertical (`3.4 mm` up / `2.6 mm` in floor above `1.40 mm` solid bottom after raising `batt_z_bot` `43.0 → 43.5 mm`) & `4.4 mm` along `X = -1.0..+3.4 mm` (`1.00 mm` belly-wall relief slot + rear wire exit); `4.60 mm` solid PETG wall between `±2.50 mm` blades! |
| Main power switch | **OMITTED (Switchless — Locked 2026-12-17)** | Use `ZK-5KX` `SW` button (power-on default `OFF`) to toggle COB, then pull `NP-FZ100` straight up out of the top chute for true `0.00 mA` isolation (never leave battery seated overnight!) |
| Uncut Pentium III heatsink (`W_center / W_fins / W_tabs × H × D`) | **Center `60.9 mm` (`56.4 mm` fan pocket) \| Fins `103.4 mm` \| Tabs `134.3 mm` × `H = 47.3 mm` × `D = 29.5 mm` (`4.0 mm` baseplate)** *(VERIFIED 2026-12-21!)* | Kept **UNCUT** per user! Caliper `D = 29.5 mm` + 4 ortho photos ([`vert`](./photos/batch2/heatsink_cob_pins_vert_36p3mm.jpg), [`od`](./photos/batch2/heatsink_cob_pin_od_2p4mm.jpg), [`horiz`](./photos/batch2/heatsink_cob_pins_horiz_50p4mm.jpg), [`side`](./photos/batch2/heatsink_side_profile_29p5mm.jpg)). Center fins stop at `18.6 mm` from COB face → `50×50×10 mm` fan seats **100% flush (`0.9 mm` recessed)** inside the `29.5 mm` tall walls! **Vertical (`±Z`) fin channels** under fan + angled `±Y` wings. |
| 4 Factory Brass Retention Pins & Fan Shroud decision | **4× `Ø 2.40 mm × 15.3 mm` pins @ `48.00 × 33.90 mm` C2C (`50.4 × 36.3 mm` outer)**; **Fan Shroud SKIPPED!** *(VERIFIED 2026-12-21!)* | All 4 pins land at `R = 28.2–30.6 mm` cleanly inside Module 3A's solid PETG chamber wall (`R = 21–34 mm`, `≥ 2.2 mm` wall around every pin!) — heatsink plugs straight into Module 3A on its 4 brass pins! Rear fan shroud omitted per user → unified active fastener count is **`13× M3 × Ø 4.5 mm`** (Rev 15). |
| Fin orientation & air exit channel clearance | **Vertical (`±Z`) center fins + horizontal (`±Y`) angled wings; `+4.7 mm` open top tunnel + 100% open `-Z`/`±Y`/rear** *(VERIFIED 2026-12-21!)* | Overhead dorsal gantry rails (`Z = 30–35 mm`, `Y = ±23 mm`) sit `+3.3 mm` above fan & `+4.7 mm` above fins, keeping vertical fin exhausts, angled wings, and open rear fan intake 100% clear. |
| COB emission surface height, LES Ø & glued offset | **`13.5 × 13.5 × 1.7 mm`, real LES `Ø 9.3 mm`; Glued offset = `-0.25 mm Y` (toward black wire), `-1.68 mm Z` (down)** *(VERIFIED 2026-12-21!)* | 3-photo zero-parallax sub-pixel metrology (`p1`/`p2` coplanar baseplate `47.28/47.30 mm` + 4-pin-base de-projection): Module 3A's 4 brass-pin sockets shift **`+0.25 mm Y, +1.68 mm Z`** so the COB's `Ø 9.3 mm` yellow LES sits **dead-center on `(Y=0, Z=0)`**! *(Orientation looking at COB face: Red `+` wire LEFT `+Y`, Black `−` wire RIGHT `-Y`.)* |
| Optimal COB → condenser distance & bench brightness/thermal gate | **`40.0 mm` LOCKED & IMPLEMENTED IN REV 15 (2026-12-24!)** | **Confirmed yellow COB face → condenser rear glass apex = `40.0 mm`** (`cob_x_emit_mm = -60.0 mm`, `39.99 mm` exact to `-20.01 mm` apex; heatsink rear `-91.20 mm` stays `3.80 mm` inside `-95.00 mm` canopy rear → **zero extra overall projector length!**). **Photometry (`99.0%` dead-flat E/C, `100%` brightest net `0.5128` [+12.5% vs `30 mm`!]; `ISO 100, f/4.0, 1/50 s`, [`cob_luminosity_vs_distance.png`](./photos/batch2/cob_sweep/cob_luminosity_vs_distance.png)):** `22 mm` (`0.4050`, `43.3%`) \| `26 mm` (`0.3779`, `45.9%`) \| `30 mm` (`0.4557`, `81.0%`) \| `34 mm` (`0.4938`, `88.9%`) \| **`40 mm` (`0.5128`, `99.0%`)**. **Thermal endurance PASSED (2026-12-22):** `37 min` `12.4 W` no-fan peaked at **`45 °C`** heatsink / `61 °C` `ZK-5KX`; sag `8.06 → 7.55 V` tabs / `7.35 V` ZK; **`LVP = 6.2 V`** (rebounds `7.03 V`). |
| Wire routing & NTC location | **`NTC 10 kΩ` glued in center fin-valley floor directly under fan hub (`STARS-922` windbreak); COB Red/Black bullet connectors** *(LOCKED 2026-12-21!)* | Zero light pickup (behind `4.0 mm` aluminum), `< 1 °C` from COB base, shielded from fan blast by hub + `STARS-922`; insulated NTC leads exit `+Z` with fan wires into dorsal chimney. |
| Hosyond `ZK-5KX` bezel OD, snap-in panel cutout (`W × H`) & rear depth | **Bezel `79.1 × 42.7 × 2.3 mm`; Rear cutout `71.45 × 38.85 mm`; Depth `46.3 mm`** *(VERIFIED 2026-12-16!)* | Photos ([`front`](./photos/batch2/zk5kx_front_bezel_ortho_ruler.jpg), [`side`](./photos/batch2/zk5kx_side_profile_ortho_ruler.jpg), [`rear`](./photos/batch2/zk5kx_rear_fan_terminals_ortho.jpg)): **HUGE catch — cutout is `71.4–71.5 × 38.8–38.9 mm` (`3.5 mm` narrower than generic `75 mm` datasheet!)**. Side (`±Y`) spring clips (`11.9 mm` tall) have 3 ratchet teeth at **`1.15 / 2.23 / 3.31 mm`** behind bezel (locks dead-on our `3.2 mm` PETG rear wall!). Gray shell = `23.7 mm` deep; total depth to `30×30 mm` 5 V top-mounted mini-fan screw heads = **`46.3 mm`**. Blue 4-pin screw terminal block (`16.1 mm` wide) sits at **bottom (`-Z`)**, `23.5–30.5 mm` behind bezel, with wires exiting **straight DOWN (`-Z`)** → wire outside first, feed through cutout, snap in, leaving `≥ 5–6 mm` wire-bend clearance under rear body! |
| `LM2577` step-up PCB (`L × W × H`) & calibrated voltage | **`43.0 × 21.0 × 13.0 mm`** *(verified 2026-12-23; calibrated **`15.3 V`** for reliable cold fan startup — verified 2026-12-21!)* | Standard stretched rectangular boost module (`43 L × 21 H × 13 T mm` standing vertically on edge in Rev 14 — **3 mm shorter & 5 mm lower** than Rev 13b placeholder `46 × 13 × 26 mm`!) |
| Hand-soldered Source-Follower Fan & Battery-Split Bakelite Perfboard (`L × W × H`) | **`30.0 × 27.0 × 20.0 mm`** *(incl. `100 µF` cap & `IRLZ24N`, verified & implemented in **Rev 14** 2026-12-23!)* | Built & working on cut `~18×12` bakelite perfboard (`LM2577 = 15.3 V`, `2.85 A` bare-wire split; **EasyEDA PCB cancelled 2026-12-21**). **Rev 14 vertical rails:** `30 (X) × 20 (Y) × 27 (Z) mm` @ `Y = 27.2 mm` next to `LM2577` @ `Y = 8.7 mm` (`2.0 mm` center rib; `+4.5 mm` ceiling headroom under `Z = 75.0 mm` lid). *No lid trimmer access hole needed per user (2026-12-23).* |

---

## 5. Fasteners & Thread Hardware — Modules 1, 2, 3A *(Unified `13× M3 × Ø 4.5 mm` Mixed-Length Inserts Locked in Rev 15!)*

> **Reference photo:** [`brass_inserts_m2_m4_kit.jpg`](./photos/batch1/brass_inserts_m2_m4_kit.jpg) *(330-pc Brass Hot Melt Nut Kit verified 2026-12-17; switched from `M2 + M4` to unified `M3` on 2026-12-24 because the local ferretería only stocks `M3` screws!)*

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Brass **`M3`** heat-set inserts *(13× active: condenser `3`, tray-to-cage `4`, canopy lid `4`, focus lock `1`, PL ring lock `1`)* | **Unified `Ø 4.5 mm` OD mixed-length bins: `M3×3×4.5`, `M3×4×4.5`, `M3×5×4.5`, `M3×6×4.5`** *(4 bins × 20 pcs = **80 pcs total** in kit!)* | Pull randomly (~3 pcs/bin so no single bin gets depleted!): `12×` deep pockets (`6.7–7.2 mm` deep) accept **`3 / 4 / 5 / 6 mm`** randomly; `1×` PL ring lock pocket (`5.5 mm` deep) accepts **`3 / 4 / 5 mm`**. Final Phase 4 PETG pilot target: **`Ø 4.15 mm` (`-0.35 mm` undersize)**; held at nominal `4.50 mm` until Phase 4! |
| **`M3`** screws (`ferretería` shopping list; `head OD × head H` `TBD`) | **`11× M3 × 8 mm`** *(buy 15–20 for spares)* + **`1× M3 × 12 mm`** (PL lock) + **`1× M3 × 16 mm`** (Focus lock) *(**not bought yet**)* | **Universal `Ø 6.2 mm` counterbores** fit both `DIN 912` Allen (`Ø 5.5 mm`) and `DIN 7985` Phillips pan-head (`Ø 5.6–6.0 mm`)! Condenser retainer (`3.76 mm` solid flange, NO CB, `3.44 mm` engagement), Tray floor (`1.0 mm` CB, `0.90 mm` margin), Top Canopy Lid (`2.0 mm` rear / `2.5 mm` front CB @ `Y = ±39.50`, `1.20 mm` margin & `1.40 mm` outer wall!). Rear fan shroud SKIPPED! |
| `1/4"-20` tripod mount hardware (`3/8"-to-1/4"` camera bushing vs. `1/4"-20` hex nut) | **`TBD` *(not bought yet)*** | Specify which part you buy + caliper OD / across-flats × height/length |
| Bambu Lab A1 Nozzle & Gobo Materials | **`0.2 mm` nozzle owned** + `0.4 mm` standard; **Light Grey PETG** on hand *(2026-12-22)* | `0.2 mm` nozzle enables `>= 0.38–0.44 mm` crisp 3DP gobo details (`24` standardized `Ø 24 mm` SVGs in workspace `gobos/` + `5` test-rig STLs `Disc1–5` in `gobos/test_rig_stl/`). Thermal check at `12.4 W`: pure Black PETG warps (`~139–175 °C`); Light Grey PETG (`α≈0.45`, high opacity) runs `~59–88 °C`; white/silver COB-side backing runs `~60–72 °C`. |

---

## 6. Godox iT32 Flash (Module 3B) *[IN PROGRESS — Batch A Photos & Sub-Pixel Metrology VERIFIED 2026-12-23!]*

> **Status (2026-12-23):** Parallel Milestone 2 CAD intake underway using Sony a6600 + 105 mm caliper ortho photos. Module 2 preserves the standardized `0°`-twist Cinema PL breech-lock rear flange (`Ø 54.4 × 4.0 mm` keyed spigot + `3 × 32°` ears) for direct drop-in compatibility.
> **Reference photos:** [`it32_90deg_side_101p8mm.jpg`](./photos/module3b/it32_90deg_side_101p8mm.jpg) (`30.710 px/mm` zero-parallax; `0.03%` ruler/jaw match!), [`it32_0deg_side_71p7mm.jpg`](./photos/module3b/it32_0deg_side_71p7mm.jpg) (`~26.15 px/mm`), [`it32_front_fresnel_56p5mm.jpg`](./photos/module3b/it32_front_fresnel_56p5mm.jpg) (`28.45 px/mm`), [`it32_rear_screen_58p8mm.jpg`](./photos/module3b/it32_rear_screen_58p8mm.jpg) (`25.735 px/mm`), [`it32_optical_test_howto.png`](./photos/module3b/it32_optical_test_howto.png) *(Batch B setup guide)*.

| Parameter | Value (mm) | Notes / Measurement Method |
|---|---|---|
| Locked mounting orientation | **`0°` head forward (`+X`), inverted so heavy battery body points UP (`+Z`)** *(LOCKED 2026-12-23!)* | Clears `Z = -42 mm` tripod base completely (`head bottom Z ≈ -14.5 mm`), keeps rear LCD/buttons facing `-X` at eye level, keeps X5 trigger unobstructed on top (`+Z > +57.2 mm`), and exposes the full `44.6 mm` unbroken `-Z` bottom head face + `~18.0 mm` forward overhang for rigid gripping + upper body cradle! |
| Optical bench test result (bare vs. diffuser) | `TBD` *(Batch B pending)* | Test bare first at ~15–40 mm behind condenser with `SK23` wide open (`23.5 mm`); check vertical clipping (`23.9 mm` Fresnel height) & ring hotspots |
| Optimal iT32 → condenser distance | `TBD` *(Batch B pending)* | Distance giving uniform aperture fill |
| Head dimensions (`W × H × D`) | **`56.5–56.6 × 28.2 mm`** (`R ≈ 5 mm` corners); sloped depth **`44.6 mm` (flat `-Z` outer side) → `30.0 mm` (hinge side)**; total depth to back of `Ø 26.9 mm` hinge ≈ **`53–56 mm`** *(bare vs. diffuser config pending Batch B)* | Clear head overhang ahead of main body front face = **`~18.0 mm`**. Top black plastic contour varies ~1–2 mm (nearly flat; Fresnel glass stays flat/straight) |
| Fresnel bezel recess & asymmetric rim walls | **Clear window `52.5 × 23.9 mm`**; L/R rims **`~1.95 mm`**; flat outer rim (now `-Z` bottom, bounce-card slot) **`2.58 mm`** (`1.9 mm` recess); hinge-side rim (now `+Z` top) **`1.62 mm`** (`0.9 mm` recess) | Straight linear slant connects `1.9 mm` (`-Z` bottom) to `0.9 mm` (`+Z` top). Optical center of Fresnel sits **`0.48 mm` closer to hinge side** (`Z_head_bot = -14.53 mm`, `Z_head_top = +13.57 mm`). Adapter grips outer housing only — never touches Fresnel glass |
| Main body, hinge & rear control/port clearances | **`0°` total height `71.7 mm`** (excl. X5) / **`90°` straight `101.8 mm`**; body below head **`42.7–44.1 mm`**; thickness **`39.3–39.4 mm`** (`~40.9 mm` @ LED bulge); width **`56.6 mm`** (**`58.8 mm`** incl. `+2.2 mm` side thumb wheel); X5 locking wheel ≈ **`31.4 mm`** | Rear LCD + `SET`/`MENU`/Power buttons, side thumb wheel (`+2.2 mm` on one side), and **USB-C port (opposite side from knurled thumb wheel / white badge side, recessed — zero interference with Module 3B support structure!)** stay 100% open; upper body cradle carries the back-heavy body so zero cantilever torque loads the tilt hinge |
| Empirical flash exposure test (`f/` @ ISO, distance) | `TBD` | Verify target `f/11–f/16` at ISO 100–400 at 35 cm – 2.0 m |

---

## 7. Test-Slice Fit Deltas (Bambu Lab A1 — Normal Black PETG)

| Test Slice (3–4 mm thick) | Nominal CAD (mm) | Material / Nozzle | Fit Result & Delta (`±0.1 mm`) | Approved? |
|---|---|---|---|---|
| 1. Permanent Reflecta 90 mm `Ø 42.25 mm` barrel sleeve | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 2. `Ø 37.90 mm` beveled condenser seat + flush circular `SK23` (`Ø 37.05 mm`) cartridge bay slice | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 3. Uncut heatsink 4-brass-pin socket plate (`Ø 2.40 mm` @ `48.0 × 33.9 mm` C2C) | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 4. Sliding focus tube + single split-collar lock interface | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 5. Vertical beveled Sony `NP-FZ100` chute + `ZK-5KX` (`71.45 × 38.85 mm`) cutout frame | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
| 6. *[Deferred — Milestone 2]* Godox iT32 head collar | `TBD` | `Black PETG / 0.4 mm` | `TBD` | [ ] |
