"""
CONCEPT MOCKUP PARAMETERS (Rev 5 — 100% BUILDABLE DFA) — Milestone 1 Mini Leko Projector

WARNING — CONCEPT MOCKUP ONLY (NOT FOR FINAL PRINTING):
  - Standard COTS hardware proxies use verified datasheet dimensions:
      * Hosyond ZK-5KX: 79 x 43 x 48 mm (75 x 39 mm cutout, 45 mm behind-bezel + internal fan)
      * Sony NP-FZ100: 51.7 x 38.7 x 22.7 mm
      * SK23 Metal Iris: Ø 37.0 x 7.0 mm
      * Compact LM2577 Boost: 46 x 26 x 13 mm
  - ALL critical optical, lens, condenser, post-cut heatsink, and fastener dimensions
    remain unverified placeholders until physically measured in Phase 3.
  - DO NOT export final print files; docs/MEASUREMENTS.md stays strictly TBD.

Rev 5 Design-for-Assembly (DFA / Buildability) Upgrades:
  Being buildable, wireable, and serviceable on a real workbench is co-equal with
  being 3D-printable! Every Rev 4 "ship-in-a-bottle" trap is eliminated:
  1. Open-Top Dorsal Chassis Tray + Removable 4-Screw M3 Chamfered Top Canopy Lid
     (split at Z = +73.0 mm behind ZK bezel & Z = +69.5 mm forward): gives 100% open
     overhead access for ZK-5KX rear screw terminals, DIY NP-FZ100 spade contacts,
     vertical slide-in LM2577 + NTC PCBs, rocker switch wiring, and wire routing!
     Includes 2 top calibration holes directly over LM2577 & 3296Y trimpots.
  2. Bolt-On Rear 50 mm Fan Safety Shroud Plate (4x M3 into brass inserts): leaves
     the rear of Module 3A's heatsink cage 100% OPEN so the pre-wired COB + Cut
     Pentium III Heatsink + 50 mm Fan slide straight in from -X, then lock cleanly!
  3. Side-by-Side Vertical Slide-In PCB Card-Guide Rails (no stacked floating PCBs!):
     BOTH LM2577 and NTC/IRLZ24N PCBs drop vertically into molded rails with both
     trimpots facing UP (+Z) and full clearance for wiring and heat dissipation.
  4. Buildable Cartridge A: open-front Ø 37.0 mm drop-in pocket for the SK23 metal
     iris + snap/retaining front bezel cap (no trapped iris inside a solid block!).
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
    # Cartridge A is 1-piece print-in-place (Bambu A1 pause-at-layer to encapsulate SK23 permanently!)
    cart_x_half_mm: float = 4.2           # 8.4 mm total cartridge thickness (Rev 4 sleek profile)
    cart_z_half_mm: float = 21.0
    cart_y_far_mm: float = -22.5
    cart_labyrinth_step_mm: float = 2.0

    # Shared Ø 37.5 mm asymmetric biconvex condenser (exact thickness & focal length TBD!)
    condenser_od_mm: float = 37.5
    condenser_clear_dia_mm: float = 35.0
    condenser_edge_thick_mm: float = 3.2
    condenser_x_rear_rim_mm: float = -12.4
    condenser_x_front_rim_mm: float = -9.2   # front apex at -5.6 (1.4 mm clear behind cartridge X=-4.2!)
    condenser_retainer_x_rear_mm: float = -17.8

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
    mod1b_x_front_mm: float = 125.0
    mod1b_bore_mm: float = 42.5
    mod1b_key_width_mm: float = 5.0
    mod1b_key_depth_mm: float = 2.0

    # ------------------------------------------------------------------
    # Module 3A: 3-Piece 100% Buildable COB Head + Open-Top Dorsal Tray + Removable Lid + Bolt-On Shroud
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

    # Bolt-on Rear Fan Safety Shroud Plate (X = -94.0..-90.0 mm; bolts to open rear cage via 4x M3!)
    rear_flush_x_mm: float = -94.0
    fan_shroud_thick_mm: float = 4.0      # X = -94.0 .. -90.0 mm (separate removable plate!)
    hs_cage_z_outer_mm: float = 30.0

    # Sculpted 85.4 mm Wide Dorsal Canopy — SPLIT into Open-Top Tray + Removable M3 Top Lid!
    canopy_width_y_mm: float = 85.4       # Y = -42.7 .. +42.7
    canopy_x_rear_mm: float = -94.0
    canopy_x_bulkhead_mm: float = -36.5
    canopy_x_front_mm: float = 32.0
    canopy_z_rear_bottom_mm: float = 35.0
    canopy_z_lid_split_mm: float = 73.0   # Clean horizontal lid split plane ABOVE ZK rear bezel frame?
    # Note: ZK rear panel cutout spans Z = 40.0..79.0; rear bezel frame rises to Z = 84.0 at X = -94..-88,
    # while the removable Top Lid drops down from Z = +84.0 (rear) / +77.0 (front) right onto the open tray rim!
    canopy_z_rear_top_mm: float = 84.0
    canopy_z_front_top_mm: float = 79.0   # 79 mm forward roofline -> encloses ~70% of vertical 51.7 mm NP-FZ100 (~1/4 proud to grab!)
    canopy_belly_radius_mm: float = 39.5

    # Verified Datasheet COTS inside Buildable Open-Top Dorsal Tray
    zk5kx_bezel_y_mm: float = 79.0
    zk5kx_bezel_z_mm: float = 43.0
    zk5kx_cutout_y_mm: float = 75.0
    zk5kx_cutout_z_mm: float = 39.0
    zk5kx_body_depth_x_mm: float = 45.0   # X = -94.0 .. -49.0 -> 11 mm open fan plenum + 100% open top access w/ lid off!

    # Sony NP-FZ100 VERTICAL TOP-DROP-IN (long 51.7 mm side pointing UP +Z; pins at bottom; ~1/4 sticks out top!)
    batt_thick_x_mm: float = 22.7         # Thickness along X
    batt_width_y_mm: float = 38.7         # Width along Y
    batt_height_z_mm: float = 51.7        # Long side pointing straight UP (+Z: Z = 43.0..94.7 -> 15.7 mm proud above Z=79 lid!)

    # Side-by-side VERTICAL card-guide PCBs (NO stacked PCBs! BOTH trimpots face straight UP!)
    lm2577_len_x_mm: float = 46.0         # Vertical on edge: 46(X) x 13(Y) x 26(Z)
    lm2577_thick_y_mm: float = 13.0
    lm2577_height_z_mm: float = 26.0

    ntc_pcb_len_x_mm: float = 30.0        # Vertical on edge beside LM2577: 30(X) x 13(Y) x 24(Z)
    ntc_pcb_thick_y_mm: float = 13.0
    ntc_pcb_height_z_mm: float = 24.0

    switch_cutout_x_mm: float = 13.0      # Right-side (+Y) red power rocker switch w/ wide open wiring room
    switch_cutout_z_mm: float = 19.0

    m3_insert_od_mm: float = 4.6
    m3_insert_len_mm: float = 5.0
    thumb_knob_od_mm: float = 13.0
    thumb_knob_len_mm: float = 8.0


P = ConceptParams()
