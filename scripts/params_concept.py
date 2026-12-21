"""
CONCEPT MOCKUP PARAMETERS (Rev 11 — ALL 7 AUDIT BLOCKERS C1-C7 + M1-M3 FIXED!)
Milestone 1 Mini Leko Projector

TOLERANCE POLICY (LOCKED PER USER):
  - All mating clearances stay at EXACT NOMINAL (0.00 mm) until final/Phase 4 test-slice stage!

REV 11 FULL AUDIT FIXES (2026-12-17 — resolves docs/AUDIT_REPORT.md C1-C7 & M1-M3):
  C1. Cinema PL Breech-Lock Ring (Part 2E, X=-36.0..-25.0, Ø 77.0 mm):
        * Narrowed Mod 3A ears (32° @ 0/120/240°) & PL rear lugs (36° @ 0/120/240°, 84° cutouts) ->
          0.0 mm³ overlap at +40°/+45° unlock!
        * Phased PL front capture hooks (36° @ 18/138/258°) against Mod 2 thrust lugs (70° @ 30/150/270°) ->
          stays 100% captive across 0°..+45° operating swing (20-25°x3 overlap!), service disassembly only at +72°!
        * Compact M3 lock knob (Ø 11 x 7 mm, R_tip = 50 mm) at X = -26.5 mm -> 0.0 mm³ Dorsal Tray & Tripod
          clearance across 0°..+45° (Z >= -39.2 mm vs -42.0 mm tripod pad) AND screw tip literally engages Mod 2
          R = 32.5 mm journal!
  C2. Mod3A_Part1 Working Light-Tight Chevron Vents:
        * True 2-bounce open V-chevron labyrinth channels on +/-Y (verified OPEN via 2D BFS & 0 straight rays!).
  C3. Mod3A_Part3A Dorsal Tray Structural Fixes:
        * Widened canopy +1.6 mm (87.0 mm) + 4 solid inward corner bosses w/ 45° print-friendly chamfers ->
          12/12 perimeter points in solid PETG around ALL 4 Top-Lid M3 inserts (>= 1.4-2.2 mm wall!).
        * Shifted PCB bay to Y >= +1.00 mm -> solid 2.00 mm divider wall to NP-FZ100 chute (was 0.20 mm!).
  C4/C7. Cartridge A (SK23) & Cartridge B (Gobo) + Lever Sleeve Fixes:
        * Widened Cartridge A to 10.4 mm (1.70 mm walls > 1.2 mm min), added 0.40 mm axial clearance relief
          over SK23 rotating ring/C-clip (prevents print-pause seizure!), flush -X print-bed face (flat bed print!).
        * Thickened lever extension stem to Ø 4.8 mm (1.26 mm wall > 1.2 mm min), widened arc slot to 104° (+/-52°),
          and moved ergonomic pinch pads to Y = 14..23 mm / Z = +/-29.5..33.2 -> 100% CLEAR across full +/-42.65° sweep!
        * Compliant PETG detent arms: 0.45 mm bump, L = 16.0 mm, h = 1.60 mm -> 8.9 MPa insertion stress (5.6x FoS!).
  C5. Mod2 Condenser Retainer & Tangential Dome Cradle Lips:
        * Expanded spigot to Ø 54.4 mm (R=27.2) & retainer OD to Ø 53.6 mm (R=26.8) -> +0.85 mm M3 SHCS head clearance!
        * True tangent bevels seating on spherical glass domes at r = 18.0 mm (front 39.7°, rear 26.7°), zero rim chipping!
  C6. Mod1A <-> Mod1B Full-Stroke Grip, Overlap, Light-Tightness & 4 Baffles:
        * Continuous r = 27.0 mm sliding OD on Mod1B (16/16 mm clamp grip across ENTIRE 42 mm stroke!).
        * Extended Mod1A front to X = 84.0 mm (26.5 mm full-OUT overlap > 25 mm spec), external-only flex groove
          (1.5 mm unbroken inner light barrier), 4 true 45° macro baffles (Mod2 + 3x Mod1B) & 2.6 mm rear lens stop!
  M1. Fan Safety Shroud Open Area:
        * Streamlined 4-spoke + 1-ring finger-safe grille -> ~81% full bore / ~86% active blade annulus open!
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
    tol_m2_insert_undersize_mm: float = 0.0    # Final target: -0.30 mm (Ø 2.90 mm PETG pilot for 3.2 mm knurl OD!)
    tol_m4_insert_undersize_mm: float = 0.0    # Final target: -0.40 mm (Ø 5.60 mm PETG pilot for 6.0 mm knurl OD!)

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
    sk23_lever_overhang_mm: float = 7.84  # Pin tip at R = 26.37 mm -> slip-on Ø 4.8 mm printed extension sleeve!
    sk23_sweep_deg: float = 85.3          # Exact measured 1.52 -> 23.51 mm sweep (+/-42.65°)!
    sk23_slot_half_deg: float = 52.0      # 104° curved arc slot (+/-42.65° + 7.45° Ø4.8 stem + 1.9° margin)!

    # Flush curved circular drop-in labyrinth cartridge bay (centered at X = 0.0, +Y entry)
    # Cartridge A is 10.4 mm thick (1.70 mm front/rear walls > 1.2 mm min) w/ flush -X bed face & 0.40 mm rotating-ring relief!
    cart_x_half_mm: float = 5.2           # 10.4 mm total cartridge thickness (X = -5.2 .. +5.2 mm)
    cart_z_half_mm: float = 28.0          # Accommodates full 104° lever sweep arc flush on R = 34.0 mm barrel!
    cart_y_far_mm: float = -22.5
    cart_labyrinth_step_mm: float = 1.6   # Outer labyrinth Z = +/-29.6 mm (clears tripod pad cleanly!)

    # [VERIFIED REAL] Shared Ø 37.90 mm Asymmetric Biconvex Condenser (caliper + 62.93 px/mm circle-fit!)
    # Shifted -1.0 mm vs Rev 10 to preserve exact 1.80 mm air gap behind 10.4 mm Cartridge A (X = -5.2)!
    condenser_od_mm: float = 37.90
    condenser_clear_dia_mm: float = 34.80
    condenser_edge_thick_mm: float = 0.91
    condenser_sag_rear_mm: float = 4.77   # Flatter face -> rearward toward COB (R = 40.06 mm)
    condenser_sag_front_mm: float = 7.33  # Steeper face -> forward toward SK23 (R = 28.16 mm)
    condenser_x_front_apex_mm: float = -7.00  # 1.80 mm air gap clear behind Cartridge A rear (X = -5.2 mm)!
    condenser_x_front_rim_mm: float = -14.33  # -7.00 - 7.33
    condenser_x_rear_rim_mm: float = -15.24   # -14.33 - 0.91 (rear apex at -20.01 mm!)
    condenser_retainer_x_rear_mm: float = -21.50

    mod2_x_front_mm: float = 10.0
    mod2_x_rear_mm: float = -30.0
    mod2_od_mm: float = 68.0
    mod2_front_spigot_od_mm: float = 58.0
    mod2_front_spigot_len_mm: float = 5.0

    # 1/4"-20 sculpted cinema tripod hill ONLY (strictly ahead of PL ring X=-25.0 & behind cartridge X=-6.5!)
    # Flat anti-twist base pad is 14.3 x 23.0 mm centered at X = -16.2 mm.
    tripod_pad_width_y_mm: float = 30.0
    tripod_pad_len_x_mm: float = 18.0
    tripod_pad_x_center_mm: float = -16.2
    tripod_pad_z_bottom_mm: float = -42.0
    tripod_bushing_od_mm: float = 9.5
    tripod_bushing_len_mm: float = 10.0
    tripod_bore_dia_mm: float = 6.35

    flange_od_mm: float = 77.0             # Cinema PL Breech-Lock Ring OD (R=38.5 -> +1.0 mm clear of R=39.5 canopy!)
    flange_spigot_dia_mm: float = 54.4     # R=27.2 mm -> cleanly passes Ø 53.6 mm condenser retainer & M3 SHCS heads!
    flange_spigot_depth_mm: float = 4.0
    flange_bayonet_x_rear_mm: float = -36.0
    condenser_retainer_od_mm: float = 53.6     # R=26.8 -> +0.85 mm radial clearance around M3 SHCS heads (R_max=25.95)!
    condenser_retainer_bolt_r_mm: float = 23.2 # +1.95 mm solid PETG wall to Ø 37.90 mm glass bore!

    # ------------------------------------------------------------------
    # Module 1: [VERIFIED REAL] Reflecta Agomar 90 mm + 42 mm Push-Pull Focus Tube
    # ------------------------------------------------------------------
    reflecta_od_mm: float = 42.25         # Smooth rear barrel (caliper stepped collar under head before final print!)
    reflecta_rear_barrel_len_mm: float = 67.5  # Narrow barrel length behind giant knurled front head
    reflecta_front_head_od_mm: float = 62.0    # Giant factory knurled front head (natural focus grip!)
    reflecta_front_head_len_mm: float = 15.5   # Total length = 67.5 + 15.5 = 83.0 mm
    reflecta_rear_glass_recess_mm: float = 27.7
    reflecta_glass_dia_mm: float = 34.0
    # Posed at mid-focus (~1.0 m throw): stroke spans 30.0 mm (-18 mm IN) to 72.0 mm (+24 mm OUT) = 42.0 mm!
    reflecta_x_rear_mm: float = 48.0      # Narrow rear rim at X=48.0, front head X=115.5..131.0 mm

    mod1a_x_rear_mm: float = 10.0
    mod1a_x_front_mm: float = 84.0        # 26.5 mm overlap at full-OUT (> 25 mm spec!) & 13.5 mm clear to Ø62 head at full-IN!
    mod1a_od_mm: float = 64.0
    mod1a_bore_mm: float = 54.0
    mod1a_clamp_len_mm: float = 16.0      # Clamp spans X = 68.0 .. 84.0 mm (16/16 mm continuous grip everywhere!)

    mod1b_x_rear_mm: float = 33.5         # Full -18 mm inward focus reaches X=15.5 (+0.5 mm clear of Mod2 spigot X=15!)
    mod1b_x_front_mm: float = 115.5       # Seats flush against back of factory Ø 62.0 mm knurled front head!
    mod1b_land_x_end_mm: float = 104.0    # Continuous r=27.0 sliding OD X=33.5..104.0 -> 16/16 mm clamp grip everywhere!
    mod1b_bore_mm: float = 42.25
    mod1b_key_width_mm: float = 5.0
    mod1b_key_depth_mm: float = 2.0

    # ------------------------------------------------------------------
    # Module 3A (Rev 13): REAL Uncut Pentium III Heatsink + 4 Brass Pins + Pixel-Math COB Offset + NO Fan Shroud!
    # ------------------------------------------------------------------
    # COB->condenser distance (PLACEHOLDER until Batch 2 optical bench sweep; 20-45 mm mandatory!)
    # Set to X = -50.0 mm (30.0 mm air gap to condenser rear apex -20.01 mm) so uncut 15.3 mm brass pins
    # end at X = -36.4 mm (+0.4 mm clear behind Cinema PL ring rear face X = -36.0 mm!).
    cob_x_emit_mm: float = -50.0          # Preserves 30.0 mm air gap to condenser rear apex (-20.01 mm)
    cob_size_mm: float = 13.5
    cob_thick_mm: float = 1.7
    cob_les_dia_mm: float = 9.3           # [VERIFIED REAL] Sub-pixel measured yellow phosphor LES Ø 9.3 mm!
    mod3a_chamber_od_mm: float = 68.0

    # [VERIFIED REAL] Uncut Pentium III Slot 1 Heatsink (4 caliper ortho photos + sub-pixel metrology 2026-12-21!)
    # Orientation looking at COB face (-X): Red (+) wire on LEFT (+Y), Black (-) wire on RIGHT (-Y), wings horizontal (+/-Y),
    # fin channels VERTICAL (+/-Z)! Heatsink & 4 brass pins shifted by (+0.25 mm Y, +1.68 mm Z) so the glued COB's
    # yellow LES sits DEAD-CENTER on the optical axis (Y = 0.00, Z = 0.00)!
    hs_center_block_y_mm: float = 60.9    # Outer-to-outer across the 2 tall walls flanking the 50 mm fan pocket
    hs_fan_pocket_y_mm: float = 56.4      # Inner clear width between the 2 tall walls
    hs_finned_width_y_mm: float = 103.4   # Across outer angled fin wings (left + right wings kept uncut per user!)
    hs_total_tabs_y_mm: float = 134.3     # Tip-to-tip including thin flat Slot-1 end tabs
    hs_height_z_mm: float = 47.3          # [VERIFIED REAL] Coplanar flat baseplate height (p1=47.28, p2=47.30 mm!)
    hs_depth_x_mm: float = 29.5           # [VERIFIED REAL] Caliper 29.5 mm (COB face to tall wall top; 50 mm fan sits FLUSH inside!)
    hs_base_thick_mm: float = 4.0         # [VERIFIED REAL] Solid black aluminum baseplate thickness
    hs_center_fin_top_x_mm: float = 18.6  # [VERIFIED REAL] Center fin tops where 50x50x10 mm fan seats recessed flush!
    hs_fin_count: int = 9
    hs_fin_thick_mm: float = 1.6
    hs_air_gap_mm: float = 1.5            # Thermal standoff gap between Mod3A chamber rear & hot aluminum baseplate

    # [VERIFIED REAL] 4 Factory Brass Retention Pins (caliper 50.4 x 36.3 mm outer, Ø 2.4 mm -> 48.0 x 33.9 mm C2C, 15.3 mm long!)
    hs_pin_od_mm: float = 2.40
    hs_pin_len_x_mm: float = 15.30        # Protrudes forward from COB baseplate (X = -51.7 -> -36.4 mm, clears PL ring!)
    hs_pin_c2c_y_mm: float = 48.00        # 50.4 - 2.4 = 48.00 mm horizontal C2C
    hs_pin_c2c_z_mm: float = 33.90        # 36.3 - 2.4 = 33.90 mm vertical C2C

    # [VERIFIED REAL] Exact Sub-Pixel Glued COB Offset Compensation (3-photo zero-parallax convergence!)
    # Measured COB LES offset relative to 4-pin / baseplate center: -0.25 mm in Y (toward -Y black wire), -1.68 mm in Z (down).
    # Therefore heatsink + 4 pin sockets shift by (+0.25 mm Y, +1.68 mm Z) so COB LES lands at EXACT (0.00, 0.00)!
    hs_offset_y_mm: float = 0.25
    hs_offset_z_mm: float = 1.68

    # 50 x 50 x 10 mm Axial Fan (recessed FLUSH inside 29.5 mm heatsink walls; Fan Shroud SKIPPED per user 2026-12-21!)
    fan_size_mm: float = 50.0
    fan_thick_mm: float = 10.0            # Seated on center fins (18.6..28.6 mm inside 29.5 mm walls -> 0.9 mm recessed!)
    fan_bore_dia_mm: float = 46.0

    rear_flush_x_mm: float = -95.0        # Dorsal tray ZK-5KX rear face stays flush at X = -95.0 mm
    hs_cage_z_outer_mm: float = 30.0

    # Sculpted 87.0 mm Wide Dorsal Canopy — SPLIT into Open-Top Tray + Removable 4xM3 Top Lid!
    # (+1.6 mm wider than Rev 10 so all 4 Top-Lid M3 inserts sit inside solid >=1.4-2.2 mm walled corner bosses!)
    canopy_width_y_mm: float = 87.0       # Y = -43.5 .. +43.5
    canopy_x_rear_mm: float = -95.0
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
    zk5kx_body_depth_x_mm: float = 46.30  # Total depth to 30x30 mm 5 V mini-fan screw heads (10.7 mm plenum!)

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

    # Side-by-side VERTICAL card-guide PCBs (LM2577 placeholder; NTC Fan PCB = REAL 23.75 x 24.00 mm EasyEDA Pro PCB!)
    lm2577_len_x_mm: float = 46.0
    lm2577_thick_y_mm: float = 13.0
    lm2577_height_z_mm: float = 26.0

    ntc_pcb_len_x_mm: float = 24.0        # [VERIFIED REAL] Custom EasyEDA Pro 2-layer PCB (24.00 x 23.75 mm, 0 DRC errors!)
    ntc_pcb_thick_y_mm: float = 13.0      # Envelope incl. vertical IRLZ24N TO-220 + 100 uF cap
    ntc_pcb_height_z_mm: float = 23.75

    # [VERIFIED REAL] Fasteners (11x M2 + 2x M4 = ZERO M3s used! Fan shroud skipped -> 4 M2s removed!)
    # M2x4x3.2 (30 pcs in kit): Condenser (3), Tray-to-cage (4), Canopy lid (4) = 11 pcs!
    m2_insert_od_mm: float = 3.2
    m2_insert_len_mm: float = 4.0
    m2_clearance_dia_mm: float = 2.3
    # M4x6x6 (10 pcs) -> Mod 1A Focus Lock | M4x4x6 (10 pcs) -> Mod 2 PL Ring Lock = 2 pcs!
    m4_insert_od_mm: float = 6.0
    m4_focus_insert_len_mm: float = 6.0
    m4_pl_insert_len_mm: float = 4.0
    m4_clearance_dia_mm: float = 4.3
    thumb_knob_od_mm: float = 15.0            # Beefy Ø 15 x 8.5 mm M4 focus lock thumb knob!
    thumb_knob_len_mm: float = 8.5
    pl_lock_knob_od_mm: float = 12.0          # Compact Ø 12 x 7 mm M4 PL lock knob (clears Tripod -42 & Tray +35 @ +45°!)
    pl_lock_knob_len_mm: float = 7.0


P = ConceptParams()
