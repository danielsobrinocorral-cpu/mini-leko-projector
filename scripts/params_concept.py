"""
CONCEPT MOCKUP PARAMETERS (Rev 4) — Milestone 1 Mini Leko Projector (Modules 1 + 2 + 3A)

WARNING — CONCEPT MOCKUP ONLY (NOT FOR FINAL PRINTING):
  - Standard COTS hardware proxies use verified datasheet dimensions:
      * Hosyond ZK-5KX: 79 x 43 x 48 mm (75 x 39 mm cutout, 45 mm behind-bezel + internal fan)
      * Sony NP-FZ100: 51.7 x 38.7 x 22.7 mm
      * SK23 Metal Iris: Ø 37.0 x 7.0 mm
      * Compact LM2577 Boost: 46 x 26 x 13 mm
  - ALL critical optical, lens, condenser, post-cut heatsink, and fastener dimensions
    remain unverified placeholders until physically measured in Phase 3.
  - DO NOT export final print files; docs/MEASUREMENTS.md stays strictly TBD.

Rev 4 Industrial Design Upgrades (per user feedback):
  1. Permanent Reflecta 90 mm lens retention (Module 1B): eliminated front clamping
     ears/screws completely; sleek pure circular stepped cinema barrel + clean circular
     front retaining bezel ring (press-fit / optional adhesive permanent mount).
  2. Flush pro-telephoto circular drop-in cartridge bay (Module 2): zero rectangular
     boss sticking out of the cylinder! Both the SK23 iris cartridge and 3D-printed
     gobo cartridge have outer caps curved to the exact R = 34.0 mm barrel radius while
     preserving the 4-bounce internal tongue-and-groove light-trap labyrinth at X = 0.0.
  3. Ultra-slim 85 mm wide sculpted dorsal canopy (Module 3A): hugs the circular barrel
     with a concentric R = 39.5 mm curved belly (clears bayonet quarter-turn twist!).
     - Rear bay (X = -94..-38): rear-facing ZK-5KX flush with the 50 mm fan safety shroud
       + 11 mm dedicated open cooling plenum + large side/top/bottom grilles for ZK fan.
     - Forward dorsal bay (X = -35..+30, tapered cinema hood above barrel): side-loading
       Sony NP-FZ100 battery + stacked LM2577 & NTC/IRLZ24N PCBs + side power switch,
       isolated from ZK exhaust by a solid bulkhead -> cuts projector width from 140 mm
       down to 85 mm while balancing CoM dead-center over the 1/4"-20 tripod screw!
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ConceptParams:
    # ------------------------------------------------------------------
    # Global / Rugged FDM Black PETG Structural Rules
    # ------------------------------------------------------------------
    min_wall_mm: float = 2.0
    structural_wall_mm: float = 3.2
    canopy_wall_mm: float = 3.2

    # ------------------------------------------------------------------
    # Module 2: Flush Circular Drop-In Iris/Gobo Hub, Condenser & Bayonet
    # ------------------------------------------------------------------
    sk23_od_mm: float = 37.0
    sk23_thickness_mm: float = 7.0        # X = -3.5 .. +3.5 mm (blade plane at X = 0.0)
    sk23_max_aperture_mm: float = 23.0
    sk23_demo_aperture_mm: float = 15.0
    sk23_lever_dia_mm: float = 3.5

    # Flush curved circular drop-in labyrinth cartridge bay (centered at X = 0.0, +Y entry)
    cart_x_half_mm: float = 4.2           # Cartridge body thickness 8.4 mm (X = -4.2..+4.2)
    cart_z_half_mm: float = 21.0          # Cartridge height 42.0 mm (Z = -21.0..+21.0)
    cart_y_far_mm: float = -22.5          # Far-side seating face inside Module 2
    cart_labyrinth_step_mm: float = 2.0   # 4-bounce stepped tongue-and-groove light-trap

    # Shared Ø 37.5 mm asymmetric biconvex condenser (exact thickness & focal length TBD!)
    condenser_od_mm: float = 37.5
    condenser_clear_dia_mm: float = 35.0
    condenser_edge_thick_mm: float = 3.2
    condenser_x_rear_rim_mm: float = -12.4
    condenser_x_front_rim_mm: float = -9.2
    condenser_retainer_x_rear_mm: float = -17.8

    # Module 2 housing envelope (100% pure circular Ø 68 mm barrel!)
    mod2_x_front_mm: float = 10.0
    mod2_x_rear_mm: float = -30.0
    mod2_od_mm: float = 68.0
    mod2_front_spigot_od_mm: float = 58.0
    mod2_front_spigot_len_mm: float = 5.0

    # 1/4"-20 tripod base pad ONLY (no Arca-Swiss rail)
    tripod_pad_width_y_mm: float = 44.0
    tripod_pad_len_x_mm: float = 42.0
    tripod_pad_x_center_mm: float = -15.0  # X = -36.0 .. +6.0
    tripod_pad_z_bottom_mm: float = -42.0
    tripod_bushing_od_mm: float = 9.5
    tripod_bushing_len_mm: float = 10.0
    tripod_bore_dia_mm: float = 6.35

    # Universal hybrid rear flange (concentric spigot + 3-lug keyed bayonet + captive M3)
    flange_od_mm: float = 76.0
    flange_spigot_dia_mm: float = 52.0
    flange_spigot_depth_mm: float = 4.0
    flange_bayonet_x_rear_mm: float = -36.0

    # ------------------------------------------------------------------
    # Module 1: Sleek Push-Pull Optical Tube + Permanent Reflecta 90 mm Mount
    # ------------------------------------------------------------------
    reflecta_od_mm: float = 42.5
    reflecta_len_mm: float = 68.0
    reflecta_x_rear_mm: float = 64.0
    reflecta_front_rim_od_mm: float = 45.5
    reflecta_front_rim_len_mm: float = 7.0
    reflecta_glass_dia_mm: float = 34.0

    mod1a_x_rear_mm: float = 10.0
    mod1a_x_front_mm: float = 76.0
    mod1a_od_mm: float = 64.0
    mod1a_bore_mm: float = 54.0
    mod1a_clamp_len_mm: float = 16.0

    mod1b_x_rear_mm: float = 28.0
    mod1b_x_front_mm: float = 125.0       # sleek full-sleeve cinema barrel right up to front trim rim!
    mod1b_bore_mm: float = 42.5
    mod1b_key_width_mm: float = 5.0
    mod1b_key_depth_mm: float = 2.0

    # ------------------------------------------------------------------
    # Module 3A: Compact Rear-Flush COB Head + Sculpted 85 mm Dorsal Canopy
    # ------------------------------------------------------------------
    cob_x_emit_mm: float = -46.0          # COB->condenser distance strictly TBD on bench!
    cob_size_mm: float = 13.5
    cob_thick_mm: float = 1.7
    cob_les_dia_mm: float = 10.5
    mod3a_chamber_od_mm: float = 68.0

    # Cut Pentium III heatsink (nominal ~50 x 50 x 25 mm; caliper TBD) — HORIZONTAL FINS (+/-Y OPEN!)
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

    rear_flush_x_mm: float = -94.0        # Common rear plane for fan shroud & ZK-5KX bezel!
    fan_shroud_thick_mm: float = 3.5      # X = -94.0 .. -90.5 mm
    hs_cage_z_outer_mm: float = 30.0

    # Sculpted 85 mm Wide Dorsal Canopy (part of Module 3A — concentric R = 39.5 mm curved belly!)
    canopy_width_y_mm: float = 85.4       # Y = -42.7 .. +42.7 (slim, matches Ø 76 mm flange!)
    canopy_x_rear_mm: float = -94.0       # Flush with rear 50 mm fan shroud!
    canopy_x_bulkhead_mm: float = -36.5   # Solid thermal bulkhead separating ZK fan plenum from forward battery bay
    canopy_x_front_mm: float = 32.0       # Smoothly covers Module 2 & rear of Module 1A (36 mm clear of focus lock!)
    canopy_z_rear_bottom_mm: float = 35.0 # 5.0 mm open thermal tunnel above heatsink cage top (+30.0)
    canopy_z_rear_top_mm: float = 84.0    # 49.0 mm rear height (houses 43 mm ZK-5KX bezel)
    canopy_z_front_top_mm: float = 77.0   # Sleek 7 mm stepped cinema hood profile over forward battery/PCB bay
    canopy_belly_radius_mm: float = 39.5  # Concentric cylindrical arc clearing Ø 76 mm bayonet & Ø 68 mm hub during twist!

    # Verified Datasheet COTS inside Sculpted 85 mm Dorsal Canopy
    zk5kx_bezel_y_mm: float = 79.0
    zk5kx_bezel_z_mm: float = 43.0
    zk5kx_cutout_y_mm: float = 75.0
    zk5kx_cutout_z_mm: float = 39.0
    zk5kx_body_depth_x_mm: float = 45.0   # X = -94.0 .. -49.0 -> 11 mm open cooling plenum before bulkhead (-38.0)!

    batt_len_x_mm: float = 51.7           # Sony NP-FZ100 lying flat, side-loading from -Y!
    batt_width_y_mm: float = 38.7
    batt_height_z_mm: float = 22.7

    lm2577_len_x_mm: float = 46.0         # Compact LM2577 lying flat on forward-right lower deck
    lm2577_width_y_mm: float = 26.0
    lm2577_height_z_mm: float = 13.0

    ntc_pcb_len_x_mm: float = 30.0        # Trimmed NTC+IRLZ24N protoboard above LM2577
    ntc_pcb_width_y_mm: float = 24.0
    ntc_pcb_height_z_mm: float = 13.0

    switch_cutout_x_mm: float = 13.0      # Side-mounted red rocker switch on +Y forward canopy wall
    switch_cutout_z_mm: float = 19.0

    # Fasteners: Brass M3 Heat-Set Inserts & Printed Thumb Knobs (caliper TBD)
    m3_insert_od_mm: float = 4.6
    m3_insert_len_mm: float = 5.0
    thumb_knob_od_mm: float = 13.0
    thumb_knob_len_mm: float = 8.0


P = ConceptParams()
