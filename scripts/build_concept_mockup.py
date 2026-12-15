"""
CONCEPT MOCKUP GENERATOR — Milestone 1 Mini Leko Projector (Modules 1 + 2 + 3A)

WARNING — CONCEPT MOCKUP ONLY (PLACEHOLDER DIMENSIONS):
  Generates a full parametric 3D B-Rep concept assembly of Milestone 1
  (Modules 1, 2, and self-contained Module 3A + color-coded hardware proxies)
  for layout, proportion, airflow, and internal optical architecture review
  BEFORE Phase 3 bench measurements.
  - Do NOT export final print meshes from this mockup.
  - All real hardware dimensions remain TBD in docs/MEASUREMENTS.md.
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
    # Ear outer faces sit at Y = -8.5 and Y = +8.5; slit is Y = -1.2..+1.2
    # Brass insert sits in +Y ear: Y = +1.5..+6.5 (OD = 4.6, ID = 3.0)
    # Thumb knob cap sits flush against -Y ear: Y = -16.5..-8.5; M3 shank (R=1.50) runs Y = -8.5..+6.5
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
        # V-groove micro-ribs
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

    clamp_x_mid = P.mod1a_x_front_mm - P.mod1a_clamp_len_mm / 2.0  # 68.0
    bolt_z = r_out + 5.5

    with BuildPart() as bp:
        bp.part = body
        # Twin radial split-collar clamping ears (+Z, Y = -8.5..+8.5)
        with Locations(Pos(clamp_x_mid, 0.0, r_out + 4.0)):
            Box(P.mod1a_clamp_len_mm, 17.0, 14.0)
        # Internal anti-rotation keyway rib along bottom (-Z)
        with Locations(Pos(51.0, 0.0, -(r_bore - P.mod1b_key_depth_mm / 2.0))):
            Box(46.0, P.mod1b_key_width_mm - 0.4, P.mod1b_key_depth_mm)
        # Split-collar axial slit & circumferential stress-relief slot
        with Locations(Pos(67.25, 0.0, r_out)):
            Box(18.5, 2.4, 24.0, mode=Mode.SUBTRACT)
        with Locations(Pos(59.2, 0.0, r_out - 4.0)):
            Box(2.4, 34.0, 14.0, mode=Mode.SUBTRACT)
        # Transverse M3 clearance bore through both ears & brass insert pocket in +Y ear (Y=1.5..6.5)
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
    r_land = P.mod1a_bore_mm / 2.0      # 27.0
    r_relief = r_land - 0.35            # 26.65
    r_lens = P.reflecta_od_mm / 2.0     # 21.25
    r_front_od = 26.2

    pts = [
        (28.0, 20.8),
        (30.0, 20.8),
        (31.0, 20.1),
        (32.0, 20.8),
        # Baffle 3 at X = 34.0 (ID = 29.0 mm)
        (32.0, 16.5),
        (33.7, 14.5),
        (34.3, 14.5),
        (36.3, 16.5),
        (36.3, 20.8),
        (37.5, 20.1),
        (38.7, 20.8),
        (39.9, 20.1),
        (41.1, 20.8),
        # Baffle 4 at X = 44.5 (ID = 31.2 mm)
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
        # Baffle 5 at X = 55.5 (ID = 33.4 mm)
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

    clamp_x_mid = P.mod1b_x_front_mm - P.mod1b_lens_clamp_len_mm / 2.0  # 99.0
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
    """Module 2: Aperture hub, SK23 seat + lever arc slot, Ø 37.5 condenser rim seat, 1/4-20 pad & hybrid bayonet."""
    r_hub = P.mod2_od_mm / 2.0               # 34.0
    r_front_spigot = P.mod2_front_spigot_od_mm / 2.0  # 29.0
    r_flange = P.flange_od_mm / 2.0          # 38.0
    r_spigot_in = P.flange_spigot_dia_mm / 2.0  # 26.0
    r_sk23 = P.sk23_od_mm / 2.0              # 18.5
    r_cond = P.condenser_od_mm / 2.0         # 18.75
    r_clear = P.condenser_clear_dia_mm / 2.0 # 17.5
    r_retainer_od = 22.5

    # Internal profile seats condenser cleanly on its FRONT RIM at X = -7.9 (with clear dome recess to X = -3.0!)
    # Retainer ring clamps condenser REAR RIM at X = -11.1 (spanning X = -16.5..-11.1)
    pts = [
        (-36.0, 31.8),
        (-30.0, 31.8),
        (-30.0, r_spigot_in),
        (-26.0, r_spigot_in),
        (-26.0, r_retainer_od),
        (P.condenser_x_rear_rim_mm, r_retainer_od),   # -11.1 retainer stop plane
        (P.condenser_x_rear_rim_mm, r_cond),          # -11.1 condenser rim OD 37.5
        (P.condenser_x_front_rim_mm, r_cond),         # -7.9  condenser front rim seat!
        (P.condenser_x_front_rim_mm + 1.5, r_clear),  # conical bevel seating strictly on rim circle, clearing convex dome
        (-3.0, r_clear),                              # -3.0  clears curved front dome (apex -4.5)
        (-3.0, r_sk23),                               # -3.0  SK23 rear stop
        (3.0, r_sk23),                                # +3.0  SK23 front stop
        (3.0, 14.0),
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

    # Captive M3 bayonet lock axis: 45 deg from +Z toward -Y -> Rot(+45, 0, 0) maps +Z to (0, -0.707, +0.707)
    s45 = math.sin(math.radians(45.0))
    lock_boss_r = r_flange + 2.5

    with BuildPart() as bp:
        bp.part = hub_core

        # Wide flat 1/4"-20 tripod base pad ONLY (NO Arca-Swiss rail)
        # Keep top safely below internal optical bores (Z = -24.0 embeds cleanly into R=34 hub wall!)
        pad_z_top = -24.0
        pad_h = pad_z_top - P.tripod_pad_z_bottom_mm
        pad_z_mid = (pad_z_top + P.tripod_pad_z_bottom_mm) / 2.0
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, pad_z_mid)):
            Box(P.tripod_pad_len_x_mm, P.tripod_pad_width_y_mm, pad_h)

        # Captive M3 rear bayonet lock boss aligned strictly with Rot(+45, 0, 0)
        with Locations(Pos(-32.0, -lock_boss_r * s45, lock_boss_r * s45) * Rot(45, 0, 0)):
            Box(11.0, 12.0, 12.0)

        # 3 internal bayonet retention lips at X = -36.0..-34.0 (notches at 0°, 120°, 240°)
        with BuildPart(mode=Mode.PRIVATE) as lip_bp:
            with Locations(Pos(-35.0, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=r_flange - 0.1, height=2.0)
                Cylinder(radius=28.2, height=2.5, mode=Mode.SUBTRACT)
            for deg, span in [(120.0, 17.0), (240.0, 13.0), (0.0, 13.0)]:
                with Locations(Pos(-35.0, 0.0, 0.0) * Rot(deg, 0, 0)):
                    with Locations(Pos(0.0, 33.0, 0.0)):
                        Box(3.0, 12.0, span, mode=Mode.SUBTRACT)
        bp.part = bp.part + lip_bp.part

        # Re-clear central bores so tripod pad never intrudes
        with Locations(Pos(-18.5, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_retainer_od, height=15.0, mode=Mode.SUBTRACT)
        with Locations(Pos(-28.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_spigot_in, height=4.0, mode=Mode.SUBTRACT)
        with Locations(Pos(-33.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=28.2, height=6.5, mode=Mode.SUBTRACT)

        # Smooth 65-degree circumferential slot for SK23 iris lever (at X = -2.8..+2.8, upper-right arc)
        for deg in range(6, 68, 2):
            rad = math.radians(deg)
            sy = 27.0 * math.sin(rad)
            sz = 27.0 * math.cos(rad)
            with Locations(Pos(0.0, sy, sz) * Rot(-deg, 0, 0)):
                Box(5.6, 5.2, 18.0, mode=Mode.SUBTRACT)

        # Cut 1/4"-20 tripod bushing pocket at center of bottom flat pad
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, P.tripod_pad_z_bottom_mm + P.tripod_bushing_len_mm / 2.0)):
            Cylinder(radius=P.tripod_bushing_od_mm / 2.0, height=P.tripod_bushing_len_mm + 0.1, mode=Mode.SUBTRACT)

        # Cut captive M3 radial lock bore (aligned with Rot(+45, 0, 0), R = 31.8..46.5)
        bore_r = 39.0
        with Locations(Pos(-32.0, -bore_r * s45, bore_r * s45) * Rot(45, 0, 0)):
            Cylinder(radius=2.3, height=16.0, mode=Mode.SUBTRACT)

    hub = bp.part
    hub.label = "Mod2_Aperture_Hub_Tripod_Bayonet_PETG"
    hub.color = Color(0.14, 0.15, 0.18)

    # Condenser bolted retaining ring (X = -16.5..-11.1 mm, beveled inner lip seats on outer glass rim & clears dome!)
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

    # Captive M3 bayonet lock thumb knob (outer face at R = 46.5..54.5, shank R = 36.5..46.5 inside bore)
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

    # Brass M3 insert inside bayonet lock boss (R = 39.0..44.0, OD 4.6, ID 3.0 -> contacts boss & shank cleanly!)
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
    """Module 3A: Hybrid male bayonet, chevron COB chamber, air-gapped corner-rib heatsink cage & balanced +/-Y pods."""
    r_spigot = P.flange_spigot_dia_mm / 2.0  # 26.0
    r_cham = P.mod3a_chamber_od_mm / 2.0     # 34.0
    hs_half = P.hs_width_y_mm / 2.0          # 25.0
    y_gap = hs_half + P.hs_air_gap_mm        # 26.8
    y_rail_out = P.hs_frame_side_wall_y_mm   # 29.8

    pts = [
        (-50.0, 21.0),
        (-26.0, 21.0),
        (-26.0, r_spigot),
        (-30.0, r_spigot),
        (-30.0, 28.0),             # clears Module 2 internal lip R=28.2 by 0.2 mm
        (-36.0, 28.0),
        (-36.0, r_cham),
        (-50.0, r_cham),
    ]
    cob_shell = _revolve_x_profile(pts)

    with BuildPart() as body_bp:
        body_bp.part = cob_shell

        # 3 keyed quarter-turn bayonet lugs fused solidly into Mod3A neck & cleanly curved to R <= 31.4 (clears Mod2 R=31.8)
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

        # Integrated top/bottom chevron light-trap vent shrouds fused solidly to COB cylinder (X = -49..-37)
        for sign_z in (1.0, -1.0):
            with Locations(Pos(-43.0, 0.0, sign_z * (r_cham + 1.0))):
                Box(12.0, 32.0, 7.0)

        # Two side frame rails along Y = ±(26.8..29.8), leaving +/-Z fin exits & -X fan intake 100% OPEN!
        rail_len_x = 86.0 - 47.7
        rail_x_mid = -47.7 - rail_len_x / 2.0
        rail_thick_y = y_rail_out - y_gap
        for sign_y in (1.0, -1.0):
            with Locations(Pos(rail_x_mid, sign_y * (y_gap + rail_thick_y / 2.0), 0.0)):
                Box(rail_len_x, rail_thick_y, 54.0)
            with Locations(Pos(-49.0, sign_y * 28.0, 0.0)):
                Box(8.0, 4.0, 48.0)
            # Twin thermal-isolation standoff bridges spanning the 4.7 mm moat to the +/-Y pods (Y = ±29.8..±34.5)
            for bx in (-56.0, -78.0):
                with Locations(Pos(bx, sign_y * 32.15, 0.0)):
                    Box(10.0, 4.7, 30.0)

        # 4 AIR-GAPPED CORNER LOCATOR RIBS (1.8 mm air gap along center 42 mm of heatsink sidewalls!)
        rib_len_x = P.hs_depth_x_mm
        rib_x_mid = -47.7 - rib_len_x / 2.0
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                with Locations(Pos(rib_x_mid, sign_y * (hs_half + P.hs_air_gap_mm / 2.0), sign_z * 23.0)):
                    Box(rib_len_x, P.hs_air_gap_mm, 4.0)
                with Locations(Pos(rib_x_mid, sign_y * 24.0, sign_z * 26.2)):
                    Box(rib_len_x, 5.6, 2.4)
                with Locations(Pos(-84.35, sign_y * 23.5, sign_z * 23.5)):
                    Box(3.3, 6.6, 6.6)
                with Locations(Pos(-46.5, sign_y * 23.5, sign_z * 23.5)):
                    Box(2.4, 6.0, 6.0)

        # Cut angled chevron light-trap vent passages while keeping shroud side/end pillars solidly connected!
        for sign_z in (1.0, -1.0):
            for vx in (-45.5, -41.5):
                with Locations(Pos(vx, 0.0, sign_z * 29.0) * Rot(0, sign_z * 42.0, 0)):
                    Box(2.0, 22.0, 10.0, mode=Mode.SUBTRACT)
                with Locations(Pos(vx - 1.5, 0.0, sign_z * (r_cham + 2.8)) * Rot(0, -sign_z * 32.0, 0)):
                    Box(1.8, 22.0, 5.5, mode=Mode.SUBTRACT)

        # Strictly clear central heatsink & fan envelopes
        with Locations(Pos(-60.2, 0.0, 0.0)):
            Box(P.hs_depth_x_mm, P.hs_width_y_mm, P.hs_height_z_mm, mode=Mode.SUBTRACT)
        with Locations(Pos(-77.7, 0.0, 0.0)):
            Box(P.fan_thick_mm, P.fan_size_mm, P.fan_size_mm, mode=Mode.SUBTRACT)

    cob_body = body_bp.part
    cob_body.label = "Mod3A_Bayonet_COBChamber_HeatsinkCage_PETG"
    cob_body.color = Color(0.20, 0.22, 0.26)

    # 2. Right (+Y) Pod: Hosyond ZK-5KX snap-in bay (X = -117..-39, Y = 34.5..73.5, 4.7 mm thermal moat!)
    pod_len_x = P.pod_x_front_mm - P.pod_x_rear_mm      # 78.0
    pod_x_mid = (P.pod_x_front_mm + P.pod_x_rear_mm) / 2.0  # -78.0
    pod_depth_y = P.pod_y_outer_mm - P.pod_y_inner_mm   # 39.0
    pod_y_mid = (P.pod_y_outer_mm + P.pod_y_inner_mm) / 2.0  # 54.0
    w = P.pod_wall_mm

    with BuildPart() as rpod_bp:
        with Locations(Pos(pod_x_mid, pod_y_mid, 0.0)):
            Box(pod_len_x, pod_depth_y, P.pod_height_z_mm)
        with Locations(Pos(pod_x_mid, pod_y_mid, 0.0)):
            Box(pod_len_x - 2 * w, pod_depth_y - 2 * w, P.pod_height_z_mm - 2 * w, mode=Mode.SUBTRACT)
        # Snap-in bezel cutout on outer +Y face for ZK-5KX (71 x 39 mm)
        with Locations(Pos(pod_x_mid, P.pod_y_outer_mm - w / 2.0, 0.0)):
            Box(71.0, w + 1.0, 39.0, mode=Mode.SUBTRACT)
        # Wire pass-through slot through forward bridge into heatsink/COB cage
        with Locations(Pos(-56.0, P.pod_y_inner_mm + w / 2.0, 0.0)):
            Box(6.0, w + 1.0, 14.0, mode=Mode.SUBTRACT)
        # Top/bottom passive cooling slots
        for vx in range(-106, -48, 8):
            with Locations(Pos(vx, pod_y_mid, P.pod_height_z_mm / 2.0 - w / 2.0)):
                Box(3.5, 22.0, w + 1.0, mode=Mode.SUBTRACT)
            with Locations(Pos(vx, pod_y_mid, -P.pod_height_z_mm / 2.0 + w / 2.0)):
                Box(3.5, 22.0, w + 1.0, mode=Mode.SUBTRACT)

    rpod = rpod_bp.part
    rpod.label = "Mod3A_RightPod_ZK5KX_PETG"
    rpod.color = Color(0.24, 0.27, 0.31)

    # 3. Left (-Y) Pod: Slide-in Sony NP-FZ100 Battery Slot + Inner LM2577/NTC PCB Bay + Rear Main Power Switch
    batt_y_mid = -(P.pod_y_outer_mm - w - P.batt_thick_y_mm / 2.0)  # -59.75
    batt_x_front = -63.0  # battery spans X = -114.7..-63.0 (slides out rearward -X)
    with BuildPart() as lpod_bp:
        with Locations(Pos(pod_x_mid, -pod_y_mid, 0.0)):
            Box(pod_len_x, pod_depth_y, P.pod_height_z_mm)
        # Outer slide-in NP-FZ100 battery bay (open at rear -X = -117 back to -63)
        slot_len = P.pod_x_rear_mm - batt_x_front  # -54.0 -> abs 54.0
        with Locations(Pos((P.pod_x_rear_mm + batt_x_front) / 2.0 - 0.5, batt_y_mid, 0.0)):
            Box(abs(slot_len) + 1.0, P.batt_thick_y_mm, P.batt_height_z_mm, mode=Mode.SUBTRACT)
        # Thumb-pull finger notch on outer -Y rear edge for easy battery extraction
        with Locations(Pos(P.pod_x_rear_mm + 6.0, -P.pod_y_outer_mm + w / 2.0, 0.0)):
            Box(14.0, w + 1.0, 22.0, mode=Mode.SUBTRACT)
        # Forward wiring/spade-contact bay ahead of battery (X = -60.5..-41.4)
        with Locations(Pos(-51.0, batt_y_mid, 0.0)):
            Box(19.0, P.batt_thick_y_mm, P.pod_height_z_mm - 2 * w, mode=Mode.SUBTRACT)
        # Inner electronics bay for LM2577 + NTC/IRLZ24N PCBs (Y = -46.0..-36.9, X = -114.6..-41.4)
        with Locations(Pos(pod_x_mid, -41.45, 0.0)):
            Box(pod_len_x - 2 * w, 9.2, P.pod_height_z_mm - 2 * w, mode=Mode.SUBTRACT)
        # Main Power Rocker Switch cutout on rear -X face of inner electronics bay (Y = -41.45)
        with Locations(Pos(P.pod_x_rear_mm + w / 2.0, -41.45, 0.0)):
            Box(w + 1.0, P.switch_cutout_y_mm, P.switch_cutout_z_mm, mode=Mode.SUBTRACT)
        # Wire pass-through slot into heatsink/fan cage
        with Locations(Pos(-56.0, -P.pod_y_inner_mm - w / 2.0, 0.0)):
            Box(6.0, w + 1.0, 14.0, mode=Mode.SUBTRACT)
        # Top trimpot adjustment & vent slots over inner PCB bay
        for vx in range(-106, -46, 10):
            with Locations(Pos(vx, -41.45, P.pod_height_z_mm / 2.0 - w / 2.0)):
                Box(4.5, 6.5, w + 1.0, mode=Mode.SUBTRACT)

    lpod = lpod_bp.part
    lpod.label = "Mod3A_LeftPod_NPFZ100_Switch_PCBs_PETG"
    lpod.color = Color(0.24, 0.27, 0.31)

    return [cob_body, rpod, lpod]


def build_hardware_proxies():
    """Color-coded visual hardware proxies (strictly non-printable reference components)."""
    proxies = []

    # 1. Reflecta Agomar 90 mm f/2.8 MC Lens Proxy (X = 64..132 mm)
    with BuildPart() as lens_bp:
        with Locations(Pos(P.reflecta_x_rear_mm + P.reflecta_len_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_od_mm / 2.0, height=P.reflecta_len_mm)
        with Locations(Pos(P.reflecta_x_rear_mm + P.reflecta_len_mm - P.reflecta_front_rim_len_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_front_rim_od_mm / 2.0, height=P.reflecta_front_rim_len_mm)
        # Front glass recess floor exactly at X = 127.80
        with Locations(Pos(130.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_glass_dia_mm / 2.0, height=4.4, mode=Mode.SUBTRACT)
    lens_body = lens_bp.part
    lens_body.label = "HW_PROXY_Reflecta_90mm_Barrel"
    lens_body.color = Color(0.35, 0.38, 0.43)
    proxies.append(lens_body)

    with BuildPart() as glass_bp:
        # Seated flush on recess floor X = 127.80..130.00 (0.0 mm gap, 0.0 overlap)
        with Locations(Pos(128.9, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_glass_dia_mm / 2.0, height=2.2)
    lens_glass = glass_bp.part
    lens_glass.label = "HW_PROXY_Reflecta_Front_Glass"
    lens_glass.color = Color(0.35, 0.78, 0.92)
    proxies.append(lens_glass)

    # 2. SK23 All-Metal Mechanical Iris Proxy (X = -3..+3 mm, blade plane at X = 0.0)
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
    sk23.label = "HW_PROXY_SK23_Metal_Iris_1_5_to_23mm"
    sk23.color = Color(0.55, 0.60, 0.68)
    proxies.append(sk23)

    # 3. Shared Ø 37.5 mm Asymmetric Biconvex Condenser Proxy (exact CenterArc revolve -> 100% closed watertight B-Rep!)
    # Rear flatter face (sagitta 2.4 mm: apex X=-13.5, rim X=-11.1); Front steeper face (sagitta 3.6 mm: rim X=-7.9, apex X=-4.3)
    r_c = P.condenser_od_mm / 2.0
    sag_rear = 2.4
    sag_front = 3.6
    R_rear = (r_c * r_c + sag_rear * sag_rear) / (2.0 * sag_rear)
    R_front = (r_c * r_c + sag_front * sag_front) / (2.0 * sag_front)
    x_rear_apex = P.condenser_x_rear_rim_mm - sag_rear    # -13.5
    x_front_apex = P.condenser_x_front_rim_mm + sag_front # -4.3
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

    # 5. Cut Pentium III Heatsink Proxy (50 x 50 x 25 mm, 11 vertical fins along Z)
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

    # 6. 12.4 W COB LED Proxy (13.5 x 13.5 x 1.7 mm + yellow LES emitter)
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

    # 7. 50 x 50 x 10 mm Rear Axial Fan Proxy (single fused solid!)
    fan_x_mid = hs_x_rear - P.fan_thick_mm / 2.0
    with BuildPart() as fan_bp:
        with Locations(Pos(fan_x_mid, 0.0, 0.0)):
            Box(P.fan_thick_mm, P.fan_size_mm, P.fan_size_mm)
        with Locations(Pos(fan_x_mid, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.fan_bore_dia_mm / 2.0, height=P.fan_thick_mm + 0.5, mode=Mode.SUBTRACT)
            Cylinder(radius=11.0, height=P.fan_thick_mm - 1.0)
        # 7 blades firmly rooted inside hub (R=8..21.5) + 4 rear spider struts bridging hub to outer frame!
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

    # 8. Hosyond ZK-5KX Driver Module Proxy (Right +Y Pod, bezel flush at Y = 73.5)
    pod_x_mid = (P.pod_x_front_mm + P.pod_x_rear_mm) / 2.0  # -78.0
    with BuildPart() as zk_bp:
        with Locations(Pos(pod_x_mid, P.pod_y_outer_mm - P.zk5kx_body_depth_y_mm / 2.0, 0.0)):
            Box(71.0, P.zk5kx_body_depth_y_mm, 39.0)
        with Locations(Pos(pod_x_mid, P.pod_y_outer_mm + 1.25, 0.0)):
            Box(P.zk5kx_bezel_x_mm, 2.5, P.zk5kx_bezel_z_mm)
        with Locations(Pos(pod_x_mid - 21.0, P.pod_y_outer_mm + 7.5, -5.0) * Rot(90, 0, 0)):
            Cylinder(radius=6.0, height=10.0)
    zk_body = zk_bp.part
    zk_body.label = "HW_PROXY_ZK5KX_BuckBoost_Driver"
    zk_body.color = Color(0.11, 0.13, 0.16)
    proxies.append(zk_body)

    with BuildPart() as lcd_bp:
        with Locations(Pos(pod_x_mid + 9.0, P.pod_y_outer_mm + 2.8, 3.0)):
            Box(36.0, 0.6, 22.0)
    zk_lcd = lcd_bp.part
    zk_lcd.label = "HW_PROXY_ZK5KX_LCD_Screen"
    zk_lcd.color = Color(0.15, 0.68, 0.85)
    proxies.append(zk_lcd)

    # 9. Slide-In Sony NP-FZ100 Battery Proxy (Left -Y Pod outer bay, X = -114.7..-63.0)
    w = P.pod_wall_mm
    batt_y_mid = -(P.pod_y_outer_mm - w - P.batt_thick_y_mm / 2.0)  # -59.75
    batt_x_mid = -63.0 - P.batt_len_x_mm / 2.0  # -88.85
    with BuildPart() as batt_bp:
        with Locations(Pos(batt_x_mid, batt_y_mid, 0.0)):
            Box(P.batt_len_x_mm, P.batt_thick_y_mm, P.batt_height_z_mm)
    batt = batt_bp.part
    batt.label = "HW_PROXY_Sony_NP_FZ100_Battery"
    batt.color = Color(0.16, 0.18, 0.22)
    proxies.append(batt)

    with BuildPart() as stripe_bp:
        with Locations(Pos(-114.7 - 0.3, batt_y_mid, 8.0)):
            Box(0.6, P.batt_thick_y_mm - 2.0, 5.0)
    stripe = stripe_bp.part
    stripe.label = "HW_PROXY_NP_FZ100_Orange_Accent"
    stripe.color = Color(0.90, 0.42, 0.10)
    proxies.append(stripe)

    # 10. Main Power Rocker Switch Proxy (Rear -X face of Left Pod inner bay, X = -117..-107, Y = -41.45)
    with BuildPart() as sw_bp:
        with Locations(Pos(P.pod_x_rear_mm + 4.5, -41.45, 0.0)):
            Box(9.0, P.switch_cutout_y_mm - 0.8, P.switch_cutout_z_mm)
        with Locations(Pos(P.pod_x_rear_mm - 2.0, -41.45, 0.0)):
            Box(4.0, P.switch_cutout_y_mm + 2.0, P.switch_cutout_z_mm + 2.0)
    sw = sw_bp.part
    sw.label = "HW_PROXY_Main_Power_Rocker_Switch"
    sw.color = Color(0.80, 0.16, 0.16)
    proxies.append(sw)

    # 11. LM2577 Boost PCB & NTC/IRLZ24N Fan Controller PCB (Left -Y Pod inner bay, X = -106..-42, Y = -46.0..-36.9)
    with BuildPart() as lm_bp:
        with Locations(Pos(-86.0, -41.45, 0.0)):
            Box(P.lm2577_len_x_mm, 9.2, P.lm2577_height_z_mm)
    lm_pcb = lm_bp.part
    lm_pcb.label = "HW_PROXY_LM2577_12V_Boost_PCB"
    lm_pcb.color = Color(0.13, 0.52, 0.26)
    proxies.append(lm_pcb)

    with BuildPart() as ntc_bp:
        # Placed cleanly ahead of LM2577 (-106..-66) with 1.5 mm gap -> X = -64.5..-41.5 (23 mm)
        with Locations(Pos(-53.0, -41.45, 0.0)):
            Box(23.0, 9.2, P.ntc_pcb_height_z_mm)
    ntc_pcb = ntc_bp.part
    ntc_pcb.label = "HW_PROXY_NTC_IRLZ24N_Fan_PCB"
    ntc_pcb.color = Color(0.15, 0.38, 0.68)
    proxies.append(ntc_pcb)

    return proxies


def build_concept_assembly(exploded=False):
    """Assemble Milestone 1 concept mockup (optionally exploded along optical axis X and +/-Y)."""
    mod1a_parts = build_module_1a_outer_barrel()
    mod1b_parts = build_module_1b_sliding_tube()
    mod2_parts = build_module_2_aperture_hub()
    mod3a_parts = build_module_3a_cob_and_saddle()
    hw_proxies = build_hardware_proxies()

    if not exploded:
        all_parts = mod2_parts + mod1a_parts + mod1b_parts + mod3a_parts + hw_proxies
        return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP", children=all_parts)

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
    _shift([mod3a_parts[0]], -45, 0, 0)
    _shift([mod3a_parts[1]], -45, 22, 0)
    _shift([mod3a_parts[2]], -45, -22, 0)

    proxy_shifts = {
        "HW_PROXY_Reflecta_90mm_Barrel": (118, 0, 0),
        "HW_PROXY_Reflecta_Front_Glass": (118, 0, 0),
        "HW_PROXY_SK23_Metal_Iris_1_5_to_23mm": (16, 0, 0),
        "HW_PROXY_Condenser_37_5mm_Asym_Biconvex": (-12, 0, 0),
        "HW_PROXY_Tripod_1_4_20_Brass_Bushing": (0, 0, -14),
        "HW_PROXY_Pentium3_Cut_Heatsink_50x50x25": (-65, 0, 0),
        "HW_PROXY_COB_12_4W_Ceramic": (-58, 0, 0),
        "HW_PROXY_COB_12_4W_Phosphor_LES": (-58, 0, 0),
        "HW_PROXY_Fan_50mm_12V_RearIntake": (-88, 0, 0),
        "HW_PROXY_ZK5KX_BuckBoost_Driver": (-45, 36, 0),
        "HW_PROXY_ZK5KX_LCD_Screen": (-45, 36, 0),
        "HW_PROXY_Main_Power_Rocker_Switch": (-60, -22, 0),
        "HW_PROXY_Sony_NP_FZ100_Battery": (-72, -22, 0),
        "HW_PROXY_NP_FZ100_Orange_Accent": (-72, -22, 0),
        "HW_PROXY_LM2577_12V_Boost_PCB": (-45, -34, 0),
        "HW_PROXY_NTC_IRLZ24N_Fan_PCB": (-45, -34, 0),
    }
    for pr in hw_proxies:
        dx, dy, dz = proxy_shifts.get(pr.label, (0, 0, 0))
        _shift([pr], dx, dy, dz)

    return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_EXPLODED", children=shifted)


result = build_concept_assembly(exploded=False)
