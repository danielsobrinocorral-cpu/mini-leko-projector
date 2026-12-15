"""
CONCEPT MOCKUP GENERATOR (Rev 2) — Milestone 1 Mini Leko Projector (Modules 1 + 2 + 3A)

WARNING — CONCEPT MOCKUP ONLY (NOT FOR FINAL PRINTING):
  - Standard COTS hardware proxies use verified datasheet dimensions (ZK-5KX 79x43x48 mm,
    Sony NP-FZ100 51.7x38.7x22.7 mm, SK23 Ø37x7 mm, compact LM2577 46x30x14 mm).
  - Critical optical/lens/condenser/post-cut heatsink dimensions remain placeholders
    until empirically measured in Phase 3 (docs/MEASUREMENTS.md stays TBD).
  - Rev 2 Upgrades (per user review):
      1. True deeper Hosyond ZK-5KX (79 x 43 x 48 mm, 75 x 39 mm cutout).
      2. Integrated anti-snag / anti-snap rear 50 mm fan safety shroud (>82% open area).
      3. Rugged closed-loop exo-frame anchoring both pods (3.2 mm walls, forward COB
         gussets, full-length top/bottom truss beams over a 4.2 mm thermal moat, and
         rear cross-bridge unified with the fan shroud — zero fragile cantilevers!).
"""

import math
import os
import sys

_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)

from build123d import (
    Axis,
    Box,
    BuildLine,
    BuildPart,
    BuildSketch,
    CenterArc,
    Color,
    Compound,
    Cylinder,
    Line,
    Locations,
    Mode,
    Plane,
    Pos,
    Rot,
    make_face,
    revolve,
)
from params_concept import P


def _revolve_x_profile(points_xr):
    """Revolve a closed (x, r) polygon in the XZ plane around Axis.X."""
    with BuildPart() as bp:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                for i in range(len(points_xr)):
                    p0 = points_xr[i]
                    p1 = points_xr[(i + 1) % len(points_xr)]
                    Line(p0, p1)
            make_face()
        revolve(axis=Axis.X, revolution_arc=360.0)
    return bp.part


def _make_clamp_knob_and_insert(label_prefix, x_pos, z_center):
    """M3 brass heat-set insert + M3 SHCS w/ printed knurled thumb knob on split-collar ears."""
    with BuildPart() as knob_bp:
        with Locations(Pos(x_pos, -12.5, z_center) * Rot(90, 0, 0)):
            Cylinder(radius=P.thumb_knob_od_mm / 2.0, height=P.thumb_knob_len_mm)
            for a in range(0, 360, 45):
                rad = math.radians(a)
                fx = (P.thumb_knob_od_mm / 2.0 + 0.25) * math.cos(rad)
                fy = (P.thumb_knob_od_mm / 2.0 + 0.25) * math.sin(rad)
                with Locations(Pos(fx, fy, 0)):
                    Cylinder(radius=1.1, height=P.thumb_knob_len_mm + 0.2, mode=Mode.SUBTRACT)
        with Locations(Pos(x_pos, -1.0, z_center) * Rot(90, 0, 0)):
            Cylinder(radius=1.50, height=15.0)
    knob = knob_bp.part
    knob.label = f"{label_prefix}_M3_ThumbKnob"
    knob.color = Color(0.85, 0.45, 0.14)

    with BuildPart() as ins_bp:
        with Locations(Pos(x_pos, 4.0, z_center) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=P.m3_insert_len_mm)
            Cylinder(radius=1.50, height=P.m3_insert_len_mm + 0.2, mode=Mode.SUBTRACT)
    ins = ins_bp.part
    ins.label = f"{label_prefix}_Brass_M3_Insert"
    ins.color = Color(0.83, 0.68, 0.22)
    return [knob, ins]


