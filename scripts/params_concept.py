"""
CONCEPT MOCKUP PARAMETERS — Milestone 1 Mini Leko Projector (Modules 1 + 2 + 3A)

WARNING — PLACEHOLDER DIMENSIONS ONLY:
  Every numerical value below is a reasonable nominal/placeholder estimate
  created strictly for visual layout, proportion, and mechanical architecture
  review BEFORE Phase 3 bench measurements.
  - DO NOT export final print files from these values.
  - DO NOT copy these placeholders into docs/MEASUREMENTS.md (which remains
    TBD until verified with calipers and empirical optical bench tests).

Coordinate System (Assembled Projector View):
  +X : Forward optical axis (toward projection target / Reflecta front glass)
  -X : Rearward optical axis (toward COB heatsink & 50 mm fan intake)
  +Z : Up (top heatsink fin exit & SK23 iris lever clearance)
  -Z : Down (1/4"-20 tripod mount pad & bottom heatsink fin exit)
  +Y : Right side (operator view from rear: ZK-5KX display & controls pod)
  -Y : Left side (slide-in Sony NP-FZ100 battery + LM2577/NTC PCB + power switch pod)
  X = 0.0 : Focal-plane datum (SK23 iris blade plane)
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ConceptParams:
    # ------------------------------------------------------------------
    # Global / FDM PETG Concept Rules (Nominal Placeholders)
    # ------------------------------------------------------------------
    min_wall_mm: float = 2.0
    structural_wall_mm: float = 3.0
    flange_wall_mm: float = 3.2
    nominal_clearance_mm: float = 0.25

    # ------------------------------------------------------------------
    # Module 2: Aperture Hub, SK23 Iris, Ø 37.5 mm Condenser & Rear Flange
    # ------------------------------------------------------------------
    # SK23 metal iris (centered at X = 0.0 blade plane)
    sk23_od_mm: float = 37.0
    sk23_thickness_mm: float = 6.0
    sk23_max_aperture_mm: float = 23.0
    sk23_demo_aperture_mm: float = 15.0  # shown partially closed in concept
    sk23_lever_dia_mm: float = 3.5
    sk23_lever_protrusion_mm: float = 16.0
    sk23_lever_angle_deg: float = 35.0   # offset from +Z toward +Y

    # Shared Ø 37.5 mm asymmetric biconvex condenser (behind SK23)
    # Apexes at X = -14.5 (rear flatter) .. -4.5 (front steeper); rim at X = -11.1 .. -7.9
    condenser_od_mm: float = 37.5
    condenser_clear_dia_mm: float = 35.0
    condenser_edge_thick_mm: float = 3.2
    condenser_center_thick_mm: float = 10.0
    condenser_x_rear_apex_mm: float = -14.5
    condenser_x_front_apex_mm: float = -4.5
    condenser_x_rear_rim_mm: float = -11.1
    condenser_x_front_rim_mm: float = -7.9
    condenser_retainer_x_rear_mm: float = -16.5

    # Module 2 housing envelope
    mod2_x_front_mm: float = 10.0
    mod2_x_rear_mm: float = -30.0
    mod2_od_mm: float = 68.0
    mod2_front_spigot_od_mm: float = 58.0
    mod2_front_spigot_len_mm: float = 5.0

    # 1/4"-20 tripod base pad ONLY (no Arca-Swiss rail)
    tripod_pad_width_y_mm: float = 44.0
    tripod_pad_len_x_mm: float = 42.0
    tripod_pad_x_center_mm: float = -12.0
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
    # Module 1: Front Sliding Optical Tube + Reflecta 90 mm f/2.8 MC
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
    # Module 3A: Self-Contained 12.4 W COB Rear Module
    # ------------------------------------------------------------------
    cob_x_emit_mm: float = -46.0
    cob_size_mm: float = 13.5
    cob_thick_mm: float = 1.7
    cob_les_dia_mm: float = 10.5
    mod3a_chamber_od_mm: float = 68.0

    # Cut Pentium III Slot 1 heatsink (50 x 50 x 25 mm) + 50 mm rear fan
    hs_width_y_mm: float = 50.0
    hs_height_z_mm: float = 50.0
    hs_depth_x_mm: float = 25.0            # X = -72.7..-47.7
    hs_base_thick_mm: float = 6.0
    hs_fin_count: int = 11                 # vertical fins -> open +/-Z air exits
    hs_fin_thick_mm: float = 1.6
    hs_air_gap_mm: float = 1.8             # radial air gap between PETG cage & heatsink faces

    fan_size_mm: float = 50.0
    fan_thick_mm: float = 10.0             # X = -82.7..-72.7
    fan_bore_dia_mm: float = 46.0

    hs_frame_x_rear_mm: float = -86.0
    hs_frame_side_wall_y_mm: float = 29.8  # inner 26.8, outer 29.8

    # Balanced Side Electronics & Battery Saddle Pods (4.7 mm thermal moat off heatsink rails!)
    # Starts at X = -39.0 (clears Module 2 bayonet at -36.0 & radial R = 34.5 clears COB cylinder R = 34.0)
    pod_x_front_mm: float = -39.0
    pod_x_rear_mm: float = -117.0          # 78 mm long pods
    pod_height_z_mm: float = 48.0          # Z = -24..+24 mm (18 mm above tripod base plane!)
    pod_y_inner_mm: float = 34.5           # 4.7 mm thermal air gap outside heatsink rail (29.8)
    pod_y_outer_mm: float = 73.5           # 39 mm deep pods
    pod_wall_mm: float = 2.4

    # Right (+Y) Pod Hardware: Hosyond ZK-5KX
    zk5kx_bezel_x_mm: float = 74.0
    zk5kx_bezel_z_mm: float = 42.0
    zk5kx_body_depth_y_mm: float = 34.0

    # Left (-Y) Pod Hardware: Slide-in Sony NP-FZ100 + LM2577 + NTC PCB + Main Power Switch
    batt_len_x_mm: float = 51.7
    batt_height_z_mm: float = 38.7
    batt_thick_y_mm: float = 22.7
    switch_cutout_y_mm: float = 10.0
    switch_cutout_z_mm: float = 18.0
    lm2577_len_x_mm: float = 40.0
    lm2577_height_z_mm: float = 28.0
    ntc_pcb_len_x_mm: float = 26.0
    ntc_pcb_height_z_mm: float = 24.0

    # Fasteners: Brass M3 Heat-Set Inserts & Printed Thumb Knobs
    m3_insert_od_mm: float = 4.6
    m3_insert_len_mm: float = 5.0
    thumb_knob_od_mm: float = 13.0
    thumb_knob_len_mm: float = 8.0


P = ConceptParams()
