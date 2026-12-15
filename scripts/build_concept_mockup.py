"""
CONCEPT MOCKUP GENERATOR (Rev 5 — 100% BUILDABLE DFA) — Milestone 1 Mini Leko Projector

WARNING — CONCEPT MOCKUP ONLY (NOT FOR FINAL PRINTING):
  - Standard COTS hardware proxies use verified datasheet dimensions:
      * Hosyond ZK-5KX: 79 x 43 x 48 mm (75 x 39 mm cutout, 45 mm behind-bezel + internal fan)
      * Sony NP-FZ100: 51.7 x 38.7 x 22.7 mm
      * SK23 Metal Iris: Ø 37.0 x 7.0 mm
      * Compact LM2577 Boost: 46 x 26 x 13 mm
  - Critical optical/lens/condenser/post-cut heatsink dimensions remain placeholders
    until physically measured in Phase 3 (docs/MEASUREMENTS.md stays strictly TBD).

Rev 5 Design-for-Assembly (DFA / Buildability) Architecture:
  1. Open-Top Dorsal Electronics Tray + Removable 4-Screw M3 Chamfered Top Canopy Lid:
     100% overhead bench access for ZK-5KX screw terminals, DIY NP-FZ100 spade-contact
     bulkhead soldering, side-by-side vertical slide-in LM2577 & NTC/IRLZ24N PCBs
     (both trimpots face straight UP + calibration ports in lid!), and wire routing.
  2. Open-Rear Heatsink Cage + Bolt-On 4-Screw M3 Rear Fan Safety Shroud Plate:
     Slide pre-wired COB + Cut Pentium III Heatsink + 50 mm Fan straight in from -X,
     feed wires up the open chimney into the open tray, then bolt shroud on cleanly!
  3. Buildable 2-Piece Flush Circular SK23 Cartridge (open-front drop-in pocket + front
     retaining ring) alongside the flush circular 3D-printed Window Gobo Cartridge.
  4. Permanent Reflecta 90 mm lens barrel + sleek circular front retaining bezel ring
     (only ONE focus-lock thumb knob on Module 1A).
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
    extrude,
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


def _make_focus_thumb_knob(label_prefix, x_pos, z_center):
    """Sole ergonomic M3 knurled thumb knob + brass insert on Module 1A focus lock."""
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
    """Module 1A: Outer barrel, rear baffles/V-grooves, keyway rib & SOLE top M3 focus lock."""
    r_out = P.mod1a_od_mm / 2.0
    r_bore = P.mod1a_bore_mm / 2.0
    r_spigot = P.mod2_front_spigot_od_mm / 2.0

    pts = [
        (10.0, r_spigot),
        (15.0, r_spigot),
        (15.0, 21.0),
        (15.0, 13.8),
        (16.2, 12.6),
        (16.8, 12.6),
        (18.8, 14.6),
        (18.8, 21.0),
        (19.8, 20.3),
        (20.8, 21.0),
        (21.8, 20.3),
        (22.8, 21.0),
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
    return [part] + _make_focus_thumb_knob("Mod1A_FocusLock", clamp_x_mid, bolt_z)


def build_module_1b_sliding_tube():
    """Module 1B: Sleek pure-circular cinema sliding barrel + permanent front lens bezel (ZERO front screws!)."""
    r_land = P.mod1a_bore_mm / 2.0
    r_relief = r_land - 0.35
    r_lens = P.reflecta_od_mm / 2.0
    r_sleeve = 25.0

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
        (P.mod1b_x_front_mm, r_sleeve),
        (82.0, r_sleeve),
        (79.0, r_land),
        (62.0, r_land),
        (61.0, r_relief),
        (43.0, r_relief),
        (42.0, r_land),
        (28.0, r_land),
    ]
    body = _revolve_x_profile(pts)

    with BuildPart() as bp:
        bp.part = body
        with Locations(Pos(55.0, 0.0, -(r_land - P.mod1b_key_depth_mm / 2.0))):
            Box(56.0, P.mod1b_key_width_mm, P.mod1b_key_depth_mm + 0.4, mode=Mode.SUBTRACT)

    part = bp.part
    part.label = "Mod1B_Sleek_Sliding_Tube_Baffles_PETG"
    part.color = Color(0.26, 0.29, 0.34)

    r_rim = P.reflecta_front_rim_od_mm / 2.0
    bezel_pts = [
        (125.0, r_rim),
        (132.0, r_rim),
        (132.0, 20.0),
        (133.5, 20.0),
        (133.5, 23.6),
        (132.0, r_sleeve),
        (125.0, r_sleeve),
    ]
    bezel = _revolve_x_profile(bezel_pts)
    bezel.label = "Mod1B_Front_Lens_Retaining_Bezel_PETG"
    bezel.color = Color(0.16, 0.18, 0.22)

    return [part, bezel]


def _build_flush_circular_cartridge(with_lever_slot=False):
    """Pro-telephoto FLUSH circular drop-in cartridge (curved cap exact R = 34.0 mm + 4-bounce labyrinth!)."""
    r_hub = P.mod2_od_mm / 2.0
    xh = P.cart_x_half_mm            # 4.6
    zh = P.cart_z_half_mm            # 21.0
    yf = P.cart_y_far_mm             # -22.5
    step = P.cart_labyrinth_step_mm  # 2.0

    with BuildPart() as bp:
        with Locations(Pos(0.0, (yf + 36.0) / 2.0, 0.0)):
            Box(2 * xh, 36.0 - yf, 2 * zh)
        with Locations(Pos(0.0, (yf - step + 36.0) / 2.0, 0.0)):
            Box(4.0, 36.0 - (yf - step), 2 * (zh + step))
        with Locations(Pos(0.0, 32.75, 0.0)):
            Box(13.2, 6.5, 2 * (zh + step))
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_hub, height=16.0, mode=Mode.INTERSECT)
        with Locations(Pos(0.0, r_hub - 0.3, 18.0)):
            Box(7.0, 2.2, 4.5, mode=Mode.SUBTRACT)

        if with_lever_slot:
            with Locations(Pos(0.0, 26.0, 4.0)):
                Box(4.6, 20.0, 22.0, mode=Mode.SUBTRACT)
    return bp


def build_module_2_aperture_hub_and_cartridges():
    """
    Module 2 (Rev 5 — 100% Buildable):
      - Pure circular Ø 68 mm barrel with flush circular drop-in labyrinth bay at X = 0.0
      - 2-Piece Buildable Cartridge A: open-front Ø 37 mm drop-in SK23 pocket + front retainer ring!
      - Companion Cartridge B (Exploded view): flush circular 3D-printed window gobo at X = 0.0
      - Shared Ø 37.5 mm asymmetric biconvex condenser + bolted retaining ring (loads from open rear!)
      - 1/4"-20 tripod base pad ONLY + hybrid rear bayonet w/ horizontal left (-Y) M3 lock
    """
    r_hub = P.mod2_od_mm / 2.0
    r_front_spigot = P.mod2_front_spigot_od_mm / 2.0
    r_flange = P.flange_od_mm / 2.0
    r_spigot_in = P.flange_spigot_dia_mm / 2.0
    r_cond = P.condenser_od_mm / 2.0
    r_clear = P.condenser_clear_dia_mm / 2.0
    r_retainer_od = 22.5
    xh = P.cart_x_half_mm
    zh = P.cart_z_half_mm
    yf = P.cart_y_far_mm
    step = P.cart_labyrinth_step_mm

    pts = [
        (-36.0, 31.8),
        (-30.0, 31.8),
        (-30.0, r_spigot_in),
        (-26.0, r_spigot_in),
        (-26.0, r_retainer_od),
        (P.condenser_x_rear_rim_mm, r_retainer_od),
        (P.condenser_x_rear_rim_mm, r_cond),
        (P.condenser_x_front_rim_mm, r_cond),
        (P.condenser_x_front_rim_mm + 1.5, r_clear),
        (-xh, r_clear),
        (15.0, 14.0),
        (15.0, r_front_spigot),
        (10.0, r_front_spigot),
        (10.0, r_hub),
        (-24.0, r_hub),
        (-26.0, r_flange),
        (-36.0, r_flange),
    ]
    hub_core = _revolve_x_profile(pts)

    with BuildPart() as bp:
        bp.part = hub_core

        pad_z_top = -24.0
        pad_h = pad_z_top - P.tripod_pad_z_bottom_mm
        pad_z_mid = (pad_z_top + P.tripod_pad_z_bottom_mm) / 2.0
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, pad_z_mid)):
            Box(P.tripod_pad_len_x_mm, P.tripod_pad_width_y_mm, pad_h)

        with Locations(Pos(-31.5, -(r_flange + 2.5), 0.0)):
            Box(9.0, 12.0, 12.0)

        with BuildPart(mode=Mode.PRIVATE) as lip_bp:
            with Locations(Pos(-35.0, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=r_flange - 0.1, height=2.0)
                Cylinder(radius=28.2, height=2.5, mode=Mode.SUBTRACT)
            for deg, span in [(120.0, 17.0), (240.0, 13.0), (0.0, 13.0)]:
                with Locations(Pos(-35.0, 0.0, 0.0) * Rot(deg, 0, 0)):
                    with Locations(Pos(0.0, 33.0, 0.0)):
                        Box(3.0, 12.0, span, mode=Mode.SUBTRACT)
        bp.part = bp.part + lip_bp.part

        with Locations(Pos(-19.5, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_retainer_od, height=13.5, mode=Mode.SUBTRACT)
        with Locations(Pos(-28.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_spigot_in, height=4.0, mode=Mode.SUBTRACT)
        with Locations(Pos(-33.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=28.2, height=6.5, mode=Mode.SUBTRACT)

        # Flush curved drop-in labyrinth slot (+Y entry)
        with Locations(Pos(0.0, (yf + 36.0) / 2.0, 0.0)):
            Box(2 * xh, 36.0 - yf, 2 * zh, mode=Mode.SUBTRACT)
        with Locations(Pos(0.0, (yf - step + 36.0) / 2.0, 0.0)):
            Box(4.0, 36.0 - (yf - step), 2 * (zh + step), mode=Mode.SUBTRACT)
        with Locations(Pos(0.0, 32.75, 0.0)):
            Box(13.2, 6.5, 2 * (zh + step), mode=Mode.SUBTRACT)

        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, P.tripod_pad_z_bottom_mm + P.tripod_bushing_len_mm / 2.0)):
            Cylinder(radius=P.tripod_bushing_od_mm / 2.0, height=P.tripod_bushing_len_mm + 0.1, mode=Mode.SUBTRACT)

        with Locations(Pos(-32.0, -39.0, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=2.3, height=16.0, mode=Mode.SUBTRACT)

    hub = bp.part
    hub.label = "Mod2_PureCircular_FlushFilterHub_Tripod_Bayonet_PETG"
    hub.color = Color(0.14, 0.15, 0.18)

    # === 2-PIECE BUILDABLE CARTRIDGE A: OPEN-FRONT DROP-IN SK23 POCKET + SNAP FRONT RETAINER RING ===
    cart_sk23_bp = _build_flush_circular_cartridge(with_lever_slot=True)
    with cart_sk23_bp:
        # Rear 1.1 mm shoulder (X = -4.6..-3.5) with Ø 28 mm clear bore; FRONT OPEN Ø 37.0 mm (X = -3.5..+4.6)!
        with Locations(Pos(0.6, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=8.2, mode=Mode.SUBTRACT)  # opens front X = -3.5..+4.7!
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=14.0, height=2 * xh + 1.0, mode=Mode.SUBTRACT)
    cart_sk23 = cart_sk23_bp.part
    cart_sk23.label = "Mod2_CartridgeA_Buildable_SK23_Body_PETG"
    cart_sk23.color = Color(0.28, 0.32, 0.38)

    # Snap-in / press-fit Front Retainer Ring locking SK23 cleanly inside Cartridge A (X = +3.5..+4.6 mm!)
    with BuildPart() as sk_ret_bp:
        with Locations(Pos(4.05, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=1.1)
            Cylinder(radius=14.0, height=2.0, mode=Mode.SUBTRACT)
    sk_ret = sk_ret_bp.part
    sk_ret.label = "Mod2_CartridgeA_SK23_FrontRetainerRing_PETG"
    sk_ret.color = Color(0.42, 0.46, 0.52)

    # Companion Cartridge B: Flush Curved 3D-Printed Window-Mullion Gobo (exact X = 0.0!)
    cart_gobo_bp = _build_flush_circular_cartridge(with_lever_slot=False)
    with cart_gobo_bp:
        with Locations(Pos(2.8, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=13.5, height=4.4, mode=Mode.SUBTRACT)
        with Locations(Pos(-2.8, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=13.5, height=4.4, mode=Mode.SUBTRACT)
        for sy in (-4.8, 4.8):
            for sz in (-4.8, 4.8):
                with Locations(Pos(0.0, sy, sz)):
                    Box(3.0, 6.8, 6.8, mode=Mode.SUBTRACT)
    cart_gobo = cart_gobo_bp.part
    cart_gobo.label = "Mod2_CartridgeB_FlushCircular_3DP_Gobo_PETG"
    cart_gobo.color = Color(0.45, 0.35, 0.58)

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

    # Captive M3 bayonet lock thumb knob & brass insert on left horizontal (-Y, Z = 0)
    with BuildPart() as lock_knob_bp:
        with Locations(Pos(-32.0, -50.5, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=P.thumb_knob_od_mm / 2.0, height=P.thumb_knob_len_mm)
        with Locations(Pos(-32.0, -41.5, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=1.5, height=10.0)
    lock_knob = lock_knob_bp.part
    lock_knob.label = "Mod2_BayonetLock_M3_ThumbKnob"
    lock_knob.color = Color(0.85, 0.45, 0.14)

    with BuildPart() as lock_ins_bp:
        with Locations(Pos(-32.0, -41.5, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=5.0)
            Cylinder(radius=1.5, height=5.5, mode=Mode.SUBTRACT)
    lock_ins = lock_ins_bp.part
    lock_ins.label = "Mod2_BayonetLock_Brass_M3_Insert"
    lock_ins.color = Color(0.83, 0.68, 0.22)

    return [hub, cart_sk23, sk_ret, retainer, lock_knob, lock_ins], cart_gobo


def _make_canopy_outer_envelope():
    """Shared outer sculpted 85.4 mm dorsal canopy solid (before splitting into Open-Top Tray + Top Lid)."""
    wy_half = P.canopy_width_y_mm / 2.0  # 42.7
    with BuildPart() as env_bp:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                pts_xz = [
                    (-94.0, 35.0),
                    (-36.5, 35.0),
                    (-36.5, 39.5),
                    (32.0, 39.5),
                    (32.0, 70.0),
                    (25.0, 77.0),
                    (-29.5, 77.0),
                    (-36.5, 84.0),
                    (-94.0, 84.0),
                ]
                for i in range(len(pts_xz)):
                    Line(pts_xz[i], pts_xz[(i + 1) % len(pts_xz)])
            make_face()
        extrude(amount=wy_half, both=True)

        # Sculpt longitudinal 45-deg top side chamfers
        for sign_y in (1.0, -1.0):
            with Locations(Pos(-65.0, sign_y * (wy_half - 1.5), 84.5) * Rot(sign_y * 45.0, 0, 0)):
                Box(62.0, 6.0, 6.0, mode=Mode.SUBTRACT)
            with Locations(Pos(-1.0, sign_y * (wy_half - 1.5), 77.5) * Rot(sign_y * 45.0, 0, 0)):
                Box(70.0, 6.0, 6.0, mode=Mode.SUBTRACT)

        # Concentric cylindrical belly (R = 39.5 mm) hugging Module 2 & Module 1A cleanly!
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.canopy_belly_radius_mm, height=74.0, mode=Mode.SUBTRACT)
        for sign_y in (1.0, -1.0):
            with Locations(Pos(-2.0, sign_y * 42.5, 39.5) * Rot(sign_y * 32.0, 0, 0)):
                Box(72.0, 12.0, 14.0, mode=Mode.SUBTRACT)
    return env_bp.part


def build_module_3a_buildable_subassembly():
    """
    Module 3A (Rev 5 — 100% Buildable & Serviceable 3-Piece Architecture!):
      1. Part 3A-1 (Open-Rear Heatsink Cage): rear is 100% OPEN at X = -90.0 so COB + Heatsink + Fan
         slide straight in from -X along 4 corner locator rails; wires rise straight up an open chimney!
      2. Part 3A-2 (Bolt-On Rear Fan Safety Shroud Plate): separate plate (X = -94.0..-90.0) bolted via
         4x M3 screws into rear cage brass inserts — traps heatsink/fan positively & guards blades (>82% open)!
      3. Part 3A-3A (Open-Top Dorsal Electronics Tray): solid rear ZK-5KX snap bezel + 100% OPEN TOP
         for ZK screw terminals, open-top accessible DIY NP-FZ100 spade bulkhead, and side-by-side
         VERTICAL slide-in PCB card-guide rails (LM2577 + NTC/IRLZ24N both trimpots facing UP!).
      4. Part 3A-3B (Removable 4-Screw M3 Chamfered Top Canopy Lid): lifts completely off for assembly/wiring,
         includes ZK cooling grilles & 2 screwdriver trimpot calibration ports!
    """
    r_spigot = P.flange_spigot_dia_mm / 2.0
    r_cham = P.mod3a_chamber_od_mm / 2.0
    hs_half = P.hs_height_z_mm / 2.0
    z_gap = hs_half + P.hs_air_gap_mm         # 26.8
    z_cage_out = P.hs_cage_z_outer_mm         # 30.0
    rear_x = P.rear_flush_x_mm                # -94.0
    cage_rear_x = rear_x + P.fan_shroud_thick_mm  # -90.0 (where bolt-on shroud mates!)

    # =========================================================================
    # PART 3A-1: OPEN-REAR COB CHAMBER + HORIZONTAL-FIN HEATSINK CAGE (X = -90.0..-26.0)
    # =========================================================================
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

    with BuildPart() as cage_bp:
        cage_bp.part = cob_shell

        with BuildPart(mode=Mode.PRIVATE) as lugs_bp:
            for deg, span in [(90.0, 14.0), (210.0, 10.0), (330.0, 10.0)]:
                rad = math.radians(deg)
                ly = 29.0 * math.cos(rad)
                lz = 29.0 * math.sin(rad)
                with Locations(Pos(-32.0, ly, lz) * Rot(deg - 90.0, 0, 0)):
                    Box(3.2, span, 6.0)
            with Locations(Pos(-32.0, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=31.4, height=4.0, mode=Mode.INTERSECT)
        cage_bp.part = cage_bp.part + lugs_bp.part

        for sign_y in (1.0, -1.0):
            with Locations(Pos(-43.0, sign_y * (r_cham + 1.0), 0.0)):
                Box(12.0, 7.0, 32.0)

        # Top & bottom horizontal cage plates ending at X = -90.0 (rear is 100% OPEN for sliding in heatsink + fan!)
        cage_len_x = abs(cage_rear_x) - 47.7  # 42.3 mm
        cage_x_mid = -47.7 - cage_len_x / 2.0 # -68.85
        plate_t = z_cage_out - z_gap          # 3.2
        for sign_z in (1.0, -1.0):
            with Locations(Pos(cage_x_mid, 0.0, sign_z * (z_gap + plate_t / 2.0))):
                Box(cage_len_x, 56.0, plate_t)
            with Locations(Pos(-49.0, 0.0, sign_z * 28.0)):
                Box(9.0, 50.0, 5.0)

        # Rear duct side walls (X = -90.0..-82.7) with 4 corner M3 brass-insert bolt bosses for Bolt-On Fan Shroud!
        duct_len_x = abs(cage_rear_x) - 82.7  # 7.3
        duct_x_mid = -82.7 - duct_len_x / 2.0 # -86.35
        for sign_y in (1.0, -1.0):
            with Locations(Pos(duct_x_mid, sign_y * 26.5, 0.0)):
                Box(duct_len_x, 3.0, 60.0)
            for sign_z in (1.0, -1.0):
                # Corner M3 boss at X = -90.0..-82.7 (outside 50x50 insertion corridor!)
                with Locations(Pos(duct_x_mid, sign_y * 26.0, sign_z * 26.5)):
                    Box(duct_len_x, 7.0, 7.0)

        # 4 heavy shear pillars + hollow wire chimney supporting Open-Top Dorsal Tray over 5 mm thermal tunnel!
        for px, plen in [(-86.0, 8.0), (-42.5, 12.0)]:
            for sign_y in (1.0, -1.0):
                with Locations(Pos(px, sign_y * 23.0, 32.5)):
                    Box(plen, 10.0, 5.0)
        # Central wire pass-through chimney (X = -47..-37, Z = 28..35)
        with Locations(Pos(-42.5, 0.0, 32.5)):
            Box(11.0, 26.0, 5.0)
        # Cut open 8 x 16 mm wire tunnel straight from COB/heatsink cavity into dorsal electronics tray!
        with Locations(Pos(-42.5, 0.0, 31.0)):
            Box(7.0, 16.0, 10.0, mode=Mode.SUBTRACT)

        # 4 AIR-GAPPED CORNER LOCATOR RIBS (1.8 mm air gap; +/-Y fin exits 100% OPEN; rear 100% slide-in!)
        rib_len_x = P.hs_depth_x_mm + P.fan_thick_mm  # 35.0 (guides BOTH heatsink & fan sliding in from -X!)
        rib_x_mid = -47.7 - rib_len_x / 2.0
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                with Locations(Pos(rib_x_mid, sign_y * 23.0, sign_z * (hs_half + P.hs_air_gap_mm / 2.0))):
                    Box(rib_len_x, 4.0, P.hs_air_gap_mm)
                with Locations(Pos(rib_x_mid, sign_y * 26.2, sign_z * 24.0)):
                    Box(rib_len_x, 2.4, 5.6)
                # Forward heatsink axial stop pad at X = -47.7
                with Locations(Pos(-46.5, sign_y * 23.5, sign_z * 23.5)):
                    Box(2.4, 6.0, 6.0)
                # Rear M3 brass-insert pilot holes at X = -90.0..-84.5 (4x corners for Bolt-On Fan Shroud!)
                with Locations(Pos(-87.5, sign_y * 26.2, sign_z * 26.5) * Rot(0, 90, 0)):
                    Cylinder(radius=2.3, height=5.5, mode=Mode.SUBTRACT)

        for sign_y in (1.0, -1.0):
            for vx in (-45.5, -41.5):
                with Locations(Pos(vx, sign_y * 29.0, 0.0) * Rot(0, 0, -sign_y * 42.0)):
                    Box(2.0, 10.0, 22.0, mode=Mode.SUBTRACT)
                with Locations(Pos(vx - 1.5, sign_y * (r_cham + 2.8), 0.0) * Rot(0, 0, sign_y * 32.0)):
                    Box(1.8, 5.5, 22.0, mode=Mode.SUBTRACT)

        # Strictly clear 50 x 50 mm slide-in corridor all the way out to X = -90.0 (ZERO trapped parts!)
        with Locations(Pos(-68.9, 0.0, 0.0)):
            Box(42.4, P.hs_width_y_mm, P.hs_height_z_mm, mode=Mode.SUBTRACT)

    cob_cage = cage_bp.part
    cob_cage.label = "Mod3A_Part1_OpenRear_HeatsinkCage_COB_PETG"
    cob_cage.color = Color(0.20, 0.22, 0.26)

    # =========================================================================
    # PART 3A-2: BOLT-ON 4-SCREW M3 REAR FAN SAFETY SHROUD PLATE (X = -94.0..-90.0)
    # =========================================================================
    shroud_t = P.fan_shroud_thick_mm  # 4.0
    shroud_x_mid = rear_x + shroud_t / 2.0  # -92.0
    with BuildPart() as shroud_bp:
        with Locations(Pos(shroud_x_mid, 0.0, 0.0)):
            Box(shroud_t, 59.0, 60.0)
        # 4 internal corner axial fan-retaining pads projecting forward (-90.0..-82.7) to clamp fan corners!
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                with Locations(Pos(-86.35, sign_y * 22.8, sign_z * 22.8)):
                    Box(7.3, 4.4, 4.4)
        # Clear 47 mm intake bore & add concentric dual-ring + 6 radial spoke safety grille (>82% open!)
        with Locations(Pos(shroud_x_mid, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=23.5, height=shroud_t + 1.0, mode=Mode.SUBTRACT)
            Cylinder(radius=17.4, height=3.0)
            Cylinder(radius=15.6, height=3.6, mode=Mode.SUBTRACT)
            Cylinder(radius=10.4, height=3.0)
            Cylinder(radius=8.6, height=3.6, mode=Mode.SUBTRACT)
            Cylinder(radius=5.5, height=3.0)
        for deg in range(0, 180, 30):
            with Locations(Pos(shroud_x_mid, 0.0, 0.0) * Rot(deg, 0, 0)):
                Box(3.0, 49.0, 1.8)
        # 4x M3 clearance holes at the 4 corners matching cage brass inserts!
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                with Locations(Pos(shroud_x_mid, sign_y * 26.2, sign_z * 26.5) * Rot(0, 90, 0)):
                    Cylinder(radius=1.65, height=shroud_t + 1.0, mode=Mode.SUBTRACT)
    fan_shroud = shroud_bp.part
    fan_shroud.label = "Mod3A_Part2_BoltOn_RearFan_SafetyShroud_PETG"
    fan_shroud.color = Color(0.32, 0.36, 0.42)

    # =========================================================================
    # PART 3A-3A & 3A-3B: SPLIT SCULPTED DORSAL CANOPY -> OPEN-TOP TRAY + REMOVABLE 4xM3 TOP LID!
    # =========================================================================
    w = P.canopy_wall_mm
    wy_half = P.canopy_width_y_mm / 2.0  # 42.7
    outer_env = _make_canopy_outer_envelope()

    # Build clean ONE-PIECE lid-cut volume (zero slivers, 5 mm continuous step bridge at X = -36.5!):
    #   Behind X = -88.5 -> rear ZK-5KX bezel frame stays 100% SOLID on the Tray (full height Z = 35..84)!
    #   X = -88.5..-36.5 -> Z >= 79.0 (clears ZK cutout & lifts right off!)
    #   X = -36.5..+32.0 -> Z >= 72.0 (captures entire 45-deg ramp inside ONE continuous Top Lid, zero tray slivers!)
    with BuildPart(mode=Mode.PRIVATE) as lid_zone_bp:
        with Locations(Pos(-62.5, 0.0, 82.5)):
            Box(52.0, 92.0, 7.0)    # X = -88.5..-36.5, Z = 79.0..86.0
        with Locations(Pos(-2.25, 0.0, 79.0)):
            Box(68.5, 92.0, 14.0)   # X = -36.5..+32.0, Z = 72.0..86.0
    lid_zone = lid_zone_bp.part

    # --- PART 3A-3A: OPEN-TOP DORSAL CHASSIS TRAY ---
    with BuildPart() as tray_bp:
        tray_bp.part = outer_env - lid_zone

        # Rear ZK-5KX bay + 11 mm open cooling plenum (100% open top above Z = 79.0!)
        with Locations(Pos(-64.4, 0.0, 60.5)):
            Box(52.8, 79.0, 44.6, mode=Mode.SUBTRACT)
        # Solid uncut rear 75 x 39 mm snap-in panel cutout at X = -94.0
        with Locations(Pos(-91.5, 0.0, 59.5)):
            Box(6.5, P.zk5kx_cutout_y_mm, P.zk5kx_cutout_z_mm, mode=Mode.SUBTRACT)
        # Generous side (+/-Y) & bottom cooling louvers over ZK-5KX 11 mm fan plenum
        for sign_y in (1.0, -1.0):
            for gz in range(44, 76, 6):
                with Locations(Pos(-44.5, sign_y * (wy_half - w / 2.0), gz)):
                    Box(12.0, w + 2.0, 3.6, mode=Mode.SUBTRACT)
        for gy in range(-30, 34, 8):
            with Locations(Pos(-44.5, gy, 36.6)):
                Box(12.0, 4.5, 4.5, mode=Mode.SUBTRACT)
        # Wide open floor wire portal matching cage chimney
        with Locations(Pos(-42.5, 0.0, 36.6)):
            Box(8.0, 16.0, 4.5, mode=Mode.SUBTRACT)
        # Open-top wiring notch across thermal bulkhead (X = -38..-35, Y = +8..+28, Z = +58..+79) for easy cable routing!
        with Locations(Pos(-36.5, 18.0, 68.5)):
            Box(5.0, 20.0, 21.0, mode=Mode.SUBTRACT)

        # Forward-Left: Slide-in Sony NP-FZ100 Battery Bay (open-top accessible DIY spade bulkhead at X = -26!)
        with Locations(Pos(-0.15, -23.6, 55.35)):
            Box(P.batt_len_x_mm, P.batt_width_y_mm + 1.0, P.batt_height_z_mm, mode=Mode.SUBTRACT)
        # Open-top access cavity behind DIY spade contact bulkhead (X = -34.5..-28.5, Y = -39..-4, Z = 44..72)
        # Lets you insert, crimp, solder & epoxy the two DIY metal spade blades effortlessly from above!
        with Locations(Pos(-31.5, -21.5, 58.0)):
            Box(6.0, 35.0, 28.0, mode=Mode.SUBTRACT)
        # Two crisp DIY metal spade blade pass-through slots in the contact bulkhead (X = -28.5..-26.0)
        for sy in (-12.0, -24.0):
            with Locations(Pos(-27.25, sy, 55.35)):
                Box(3.5, 2.2, 12.0, mode=Mode.SUBTRACT)
        # Thumb-pull notch on outer -Y lip
        with Locations(Pos(-12.0, -wy_half + 1.5, 68.0)):
            Box(16.0, 5.0, 8.0, mode=Mode.SUBTRACT)

        # Forward-Right: 100% Open-Top Vertical Card-Guide Electronics Bay (X = -34.0..+28.8, Y = -0.8..+39.5)
        with Locations(Pos(-3.0, 19.35, 58.0)):
            Box(62.0, 40.3, 29.0, mode=Mode.SUBTRACT)
        # Side (+Y) Red Power Rocker Switch cutout (X = +19.5, Y = +42.7, Z = +57.5)
        with Locations(Pos(19.5, wy_half - w / 2.0, 57.5)):
            Box(P.switch_cutout_x_mm, w + 2.0, P.switch_cutout_z_mm, mode=Mode.SUBTRACT)

        # Add MOLDED VERTICAL SLIDE-IN PCB CARD-GUIDE RAILS on bay floor (Z = 43.5..48.5) — zero floating PCBs!
        # Guides LM2577 (Y = +1.5..+14.5, X = -33..+13) and NTC PCB (Y = +21.0..+34.0, X = -33..-3) side-by-side!
        for gy, gx_mid, glen in [
            (0.4, -10.0, 46.0),    # LM2577 inner rail
            (15.6, -10.0, 46.0),   # LM2577 outer rail
            (19.9, -18.0, 30.0),   # NTC inner rail
            (35.1, -18.0, 30.0),   # NTC outer rail
        ]:
            with Locations(Pos(gx_mid, gy, 46.0)):
                Box(glen, 2.2, 5.0)

        # 4 corner M3 brass-insert screw holes on tray rim for Removable Top Lid!
        for lx, ly, lz in [(-85.0, -39.0, 76.5), (-85.0, 39.0, 76.5), (27.5, -39.0, 69.5), (27.5, 39.0, 69.5)]:
            with Locations(Pos(lx, ly, lz)):
                Cylinder(radius=2.3, height=5.5, mode=Mode.SUBTRACT)

    dorsal_tray = tray_bp.part
    dorsal_tray.label = "Mod3A_Part3A_OpenTop_DorsalTray_PCBGuides_PETG"
    dorsal_tray.color = Color(0.22, 0.25, 0.29)

    # --- PART 3A-3B: REMOVABLE 4-SCREW M3 CHAMFERED TOP CANOPY LID ---
    with BuildPart() as lid_bp:
        lid_bp.part = outer_env & lid_zone
        # Hollow underside of lid gently by 2.2 mm where needed so vertical PCBs & ZK bezel clear cleanly
        with Locations(Pos(-61.75, 0.0, 79.6)):
            Box(51.0, 75.0, 1.4, mode=Mode.SUBTRACT)
        with Locations(Pos(-2.5, 0.0, 72.6)):
            Box(58.0, 75.0, 1.4, mode=Mode.SUBTRACT)
        # Top cooling louver grille over ZK-5KX 11 mm fan plenum
        for gy in range(-30, 34, 8):
            with Locations(Pos(-44.5, gy, 82.0)):
                Box(12.0, 4.5, 6.0, mode=Mode.SUBTRACT)
        # Top ventilation slots over vertical LM2577 & NTC/IRLZ24N bay
        for gx in (-26.0, -16.0, -6.0, 4.0):
            with Locations(Pos(gx, 18.0, 75.0)):
                Box(4.5, 28.0, 6.0, mode=Mode.SUBTRACT)
        # 2 Dedicated Ø 4.5 mm screwdriver calibration ports directly over LM2577 & 3296Y trimpots!
        with Locations(Pos(-2.0, 8.0, 75.0)):
            Cylinder(radius=2.25, height=6.0, mode=Mode.SUBTRACT)   # LM2577 12V trimpot access
        with Locations(Pos(-18.0, 27.5, 75.0)):
            Cylinder(radius=2.25, height=6.0, mode=Mode.SUBTRACT)   # 3296Y 10k fan idle trimpot access
        # 4x M3 mounting screw clearance holes matching tray corner brass inserts!
        for lx, ly, lz in [(-85.0, -39.0, 81.5), (-85.0, 39.0, 81.5), (27.5, -39.0, 74.5), (27.5, 39.0, 74.5)]:
            with Locations(Pos(lx, ly, lz)):
                Cylinder(radius=1.65, height=8.0, mode=Mode.SUBTRACT)

    top_lid = lid_bp.part
    top_lid.label = "Mod3A_Part3B_Removable_4xM3_CanopyTopLid_PETG"
    top_lid.color = Color(0.30, 0.34, 0.40)  # lighter slate so the removable lid split line reads clearly!

    return [cob_cage, fan_shroud, dorsal_tray, top_lid]


def build_hardware_proxies():
    """Color-coded visual hardware proxies (verified COTS sizes; optical/custom hardware TBD)."""
    proxies = []

    # 1. Reflecta Agomar 90 mm f/2.8 MC Lens Proxy (TBD on bench)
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

    # 2. SK23 All-Metal Mechanical Iris Proxy (Ø 37.0 x 7.0 mm inside Buildable Cartridge A)
    with BuildPart() as sk23_bp:
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=P.sk23_thickness_mm)
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0, height=P.sk23_thickness_mm + 0.5, mode=Mode.SUBTRACT)
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0 + 0.5, height=1.2)
            Cylinder(radius=P.sk23_demo_aperture_mm / 2.0, height=2.0, mode=Mode.SUBTRACT)
        ang_deg = 12.0
        ang_rad = math.radians(ang_deg)
        lever_len = 28.0
        r_mid = P.sk23_od_mm / 2.0 + lever_len / 2.0 - 0.5
        ly = r_mid * math.cos(ang_rad)
        lz = r_mid * math.sin(ang_rad)
        with Locations(Pos(0.0, ly, lz) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=P.sk23_lever_dia_mm / 2.0, height=lever_len)
        tip_r = P.sk23_od_mm / 2.0 + lever_len - 1.5
        with Locations(Pos(0.0, tip_r * math.cos(ang_rad), tip_r * math.sin(ang_rad)) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=3.0, height=4.5)
    sk23 = sk23_bp.part
    sk23.label = "HW_PROXY_SK23_Metal_Iris_37x7mm"
    sk23.color = Color(0.55, 0.60, 0.68)
    proxies.append(sk23)

    # 3. Shared Ø 37.5 mm Asymmetric Biconvex Condenser Proxy (TBD on bench!)
    r_c = P.condenser_od_mm / 2.0
    sag_rear = 2.4
    sag_front = 3.6
    R_rear = (r_c * r_c + sag_rear * sag_rear) / (2.0 * sag_rear)
    R_front = (r_c * r_c + sag_front * sag_front) / (2.0 * sag_front)
    x_rear_apex = P.condenser_x_rear_rim_mm - sag_rear
    x_front_apex = P.condenser_x_front_rim_mm + sag_front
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

    # 5. Cut Pentium III Heatsink Proxy (Horizontal Fins -> slides straight into Open-Rear Cage!)
    hs_x_front = -47.7
    hs_x_rear = hs_x_front - P.hs_depth_x_mm
    with BuildPart() as hs_bp:
        with Locations(Pos(hs_x_front - P.hs_base_thick_mm / 2.0, 0.0, 0.0)):
            Box(P.hs_base_thick_mm, P.hs_width_y_mm, P.hs_height_z_mm)
        fin_depth_x = P.hs_depth_x_mm - P.hs_base_thick_mm
        fin_x_mid = hs_x_rear + fin_depth_x / 2.0
        pitch_z = (P.hs_height_z_mm - P.hs_fin_thick_mm) / (P.hs_fin_count - 1)
        for i in range(P.hs_fin_count):
            fz = -(P.hs_height_z_mm - P.hs_fin_thick_mm) / 2.0 + i * pitch_z
            with Locations(Pos(fin_x_mid, 0.0, fz)):
                Box(fin_depth_x, P.hs_width_y_mm, P.hs_fin_thick_mm)
    heatsink = hs_bp.part
    heatsink.label = "HW_PROXY_Pentium3_Cut_Heatsink_HorizFins_50x50x25"
    heatsink.color = Color(0.75, 0.79, 0.84)
    proxies.append(heatsink)

    # 6. 12.4 W COB LED Proxy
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

    # 7. 50 x 50 x 10 mm Rear Axial Fan Proxy (slides in from -X behind heatsink, clamped by Bolt-On Shroud!)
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

    # 8. Verified Hosyond ZK-5KX Proxy (79 x 43 x 48 mm) — snaps into rigid rear frame, open-top terminal access!
    with BuildPart() as zk_bp:
        with Locations(Pos(P.canopy_x_rear_mm + P.zk5kx_body_depth_x_mm / 2.0, 0.0, 59.5)):
            Box(P.zk5kx_body_depth_x_mm, P.zk5kx_cutout_y_mm, P.zk5kx_cutout_z_mm)
        with Locations(Pos(P.canopy_x_rear_mm - 1.5, 0.0, 59.5)):
            Box(3.0, P.zk5kx_bezel_y_mm, P.zk5kx_bezel_z_mm)
        with Locations(Pos(P.canopy_x_rear_mm - 8.0, 24.0, 54.5) * Rot(0, 90, 0)):
            Cylinder(radius=6.0, height=10.0)
        with Locations(Pos(-47.75, -14.0, 59.5) * Rot(0, 90, 0)):
            Cylinder(radius=11.0, height=2.5)
    zk_body = zk_bp.part
    zk_body.label = "HW_PROXY_ZK5KX_79x43x48mm_WithInternalFan"
    zk_body.color = Color(0.11, 0.13, 0.16)
    proxies.append(zk_body)

    with BuildPart() as lcd_bp:
        with Locations(Pos(P.canopy_x_rear_mm - 3.3, -9.0, 62.5)):
            Box(0.6, 38.0, 23.0)
    zk_lcd = lcd_bp.part
    zk_lcd.label = "HW_PROXY_ZK5KX_LCD_Screen"
    zk_lcd.color = Color(0.15, 0.68, 0.85)
    proxies.append(zk_lcd)

    # 9. Verified Sony NP-FZ100 Battery Proxy (side-loading on -Y, mates open-top DIY spade bulkhead!)
    wy_half = P.canopy_width_y_mm / 2.0
    batt_y_mid = -wy_half + P.batt_width_y_mm / 2.0
    with BuildPart() as batt_bp:
        with Locations(Pos(-0.15, batt_y_mid, 55.35)):
            Box(P.batt_len_x_mm, P.batt_width_y_mm, P.batt_height_z_mm)
    batt = batt_bp.part
    batt.label = "HW_PROXY_Sony_NP_FZ100_51_7x38_7x22_7"
    batt.color = Color(0.16, 0.18, 0.22)
    proxies.append(batt)

    with BuildPart() as stripe_bp:
        with Locations(Pos(-0.15, -wy_half - 0.3, 61.0)):
            Box(P.batt_len_x_mm - 6.0, 0.6, 4.5)
    stripe = stripe_bp.part
    stripe.label = "HW_PROXY_NP_FZ100_Orange_Accent"
    stripe.color = Color(0.90, 0.42, 0.10)
    proxies.append(stripe)

    # 10. Side-by-Side VERTICAL Card-Guide PCBs (NO stacked PCBs! BOTH trimpots face UP +Z!)
    # LM2577 seated cleanly on tray floor Z = 43.5 between molded card-guide rails (Y = +1.5..+14.5, X = -33..+13)
    with BuildPart() as lm_bp:
        with Locations(Pos(-10.0, 8.0, 43.5 + P.lm2577_height_z_mm / 2.0)):
            Box(P.lm2577_len_x_mm, P.lm2577_thick_y_mm, P.lm2577_height_z_mm)
    lm_pcb = lm_bp.part
    lm_pcb.label = "HW_PROXY_LM2577_VerticalSlideIn_Boost_PCB"
    lm_pcb.color = Color(0.13, 0.52, 0.26)
    proxies.append(lm_pcb)

    # NTC + IRLZ24N Fan Controller seated beside LM2577 between card-guide rails (Y = +21.0..+34.0, X = -33..-3)
    with BuildPart() as ntc_bp:
        with Locations(Pos(-18.0, 27.5, 43.5 + P.ntc_pcb_height_z_mm / 2.0)):
            Box(P.ntc_pcb_len_x_mm, P.ntc_pcb_thick_y_mm, P.ntc_pcb_height_z_mm)
    ntc_pcb = ntc_bp.part
    ntc_pcb.label = "HW_PROXY_NTC_IRLZ24N_VerticalSlideIn_Fan_PCB"
    ntc_pcb.color = Color(0.15, 0.38, 0.68)
    proxies.append(ntc_pcb)

    # 11. Main Power Rocker Switch Proxy (right +Y wall at X = +19.5, wide open behind it for spade crimps!)
    with BuildPart() as sw_bp:
        with Locations(Pos(19.5, wy_half - 4.5, 57.5)):
            Box(P.switch_cutout_x_mm, 9.0, P.switch_cutout_z_mm)
        with Locations(Pos(19.5, wy_half + 1.8, 57.5)):
            Box(P.switch_cutout_x_mm + 2.0, 3.6, P.switch_cutout_z_mm + 2.0)
    sw = sw_bp.part
    sw.label = "HW_PROXY_Main_Power_Rocker_Switch"
    sw.color = Color(0.80, 0.16, 0.16)
    proxies.append(sw)

    return proxies


def build_concept_assembly(exploded=False):
    """Assemble Milestone 1 Rev 5 (100% Buildable DFA!) — exploded view shows real bench assembly order!"""
    mod1a_parts = build_module_1a_outer_barrel()
    mod1b_parts = build_module_1b_sliding_tube()
    mod2_parts, cart_gobo = build_module_2_aperture_hub_and_cartridges()
    mod3a_parts = build_module_3a_buildable_subassembly()
    hw_proxies = build_hardware_proxies()

    if not exploded:
        all_parts = mod2_parts + mod1a_parts + mod1b_parts + mod3a_parts + hw_proxies
        return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v5_BUILDABLE", children=all_parts)

    shifted = []

    def _shift(items, dx=0.0, dy=0.0, dz=0.0):
        for it in items:
            c = it.moved(Pos(dx, dy, dz))
            c.label = it.label
            c.color = it.color
            shifted.append(c)

    # Module 2 anchored at X = 0
    _shift([mod2_parts[0], mod2_parts[4], mod2_parts[5]], 0, 0, 0)
    _shift([mod2_parts[1]], 0, 48, 0)         # Cartridge A body pulled out +Y
    _shift([mod2_parts[2]], 18, 48, 0)        # Cartridge A front retainer ring pulled forward (+X) showing drop-in SK23!
    _shift([cart_gobo], 0, 96, 0)             # Companion 3D-printed Window Gobo cartridge!
    _shift([mod2_parts[3]], -22, 0, 0)        # Condenser retaining ring
    # Module 1A & sleek permanent-lens Module 1B + front bezel forward (+X)
    _shift(mod1a_parts, 38, 0, 0)
    _shift([mod1b_parts[0]], 82, 0, 0)
    _shift([mod1b_parts[1]], 116, 0, 0)
    # Module 3A REAL BENCH ASSEMBLY EXPLOSION:
    #   - Part 3A-1 (Open-Rear Cage) at X = -48
    #   - Part 3A-2 (Bolt-On Rear Fan Safety Shroud) pulled back to X = -120!
    #   - Part 3A-3A (Open-Top Dorsal Tray) lifted slightly to Z = +18
    #   - Part 3A-3B (Removable 4xM3 Top Canopy Lid) lifted high to Z = +78 exposing entire interior!
    _shift([mod3a_parts[0]], -48, 0, 0)
    _shift([mod3a_parts[1]], -120, 0, 0)
    _shift([mod3a_parts[2]], -48, 0, 18)
    _shift([mod3a_parts[3]], -48, 0, 78)

    proxy_shifts = {
        "HW_PROXY_Reflecta_90mm_Barrel": (104, 0, 0),
        "HW_PROXY_Reflecta_Front_Glass": (104, 0, 0),
        "HW_PROXY_SK23_Metal_Iris_37x7mm": (8, 48, 0),             # dropping straight into Cartridge A front!
        "HW_PROXY_Condenser_37_5mm_Asym_Biconvex": (-12, 0, 0),
        "HW_PROXY_Tripod_1_4_20_Brass_Bushing": (0, 0, -14),
        "HW_PROXY_Pentium3_Cut_Heatsink_HorizFins_50x50x25": (-72, 0, 0),  # sliding straight into Open-Rear Cage!
        "HW_PROXY_COB_12_4W_Ceramic": (-66, 0, 0),
        "HW_PROXY_COB_12_4W_Phosphor_LES": (-66, 0, 0),
        "HW_PROXY_Fan_50mm_12V_RearIntake": (-96, 0, 0),           # sliding behind heatsink before Bolt-On Shroud!
        "HW_PROXY_ZK5KX_79x43x48mm_WithInternalFan": (-82, 0, 18), # snapping into solid rear bezel from -X!
        "HW_PROXY_ZK5KX_LCD_Screen": (-82, 0, 18),
        "HW_PROXY_Sony_NP_FZ100_51_7x38_7x22_7": (-48, -36, 18),   # sliding in from -Y into open tray!
        "HW_PROXY_NP_FZ100_Orange_Accent": (-48, -36, 18),
        "HW_PROXY_LM2577_VerticalSlideIn_Boost_PCB": (-48, 0, 48), # dropping straight DOWN into vertical card guides!
        "HW_PROXY_NTC_IRLZ24N_VerticalSlideIn_Fan_PCB": (-48, 0, 48),
        "HW_PROXY_Main_Power_Rocker_Switch": (-48, 18, 18),
    }
    for pr in hw_proxies:
        dx, dy, dz = proxy_shifts.get(pr.label, (0, 0, 0))
        _shift([pr], dx, dy, dz)

    return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v5_BUILDABLE_EXPLODED", children=shifted)


result = build_concept_assembly(exploded=False)