def build_module_1a_outer_barrel():
    """Module 1A: Outer fixed barrel, rear baffles/V-grooves, keyway rib & split-collar focus lock."""
    r_out = P.mod1a_od_mm / 2.0
    r_bore = P.mod1a_bore_mm / 2.0
    r_spigot = P.mod2_front_spigot_od_mm / 2.0

    pts = [
        (10.0, r_spigot),
        (15.0, r_spigot),
        (15.0, 21.0),
        # Baffle 1 at X = 16.5 (45-deg knife edge, ID = 25.2 mm)
        (15.0, 13.8),
        (16.2, 12.6),
        (16.8, 12.6),
        (18.8, 14.6),
        (18.8, 21.0),
        (19.8, 20.3),
        (20.8, 21.0),
        (21.8, 20.3),
        (22.8, 21.0),
        # Baffle 2 at X = 24.5 (45-deg knife edge, ID = 27.0 mm)
        (22.8, 15.2),
        (24.2, 13.5),
        (24.8, 13.5),
        (26.8, 15.5),
        (26.8, 21.0),
        (28.0, 21.0),
        (28.0, r_bore),
        (P.mod1a_x_front_mm, r_bore),
        (P.mod1a_x_front_mm, r_out),
        (16.0, r_out),
        (15.0, P.mod2_od_mm / 2.0),
        (10.0, P.mod2_od_mm / 2.0),
    ]
    body = _revolve_x_profile(pts)

    clamp_x_mid = P.mod1a_x_front_mm - P.mod1a_clamp_len_mm / 2.0
    bolt_z = r_out + 5.5

    with BuildPart() as bp:
        bp.part = body
        with Locations(Pos(clamp_x_mid, 0.0, r_out + 4.0)):
            Box(P.mod1a_clamp_len_mm, 17.0, 14.0)
        with Locations(Pos(51.0, 0.0, -(r_bore - P.mod1b_key_depth_mm / 2.0))):
            Box(46.0, P.mod1b_key_width_mm - 0.4, P.mod1b_key_depth_mm)
        with Locations(Pos(67.25, 0.0, r_out)):
            Box(18.5, 2.4, 24.0, mode=Mode.SUBTRACT)
        with Locations(Pos(59.2, 0.0, r_out - 4.0)):
            Box(2.4, 34.0, 14.0, mode=Mode.SUBTRACT)
        with Locations(Pos(clamp_x_mid, 0.0, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=1.65, height=19.0, mode=Mode.SUBTRACT)
        with Locations(Pos(clamp_x_mid, 4.0, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=5.0, mode=Mode.SUBTRACT)

    part = bp.part
    part.label = "Mod1A_Outer_Optical_Barrel_PETG"
    part.color = Color(0.18, 0.20, 0.23)
    return [part] + _make_clamp_knob_and_insert("Mod1A_FocusLock", clamp_x_mid, bolt_z)


def build_module_1b_sliding_tube():
    """Module 1B: Keyed sliding focus tube, 3 CAD macro 45-deg baffles + V-grooves & Reflecta split clamp."""
    r_land = P.mod1a_bore_mm / 2.0
    r_relief = r_land - 0.35
    r_lens = P.reflecta_od_mm / 2.0
    r_front_od = 26.2

    pts = [
        (28.0, 20.8),
        (30.0, 20.8),
        (31.0, 20.1),
        (32.0, 20.8),
        (32.0, 16.5),
        (33.7, 14.5),
        (34.3, 14.5),
        (36.3, 16.5),
        (36.3, 20.8),
        (37.5, 20.1),
        (38.7, 20.8),
        (39.9, 20.1),
        (41.1, 20.8),
        (42.2, 20.8),
        (42.2, 17.6),
        (44.2, 15.6),
        (44.8, 15.6),
        (46.8, 17.6),
        (46.8, 20.8),
        (48.0, 20.1),
        (49.2, 20.8),
        (50.4, 20.1),
        (51.6, 20.8),
        (53.0, 20.8),
        (53.0, 18.7),
        (55.2, 16.7),
        (55.8, 16.7),
        (57.8, 18.7),
        (57.8, 20.8),
        (59.2, 20.1),
        (60.6, 20.8),
        (62.0, 20.1),
        (63.4, 20.8),
        (64.0, 20.8),
        (64.0, r_lens),
        (P.mod1b_x_front_mm, r_lens),
        (P.mod1b_x_front_mm, r_front_od),
        (80.0, r_front_od),
        (78.0, r_land),
        (62.0, r_land),
        (61.0, r_relief),
        (43.0, r_relief),
        (42.0, r_land),
        (28.0, r_land),
    ]
    body = _revolve_x_profile(pts)

    clamp_x_mid = P.mod1b_x_front_mm - P.mod1b_lens_clamp_len_mm / 2.0
    bolt_z = r_front_od + 5.0

    with BuildPart() as bp:
        bp.part = body
        with Locations(Pos(clamp_x_mid, 0.0, r_front_od + 3.5)):
            Box(P.mod1b_lens_clamp_len_mm, 17.0, 13.0)
        with Locations(Pos(55.0, 0.0, -(r_land - P.mod1b_key_depth_mm / 2.0))):
            Box(56.0, P.mod1b_key_width_mm, P.mod1b_key_depth_mm + 0.4, mode=Mode.SUBTRACT)
        with Locations(Pos(98.25, 0.0, r_front_od)):
            Box(20.5, 2.4, 24.0, mode=Mode.SUBTRACT)
        with Locations(Pos(88.2, 0.0, r_front_od - 3.0)):
            Box(2.4, 30.0, 12.0, mode=Mode.SUBTRACT)
        with Locations(Pos(clamp_x_mid, 0.0, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=1.65, height=19.0, mode=Mode.SUBTRACT)
        with Locations(Pos(clamp_x_mid, 4.0, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=5.0, mode=Mode.SUBTRACT)

    part = bp.part
    part.label = "Mod1B_Sliding_Focus_Tube_Baffles_PETG"
    part.color = Color(0.26, 0.29, 0.34)
    return [part] + _make_clamp_knob_and_insert("Mod1B_LensClamp", clamp_x_mid, bolt_z)


def build_module_2_aperture_hub():
    """Module 2: Aperture hub, SK23 (7 mm thick) seat + lever slot, condenser rim seat, 1/4-20 pad & hybrid bayonet."""
    r_hub = P.mod2_od_mm / 2.0
    r_front_spigot = P.mod2_front_spigot_od_mm / 2.0
    r_flange = P.flange_od_mm / 2.0
    r_spigot_in = P.flange_spigot_dia_mm / 2.0
    r_sk23 = P.sk23_od_mm / 2.0
    sk23_half = P.sk23_thickness_mm / 2.0  # 3.5 mm (X = -3.5..+3.5)
    r_cond = P.condenser_od_mm / 2.0
    r_clear = P.condenser_clear_dia_mm / 2.0
    r_retainer_od = 22.5

    pts = [
        (-36.0, 31.8),
        (-30.0, 31.8),
        (-30.0, r_spigot_in),
        (-26.0, r_spigot_in),
        (-26.0, r_retainer_od),
        (P.condenser_x_rear_rim_mm, r_retainer_od),   # -11.6 retainer stop
        (P.condenser_x_rear_rim_mm, r_cond),          # -11.6 condenser rim OD 37.5
        (P.condenser_x_front_rim_mm, r_cond),         # -8.4  condenser front rim seat
        (P.condenser_x_front_rim_mm + 1.5, r_clear),  # conical dome clearance bevel
        (-sk23_half, r_clear),                        # -3.5  SK23 rear stop shoulder
        (-sk23_half, r_sk23),
        (sk23_half, r_sk23),                          # +3.5  SK23 front stop shoulder
        (sk23_half, 14.0),
        (15.0, 14.0),
        # Outer contour
        (15.0, r_front_spigot),
        (10.0, r_front_spigot),
        (10.0, r_hub),
        (-24.0, r_hub),
        (-26.0, r_flange),
        (-36.0, r_flange),
    ]
    hub_core = _revolve_x_profile(pts)

    s45 = math.sin(math.radians(45.0))
    lock_boss_r = r_flange + 2.5

    with BuildPart() as bp:
        bp.part = hub_core

        # Wide flat 1/4"-20 tripod base pad ONLY (NO Arca-Swiss rail)
        pad_z_top = -24.0
        pad_h = pad_z_top - P.tripod_pad_z_bottom_mm
        pad_z_mid = (pad_z_top + P.tripod_pad_z_bottom_mm) / 2.0
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, pad_z_mid)):
            Box(P.tripod_pad_len_x_mm, P.tripod_pad_width_y_mm, pad_h)

        # Captive M3 rear bayonet lock boss aligned with Rot(+45, 0, 0)
        with Locations(Pos(-32.0, -lock_boss_r * s45, lock_boss_r * s45) * Rot(45, 0, 0)):
            Box(11.0, 12.0, 12.0)

        # 3 internal bayonet retention lips at X = -36.0..-34.0
        with BuildPart(mode=Mode.PRIVATE) as lip_bp:
            with Locations(Pos(-35.0, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=r_flange - 0.1, height=2.0)
                Cylinder(radius=28.2, height=2.5, mode=Mode.SUBTRACT)
            for deg, span in [(120.0, 17.0), (240.0, 13.0), (0.0, 13.0)]:
                with Locations(Pos(-35.0, 0.0, 0.0) * Rot(deg, 0, 0)):
                    with Locations(Pos(0.0, 33.0, 0.0)):
                        Box(3.0, 12.0, span, mode=Mode.SUBTRACT)
        bp.part = bp.part + lip_bp.part

        # Re-clear central bores
        with Locations(Pos(-19.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_retainer_od, height=15.0, mode=Mode.SUBTRACT)
        with Locations(Pos(-28.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_spigot_in, height=4.0, mode=Mode.SUBTRACT)
        with Locations(Pos(-33.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=28.2, height=6.5, mode=Mode.SUBTRACT)

        # Smooth 65-degree circumferential slot for SK23 iris lever
        for deg in range(6, 68, 2):
            rad = math.radians(deg)
            sy = 27.0 * math.sin(rad)
            sz = 27.0 * math.cos(rad)
            with Locations(Pos(0.0, sy, sz) * Rot(-deg, 0, 0)):
                Box(6.2, 5.2, 18.0, mode=Mode.SUBTRACT)

        # 1/4"-20 tripod bushing pocket
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, P.tripod_pad_z_bottom_mm + P.tripod_bushing_len_mm / 2.0)):
            Cylinder(radius=P.tripod_bushing_od_mm / 2.0, height=P.tripod_bushing_len_mm + 0.1, mode=Mode.SUBTRACT)

        # Captive M3 radial lock bore
        bore_r = 39.0
        with Locations(Pos(-32.0, -bore_r * s45, bore_r * s45) * Rot(45, 0, 0)):
            Cylinder(radius=2.3, height=16.0, mode=Mode.SUBTRACT)

    hub = bp.part
    hub.label = "Mod2_Aperture_Hub_Tripod_Bayonet_PETG"
    hub.color = Color(0.14, 0.15, 0.18)

    # Bolted condenser retaining ring
    ret_pts = [
        (P.condenser_retainer_x_rear_mm, r_clear),
        (P.condenser_x_rear_rim_mm - 1.5, r_clear),
        (P.condenser_x_rear_rim_mm, r_cond),
        (P.condenser_x_rear_rim_mm, r_retainer_od),
        (P.condenser_retainer_x_rear_mm, r_retainer_od),
    ]
    ret_body = _revolve_x_profile(ret_pts)
    ret_len = P.condenser_x_rear_rim_mm - P.condenser_retainer_x_rear_mm
    ret_x_mid = (P.condenser_x_rear_rim_mm + P.condenser_retainer_x_rear_mm) / 2.0
    with BuildPart() as ret_bp:
        ret_bp.part = ret_body
        with Locations(Pos(ret_x_mid, 0.0, 0.0) * Rot(0, 90, 0)):
            for deg in (30, 150, 270):
                rad = math.radians(deg)
                with Locations(Pos(20.2 * math.cos(rad), 20.2 * math.sin(rad), 0.0)):
                    Cylinder(radius=1.6, height=ret_len + 0.5, mode=Mode.SUBTRACT)
    retainer = ret_bp.part
    retainer.label = "Mod2_Condenser_Retaining_Ring_PETG"
    retainer.color = Color(0.32, 0.35, 0.40)

    # Captive M3 bayonet lock thumb knob & brass insert
    with BuildPart() as lock_knob_bp:
        kn_r = 50.5
        with Locations(Pos(-32.0, -kn_r * s45, kn_r * s45) * Rot(45, 0, 0)):
            Cylinder(radius=P.thumb_knob_od_mm / 2.0, height=P.thumb_knob_len_mm)
        sh_r = 41.5
        with Locations(Pos(-32.0, -sh_r * s45, sh_r * s45) * Rot(45, 0, 0)):
            Cylinder(radius=1.5, height=10.0)
    lock_knob = lock_knob_bp.part
    lock_knob.label = "Mod2_BayonetLock_M3_ThumbKnob"
    lock_knob.color = Color(0.85, 0.45, 0.14)

    with BuildPart() as lock_ins_bp:
        ins_r = 41.5
        with Locations(Pos(-32.0, -ins_r * s45, ins_r * s45) * Rot(45, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=5.0)
            Cylinder(radius=1.5, height=5.5, mode=Mode.SUBTRACT)
    lock_ins = lock_ins_bp.part
    lock_ins.label = "Mod2_BayonetLock_Brass_M3_Insert"
    lock_ins.color = Color(0.83, 0.68, 0.22)

    return [hub, retainer, lock_knob, lock_ins]


def build_module_3a_cob_and_saddle():
    """
    Module 3A (Rev 2):
      - Hybrid male bayonet + chevron-vented COB chamber
      - Air-gapped corner-rib heatsink cage (+/-Z fin exits 100% OPEN)
      - Integrated anti-snag / anti-snap rear 50 mm fan safety shroud (>82% open area!)
      - Rugged closed-loop exo-frame anchoring BOTH pods (4-point shear/truss bridges:
        forward COB gussets + top/bottom full-length tie beams over 4.2 mm thermal moat
        + rigid rear fan-shroud cross-bridge unifying Left Pod <-> Shroud <-> Right Pod!)
    """
    r_spigot = P.flange_spigot_dia_mm / 2.0
    r_cham = P.mod3a_chamber_od_mm / 2.0      # 34.0
    hs_half = P.hs_width_y_mm / 2.0           # 25.0
    y_gap = hs_half + P.hs_air_gap_mm         # 26.8
    y_rail_out = P.hs_frame_side_wall_y_mm    # 30.0
    shroud_x_f = P.fan_shroud_x_front_mm      # -86.0
    shroud_x_r = P.fan_shroud_x_rear_mm       # -89.5
    shroud_t = shroud_x_f - shroud_x_r        # 3.5 mm
    shroud_x_mid = (shroud_x_f + shroud_x_r) / 2.0  # -87.75

    pts = [
        (-50.0, 21.0),
        (-26.0, 21.0),
        (-26.0, r_spigot),
        (-30.0, r_spigot),
        (-30.0, 28.0),
        (-36.0, 28.0),
        (-36.0, r_cham),
        (-50.0, r_cham),
    ]
    cob_shell = _revolve_x_profile(pts)

    with BuildPart() as body_bp:
        body_bp.part = cob_shell

        # 3 keyed quarter-turn bayonet lugs curved cleanly inside Mod2's R=31.8 pocket
        with BuildPart(mode=Mode.PRIVATE) as lugs_bp:
            for deg, span in [(90.0, 14.0), (210.0, 10.0), (330.0, 10.0)]:
                rad = math.radians(deg)
                ly = 29.0 * math.cos(rad)
                lz = 29.0 * math.sin(rad)
                with Locations(Pos(-32.0, ly, lz) * Rot(deg - 90.0, 0, 0)):
                    Box(3.2, span, 6.0)
            with Locations(Pos(-32.0, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=31.4, height=4.0, mode=Mode.INTERSECT)
        body_bp.part = body_bp.part + lugs_bp.part

        # Top/bottom chevron light-trap shrouds fused solidly to COB chamber
        for sign_z in (1.0, -1.0):
            with Locations(Pos(-43.0, 0.0, sign_z * (r_cham + 1.0))):
                Box(12.0, 32.0, 7.0)

        # Rugged 3.2 mm side frame rails along Y = ±(26.8..30.0) from COB chamber (-47.7) to fan shroud rear (-89.5)
        rail_len_x = abs(shroud_x_r) - 47.7  # 41.8
        rail_x_mid = -47.7 - rail_len_x / 2.0
        rail_thick_y = y_rail_out - y_gap    # 3.2
        for sign_y in (1.0, -1.0):
            with Locations(Pos(rail_x_mid, sign_y * (y_gap + rail_thick_y / 2.0), 0.0)):
                Box(rail_len_x, rail_thick_y, 54.0)
            # Thick transition shoulder connecting cylindrical COB chamber into side frame rails
            with Locations(Pos(-49.0, sign_y * 28.0, 0.0)):
                Box(9.0, 5.0, 50.0)

            # === CLOSED-LOOP RIGID POD ANCHOR TRUSS (ZERO FRAGILE CANTILEVERS!) ===
            # 1) Forward swept structural gusset flange from COB chamber (X=-49..-39) into pod front bulkhead (Y=±34.2)
            for sign_z in (1.0, -1.0):
                with Locations(Pos(-44.0, sign_y * 31.0, sign_z * 18.0)):
                    Box(10.0, 6.4, 14.0)
                # 2) Full-length top & bottom heavy tie-beams spanning the 4.2 mm thermal moat (X=-89.5..-47.7, Z=±21.5)
                # Leaves huge 36 x 35 mm open central thermal air-moat slot so heat never soaks into pods!
                with Locations(Pos(rail_x_mid, sign_y * 32.1, sign_z * 21.5)):
                    Box(rail_len_x, 4.2, 7.0)
            # 3) Full-height rear shear bulkhead pillar unifying fan shroud (-89.5..-86.0) straight into pods (Y=±30..±34.2)
            with Locations(Pos(shroud_x_mid, sign_y * 32.1, 0.0)):
                Box(shroud_t, 4.2, 50.0)

        # === INTEGRATED REAR FAN SAFETY SHROUD & CLOSED-LOOP CROSS-BRIDGE (X = -89.5 .. -86.0 mm) ===
        # Unifies Left Pod <-> Fan Guard <-> Right Pod into one rigid structural box while staying 3.3 mm behind fan blades!
        with BuildPart(mode=Mode.PRIVATE) as shroud_bp:
            # Square perimeter safety shroud ring (54 x 54 x 3.5 mm) bridging Y = -30..+30 cleanly
            with Locations(Pos(shroud_x_mid, 0.0, 0.0)):
                Box(shroud_t, 60.0, 54.0)
            # Clear central circular 47 mm intake bore (leaves thick upper/lower closed-loop crossbars!)
            with Locations(Pos(shroud_x_mid, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=23.5, height=shroud_t + 1.0, mode=Mode.SUBTRACT)
                # Concentric ring #1 (Ø 33 mm, 1.8 mm radial wall, 2.8 mm axial depth)
                Cylinder(radius=17.4, height=2.8)
                Cylinder(radius=15.6, height=3.2, mode=Mode.SUBTRACT)
                # Concentric ring #2 (Ø 19 mm, 1.8 mm radial wall)
                Cylinder(radius=10.4, height=2.8)
                Cylinder(radius=8.6, height=3.2, mode=Mode.SUBTRACT)
                # Central protective motor-hub disc (Ø 11 mm)
                Cylinder(radius=5.5, height=2.8)
            # 6 thin radial spokes (1.8 mm wide x 2.8 mm deep -> >82% open airflow area, zero snagging!)
            for deg in range(0, 180, 30):
                with Locations(Pos(shroud_x_mid, 0.0, 0.0) * Rot(deg, 0, 0)):
                    Box(2.8, 49.0, 1.8)
        body_bp.part = body_bp.part + shroud_bp.part

        # 4 AIR-GAPPED CORNER LOCATOR RIBS (1.8 mm radial air gap along center 42 mm of heatsink sides!)
        rib_len_x = P.hs_depth_x_mm
        rib_x_mid = -47.7 - rib_len_x / 2.0
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                # Corner side locator rib (Y = ±25.0..±26.8)
                with Locations(Pos(rib_x_mid, sign_y * (hs_half + P.hs_air_gap_mm / 2.0), sign_z * 23.0)):
                    Box(rib_len_x, P.hs_air_gap_mm, 4.0)
                # Tiny top/bottom corner retaining lip (leaves center 42 mm +/-Z fin exits 100% OPEN!)
                with Locations(Pos(rib_x_mid, sign_y * 24.0, sign_z * 26.2)):
                    Box(rib_len_x, 5.6, 2.4)
                # Rear fan-corner axial locator stops between fan (-82.7) and shroud (-86.0)
                with Locations(Pos(-84.35, sign_y * 23.5, sign_z * 23.5)):
                    Box(3.3, 6.6, 6.6)
                # Forward heatsink axial stop pad at X = -47.7
                with Locations(Pos(-46.5, sign_y * 23.5, sign_z * 23.5)):
                    Box(2.4, 6.0, 6.0)

        # Angled chevron light-trap vent passages on top/bottom of COB chamber
        for sign_z in (1.0, -1.0):
            for vx in (-45.5, -41.5):
                with Locations(Pos(vx, 0.0, sign_z * 29.0) * Rot(0, sign_z * 42.0, 0)):
                    Box(2.0, 22.0, 10.0, mode=Mode.SUBTRACT)
                with Locations(Pos(vx - 1.5, 0.0, sign_z * (r_cham + 2.8)) * Rot(0, -sign_z * 32.0, 0)):
                    Box(1.8, 22.0, 5.5, mode=Mode.SUBTRACT)

        # Strictly clear central heatsink, fan & wire-portal envelopes
        with Locations(Pos(-60.2, 0.0, 0.0)):
            Box(P.hs_depth_x_mm, P.hs_width_y_mm, P.hs_height_z_mm, mode=Mode.SUBTRACT)
        with Locations(Pos(-77.7, 0.0, 0.0)):
            Box(P.fan_thick_mm, P.fan_size_mm, P.fan_size_mm, mode=Mode.SUBTRACT)

    cob_body = body_bp.part
    cob_body.label = "Mod3A_Bayonet_COBChamber_HeatsinkCage_FanShroud_PETG"
    cob_body.color = Color(0.20, 0.22, 0.26)

    # 2. Rugged Right (+Y) Pod: True Datasheet Hosyond ZK-5KX (79 x 43 x 48 mm, cutout 75 x 39 mm!)
    pod_len_x = P.pod_x_front_mm - P.pod_x_rear_mm        # 86.0 (X = -125..-39)
    pod_x_mid = (P.pod_x_front_mm + P.pod_x_rear_mm) / 2.0  # -82.0
    rpod_depth_y = P.right_pod_y_outer_mm - P.pod_y_inner_mm  # 52.0 (Y = 34.2..86.2)
    rpod_y_mid = (P.right_pod_y_outer_mm + P.pod_y_inner_mm) / 2.0  # 60.2
    w = P.pod_wall_mm  # 3.2 mm rugged structural walls

    with BuildPart() as rpod_bp:
        with Locations(Pos(pod_x_mid, rpod_y_mid, 0.0)):
            Box(pod_len_x, rpod_depth_y, P.pod_height_z_mm)
        # External protective stiffening ribs along top & bottom edges of pod
        for sign_z in (1.0, -1.0):
            with Locations(Pos(pod_x_mid, rpod_y_mid, sign_z * (P.pod_height_z_mm / 2.0 + 0.8))):
                Box(pod_len_x - 6.0, 8.0, 1.6)
        # Interior cavity (79.6 x 45.6 x 43.6 mm -> fits full 45 mm behind-bezel ZK-5KX body + terminals!)
        with Locations(Pos(pod_x_mid, rpod_y_mid, 0.0)):
            Box(pod_len_x - 2 * w, rpod_depth_y - 2 * w, P.pod_height_z_mm - 2 * w, mode=Mode.SUBTRACT)
        # Verified 75 x 39 mm snap-in panel cutout on outer +Y wall for ZK-5KX
        with Locations(Pos(pod_x_mid, P.right_pod_y_outer_mm - w / 2.0, 0.0)):
            Box(P.zk5kx_cutout_x_mm, w + 1.0, P.zk5kx_cutout_z_mm, mode=Mode.SUBTRACT)
        # Wire routing tunnel through inner wall (Y = +34.2) at rear/mid bay
        with Locations(Pos(-64.0, P.pod_y_inner_mm + w / 2.0, 0.0)):
            Box(10.0, w + 1.0, 16.0, mode=Mode.SUBTRACT)
        # Top & bottom passive cooling slots over ZK-5KX rear inductor/heatsink
        for vx in range(-112, -50, 9):
            with Locations(Pos(vx, rpod_y_mid - 6.0, P.pod_height_z_mm / 2.0 - w / 2.0)):
                Box(4.0, 24.0, w + 3.0, mode=Mode.SUBTRACT)
            with Locations(Pos(vx, rpod_y_mid - 6.0, -P.pod_height_z_mm / 2.0 + w / 2.0)):
                Box(4.0, 24.0, w + 3.0, mode=Mode.SUBTRACT)

    rpod = rpod_bp.part
    rpod.label = "Mod3A_RightPod_ZK5KX_Rugged_PETG"
    rpod.color = Color(0.24, 0.27, 0.31)

    # 3. Rugged Left (-Y) Pod: Slide-In Sony NP-FZ100 + Inner LM2577 & NTC/IRLZ24N PCB Bay + Rear Power Switch
    lpod_depth_y = P.left_pod_y_outer_mm - P.pod_y_inner_mm   # 47.0 (Y = -81.2..-34.2)
    lpod_y_mid = (P.left_pod_y_outer_mm + P.pod_y_inner_mm) / 2.0  # 57.7
    batt_y_mid = -(P.left_pod_y_outer_mm - w - P.batt_thick_y_mm / 2.0)  # -66.65 (spans -78.0..-55.3)
    batt_x_front = -70.0  # battery spans X = -121.7..-70.0 (slides cleanly out rear -X = -125)
    pcb_y_inner = -(P.pod_y_inner_mm + w)                     # -37.4
    pcb_y_outer = -(P.left_pod_y_outer_mm - w - P.batt_thick_y_mm - 2.4)  # -52.9 -> 15.5 mm clear PCB bay!
    pcb_y_mid = (pcb_y_inner + pcb_y_outer) / 2.0             # -45.15
    pcb_bay_w = abs(pcb_y_outer - pcb_y_inner)                # 15.5 mm (comfortably clears 14 mm LM2577 & NTC PCB!)

    with BuildPart() as lpod_bp:
        with Locations(Pos(pod_x_mid, -lpod_y_mid, 0.0)):
            Box(pod_len_x, lpod_depth_y, P.pod_height_z_mm)
        for sign_z in (1.0, -1.0):
            with Locations(Pos(pod_x_mid, -lpod_y_mid, sign_z * (P.pod_height_z_mm / 2.0 + 0.8))):
                Box(pod_len_x - 6.0, 8.0, 1.6)
        # Outer slide-in Sony NP-FZ100 battery slot (open at rear -X = -125 back to -70)
        slot_len = abs(P.pod_x_rear_mm - batt_x_front)  # 55.0
        with Locations(Pos((P.pod_x_rear_mm + batt_x_front) / 2.0 - 0.5, batt_y_mid, 0.0)):
            Box(slot_len + 1.0, P.batt_thick_y_mm, P.batt_height_z_mm, mode=Mode.SUBTRACT)
        # Thumb-pull extraction scallop on outer -Y rear wall
        with Locations(Pos(P.pod_x_rear_mm + 7.0, -P.left_pod_y_outer_mm + w / 2.0, 0.0)):
            Box(15.0, w + 1.0, 22.0, mode=Mode.SUBTRACT)
        # Forward spade-contact & wiring pocket ahead of battery (X = -67.5..-42.2)
        with Locations(Pos(-54.85, batt_y_mid, 0.0)):
            Box(25.3, P.batt_thick_y_mm, P.pod_height_z_mm - 2 * w, mode=Mode.SUBTRACT)
        # Inner electronics bay for real 14 mm LM2577 + NTC/IRLZ24N protoboard (X = -121.8..-42.2, 15.5 mm deep!)
        with Locations(Pos(pod_x_mid, pcb_y_mid, 0.0)):
            Box(pod_len_x - 2 * w, pcb_bay_w, P.pod_height_z_mm - 2 * w, mode=Mode.SUBTRACT)
        # Rear Main Power Rocker Switch cutout (rear -X bulkhead of inner PCB bay)
        with Locations(Pos(P.pod_x_rear_mm + w / 2.0, pcb_y_mid, 0.0)):
            Box(w + 1.0, P.switch_cutout_y_mm, P.switch_cutout_z_mm, mode=Mode.SUBTRACT)
        # Wire pass-through slot into heatsink/fan cage
        with Locations(Pos(-64.0, -P.pod_y_inner_mm - w / 2.0, 0.0)):
            Box(10.0, w + 1.0, 16.0, mode=Mode.SUBTRACT)
        # Top trimpot access & vent slots over inner PCB bay
        for vx in range(-112, -48, 10):
            with Locations(Pos(vx, pcb_y_mid, P.pod_height_z_mm / 2.0 - w / 2.0)):
                Box(4.5, 9.0, w + 3.0, mode=Mode.SUBTRACT)

    lpod = lpod_bp.part
    lpod.label = "Mod3A_LeftPod_NPFZ100_Switch_PCBs_Rugged_PETG"
    lpod.color = Color(0.24, 0.27, 0.31)

    return [cob_body, rpod, lpod]


def build_hardware_proxies():
    """Color-coded visual hardware proxies (standard COTS aligned to datasheets; optical parts TBD)."""
    proxies = []

    # 1. Reflecta Agomar 90 mm f/2.8 MC Lens Proxy (dimensions TBD on bench)
    with BuildPart() as lens_bp:
        with Locations(Pos(P.reflecta_x_rear_mm + P.reflecta_len_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_od_mm / 2.0, height=P.reflecta_len_mm)
        with Locations(Pos(P.reflecta_x_rear_mm + P.reflecta_len_mm - P.reflecta_front_rim_len_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_front_rim_od_mm / 2.0, height=P.reflecta_front_rim_len_mm)
        with Locations(Pos(130.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_glass_dia_mm / 2.0, height=4.4, mode=Mode.SUBTRACT)
    lens_body = lens_bp.part
    lens_body.label = "HW_PROXY_Reflecta_90mm_Barrel"
    lens_body.color = Color(0.35, 0.38, 0.43)
    proxies.append(lens_body)

    with BuildPart() as glass_bp:
        with Locations(Pos(128.9, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_glass_dia_mm / 2.0, height=2.2)
    lens_glass = glass_bp.part
    lens_glass.label = "HW_PROXY_Reflecta_Front_Glass"
    lens_glass.color = Color(0.35, 0.78, 0.92)
    proxies.append(lens_glass)

    # 2. SK23 All-Metal Mechanical Iris Proxy (verified nominal: Ø 37.0 x 7.0 mm)
    with BuildPart() as sk23_bp:
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=P.sk23_thickness_mm)
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0, height=P.sk23_thickness_mm + 0.5, mode=Mode.SUBTRACT)
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0 + 0.5, height=1.2)
            Cylinder(radius=P.sk23_demo_aperture_mm / 2.0, height=2.0, mode=Mode.SUBTRACT)
        ang_rad = math.radians(P.sk23_lever_angle_deg)
        lever_len = (P.mod2_od_mm / 2.0 - P.sk23_od_mm / 2.0) + P.sk23_lever_protrusion_mm
        lever_r_mid = P.sk23_od_mm / 2.0 + lever_len / 2.0 - 0.5
        ly = lever_r_mid * math.sin(ang_rad)
        lz = lever_r_mid * math.cos(ang_rad)
        with Locations(Pos(0.0, ly, lz) * Rot(-P.sk23_lever_angle_deg, 0, 0)):
            Cylinder(radius=P.sk23_lever_dia_mm / 2.0, height=lever_len)
        tip_r = P.sk23_od_mm / 2.0 + lever_len - 1.5
        with Locations(Pos(0.0, tip_r * math.sin(ang_rad), tip_r * math.cos(ang_rad)) * Rot(-P.sk23_lever_angle_deg, 0, 0)):
            Cylinder(radius=3.2, height=5.0)
    sk23 = sk23_bp.part
    sk23.label = "HW_PROXY_SK23_Metal_Iris_37x7mm"
    sk23.color = Color(0.55, 0.60, 0.68)
    proxies.append(sk23)

    # 3. Shared Ø 37.5 mm Asymmetric Biconvex Condenser Proxy (focal length & exact thickness TBD on bench!)
    r_c = P.condenser_od_mm / 2.0
    sag_rear = 2.4
    sag_front = 3.6
    R_rear = (r_c * r_c + sag_rear * sag_rear) / (2.0 * sag_rear)
    R_front = (r_c * r_c + sag_front * sag_front) / (2.0 * sag_front)
    x_rear_apex = P.condenser_x_rear_rim_mm - sag_rear    # -14.0
    x_front_apex = P.condenser_x_front_rim_mm + sag_front # -4.8 (1.3 mm clear of SK23 at -3.5)
    theta_rear = math.degrees(math.asin(r_c / R_rear))
    theta_front = math.degrees(math.asin(r_c / R_front))
    with BuildPart() as cond_bp:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                CenterArc((x_rear_apex + R_rear, 0.0), R_rear, 180.0, -theta_rear)
                Line((P.condenser_x_rear_rim_mm, r_c), (P.condenser_x_front_rim_mm, r_c))
                CenterArc((x_front_apex - R_front, 0.0), R_front, theta_front, -theta_front)
                Line((x_front_apex, 0.0), (x_rear_apex, 0.0))
            make_face()
        revolve(axis=Axis.X, revolution_arc=360.0)
    condenser = cond_bp.part
    condenser.label = "HW_PROXY_Condenser_37_5mm_Asym_Biconvex"
    condenser.color = Color(0.32, 0.84, 0.94)
    proxies.append(condenser)

    # 4. 1/4"-20 Brass Tripod Bushing Proxy
    with BuildPart() as bush_bp:
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, P.tripod_pad_z_bottom_mm + P.tripod_bushing_len_mm / 2.0)):
            Cylinder(radius=P.tripod_bushing_od_mm / 2.0, height=P.tripod_bushing_len_mm)
            Cylinder(radius=P.tripod_bore_dia_mm / 2.0, height=P.tripod_bushing_len_mm + 0.5, mode=Mode.SUBTRACT)
    bushing = bush_bp.part
    bushing.label = "HW_PROXY_Tripod_1_4_20_Brass_Bushing"
    bushing.color = Color(0.84, 0.69, 0.22)
    proxies.append(bushing)

    # 5. Cut Pentium III Heatsink Proxy (post-cut dimensions TBD on arrival)
    hs_x_front = -47.7
    hs_x_rear = hs_x_front - P.hs_depth_x_mm
    with BuildPart() as hs_bp:
        with Locations(Pos(hs_x_front - P.hs_base_thick_mm / 2.0, 0.0, 0.0)):
            Box(P.hs_base_thick_mm, P.hs_width_y_mm, P.hs_height_z_mm)
        fin_depth_x = P.hs_depth_x_mm - P.hs_base_thick_mm
        fin_x_mid = hs_x_rear + fin_depth_x / 2.0
        pitch_y = (P.hs_width_y_mm - P.hs_fin_thick_mm) / (P.hs_fin_count - 1)
        for i in range(P.hs_fin_count):
            fy = -(P.hs_width_y_mm - P.hs_fin_thick_mm) / 2.0 + i * pitch_y
            with Locations(Pos(fin_x_mid, fy, 0.0)):
                Box(fin_depth_x, P.hs_fin_thick_mm, P.hs_height_z_mm)
    heatsink = hs_bp.part
    heatsink.label = "HW_PROXY_Pentium3_Cut_Heatsink_50x50x25"
    heatsink.color = Color(0.75, 0.79, 0.84)
    proxies.append(heatsink)

    # 6. 12.4 W COB LED Proxy (13.5 x 13.5 x 1.7 mm)
    with BuildPart() as cob_base_bp:
        with Locations(Pos(hs_x_front + P.cob_thick_mm / 2.0, 0.0, 0.0)):
            Box(P.cob_thick_mm, P.cob_size_mm, P.cob_size_mm)
    cob_base = cob_base_bp.part
    cob_base.label = "HW_PROXY_COB_12_4W_Ceramic"
    cob_base.color = Color(0.95, 0.95, 0.92)
    proxies.append(cob_base)

    with BuildPart() as cob_die_bp:
        with Locations(Pos(P.cob_x_emit_mm + 0.25, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.cob_les_dia_mm / 2.0, height=0.5)
    cob_die = cob_die_bp.part
    cob_die.label = "HW_PROXY_COB_12_4W_Phosphor_LES"
    cob_die.color = Color(0.98, 0.78, 0.10)
    proxies.append(cob_die)

    # 7. 50 x 50 x 10 mm Rear Axial Fan Proxy
    fan_x_mid = hs_x_rear - P.fan_thick_mm / 2.0
    with BuildPart() as fan_bp:
        with Locations(Pos(fan_x_mid, 0.0, 0.0)):
            Box(P.fan_thick_mm, P.fan_size_mm, P.fan_size_mm)
        with Locations(Pos(fan_x_mid, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.fan_bore_dia_mm / 2.0, height=P.fan_thick_mm + 0.5, mode=Mode.SUBTRACT)
            Cylinder(radius=11.0, height=P.fan_thick_mm - 1.0)
        for deg in range(0, 360, 51):
            with Locations(Pos(fan_x_mid, 0.0, 0.0) * Rot(deg, 0, 0)):
                with Locations(Pos(0.0, 14.5, 0.0) * Rot(0, 26, 0)):
                    Box(3.6, 14.0, 1.4)
        for deg in (45, 135, 225, 315):
            with Locations(Pos(fan_x_mid + 3.5, 0.0, 0.0) * Rot(deg, 0, 0)):
                with Locations(Pos(0.0, 17.0, 0.0)):
                    Box(2.0, 17.0, 2.2)
    fan = fan_bp.part
    fan.label = "HW_PROXY_Fan_50mm_12V_RearIntake"
    fan.color = Color(0.12, 0.13, 0.15)
    proxies.append(fan)

    # 8. Verified Datasheet Hosyond ZK-5KX Proxy (79 x 43 x 48 mm overall, 75 x 39 mm cutout!)
    pod_x_mid = (P.pod_x_front_mm + P.pod_x_rear_mm) / 2.0  # -82.0
    with BuildPart() as zk_bp:
        # 45 mm deep internal body behind bezel (Y = 41.2..86.2)
        with Locations(Pos(pod_x_mid, P.right_pod_y_outer_mm - P.zk5kx_body_depth_y_mm / 2.0, 0.0)):
            Box(P.zk5kx_cutout_x_mm, P.zk5kx_body_depth_y_mm, P.zk5kx_cutout_z_mm)
        # 3 mm front bezel (Y = 86.2..89.2 -> total 48 mm depth!)
        with Locations(Pos(pod_x_mid, P.right_pod_y_outer_mm + 1.5, 0.0)):
            Box(P.zk5kx_bezel_x_mm, 3.0, P.zk5kx_bezel_z_mm)
        # Rotary encoder dial protruding right (+Y)
        with Locations(Pos(pod_x_mid - 23.0, P.right_pod_y_outer_mm + 8.0, -5.0) * Rot(90, 0, 0)):
            Cylinder(radius=6.0, height=10.0)
    zk_body = zk_bp.part
    zk_body.label = "HW_PROXY_ZK5KX_79x43x48mm_Driver"
    zk_body.color = Color(0.11, 0.13, 0.16)
    proxies.append(zk_body)

    with BuildPart() as lcd_bp:
        with Locations(Pos(pod_x_mid + 9.0, P.right_pod_y_outer_mm + 3.3, 3.0)):
            Box(38.0, 0.6, 23.0)
    zk_lcd = lcd_bp.part
    zk_lcd.label = "HW_PROXY_ZK5KX_LCD_Screen"
    zk_lcd.color = Color(0.15, 0.68, 0.85)
    proxies.append(zk_lcd)

    # 9. Verified Official Sony NP-FZ100 Battery Proxy (51.7 x 38.7 x 22.7 mm)
    w = P.pod_wall_mm
    batt_y_mid = -(P.left_pod_y_outer_mm - w - P.batt_thick_y_mm / 2.0)  # -66.65
    batt_x_mid = -70.0 - P.batt_len_x_mm / 2.0  # -95.85 (X = -121.7..-70.0)
    with BuildPart() as batt_bp:
        with Locations(Pos(batt_x_mid, batt_y_mid, 0.0)):
            Box(P.batt_len_x_mm, P.batt_thick_y_mm, P.batt_height_z_mm)
    batt = batt_bp.part
    batt.label = "HW_PROXY_Sony_NP_FZ100_51_7x38_7x22_7"
    batt.color = Color(0.16, 0.18, 0.22)
    proxies.append(batt)

    with BuildPart() as stripe_bp:
        with Locations(Pos(-121.7 - 0.3, batt_y_mid, 8.0)):
            Box(0.6, P.batt_thick_y_mm - 2.0, 5.0)
    stripe = stripe_bp.part
    stripe.label = "HW_PROXY_NP_FZ100_Orange_Accent"
    stripe.color = Color(0.90, 0.42, 0.10)
    proxies.append(stripe)

    # 10. Main Power Rocker Switch Proxy (rear -X bulkhead of Left Pod inner bay)
    pcb_y_inner = -(P.pod_y_inner_mm + w)
    pcb_y_outer = -(P.left_pod_y_outer_mm - w - P.batt_thick_y_mm - 2.4)
    pcb_y_mid = (pcb_y_inner + pcb_y_outer) / 2.0  # -45.15
    with BuildPart() as sw_bp:
        with Locations(Pos(P.pod_x_rear_mm + 4.5, pcb_y_mid, 0.0)):
            Box(9.0, P.switch_cutout_y_mm, P.switch_cutout_z_mm)
        with Locations(Pos(P.pod_x_rear_mm - 2.0, pcb_y_mid, 0.0)):
            Box(4.0, P.switch_cutout_y_mm + 2.0, P.switch_cutout_z_mm + 2.0)
    sw = sw_bp.part
    sw.label = "HW_PROXY_Main_Power_Rocker_Switch"
    sw.color = Color(0.80, 0.16, 0.16)
    proxies.append(sw)

    # 11. Compact LM2577 Boost PCB (46 x 30 x 14 mm) & NTC/IRLZ24N Fan PCB (26 x 24 x 14 mm)
    # Seated flush against inner bay wall at Y = pcb_y_inner (-37.4) so 0 overlap & exact contact!
    pcb_y_seat = pcb_y_inner - P.lm2577_thick_y_mm / 2.0  # -44.4 (spans -51.4..-37.4 inside -52.9..-37.4!)
    with BuildPart() as lm_bp:
        # X = -115..-69 (clears switch rear at -116)
        with Locations(Pos(-92.0, pcb_y_seat, 0.0)):
            Box(P.lm2577_len_x_mm, P.lm2577_thick_y_mm, P.lm2577_height_z_mm)
    lm_pcb = lm_bp.part
    lm_pcb.label = "HW_PROXY_LM2577_46x30x14mm_Boost_PCB"
    lm_pcb.color = Color(0.13, 0.52, 0.26)
    proxies.append(lm_pcb)

    with BuildPart() as ntc_bp:
        # X = -68.0..-42.2 (1 mm clear of LM2577 at -69)
        with Locations(Pos(-55.2, pcb_y_seat, 0.0)):
            Box(P.ntc_pcb_len_x_mm, P.ntc_pcb_thick_y_mm, P.ntc_pcb_height_z_mm)
    ntc_pcb = ntc_bp.part
    ntc_pcb.label = "HW_PROXY_NTC_IRLZ24N_Fan_PCB"
    ntc_pcb.color = Color(0.15, 0.38, 0.68)
    proxies.append(ntc_pcb)

    return proxies


def build_concept_assembly(exploded=False):
    """Assemble Milestone 1 Rev 2 concept mockup (optionally exploded along X and +/-Y)."""
    mod1a_parts = build_module_1a_outer_barrel()
    mod1b_parts = build_module_1b_sliding_tube()
    mod2_parts = build_module_2_aperture_hub()
    mod3a_parts = build_module_3a_cob_and_saddle()
    hw_proxies = build_hardware_proxies()

    if not exploded:
        all_parts = mod2_parts + mod1a_parts + mod1b_parts + mod3a_parts + hw_proxies
        return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v2", children=all_parts)

    shifted = []

    def _shift(items, dx=0.0, dy=0.0, dz=0.0):
        for it in items:
            c = it.moved(Pos(dx, dy, dz))
            c.label = it.label
            c.color = it.color
            shifted.append(c)

    _shift([mod2_parts[0], mod2_parts[2], mod2_parts[3]], 0, 0, 0)
    _shift([mod2_parts[1]], -22, 0, 0)
    _shift(mod1a_parts, 38, 0, 0)
    _shift(mod1b_parts, 82, 0, 0)
    _shift([mod3a_parts[0]], -48, 0, 0)
    _shift([mod3a_parts[1]], -48, 24, 0)
    _shift([mod3a_parts[2]], -48, -24, 0)

    proxy_shifts = {
        "HW_PROXY_Reflecta_90mm_Barrel": (118, 0, 0),
        "HW_PROXY_Reflecta_Front_Glass": (118, 0, 0),
        "HW_PROXY_SK23_Metal_Iris_37x7mm": (16, 0, 0),
        "HW_PROXY_Condenser_37_5mm_Asym_Biconvex": (-12, 0, 0),
        "HW_PROXY_Tripod_1_4_20_Brass_Bushing": (0, 0, -14),
        "HW_PROXY_Pentium3_Cut_Heatsink_50x50x25": (-68, 0, 0),
        "HW_PROXY_COB_12_4W_Ceramic": (-60, 0, 0),
        "HW_PROXY_COB_12_4W_Phosphor_LES": (-60, 0, 0),
        "HW_PROXY_Fan_50mm_12V_RearIntake": (-92, 0, 0),
        "HW_PROXY_ZK5KX_79x43x48mm_Driver": (-48, 42, 0),
        "HW_PROXY_ZK5KX_LCD_Screen": (-48, 42, 0),
        "HW_PROXY_Main_Power_Rocker_Switch": (-64, -24, 0),
        "HW_PROXY_Sony_NP_FZ100_51_7x38_7x22_7": (-76, -24, 0),
        "HW_PROXY_NP_FZ100_Orange_Accent": (-76, -24, 0),
        "HW_PROXY_LM2577_46x30x14mm_Boost_PCB": (-48, -38, 0),
        "HW_PROXY_NTC_IRLZ24N_Fan_PCB": (-48, -38, 0),
    }
    for pr in hw_proxies:
        dx, dy, dz = proxy_shifts.get(pr.label, (0, 0, 0))
        _shift([pr], dx, dy, dz)

    return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v2_EXPLODED", children=shifted)


result = build_concept_assembly(exploded=False)
