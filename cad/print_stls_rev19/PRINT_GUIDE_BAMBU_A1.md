# Bambu Lab A1 Print Guide — Mini Leko Projector (Rev 19)

Generated reproducibly by [`scripts/export_print_stls.py`](../../scripts/export_print_stls.py) from `scripts/params_concept.py` + `scripts/build_concept_mockup.py`.

## Global Recommended Slicer Settings (Bambu Studio — Black PETG)
- **Material:** Normal Black PETG *(do NOT use PLA — heatsink/enclosure heat)*; `11_DemoGobo` in **Light Grey PETG** (0.2 mm nozzle optional for fine gobos)
- **Nozzle / Layer height:** `0.4 mm` nozzle, **`0.20 mm`** layer height (`0.16 mm` optional for `TS01/TS02/03_Mod1C`)
- **Walls / Infill:** **`4` wall loops**, **`25%` Gyroid** infill (`100%` infill on `11_DemoGobo` and `15`/`16` thumb knobs)
- **Cooling:** Low part-cooling fan (`20–40%`) for strong PETG inter-layer bonding; avoid drafts
- **Brim:** Outer brim `5 mm` on tall slender parts (`01`, `02`, `04`, `12`) if bed adhesion is borderline
- **Hardware check before assembly:**
  - `13× M3 × Ø 4.5 mm` mixed-length brass inserts (`M3×3/4/5/6 × Ø 4.5 mm`)
  - Ferretería steel screws: `11× M3 × 8 mm` (+ spares), `1× M3 × 12 mm` (PL lock), `1× M3 × 20 mm` (focus lock)
  - Thumb knobs (`15`, `16`) have **anti-rotation `5.65 mm` AF hex sockets**: `DIN 933` `M3` hex bolts drop in tool-free; `DIN 912` Allen / `DIN 7985` Phillips lock cleanly with 1 drop of CA glue in the hex corners.

---

## Print-First Phase-4 Test Slices (`test_slices/`)
| File | What to Test | Supports? | Notes |
|---|---|---|---|
| `TS01a_FrontBayonet_MaleSpigot_Mod2_TestSlice.stl` | CW-locking male bayonet lugs + 3 click-detents | Tree (touching build plate only) | Twist `-60°` **CW** to lock onto `TS01b` (detent clicks cleanly at `0°`!) |
| `TS01b_FrontBayonet_FemaleCollar_Mod1_TestSlice.stl` | CW-locking female bayonet + detent pockets | **None** | Insert at `+60°` CCW, twist `-60°` **CW** until hard stop |
| `TS02_PentaxK_MountRing_Chinon50mm_TestSlice.stl` | **[PRE-CALIPER PROTOTYPE]** PK flange (`1.70 mm`) + `Ø 49.10 mm` lug groove | **Tree under 3 curved flange teeth** (`Z ≈ 7.1 mm`) | **Do NOT print `03_Mod1C` until the Auto Chinon `50 mm f/1.9` arrives and passes `TS02` + caliper checks!** |
| `TS03_M3Insert_BrassPin_Faston_FitBlock.stl` | `Ø 4.15` M3 insert, `Ø 2.60` brass pin, `2× 0.36×4.40` Faston slits, `5.65` AF hex socket | **None** | Safe to print immediately today! |

---

## Full Production Parts (`01..16`) — Orientation & Support Zones
*(Every STL is pre-oriented flat on `Z = 0.00 mm` as exported.)*

