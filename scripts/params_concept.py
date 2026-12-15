"""
CONCEPT MOCKUP PARAMETERS (Rev 3) — Milestone 1 Mini Leko Projector (Modules 1 + 2 + 3A)

WARNING — CONCEPT MOCKUP ONLY (NOT FOR FINAL PRINTING):
  - Standard COTS hardware proxies use verified datasheet dimensions:
      * Hosyond ZK-5KX: 79 x 43 x 48 mm overall (75 x 39 mm cutout, 45 mm behind-bezel)
      * Sony NP-FZ100: 51.7 x 38.7 x 22.7 mm
      * SK23 Metal Iris: Ø 37.0 x 7.0 mm
      * Compact LM2577 Boost: 46 x 28 x 14 mm
  - ALL critical optical, lens, condenser, post-cut heatsink, and fastener dimensions
    remain unverified placeholders until physically measured in Phase 3.
  - DO NOT export final print files; docs/MEASUREMENTS.md stays strictly TBD.

Rev 3 Architecture Upgrades (per user review):
  1. Rear-flush monolithic top control deck (X = -94.0 .. -36.5 mm): ZK-5KX faces
     rearward (-X) flush with the 50 mm fan safety shroud -> zero rear lever arm,
     35 mm shorter & 41 mm narrower than Rev 2, with 10+ mm open cooling plenum +
     large vents directly behind ZK-5KX's built-in mini fan (essential for 6-8V->35V).
  2. Heatsink rotated 90 deg (horizontal fins -> 100% open +/-Y left/right exhausts)
     with a 5 mm thermal isolation tunnel between heatsink cage and top control deck.
  3. Module 1 simplified to ONE top focus-lock thumb knob + sleek recessed M3 Allen
     pinch clamp on the Reflecta barrel (no confusing second front thumb knob).
  4. Light-tight stepped-labyrinth swappable cartridge bay in Module 2 at exact X = 0.0:
     hot-swap between the SK23 metal iris cartridge and 3D-printed gobo cartridges at
     the exact same focal plane with zero axial stackup penalty.

Coordinate System (Assembled Projector View):
  +X : Forward optical axis (toward projection target / Reflecta front glass)
  -X : Rearward optical axis (all controls, battery slot & fan shroud flush at X = -94.0)
  +Z : Up (monolithic rear-flush control deck above 5 mm thermal tunnel)
  -Z : Down (1/4"-20 tripod mount pad only)
  +Y : Right side (light-tight cartridge entry slot & SK23 iris lever)
  -Y : Left side (captive M3 bayonet lock & horizontal heatsink exhaust)
  X = 0.0 : Focal-plane datum (shared by SK23 iris cartridge AND 3D-printed gobo cartridge)
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ConceptParams:
    # ------------------------------------------------------------------
    # Global / Rugged FDM Black PETG Structural Rules
    # ------------------------------------------------------------------
    min_wall_mm: float = 2.0
    structural_wall_mm: float = 3.2
    deck_wall_mm: float = 3.2

    # ------------------------------------------------------------------
    # Module 2: Light-Tight Swappable Iris/Gobo Cartridge Hub, Condenser & Bayonet
    # ------------------------------------------------------------------
    # SK23 metal iris (verified nominal datasheet: Ø 37.0 x 7.0 mm; caliper TBD)
    sk23_od_mm: float = 37.0
    sk23_thickness_mm: float = 7.0        # X = -3.5 .. +3.5 mm (blade plane at X = 0.0)
    sk23_max_aperture_mm: float = 23.0
    sk23_demo_aperture_mm: float = 15.0
    sk23_lever_dia_mm: float = 3.5
    sk23_lever_protrusion_mm: float = 18.0

    # Light-tight stepped-labyrinth cartridge bay (centered at X = 0.0, slides in from +Y)
    cart_x_half_mm: float = 4.2           # Cartridge body thickness 8.4 mm (X = -4.2..+4.2)
    cart_z_half_mm: float = 21.5          # Cartridge body height 43.0 mm (Z = -21.5..+21.5)
    cart_y_far_mm: float = -22.5          # Far-side seating face inside Module 2
    cart_y_face_mm: float = 32.0          # Flat +Y receiver sealing face on Module 2
    cart_labyrinth_step_mm: float = 2.0   # Stepped tongue-and-groove light-trap depth

    # Shared Ø 37.5 mm asymmetric biconvex condenser (exact thickness & focal length TBD!)
    condenser_od_mm: float = 37.5
    condenser_clear_dia_mm: float = 35.0
    condenser_edge_thick_mm: float = 3.2
    condenser_x_rear_rim_mm: float = -12.4
    condenser_x_front_rim_mm: float = -9.2   # front apex at -5.6 (1.4 mm clear behind cart X=-4.2!)
    condenser_retainer_x_rear_mm: float = -17.8

    # Module 2 housing envelope
    mod2_x_front_mm: float = 10.0
    mod2_x_rear_mm: float = -30.0
    mod2_od_mm: float = 68.0
    mod2_front_spigot_od_mm: float = 58.0
    mod2_front_spigot_len_mm: float = 5.0

    # 1/4"-20 tripod base pad ONLY (no Arca-Swiss rail)
    tripod_pad_width_y_mm: float = 44.0
    tripod_pad_len_x_mm: float = 42.0
    tripod_pad_x_center_mm: float = -15.0  # X = -36.0 .. +6.0 (flush w/ bayonet rear)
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
    # Module 1: Front Sliding Optical Tube + Reflecta 90 mm f/2.8 MC (ALL TBD on bench)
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
    mod1b_x_front_mm: float = 108.0
    mod1b_bore_mm: float = 42.5
    mod1b_lens_clamp_len_mm: float = 16.0
    mod1b_key_width_mm: float = 5.0
    mod1b_key_depth_mm: float = 2.0

    # ------------------------------------------------------------------
    # Module 3A: Compact Rear-Flush COB Head + Horizontal Fins + Monolithic Top Control Deck
    # ------------------------------------------------------------------
    cob_x_emit_mm: float = -46.0           # COB->condenser distance strictly TBD on bench!
    cob_size_mm: float = 13.5
    cob_thick_mm: float = 1.7
    cob_les_dia_mm: float = 10.5
    mod3a_chamber_od_mm: float = 68.0

    # Cut Pentium III heatsink (nominal ~50 x 50 x 25 mm; caliper TBD) — HORIZONTAL FINS (+/-Y OPEN!)
    hs_width_y_mm: float = 50.0
    hs_height_z_mm: float = 50.0
    hs_depth_x_mm: float = 25.0            # X = -72.7 .. -47.7
    hs_base_thick_mm: float = 6.0
    hs_fin_count: int = 11                 # horizontal fins -> 100% open left (-Y) & right (+Y) exits!
    hs_fin_thick_mm: float = 1.6
    hs_air_gap_mm: float = 1.8             # air gap between heatsink top/bottom & PETG cage plates

    fan_size_mm: float = 50.0
    fan_thick_mm: float = 10.0             # X = -82.7 .. -72.7
    fan_bore_dia_mm: float = 46.0

    # Integrated Rear Fan Safety Shroud — 100% FLUSH at rear plane X = -94.0 mm!
    rear_flush_x_mm: float = -94.0         # Common rear plane for fan shroud, ZK-5KX, battery & switch!
    fan_shroud_thick_mm: float = 3.5       # Grille at X = -94.0 .. -90.5 mm (7.8 mm safe duct behind fan!)
    hs_cage_z_outer_mm: float = 30.0       # Cage top/bottom plates Z = ±(26.8..30.0)

    # Monolithic Rugged Top Control Deck (above 5.0 mm thermal air-gap tunnel Z = 30..35 mm!)
    # Completely behind Module 2 bayonet (-36.0) and flush with rear fan shroud (-94.0)!
    deck_x_front_mm: float = -36.5
    deck_x_rear_mm: float = -94.0          # 57.5 mm long -> gives ZK-5KX (45 mm body) 10+ mm open fan plenum!
    deck_z_bottom_mm: float = 35.0         # 5.0 mm open thermal tunnel above heatsink cage top (+30.0)!
    deck_z_top_mm: float = 84.0            # 49.0 mm tall (fits 43 mm ZK-5KX bezel + 3.2 mm rugged walls!)
    deck_y_right_mm: float = 68.5          # Right outer edge (+Y)
    deck_y_left_mm: float = -71.5          # Left outer edge (-Y) -> total width 140.0 mm (40 mm narrower!)

    # Verified Datasheet COTS inside Top Control Deck (ALL facing rearward -X!)
    zk5kx_bezel_y_mm: float = 79.0         # Horizontal screen width along Y
    zk5kx_bezel_z_mm: float = 43.0         # Vertical height along Z
    zk5kx_cutout_y_mm: float = 75.0
    zk5kx_cutout_z_mm: float = 39.0
    zk5kx_body_depth_x_mm: float = 45.0    # X = -94.0 .. -49.0 -> 9.3 mm open plenum + open front grille for ZK fan!

    batt_len_x_mm: float = 51.7            # Official Sony NP-FZ100 (slides straight out -X!)
    batt_height_z_mm: float = 38.7
    batt_thick_y_mm: float = 22.7

    lm2577_len_x_mm: float = 46.0          # Standard compact LM2577 lying flat on lower inner shelf
    lm2577_width_y_mm: float = 26.0
    lm2577_height_z_mm: float = 13.0

    ntc_pcb_len_x_mm: float = 30.0         # Trimmed NTC+IRLZ24N protoboard on upper inner shelf
    ntc_pcb_width_y_mm: float = 24.0
    ntc_pcb_height_z_mm: float = 13.0

    switch_cutout_y_mm: float = 13.0
    switch_cutout_z_mm: float = 19.0

    # Fasteners: Brass M3 Heat-Set Inserts & Printed Thumb Knobs (caliper TBD)
    m3_insert_od_mm: float = 4.6
    m3_insert_len_mm: float = 5.0
    thumb_knob_od_mm: float = 13.0
    thumb_knob_len_mm: float = 8.0


P = ConceptParams()
