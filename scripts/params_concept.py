"""
CONCEPT MOCKUP PARAMETERS (Rev 19 — Print-Ready Bambu Lab A1 Black PETG + CW-Locking Detent Front Bayonet + Fixed Chinon 50mm PK Stub!)
Milestone 1 Mini Leko Projector

REV 19 UPDATES (2026-12-26 — Resolves All Rev 18 Zero-Trust Audit Findings: CRIT-1..4, MED-1..4, LOW-1):
  - CRIT-1 (FRONT-BAYONET): Flipped Mod2 <-> Mod1A/Mod1C bayonet to CLOCKWISE-to-lock (+60° CCW insert, -60° CW lock
    into hard stop at 0° upright so mounting a Pentax K lens drives Mod1C INTO its stop!) + added 3-point tactile
    45°-ramped radial click-detents (front_bayonet_detent_protrusion_mm = 0.35 mm, +0.10 mm drag, 0.0000 mm³ locked!).
  - CRIT-2/3 (CHINON-50MM PRE-CALIPER PROTOTYPE): Set pk_close_focus_bias_mm = 0.00 mm (exact 45.46 mm FFD -> full
    0.45 m to infinity sharp projection), updated pk_lug_od_mm = 48.60 mm & pk_flange_plate_thick_mm = 1.70 mm, and
    removed the dead/erased internal baffle profile from Mod1C. Verify TS02 on calipers once Chinon 50mm arrives!
  - CRIT-4 (HEX-SOCKET KNOBS): Replaced smooth Ø 6.20 mm round bores in printable M3 thumb knobs with anti-rotation
    5.65 mm AF hexagonal sockets (m3_hex_socket_af_mm; DIN 933 drops in tool-free, DIN 912/7985 locks w/ 1 drop CA).
  - MED-1 (MOD1A-DFM): Replaced 81.5° Mod1A flex groove overhang with a 45.0° support-free upper ramp.
  - MED-3 (PCB-RAILS): Centered BOTH LM2577 and Bakelite perfboard rail slots symmetrically (+0.20 mm/side).
  - MED-4 (REPRODUCIBLE EXPORT): Added scripts/export_print_stls.py -> cad/print_stls_rev19/ + PRINT_GUIDE_BAMBU_A1.md.
  - LOW-1 (SK23-SLEEVE): Thickened SK23 lever extension sleeve stem OD Ø 4.80 -> Ø 5.00 mm (1.25 mm wall!).
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ConceptParams:
    # ------------------------------------------------------------------
    # Global / Rugged FDM Black PETG Structural Rules & ACTIVE Print Tolerances (Bambu Lab A1 PETG!)
    # ------------------------------------------------------------------
    canopy_wall_mm: float = 3.2

    # ALL Bambu Lab A1 Black PETG printing tolerances ENABLED (Rev 18 Print-Ready!)
    tol_reflecta_bore_dia_mm: float = 0.25      # Ø 42.50 mm bore for Ø 42.25 mm Reflecta barrel
    tol_sliding_tube_dia_mm: float = 0.30       # Ø 54.30 mm bore for Ø 54.00 mm Mod1B sliding barrel
    tol_condenser_od_dia_mm: float = 0.35       # Ø 38.25 mm radial glass relief (clamped axially by bevels!)
    tol_cartridge_slot_side_mm: float = 0.25    # +0.25 mm/side on Mod2 drop-in cartridge bay & labyrinth
    tol_sk23_pocket_dia_mm: float = 0.35        # Ø 37.40 mm easy drop-in during Pause-at-Layer for Ø 37.05 SK23!
    tol_sk23_thick_mm: float = 0.20             # 7.20 mm pocket height so nozzle never clips steel SK23 rim!
    tol_sk23_pin_dia_mm: float = 0.22           # Ø 2.50 mm slip-on socket for Ø 2.28 mm SK23 lever pin!
    tol_pl_ring_radial_mm: float = 0.25         # +0.25 mm/side smooth rotation on Cinema PL ring & Mod3A spigot!
    tol_pl_ring_axial_mm: float = 0.20          # +0.20 mm axial running clearance on PL ring hooks & lugs!
    tol_front_bayonet_radial_mm: float = 0.25   # +0.25 mm/side radial clearance on Mod2 <-> Mod1A/1C front bayonet!
    tol_front_bayonet_axial_mm: float = 0.25    # +0.25 mm axial groove clearance on Mod2 <-> Mod1A/1C front bayonet!
    tol_npfz100_chute_total_mm: float = 0.40    # +0.40 mm total (+0.20 mm/wall) smooth vertical battery drop-in!
    tol_npfz100_meltin_slot_mm: float = -0.04   # 0.36 mm heat-set melt-in slit for 0.40 mm brass Faston blades!
    tol_zk5kx_cutout_mm: float = 0.30           # 71.75 x 39.15 mm easy snap-in for 71.45 x 38.85 mm ZK-5KX body!
    tol_pcb_rail_side_mm: float = 0.20          # +0.20 mm/side on LM2577 & bakelite perfboard vertical slots!
    tol_heatsink_pin_dia_mm: float = 0.20       # Ø 2.60 mm sockets for Ø 2.40 mm brass heatsink pins!
    tol_m3_insert_undersize_mm: float = -0.35   # Ø 4.15 mm PETG heat-set pilot for Ø 4.50 mm knurled M3 inserts!
    tol_gobo_disc_dia_mm: float = 0.30          # Ø 34.30 mm pocket for Ø 34.00 mm flat gobo discs
    tol_gobo_disc_thick_mm: float = 0.25        # +0.25 mm axial bayonet groove clearance on Cartridge B
    tol_gobo_ring_radial_mm: float = 0.25       # +0.25 mm/side radial clearance on Cartridge B bayonet ring

    # Condenser zero-rattle axial clamp take-up gap (outer M3 flange sits 0.80 mm behind seat shoulder!)
    condenser_clamp_takeup_gap_mm: float = 0.80

    # ------------------------------------------------------------------
    # Module 2: Flush Circular Drop-In Iris/Gobo Hub, REAL SK23 & REAL Condenser
    # ------------------------------------------------------------------
    # [VERIFIED REAL] SK23 All-Metal Iris (caliper + 2-photo Open/Closed + 1.80/5.20 mm blade plane 2026-12-22!)
    sk23_od_mm: float = 37.05
    sk23_thickness_mm: float = 7.0        # X = -3.50 .. +3.50 mm (shallow 1.80 mm face rearward toward condenser!)
    sk23_blade_from_shallow_mm: float = 1.80  # Blades at X = -1.70 mm (deep 5.20 mm lever side forward!)
    sk23_lever_x_mm: float = 1.50         # Lever pin on deep forward side (2.0 mm inside +3.50 face, 3.2 mm ahead of blades)
    sk23_max_aperture_mm: float = 23.51
    sk23_demo_aperture_mm: float = 15.0
    sk23_lever_dia_mm: float = 2.28       # Removable threaded steel pin!
    sk23_lever_overhang_mm: float = 7.84  # Pin tip at R = 26.37 mm -> slip-on Ø 4.8 mm printed extension sleeve!
    sk23_slot_half_deg: float = 52.0      # 104° curved arc slot (clears 85.3° / ±42.65° sweep + Ø4.8 stem + margin!)

    # Flush curved circular drop-in labyrinth cartridge bay (X = -5.20 .. +6.00 = 11.2 mm thick, +Y entry)
    cart_x_rear_mm: float = -5.2          # Flush -X print-bed face (1.70 mm solid rear wall behind SK23 -3.50!)
    cart_x_front_mm: float = 6.0          # 1.70 mm solid front wall ahead of +4.30 lever slot (+4.0 mm Mod2 front wall!)
    cart_z_half_mm: float = 28.0          # Accommodates full 104° lever sweep arc flush on R = 34.0 mm barrel!
    cart_y_far_mm: float = -22.5
    cart_labyrinth_step_mm: float = 1.6   # Outer labyrinth Z = +/-29.6 mm (clears tripod pad cleanly!)

    # Reusable Drop-In Gobo Holder (Cartridge B): Ø 34.0 x 1.00 mm swappable discs parfocal w/ SK23 blades (X = -1.70 mm!)
    gobo_disc_od_mm: float = 34.00        # Flat Ø 34.0 x 1.00 mm disc (~0.6 g PETG, 360° rotatable, Ø 24.0 mm active!)
    gobo_disc_thick_mm: float = 1.00      # Seated X = -2.20 .. -1.20 mm -> center at X = -1.70 mm (0.00 mm match to SK23!)
    gobo_active_dia_mm: float = 24.00     # Standardized Ø 24.0 mm optical gobo aperture
    gobo_ring_id_mm: float = 28.00        # +1.64 mm radial clearance outside Ø 24.0 mm optical cone at full-IN!
    gobo_ring_lug_od_mm: float = 38.40    # R_lug = 19.20 mm (+2.20 mm engagement, >= 3.30 mm wall to Y=-22.5!)

    # [VERIFIED REAL] Shared Ø 37.90 mm Asymmetric Biconvex Condenser (caliper + 62.93 px/mm circle-fit!)
    condenser_od_mm: float = 37.90
    condenser_clear_dia_mm: float = 34.80
    condenser_sag_rear_mm: float = 4.77   # Flatter face -> rearward toward COB (R = 40.03 mm)
    condenser_sag_front_mm: float = 7.33  # Steeper face -> forward toward SK23 (R = 28.16 mm)
    condenser_x_front_apex_mm: float = -7.00  # 1.80 mm air gap clear behind Cartridge A rear (X = -5.2 mm)!
    condenser_x_front_rim_mm: float = -14.33  # -7.00 - 7.33
    condenser_x_rear_rim_mm: float = -15.24   # -14.33 - 0.91 (rear apex at -20.01 mm!)
    condenser_retainer_x_rear_mm: float = -19.80  # 3.76 mm stack -> M3x8 flush w/ zero counterbore!

    mod2_x_front_mm: float = 10.0
    mod2_x_rear_mm: float = -30.0
    mod2_od_mm: float = 68.0
    mod2_front_spigot_od_mm: float = 59.0      # R = 29.50 mm -> 2.20 mm wall around R=27.30 inner bore!
    mod2_front_spigot_len_mm: float = 8.0      # X = 10.0 .. 18.0 mm (lugs X=15.0..18.0 w/ 45° support-free rear ramp!)
    front_bayonet_lug_od_mm: float = 63.6      # R_lug = 31.80 mm (+2.30 mm radial hook; Mod1A/1C collar R=34.50 -> 2.45 mm wall!)
    front_bayonet_collar_od_mm: float = 69.0   # R = 34.50 mm flush rear collar on Mod1A & Mod1C (tapers at 45° to barrel!)
    front_bayonet_detent_protrusion_mm: float = 0.35  # 3x tactile click-detent bumps (R=29.85, +0.10 mm drag, snaps into R=30.15 pocket!)

    # Module 1C: Tool-Free Auto Chinon 50mm f/1.9 Pentax K (PK) Quick-Swap Stub [PRE-CALIPER PROTOTYPE — verify TS02 on arrival!]
    pk_ffd_mm: float = 45.46                   # Official Pentax K Flange Focal Distance
    pk_close_focus_bias_mm: float = 0.00       # Exact 45.46 mm FFD -> full 0.45 m to infinity sharp focus!
    pk_throat_dia_mm: float = 44.80            # Lens chrome spigot OD (photo-calibrated 44.8 mm; caliper-verify!)
    pk_lug_od_mm: float = 48.60                # Real Pentax K 3-lug OD (~48.5-48.6 mm -> Ø 49.10 mm groove w/ +0.25/side!)
    pk_flange_od_mm: float = 59.00             # Outer seating ring matching Chinon Ø 55.5..59 mm mount flange
    pk_flange_plate_thick_mm: float = 1.70     # Real Pentax K body flange plate (~1.6-1.75 mm; caliper-verify!)
    pk_lug_groove_depth_mm: float = 2.40       # Clears ~2.0 mm chrome bayonet lugs cleanly behind flange plate
    tol_pk_radial_mm: float = 0.25             # +0.25 mm/side radial clearance on printed PK throat & lug groove!

    # 1/4"-20 sculpted cinema tripod hill ONLY (strictly ahead of PL ring X=-25.0 & behind cartridge X=-6.5!)
    # Flat anti-twist base pad is 14.3 x 23.0 mm centered at X = -16.2 mm.
    tripod_pad_x_center_mm: float = -16.2
    tripod_pad_z_bottom_mm: float = -42.0
    tripod_bushing_od_mm: float = 9.5
    tripod_bushing_len_mm: float = 10.0
    tripod_bore_dia_mm: float = 6.35

    flange_od_mm: float = 77.0             # Cinema PL Breech-Lock Ring OD (R=38.5 -> +1.0 mm clear of R=39.5 canopy!)
    flange_spigot_dia_mm: float = 54.4     # R=27.2 mm -> cleanly passes Ø 53.6 mm condenser retainer & M3 SHCS heads!
    flange_spigot_depth_mm: float = 4.0
    flange_bayonet_x_rear_mm: float = -36.0
    condenser_retainer_od_mm: float = 53.6     # R=26.8 -> +0.85 mm (DIN 912) / +0.60 mm (DIN 7985) radial M3 head clearance!
    condenser_retainer_bolt_r_mm: float = 23.2 # +2.00 mm solid PETG wall from Ø 4.5 pilot to Ø 37.90 mm glass bore!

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
    mod1b_collar_relief_dia_mm: float = 48.0   # Eliminates Reflecta stepped-collar uncertainty cleanly!
    mod1b_collar_relief_depth_mm: float = 3.0  # Front recess X = 112.5 .. 115.5 (3.0 mm solid wall to r=27.0 OD)
    mod1b_key_width_mm: float = 5.0
    mod1b_key_depth_mm: float = 2.0

    # ------------------------------------------------------------------
    # Module 3A (Rev 17): LOCKED 40.0mm COB Gap + Real Uncut Heatsink + 4 Brass Pin Sockets + NO Fan Shroud!
    # ------------------------------------------------------------------
    # [LOCKED 2026-12-24] Optical sweep winner: 40.0 mm COB -> condenser rear apex (-20.01 mm) -> cob_x_emit = -60.0 mm!
    # (99.0% dead-flat E/C, 100% brightest net 0.5128 @ ISO 100, f/4.0, 1/50 s; hs_x_rear = -91.2 inside -95.0 canopy!)
    cob_x_emit_mm: float = -60.0          # 39.99 mm exact air gap to condenser rear apex (-20.01 mm)
    cob_size_mm: float = 13.5
    cob_thick_mm: float = 1.7
    cob_les_dia_mm: float = 9.3           # [VERIFIED REAL] Sub-pixel measured yellow phosphor LES Ø 9.3 mm!
    mod3a_chamber_od_mm: float = 68.0

    # [VERIFIED REAL] Uncut Pentium III Slot 1 Heatsink (4 caliper ortho photos + sub-pixel metrology 2026-12-21!)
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
    hs_pin_len_x_mm: float = 15.30        # Protrudes forward from COB baseplate (X = -61.7 -> -46.4 mm, 10.40 mm solid wall to PL ring!)
    hs_pin_c2c_y_mm: float = 48.00        # 50.4 - 2.4 = 48.00 mm horizontal C2C
    hs_pin_c2c_z_mm: float = 33.90        # 36.3 - 2.4 = 33.90 mm vertical C2C

    # [VERIFIED REAL] Exact Sub-Pixel Glued COB Offset Compensation (3-photo zero-parallax convergence!)
    hs_offset_y_mm: float = 0.25
    hs_offset_z_mm: float = 1.68

    # 50 x 50 x 10 mm Axial Fan (recessed FLUSH inside 29.5 mm heatsink walls; Fan Shroud SKIPPED per user 2026-12-21!)
    fan_size_mm: float = 50.0
    fan_thick_mm: float = 10.0            # Seated on center fins (18.6..28.6 mm inside 29.5 mm walls -> 0.9 mm recessed!)
    fan_bore_dia_mm: float = 46.0

    # Sculpted 88.0 mm Wide Dorsal Canopy — SPLIT into Open-Top Tray + Removable 4xM3 Top Lid!
    canopy_width_y_mm: float = 88.0       # Y = -44.0 .. +44.0 (+0.5 mm/side so rear M3 bosses clear ZK-5KX ±35.725!)
    canopy_x_rear_mm: float = -95.0
    canopy_x_bulkhead_mm: float = -36.5
    canopy_x_front_mm: float = 32.0
    canopy_z_rear_bottom_mm: float = 35.0
    canopy_z_rear_top_mm: float = 88.0    # 4.5 mm rear lid (Z=83.5..88.0) -> true flush 3.0 mm M3 CBs + clears ZK fan (Z=83.03)!
    canopy_z_front_top_mm: float = 79.0   # Encloses ~70% of 51.6 mm NP-FZ100 (16.1 mm proud to grab!)
    canopy_belly_radius_mm: float = 39.5

    # [VERIFIED REAL] Hosyond ZK-5KX (caliper + 3 ortho photos 2026-12-16!)
    zk5kx_bezel_y_mm: float = 79.10
    zk5kx_bezel_z_mm: float = 42.70
    zk5kx_bezel_thick_x_mm: float = 2.30
    zk5kx_cutout_y_mm: float = 71.45      # 3.5 mm narrower than generic 75 mm datasheet!
    zk5kx_cutout_z_mm: float = 38.85
    zk5kx_z_center_mm: float = 63.625     # Bottom of rear body at Z=44.20 -> 6.0 mm clear above Z=38.2 floor!
    zk5kx_shell_depth_x_mm: float = 23.70 # Gray plastic body behind bezel

    # [VERIFIED REAL] Neewer/Sony NP-FZ100 — VERTICAL TOP-DROP-IN w/ Reverse-Polarity-Proof Bevels!
    batt_thick_x_mm: float = 22.70        # Along X: flat belly at -X, symmetric 45° bevels at +X
    batt_width_y_mm: float = 38.50        # Along Y (verified 38.50 +/- 0.10 mm)
    batt_height_z_mm: float = 51.60       # Caliper-verified L = 51.60 mm (Z = 43.5 .. 95.1 -> 16.1 mm proud!)
    batt_z_bot_mm: float = 43.50          # Leaves 1.40 mm solid floor below 2.60 mm embedded Faston base (Z = 40.90..43.50)!
    batt_bevel_mm: float = 6.10           # Symmetric 6.1 x 6.1 mm (45°) upper back bevels!
    batt_belly_step_x_mm: float = 5.10    # Lower belly step height from flat belly face
    batt_belly_width_y_mm: float = 30.10  # Narrow lower belly width (4.2 mm step each side)
    batt_pin_spacing_y_mm: float = 5.00   # Exact (+) to (-) center-to-center (+/-2.50 mm from centerline!)
    batt_pin_x_from_belly_mm: float = 1.40  # Gold fork center above flat belly face
    batt_slot_width_y_mm: float = 1.05    # Individual terminal slot width
    batt_slot_depth_z_mm: float = 4.90    # Total slot depth into battery bottom
    # [VERIFIED REAL] No-Trim Melt-In Faston 2.8 mm Brass Tabs (6.0 Z x 0.40 Y x 4.40 X mm, 2026-12-23!)
    batt_blade_thick_y_mm: float = 0.40   # Real Faston brass thickness (0.65 mm clear inside 1.05 mm slot!)
    batt_blade_width_x_mm: float = 4.40   # X = -12.60 .. -8.20 mm (+0.35 mm nom / +0.15 mm Phase-4 clear under 3.5 mm roof!)
    batt_blade_belly_overhang_x_mm: float = 1.25  # Relief tucked behind -X belly face (prevents Phase-4 -0.20 mm shift hit!)
    batt_blade_protrusion_z_mm: float = 3.40      # Protrudes cleanly into 4.9 mm slot (+1.5 mm top headroom!)
    batt_blade_embed_z_mm: float = 2.60           # 6.0 - 3.4 = 2.60 mm melted solidly down into PETG floor!

    # [VERIFIED REAL] Side-by-Side VERTICAL Card-Guide Boards (2026-12-23 calipers!)
    lm2577_len_x_mm: float = 43.0
    lm2577_thick_y_mm: float = 13.0
    lm2577_height_z_mm: float = 21.0

    ntc_pcb_len_x_mm: float = 30.0
    ntc_pcb_thick_y_mm: float = 20.0
    ntc_pcb_height_z_mm: float = 27.0

    # [LOCKED 2026-12-24] Unified 13x M3 x Ø 4.5 mm Mixed-Length Brass Inserts (4 bins x 20 = 80 pcs in kit!)
    # 12x pockets (6.2-7.5 mm deep) take M3x3/4/5/6 x Ø4.5 randomly; PL lock (5.6 mm deep) takes M3x3/4/5 x Ø4.5!
    # Screws: 11x M3x8 mm (+ spares), 1x M3x12 mm (PL lock), 1x M3x20 mm (focus lock) — DIN 912 Allen or DIN 7985 Phillips!
    m3_insert_od_mm: float = 4.50
    m3_insert_len_mm: float = 5.0         # Nominal CAD proxy length (pockets accept 3/4/5/6 mm randomly!)
    m3_clearance_dia_mm: float = 3.30
    m3_counterbore_dia_mm: float = 6.20   # Clears both DIN 912 Allen (5.5) & DIN 7985 Phillips (5.6-6.0)!
    m3_hex_socket_af_mm: float = 5.65     # Anti-rotation hex pocket for printable M3 thumb knobs (DIN 933 5.5 mm AF slip-fit!)
    thumb_knob_od_mm: float = 15.0        # Beefy Ø 15 x 8.5 mm M3 focus lock thumb knob!
    thumb_knob_len_mm: float = 8.5
    pl_lock_knob_od_mm: float = 12.0      # Compact Ø 12 x 7 mm M3 PL lock knob (clears Tripod -42 & Tray +35 @ +45°!)
    pl_lock_knob_len_mm: float = 7.0


P = ConceptParams()