| STL | Orientation (Pre-Set) | Supports Required? | Critical Print / Assembly Note |
|---|---|---|---|
| `01_Mod1A_OuterBarrel_QuickSwap_PETG.stl` | `-X` bed (`74.0 mm` H) | **None** *(45° flex groove & gusset!)* | Only top screw bore bridges `3.3 mm` horizontally |
| `02_Mod1B_SlidingTube_Reflecta90mm_PETG.stl` | `-X` bed (`82.0 mm` H) | **None** | Clean smooth `Ø 42.50` Reflecta bore + `Ø 48.0×3.0` collar relief |
| `03_Mod1C_Chinon50mm_PentaxK_Stub_PETG.stl` | `-X` bed (`33.8 mm` H) | **Yes — Tree under 3 curved PK flange teeth** (`Z ≈ 32.1 mm`) | **PRE-CALIPER PROTOTYPE — test `TS02` first!** Exact `45.46 mm` FFD (`0.00 mm` bias) |
| `04_Mod2_Hub_FrontBayonet_CinemaPL_PETG.stl` | `-X` bed (`48.0 mm` H) | **Yes — Tree (build plate / cartridge ceiling & tripod recess)** | Do NOT put supports inside M3 insert pilot holes |
| `05_Mod2_Part2E_CinemaPL_LockRing_PETG.stl` | `-X` bed (`11.0 mm` H) | **Yes — Light tree under front hooks** (`Z ≈ 8.9 mm`) | Clean support stubs smoothly before twisting onto `Mod2` |
| `06_Mod2_CondenserRetainer_37_9mm_PETG.stl` | `-X` bed (`4.5 mm` H) | **None** | Keep tangential dome bevel clean |
| `07_Mod2_CartridgeA_SK23_PAUSE_AT_LAYER_PETG.stl` | `-X` bed (`12.0 mm` H) | **Yes — ONLY inside outer `104°` lever slot (`Z ≈ 9.5 mm`)!** | **PAUSE AT LAYER `Z = 8.90 mm`** (right before ceiling bridges over `SK23` rim): remove threaded lever pin, drop `SK23` **shallow `1.80 mm` face DOWN** onto bed side, resume! **NEVER allow slicer supports inside the `Ø 37.4 mm` SK23 pocket!** |
| `08_Mod2_SK23_LeverExtensionSleeve_PETG.stl` | **Knob-down (`23.3 mm` H)** | **None** | Updated Rev 19 `Ø 5.00 mm` stem (`1.25 mm` wall) |
| `09_Mod2_CartridgeB_ReusableGoboHolder_PETG.stl` | `-X` bed (`12.0 mm` H) | **None** | Support-free `45°` bayonet ramp |
| `10_Mod2_CartridgeB_GoboRetainerRing_PETG.stl` | `-X` bed (`6.7 mm` H) | **None** | `+48°` twist-lock onto `09` |
| `11_Mod2_CartridgeB_DemoGobo_6Pane_34x1mm_PETG.stl` | Flat (`1.0 mm` H) | **None** | Print `100%` infill in Light Grey PETG (`0.2 mm` nozzle optional) |
| `12_Mod3A_Part1_HeatsinkMount_4Pin_COB_PETG.stl` | `-X` bed (`65.0 mm` H) | **Yes — Tree under gantry ledges & louver pockets** | Block supports inside the `Ø 2.60 mm` brass pin sockets & V-chevron throat |
| `13_Mod3A_Part3A_DorsalElectronicsTray_PETG.stl` | Upright (`53.0 mm` H) | **Yes — Tree under outer `R=39.5` belly & stepped floor** | Block supports inside `0.36 mm` Faston melt-in slits & `Ø 4.15` M3 pilots |
| `14_Mod3A_Part3B_CanopyTopLid_4xM3_PETG.stl` | **Upside-down** (`14.0 mm` H) | **Yes — Normal/Tree under `Z = 9.0 mm` rear-to-front step ledge** | Flat `Z = 88.0` roof on bed keeps screw CBs crisp |
| `15_Mod1A_FocusLock_M3x20_ThumbKnob_PETG.stl` | Collar-down (`8.5 mm` H) | **None** | `5.65 mm` AF hex socket up |
| `16_Mod2_PLLock_M3x12_ThumbKnob_PETG.stl` | Collar-down (`7.0 mm` H) | **None** | `5.65 mm` AF hex socket up |
