"""
CONCEPT MOCKUP PARAMETERS (Rev 2) — Milestone 1 Mini Leko Projector (Modules 1 + 2 + 3A)

WARNING — CONCEPT MOCKUP ONLY (NOT FOR FINAL PRINTING):
  Standard COTS dimensions below are aligned to published manufacturer datasheets
  (ZK-5KX, Sony NP-FZ100, SK23, compact LM2577) so proportions are realistic for
  layout/ergonomic review.
  ALL critical optical, lens, condenser, post-cut heatsink, and fastener values
  remain unverified placeholders until physically measured in Phase 3:
  - DO NOT export final print files from these values.
  - DO NOT copy these values into docs/MEASUREMENTS.md (all real readings stay TBD).

Coordinate System (Assembled Projector View):
  +X : Forward optical axis (toward projection target / Reflecta front glass)
  -X : Rearward optical axis (toward COB heatsink & shrouded 50 mm fan intake)
  +Z : Up (top heatsink fin exit & SK23 iris lever clearance)
  -Z : Down (1/4"-20 tripod mount pad & bottom heatsink fin exit)
  +Y : Right side (Hosyond ZK-5KX 79 x 43 x 48 mm pod)
  -Y : Left side (slide-in Sony NP-FZ100 + LM2577 + NTC/IRLZ24N PCB + power switch pod)
  X = 0.0 : Focal-plane datum (SK23 iris blade plane)
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ConceptParams:
    # ------------------------------------------------------------------
    # Global / Rugged FDM Black PETG Structural Rules
    # ------------------------------------------------------------------
    min_wall_mm: float = 2.0
    structural_wall_mm: float = 3.2
    flange_wall_mm: float = 3.4
    pod_wall_mm: float = 3.2              # beefed up from 2.4 -> 3.2 mm for rugged bag/handling strength

    # ------------------------------------------------------------------
    # Module 2: Aperture Hub, SK23 Iris, Ø 37.5 mm Condenser & Rear Flange
    # ------------------------------------------------------------------
    # SK23 metal iris (verified nominal datasheet: Ø 37.0 mm OD x 7.0 mm thick; caliper TBD)
    sk23_od_mm: float = 37.0
    sk23_thickness_mm: float = 7.0        # X = -3.5 .. +3.5 mm (blade plane at X = 0.0)
    sk23_max_aperture_mm: float = 23.0
    sk23_demo_aperture_mm: float = 15.0
    sk23_lever_dia_mm: float = 3.5
    sk23_lever_protrusion_mm: float = 16.0
    sk23_lever_angle_deg: float = 35.0

    # Shared Ø 37.5 mm asymmetric biconvex condenser (exact thickness/focal length TBD on bench!)
    condenser_od_mm: float = 37.5
    condenser_clear_dia_mm: float = 35.0
    condenser_edge_thick_mm: float = 3.2
    condenser_x_rear_rim_mm: float = -11.6
    condenser_x_front_rim_mm: float = -8.4
    condenser_retainer_x_rear_mm: float = -17.0

    # Module 2 housing envelope
    mod2_x_front_mm: float = 10.0
    mod2_x_rear_mm: float = -30.0
    mod2_od_mm: float = 68.0
    mod2_front_spigot_od_mm: float = 58.0
    mod2_front_spigot_len_mm: float = 5.0

    # 1/4"-20 tripod base pad ONLY (no Arca-Swiss rail)
    # Rear face stays flush at X = -36.0 so Module 3A bayonet twist clears cleanly!
    tripod_pad_width_y_mm: float = 44.0
    tripod_pad_len_x_mm: float = 42.0
    tripod_pad_x_center_mm: float = -15.0  # spans X = -36.0 .. +6.0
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
    mod1b_lens_clamp_len_mm: float = 18.0
    mod1b_key_width_mm: float = 5.0
    mod1b_key_depth_mm: float = 2.0

    # ------------------------------------------------------------------
    # Module 3A: Self-Contained 12.4 W COB Rear Module (Rigid Exo-Frame + Fan Shroud)
    # ------------------------------------------------------------------
    # COB optical chamber (COB->condenser distance strictly TBD on bench!)
    cob_x_emit_mm: float = -46.0
    cob_size_mm: float = 13.5
    cob_thick_mm: float = 1.7
    cob_les_dia_mm: float = 10.5
    mod3a_chamber_od_mm: float = 68.0

    # Cut Pentium III Slot 1 heatsink (nominal post-cut ~50 x 50 x 25 mm; caliper TBD) + 5010 fan
    hs_width_y_mm: float = 50.0
    hs_height_z_mm: float = 50.0
    hs_depth_x_mm: float = 25.0            # X = -72.7 .. -47.7
    hs_base_thick_mm: float = 6.0
    hs_fin_count: int = 11                 # vertical fins -> open +/-Z exits
    hs_fin_thick_mm: float = 1.6
    hs_air_gap_mm: float = 1.8             # radial air gap between PETG cage & heatsink faces

    fan_size_mm: float = 50.0
    fan_thick_mm: float = 10.0             # X = -82.7 .. -72.7
    fan_bore_dia_mm: float = 46.0

    # Integrated Rear Fan Safety Shroud (anti-snag / anti-snap radial-ring guard, >80% open!)
    fan_shroud_x_front_mm: float = -86.0   # 3.3 mm acoustic/blade clearance behind fan rear (-82.7)
    fan_shroud_x_rear_mm: float = -89.5    # 3.5 mm thick rugged grille & closed-loop perimeter ring
    hs_frame_side_wall_y_mm: float = 30.0  # inner 26.8, outer 30.0 (3.2 mm thick side rails)

    # Rugged Closed-Loop Side Pods (4.2 mm thermal air-moat off heatsink rails!)
    # Starts at X = -39.0 (clears Module 2 bayonet at -36.0 & radial R = 34.2 clears COB chamber R = 34.0)
    pod_x_front_mm: float = -39.0
    pod_x_rear_mm: float = -125.0          # 86 mm long (comfortably houses real 79 mm ZK-5KX + 3.2 mm walls!)
    pod_height_z_mm: float = 50.0          # Z = -25..+25 mm (matches 50 mm heatsink/fan, 17 mm above tripod plane!)
    pod_y_inner_mm: float = 34.2           # 4.2 mm thermal isolation moat outside heatsink rail (30.0)

    # Right (+Y) Pod: Verified datasheet Hosyond ZK-5KX (79 x 43 x 48 mm overall, 75 x 39 mm cutout!)
    zk5kx_bezel_x_mm: float = 79.0
    zk5kx_bezel_z_mm: float = 43.0
    zk5kx_cutout_x_mm: float = 75.0
    zk5kx_cutout_z_mm: float = 39.0
    zk5kx_body_depth_y_mm: float = 45.0    # 45 mm behind bezel + 3 mm front bezel = 48 mm total depth!
    right_pod_y_outer_mm: float = 86.2     # 52.0 mm deep pod (45.6 mm clear interior + 3.2 mm walls -> fits 45 mm body!)

    # Left (-Y) Pod: Verified Sony NP-FZ100 (51.7 x 38.7 x 22.7 mm) + Compact LM2577 (48 x 30 x 14 mm) + NTC PCB + Switch
    left_pod_y_outer_mm: float = 81.2      # 47.0 mm deep pod (outer 22.7 mm battery + 2.4 mm divider + 15.5 mm PCB bay!)
    batt_len_x_mm: float = 51.7            # Official Sony NP-FZ100 spec
    batt_height_z_mm: float = 38.7         # Official Sony NP-FZ100 spec
    batt_thick_y_mm: float = 22.7          # Official Sony NP-FZ100 spec
    lm2577_len_x_mm: float = 46.0          # Standard compact LM2577 (43-48 x 23-30 x 12-14 mm)
    lm2577_height_z_mm: float = 30.0
    lm2577_thick_y_mm: float = 14.0
    ntc_pcb_len_x_mm: float = 26.0
    ntc_pcb_height_z_mm: float = 24.0
    ntc_pcb_thick_y_mm: float = 14.0
    switch_cutout_y_mm: float = 13.0
    switch_cutout_z_mm: float = 19.0

    # Fasteners: Brass M3 Heat-Set Inserts & Printed Thumb Knobs (caliper TBD)
    m3_insert_od_mm: float = 4.6
    m3_insert_len_mm: float = 5.0
    thumb_knob_od_mm: float = 13.0
    thumb_knob_len_mm: float = 8.0


P = ConceptParams()
