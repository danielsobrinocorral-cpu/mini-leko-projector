"""
CONCEPT MOCKUP PARAMETERS (Rev 8 — ZERO-RATTLE CONDENSER, MELT-IN PIN SLOTS & COB/NTC WIRE CHASE)
Milestone 1 Mini Leko Projector

TOLERANCE POLICY (LOCKED PER USER):
  - All mating clearances in Rev 8 stay at EXACT NOMINAL (0.00 mm) while Batch 1/2 measurements
    are being finalized; all Bambu Lab A1 Black PETG tolerance knobs are parameterized below as
    `tol_* = 0.0` so we flip them on cleanly at the end / Phase 4 test-slice stage!

REV 8 UPGRADES:
  1. Zero-Rattle Condenser Retaining Ring: 0.80 mm axial clamp-takeup gap on outer M3 bolt flange
     so 3x M3 screws ALWAYS pull the beveled rear lip tight onto the glass dome (never bottoms out
     plastic-on-plastic!) + dual conical bevels self-center the 0.91 mm rim without radial pinch.
  2. Exact-Size Heat-Set / Melt-In NP-FZ100 Blade Slots: narrow precision vertical locator slits
     (exact blade thickness) so thin brass/copper blades can be heated and melted firmly into PETG
     with zero wiggle or stray-pin risk on batteries.
  3. Zero-Light-Loss COB + NTC Top-Baseplate Wire Chase: recessed top-center (+Z) groove at the
     heatsink front baseplate (outside the Ø 34.8 mm optical cone!) routing BOTH COB leads AND
     NTC 10 kΩ thermistor leads straight up the hollow chimney into the sealed Dorsal Tray.

STATUS — HYBRID REAL + PLACEHOLDER MOCKUP (NOT YET FOR FINAL PRINTING):
  [VERIFIED REAL HARDWARE — Batch 1 Measured 2026-12-16]:
    * Reflecta Agomar 90 mm f/2.8 MC:
        - Rear cylindrical barrel: Ø 42.25 mm x 67.5 mm (recessed ~19.2 mm-pitch helical grooves)
        - Giant factory knurled front head: Ø 62.0 mm x 15.5 mm (total length 83.0 mm; natural push-pull grip!)
        - Rear glass recessed 27.7 mm inside narrow rear rim
        - Optical focus verified (right-way-around): 2.0 m = 40 mm, 50 cm = 55 mm, 35 cm = 60 mm
          -> Locked 42.0 mm sliding focus stroke (30.0 to 72.0 mm rear-rim-to-SK23; posed at 48.0 mm mid-focus!)
    * Shared Asymmetric Biconvex Condenser (Caliper + 62.93 px/mm Circle-Fit):
        - Exact OD: Ø 37.90 mm (+0.4 mm over nominal 37.5 mm!)
        - Center thickness: 13.01 mm (caliper 13.00 mm!)
        - Equatorial frosted rim: 0.91 mm (requires beveled circular cradle lips, no sharp step!)
        - Flatter rear dome (toward COB): sag = 4.77 mm, R_flat = 40.1 mm
        - Steeper front dome (toward SK23): sag = 7.33 mm, R_steep = 28.1 mm
        - Thick-lens EFL = 33.8 mm, BFL = 28.3 mm (matches 23-28 mm sun-to-card!)
    * Neewer/Sony NP-FZ100 Battery + Terminal Contacts (Caliper + 4 De-Rotated Ortho Photos):
        - Exact outer body: 38.5 x 22.7 x 51.6 mm (vertical top-drop-in; ~1/4 proud to grab!)
        - Exact reverse-polarity-proof cross-section: 24.8 mm flat back w/ symmetric 6.1 x 6.1 mm (45°) bevels,
          5.1 mm lower step to 30.1 mm narrow belly!
        - Terminal contacts: 3 centered gold forks (+, C, -) at exact 5.0 mm C-to-C (+/-2.50 mm, 2.50 mm pitch),
          1.05 mm slot width, 4.9 mm slot depth, 2.3 mm fork depth, 1.4 mm above flat belly;
          0.2-0.5 mm thin vertical blades protruding ~3.4 mm!

  [STILL PLACEHOLDERS — Awaiting Remaining Batch 1 & Batch 2 Measurements]:
    * M3 brass heat-set inserts, M3 SHCS screws, 1/4"-20 tripod hardware, main power switch
    * SK23 all-metal iris (nominal Ø 37.0 x 7.0 mm; lever overhang & sweep angle TBD)
    * Post-cut Pentium III heatsink (~50 x 50 x 25 mm), 50 mm fan, COB->condenser bench distance
    * Hosyond ZK-5KX (datasheet 79 x 43 x 48 mm), LM2577 boost PCB, trimmed NTC/IRLZ24N protoboard
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ConceptParams:
    # ------------------------------------------------------------------
    # Global / Rugged FDM Black PETG Structural Rules & Deferred Tolerance Knobs
    # ------------------------------------------------------------------
    min_wall_mm: float = 2.0
    structural_wall_mm: float = 3.2
    canopy_wall_mm: float = 3.2

    # ALL FDM printing tolerances intentionally held at 0.00 mm (EXACT NOMINAL) per user request
    # until remaining Batch 1/2 hardware is measured & Phase 4 test slices begin!
    tol_reflecta_bore_dia_mm: float = 0.0      # Final target: +0.25 mm diametral
    tol_sliding_tube_dia_mm: float = 0.0       # Final target: +0.30 mm diametral
    tol_condenser_od_dia_mm: float = 0.0       # Final target: +0.35 mm radial relief (clamped axially by bevels!)
    tol_cartridge_slot_side_mm: float = 0.0    # Final target: +0.25 mm per side
    tol_npfz100_chute_total_mm: float = 0.0    # Final target: +0.40 mm total (+0.20 mm/wall)
    tol_npfz100_meltin_slot_mm: float = 0.0    # Heat-set melt-in: 0.00 to -0.05 mm vs real blade thickness!
    tol_heatsink_rib_slide_mm: float = 0.0     # Final target: +0.35 mm corner slide-in

    # Condenser zero-rattle axial clamp take-up gap (outer M3 flange sits 0.80 mm behind seat shoulder!)
    condenser_clamp_takeup_gap_mm: float = 0.80

    # ------------------------------------------------------------------
    # Module 2: Flush Circular Drop-In Iris/Gobo Hub, REAL Condenser & Bayonet
    # ------------------------------------------------------------------
    # SK23 iris (PLACEHOLDER until Batch 2 arrival)
    sk23_od_mm: float = 37.0
    sk23_thickness_mm: float = 7.0        # X = -3.5 .. +3.5 mm (blade plane at X = 0.0)
    sk23_max_aperture_mm: float = 23.0
    sk23_demo_aperture_mm: float = 15.0
    sk23_lever_dia_mm: float = 3.5

    # Flush curved circular drop-in labyrinth cartridge bay (centered at X = 0.0, +Y entry)
    # Cartridge A is 1-piece print-pause encapsulated SK23 (Rev 4/6 design!)
    cart_x_half_mm: float = 4.2           # 8.4 mm total cartridge thickness
    cart_z_half_mm: float = 21.0
    cart_y_far_mm: float = -22.5
    cart_labyrinth_step_mm: float = 2.0

    # [VERIFIED REAL] Shared Ø 37.90 mm Asymmetric Biconvex Condenser (caliper + 62.93 px/mm circle-fit!)
    condenser_od_mm: float = 37.90
    condenser_clear_dia_mm: float = 34.80
    condenser_edge_thick_mm: float = 0.91
    condenser_sag_rear_mm: float = 4.77   # Flatter face -> rearward toward COB (R = 40.1 mm)
    condenser_sag_front_mm: float = 7.33  # Steeper face -> forward toward SK23 (R = 28.1 mm)
    condenser_x_front_apex_mm: float = -6.00  # 1.8 mm air gap clear behind Cartridge A rear (X = -4.2 mm)!
    condenser_x_front_rim_mm: float = -13.33  # -6.00 - 7.33
    condenser_x_rear_rim_mm: float = -14.24   # -13.33 - 0.91 (rear apex at -19.01 mm!)
    condenser_retainer_x_rear_mm: float = -20.50

    mod2_x_front_mm: float = 10.0
    mod2_x_rear_mm: float = -30.0
    mod2_od_mm: float = 68.0
    mod2_front_spigot_od_mm: float = 58.0
    mod2_front_spigot_len_mm: float = 5.0

    # 1/4"-20 tripod base pad ONLY (no Arca-Swiss rail; hardware type PLACEHOLDER)
    tripod_pad_width_y_mm: float = 44.0
    tripod_pad_len_x_mm: float = 42.0
    tripod_pad_x_center_mm: float = -15.0  # X = -36.0 .. +6.0
    tripod_pad_z_bottom_mm: float = -42.0
    tripod_bushing_od_mm: float = 9.5
    tripod_bushing_len_mm: float = 10.0
    tripod_bore_dia_mm: float = 6.35

    flange_od_mm: float = 76.0
    flange_spigot_dia_mm: float = 52.0
    flange_spigot_depth_mm: float = 4.0
    flange_bayonet_x_rear_mm: float = -36.0

    # ------------------------------------------------------------------
    # Module 1: [VERIFIED REAL] Reflecta Agomar 90 mm + 42 mm Push-Pull Focus Tube
    # ------------------------------------------------------------------
    # Real caliper + right-way-around optical focus verified 2026-12-16!
    reflecta_od_mm: float = 42.25         # Smooth rear barrel (with recessed helical grooves)
    reflecta_rear_barrel_len_mm: float = 67.5  # Narrow barrel length behind giant knurled front head
    reflecta_front_head_od_mm: float = 62.0    # Giant factory knurled front head (natural focus grip!)
    reflecta_front_head_len_mm: float = 15.5   # Total length = 67.5 + 15.5 = 83.0 mm
    reflecta_rear_glass_recess_mm: float = 27.7
    reflecta_glass_dia_mm: float = 34.0
    # Posed at mid-focus (~1.0 m throw): stroke spans 30.0 mm (-18 mm IN) to 72.0 mm (+24 mm OUT) = 42.0 mm!
    reflecta_x_rear_mm: float = 48.0      # Narrow rear rim at X=48.0, front head X=115.5..131.0 mm

    mod1a_x_rear_mm: float = 10.0
    mod1a_x_front_mm: float = 82.0        # Leaves 15.5 mm clear to Ø62 head at full-IN & 26 mm overlap at full-OUT!
    mod1a_od_mm: float = 64.0
    mod1a_bore_mm: float = 54.0
    mod1a_clamp_len_mm: float = 16.0      # Clamp spans X = 66.0 .. 82.0 mm

    mod1b_x_rear_mm: float = 32.0         # Full -18 mm inward focus reaches X=14.0 (clears Mod1A rear!)
    mod1b_x_front_mm: float = 115.5       # Seats flush against back of factory Ø 62.0 mm knurled front head!
    mod1b_bore_mm: float = 42.25
    mod1b_key_width_mm: float = 5.0
    mod1b_key_depth_mm: float = 2.0

    # ------------------------------------------------------------------
    # Module 3A: Buildable COB Head + Open-Top Dorsal Tray + Removable Lid + Bolt-On Shroud
    # ------------------------------------------------------------------
    # COB->condenser distance (PLACEHOLDER until Batch 2 bench test; 27.0 mm air gap matches 28.3 mm BFL!)
    cob_x_emit_mm: float = -46.0
    cob_size_mm: float = 13.5
    cob_thick_mm: float = 1.7
    cob_les_dia_mm: float = 10.5
    mod3a_chamber_od_mm: float = 68.0

    # Cut Pentium III heatsink (PLACEHOLDER until Batch 2 arrival) — HORIZONTAL FINS (+/-Y OPEN!)
    hs_width_y_mm: float = 50.0
    hs_height_z_mm: float = 50.0
    hs_depth_x_mm: float = 25.0           # X = -72.7 .. -47.7
    hs_base_thick_mm: float = 6.0
    hs_fin_count: int = 11
    hs_fin_thick_mm: float = 1.6
    hs_air_gap_mm: float = 1.8

    fan_size_mm: float = 50.0
    fan_thick_mm: float = 10.0            # X = -82.7 .. -72.7
    fan_bore_dia_mm: float = 46.0

    # Bolt-on Rear Fan Safety Shroud Plate (X = -94.0..-90.0 mm; bolts to open rear cage via 4x M3!)
    rear_flush_x_mm: float = -94.0
    fan_shroud_thick_mm: float = 4.0      # X = -94.0 .. -90.0 mm
    hs_cage_z_outer_mm: float = 30.0

    # Sculpted 85.4 mm Wide Dorsal Canopy — SPLIT into Open-Top Tray + Removable M3 Top Lid!
    canopy_width_y_mm: float = 85.4       # Y = -42.7 .. +42.7
    canopy_x_rear_mm: float = -94.0
    canopy_x_bulkhead_mm: float = -36.5
    canopy_x_front_mm: float = 32.0
    canopy_z_rear_bottom_mm: float = 35.0
    canopy_z_rear_top_mm: float = 84.0
    canopy_z_front_top_mm: float = 79.0   # Encloses ~70% of 51.6 mm NP-FZ100 (~15.6 mm proud to grab!)
    canopy_belly_radius_mm: float = 39.5

    # Hosyond ZK-5KX (Datasheet placeholder until Batch 2 caliper verification)
    zk5kx_bezel_y_mm: float = 79.0
    zk5kx_bezel_z_mm: float = 43.0
    zk5kx_cutout_y_mm: float = 75.0
    zk5kx_cutout_z_mm: float = 39.0
    zk5kx_body_depth_x_mm: float = 45.0   # X = -94.0 .. -49.0 -> 11 mm open fan plenum

    # [VERIFIED REAL] Neewer/Sony NP-FZ100 — VERTICAL TOP-DROP-IN w/ Reverse-Polarity-Proof Bevels!
    batt_thick_x_mm: float = 22.70        # Along X: flat belly at -X, symmetric 45° bevels at +X
    batt_width_y_mm: float = 38.50        # Along Y (verified 38.50 +/- 0.10 mm)
    batt_height_z_mm: float = 51.60       # Caliper-verified L = 51.60 mm (Z = 43.0 .. 94.6 -> 15.6 mm proud!)
    batt_bevel_mm: float = 6.10           # Symmetric 6.1 x 6.1 mm (45°) upper back bevels!
    batt_belly_step_x_mm: float = 5.10    # Lower belly step height from flat belly face
    batt_belly_width_y_mm: float = 30.10  # Narrow lower belly width (4.2 mm step each side)
    batt_pin_spacing_y_mm: float = 5.00   # Exact (+) to (-) center-to-center (+/-2.50 mm from centerline!)
    batt_pin_x_from_belly_mm: float = 1.40  # Gold fork center above flat belly face
    batt_slot_width_y_mm: float = 1.05    # Individual terminal slot width
    batt_slot_depth_z_mm: float = 4.90    # Total slot depth into battery bottom
    batt_blade_thick_y_mm: float = 0.35   # Thin 0.2-0.5 mm contact strip (commercial charger = 0.2 mm)
    batt_blade_width_x_mm: float = 2.20   # Fits inside 3.5 mm terminal recess height
    batt_blade_protrusion_z_mm: float = 3.40  # Protrudes cleanly past 2.3 mm gold fork center!

    # Side-by-side VERTICAL card-guide PCBs (PLACEHOLDERS until Batch 2 arrival)
    lm2577_len_x_mm: float = 46.0
    lm2577_thick_y_mm: float = 13.0
    lm2577_height_z_mm: float = 26.0

    ntc_pcb_len_x_mm: float = 30.0
    ntc_pcb_thick_y_mm: float = 13.0
    ntc_pcb_height_z_mm: float = 24.0

    # Main power switch & fasteners (PLACEHOLDERS until final Batch 1 caliper readings)
    switch_cutout_x_mm: float = 13.0
    switch_cutout_z_mm: float = 19.0

    m3_insert_od_mm: float = 4.6
    m3_insert_len_mm: float = 5.0
    thumb_knob_od_mm: float = 13.0
    thumb_knob_len_mm: float = 8.0


P = ConceptParams()
