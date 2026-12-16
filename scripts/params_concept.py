"""
CONCEPT MOCKUP PARAMETERS (Rev 10 — CINEMA PL BREECH-LOCK RING + FULL AUDIT FIXES!)
Milestone 1 Mini Leko Projector

TOLERANCE POLICY (LOCKED PER USER):
  - All mating clearances stay at EXACT NOMINAL (0.00 mm) until final/Phase 4 test-slice stage!

REV 10 MECHANICAL AUDIT FIXES (2026-12-16):
  1. Cinema PL / Canon FD-Style Captive Rotating Breech-Lock Ring on Module 2 (X = -36.0..-25.0, Ø 77 mm):
       * 0° twist on Module 3A (and future Module 3B Godox iT32)! Slide straight onto keyed concentric spigot,
         twist ONLY the slim knurled PL ring 45° (+ captive M3 lock knob) -> ZERO Canopy/SK23/Tripod collision!
       * Sculpted tripod hill shifted cleanly ahead of PL ring (X = -24.5..-6.5 mm, centered at X = -16.2 mm).
  2. Condenser Retainer Safe Bolt Circle (R = 23.2 mm, OD = Ø 51.0 mm):
       * Expanded from R = 21.2 mm (-0.05 mm wall blowout!) to R = 23.2 mm (+1.95 mm solid PETG wall around
         Ø 37.90 mm glass bore!) and cut 3 matching M3 brass-insert pilot holes straight into Module 2!
  3. Module 1A <-> 1B Full 42.0 mm Stroke Clearance Fix (30.0..72.0 mm):
       * Extended Mod 1B r = 27.0 mm bearing land & keyway forward to X = 104.0 mm (16/16 mm full clamp grip
         & +10 mm key clearance at full-IN!) and trimmed Mod 1B rear start to X = 33.5 mm (+0.5 mm clear of Mod 2!).
  4. Module 3A DFA & Cooling Fixes:
       * Added 4x M3 tray-to-cage bolt-down clearance bores & brass insert pockets at Z = 35.0 mm!
       * Relocated ZK-5KX bottom cooling vents to unblocked open-air tunnel zone (X = -68..-52 mm)!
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
    # Module 2: Flush Circular Drop-In Iris/Gobo Hub, REAL SK23 & REAL Condenser
    # ------------------------------------------------------------------
    # [VERIFIED REAL] SK23 All-Metal Iris (caliper + 2-photo Open/Closed metrology 2026-12-16!)
    sk23_od_mm: float = 37.05
    sk23_thickness_mm: float = 7.0        # X = -3.5 .. +3.5 mm (blade plane at X = 0.0)
    sk23_max_aperture_mm: float = 23.51
    sk23_demo_aperture_mm: float = 15.0
    sk23_lever_dia_mm: float = 2.28       # Removable threaded steel pin!
    sk23_lever_overhang_mm: float = 7.84  # Pin tip at R = 26.37 mm -> needs slip-on printed extension sleeve!
    sk23_sweep_deg: float = 85.3          # Exact measured 1.52 -> 23.51 mm sweep!
    sk23_slot_half_deg: float = 44.0      # 88.0° curved radial arc slot (-44° .. +44° around +Y!)

    # Flush curved circular drop-in labyrinth cartridge bay (centered at X = 0.0, +Y entry)
    # Cartridge A is 1-piece Bambu A1 print-pause encapsulated SK23 (pin unscrewed during print!)
    cart_x_half_mm: float = 4.2           # 8.4 mm total cartridge thickness
    cart_z_half_mm: float = 28.0          # Accommodates full 88° lever sweep arc flush on R = 34.0 mm barrel!
    cart_y_far_mm: float = -22.5
    cart_labyrinth_step_mm: float = 1.6   # Outer labyrinth Z = +/-29.6 mm (clears tripod pad cleanly!)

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

    # 1/4"-20 sculpted cinema tripod hill ONLY (strictly ahead of PL ring X=-25.0 & behind cartridge X=-6.5!)
    tripod_pad_width_y_mm: float = 30.0
    tripod_pad_len_x_mm: float = 18.0
    tripod_pad_x_center_mm: float = -16.2  # Screw centered at X=-16.2 (clear of both X=0 cartridge & PL ring!)
    tripod_pad_z_bottom_mm: float = -42.0
    tripod_bushing_od_mm: float = 9.5
    tripod_bushing_len_mm: float = 10.0
    tripod_bore_dia_mm: float = 6.35

    flange_od_mm: float = 77.0             # Cinema PL Breech-Lock Ring OD (R=38.5 -> +1.0 mm clear of R=39.5 canopy!)
    flange_spigot_dia_mm: float = 52.0
    flange_spigot_depth_mm: float = 4.0
    flange_bayonet_x_rear_mm: float = -36.0
    condenser_retainer_od_mm: float = 51.2     # R=25.6 -> bolt circle R=23.2 (+1.95 mm solid PETG wall to glass!)
    condenser_retainer_bolt_r_mm: float = 23.2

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

    mod1b_x_rear_mm: float = 33.5         # Full -18 mm inward focus reaches X=15.5 (+0.5 mm clear of Mod2 spigot X=15!)
    mod1b_x_front_mm: float = 115.5       # Seats flush against back of factory Ø 62.0 mm knurled front head!
    mod1b_land_x_end_mm: float = 104.0    # Full r=27 land & keyway to X=104 -> 16/16 mm clamp grip & +10 mm key clear!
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
    canopy_z_rear_top_mm: float = 87.5    # 4.0 mm rear lid (Z=83.5..87.5) cleanly clears 30x30 fan (Z=83.03)!
    canopy_z_front_top_mm: float = 79.0   # Encloses ~70% of 51.6 mm NP-FZ100 (~15.6 mm proud to grab!)
    canopy_belly_radius_mm: float = 39.5

    # [VERIFIED REAL] Hosyond ZK-5KX (caliper + 3 ortho photos 2026-12-16!)
    zk5kx_bezel_y_mm: float = 79.10
    zk5kx_bezel_z_mm: float = 42.70
    zk5kx_bezel_thick_x_mm: float = 2.30
    zk5kx_cutout_y_mm: float = 71.45      # 3.5 mm narrower than generic 75 mm datasheet!
    zk5kx_cutout_z_mm: float = 38.85
    zk5kx_z_center_mm: float = 63.625     # Bottom of rear body at Z=44.20 -> 6.0 mm clear above Z=38.2 floor!
    zk5kx_shell_depth_x_mm: float = 23.70 # Gray plastic body behind bezel
    zk5kx_body_depth_x_mm: float = 46.30  # Total depth to 30x30 mm 5 V mini-fan screw heads (9.7 mm plenum!)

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
