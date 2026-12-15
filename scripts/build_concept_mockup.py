"""
CONCEPT MOCKUP GENERATOR (Rev 3) — Milestone 1 Mini Leko Projector (Modules 1 + 2 + 3A)

WARNING — CONCEPT MOCKUP ONLY (NOT FOR FINAL PRINTING):
  - Standard COTS hardware proxies use verified datasheet dimensions:
      * Hosyond ZK-5KX: 79 x 43 x 48 mm (75 x 39 mm cutout, 45 mm behind-bezel + built-in mini fan)
      * Sony NP-FZ100: 51.7 x 38.7 x 22.7 mm
      * SK23 Metal Iris: Ø 37.0 x 7.0 mm
      * Compact LM2577 Boost: 46 x 26 x 13 mm
  - Critical optical/lens/condenser/post-cut heatsink dimensions remain placeholders
    until physically measured in Phase 3 (docs/MEASUREMENTS.md stays strictly TBD).

Rev 3 Highlights:
  1. Rear-flush monolithic Top Control Deck (X = -94.0..-36.5 mm): ZK-5KX, red power
     switch, slide-in NP-FZ100 battery, and the 50 mm fan safety shroud ALL sit flush
     at X = -94.0 mm (zero rear lever arm, 35 mm shorter & 40 mm narrower than Rev 2!).
  2. Dedicated ~10 mm open cooling plenum + large front/top/bottom louver grilles right
     in front of ZK-5KX's internal mini fan for sustained 6-8 V -> 35 V boost cooling.
  3. Horizontal heatsink fins (+/-Y 100% open exhausts) + 5 mm thermal isolation tunnel
     under the top deck + >82%-open concentric-ring rear 50 mm fan safety shroud.
  4. Module 1 simplified to ONE top focus-lock thumb knob + sleek low-profile recessed
     M3 Allen pinch clamp on the Reflecta barrel.
  5. Light-tight stepped-labyrinth swappable cartridge bay in Module 2 at exact X = 0.0:
     hot-swap between the SK23 metal iris cartridge (installed) and 3D-printed gobo
     cartridges (demo window-mullion gobo cartridge shown in Exploded view!).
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


def _make_focus_thumb_knob(label_prefix, x_pos, z_center):
    """M3 brass heat-set insert + M3 SHCS w/ ergonomic printed knurled thumb knob (sole front knob)."""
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


def _make_flush_m3_shcs(label_prefix, x_pos, z_center):
    """Low-profile flush M3 stainless Allen socket-head screw + brass insert (for set-and-forget lens clamp)."""
    with BuildPart() as screw_bp:
        # Compact 5.5 mm OD x 3.0 mm head seated cleanly in -Y counterbore (Y = -7.5..-4.5)
        with Locations(Pos(x_pos, -6.0, z_center) * Rot(90, 0, 0)):
            Cylinder(radius=2.75, height=3.0)
        # M3 shank through slit into +Y brass insert (Y = -4.5..+6.5)
        with Locations(Pos(x_pos, 1.0, z_center) * Rot(90, 0, 0)):
            Cylinder(radius=1.50, height=11.0)
    screw = screw_bp.part
    screw.label = f"HW_PROXY_{label_prefix}_Flush_M3_SHCS"
    screw.color = Color(0.72, 0.75, 0.80)

    with BuildPart() as ins_bp:
        with Locations(Pos(x_pos, 4.0, z_center) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=P.m3_insert_len_mm)
            Cylinder(radius=1.50, height=P.m3_insert_len_mm + 0.2, mode=Mode.SUBTRACT)
    ins = ins_bp.part
    ins.label = f"{label_prefix}_Brass_M3_Insert"
    ins.color = Color(0.83, 0.68, 0.22)
    return [screw, ins]


def build_module_1a_outer_barrel():
    """Module 1A: Outer barrel, rear baffles/V-grooves, keyway rib & SOLE ergonomic top M3 focus lock."""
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
    """Module 1B: Keyed sliding focus tube, 3 CAD baffles + V-grooves & sleek flush-screw Reflecta clamp."""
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

    # Low-profile sleek Reflecta pinch clamp (recessed M3 Allen screw — no protruding second thumb knob!)
    clamp_x_mid = P.mod1b_x_front_mm - P.mod1b_lens_clamp_len_mm / 2.0  # 100.0
    bolt_z = r_front_od + 3.2

    with BuildPart() as bp:
        bp.part = body
        # Compact low-profile pinch boss (+Z, only 7.5 mm above barrel!)
        with Locations(Pos(clamp_x_mid, 0.0, r_front_od + 1.8)):
            Box(P.mod1b_lens_clamp_len_mm, 15.6, 9.5)
        with Locations(Pos(55.0, 0.0, -(r_land - P.mod1b_key_depth_mm / 2.0))):
            Box(56.0, P.mod1b_key_width_mm, P.mod1b_key_depth_mm + 0.4, mode=Mode.SUBTRACT)
        # Split-collar slit & stress relief
        with Locations(Pos(99.25, 0.0, r_front_od)):
            Box(18.5, 2.2, 20.0, mode=Mode.SUBTRACT)
        with Locations(Pos(90.0, 0.0, r_front_od - 3.0)):
            Box(2.2, 28.0, 11.0, mode=Mode.SUBTRACT)
        # Flush M3 Allen counterbore (-Y, Y=-8.0..-4.5) + M3 through bore + brass insert (+Y, Y=1.5..6.5)
        with Locations(Pos(clamp_x_mid, 0.0, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=1.65, height=17.0, mode=Mode.SUBTRACT)
        with Locations(Pos(clamp_x_mid, -6.25, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=2.95, height=3.5, mode=Mode.SUBTRACT)
        with Locations(Pos(clamp_x_mid, 4.0, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=5.0, mode=Mode.SUBTRACT)

    part = bp.part
    part.label = "Mod1B_Sliding_Focus_Tube_Baffles_PETG"
    part.color = Color(0.26, 0.29, 0.34)
    return [part] + _make_flush_m3_shcs("Mod1B_LensClamp", clamp_x_mid, bolt_z)


def _build_labyrinth_cartridge_blank(with_lever_slot=False):
    """Shared light-tight stepped-labyrinth cartridge outer body (X = -4.2..+4.2, slides from +Y)."""
    xh = P.cart_x_half_mm            # 4.2
    zh = P.cart_z_half_mm            # 21.5
    yf = P.cart_y_far_mm             # -22.5
    yr = P.cart_y_face_mm            # +32.0
    step = P.cart_labyrinth_step_mm  # 2.0

    with BuildPart() as bp:
        # 1. Main cartridge sled body inside Module 2 (Y = -22.5..+32.0, Z = -21.5..+21.5, X = -4.2..+4.2)
        with Locations(Pos(0.0, (yf + yr) / 2.0, 0.0)):
            Box(2 * xh, yr - yf, 2 * zh)
        # 2. Stepped 4.0 mm light-trap labyrinth tongue protruding 2.0 mm on +Z, -Z, and -Y inner edges!
        with Locations(Pos(0.0, (yf - step + yr) / 2.0, 0.0)):
            Box(4.0, yr - (yf - step), 2 * (zh + step))
        # 3. Stepped outer face-seal spigot lip seating inside Module 2's +Y recess (Y = +30.0..+32.0)
        with Locations(Pos(0.0, yr - 1.0, 0.0)):
            Box(12.0, 2.0, 2 * (zh + step))
        # 4. Oversized light-tight +Y outer overlap cap (Y = +32.0..+36.0)
        with Locations(Pos(0.0, yr + 2.0, 0.0)):
            Box(15.0, 4.0, 52.0)
        # Small ergonomic grip pull-tab at top of cap (+Y, Z = +24)
        with Locations(Pos(0.0, yr + 5.5, 22.0)):
            Box(13.0, 3.0, 8.0)

        if with_lever_slot:
            # Baffled side arc slot on +Y end-cap allowing live SK23 iris lever adjustment!
            with Locations(Pos(0.0, 27.0, 5.0)):
                Box(4.8, 22.0, 26.0, mode=Mode.SUBTRACT)
    return bp


def build_module_2_aperture_hub_and_cartridges():
    """
    Module 2 (Rev 3):
      - Light-tight stepped-labyrinth swappable cartridge bay at exact X = 0.0 mm
      - Installed Cartridge A: SK23 all-metal iris (Ø 37 x 7 mm) w/ live +Y lever slot
      - Companion Cartridge B (shown in Exploded view): 3D-printed window-mullion gobo at X = 0.0
      - Shared Ø 37.5 mm asymmetric biconvex condenser + bolted retaining ring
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
    yr = P.cart_y_face_mm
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
        # Outer contour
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

        # Flat machined +Y cartridge receiver flange boss (Y = +22..+32, X = -8..+8, Z = -27..+27)
        with Locations(Pos(0.0, 27.0, 0.0)):
            Box(16.0, 10.0, 54.0)

        # Wide flat 1/4"-20 tripod base pad ONLY (NO Arca-Swiss rail; rear flush at X = -36.0!)
        pad_z_top = -24.0
        pad_h = pad_z_top - P.tripod_pad_z_bottom_mm
        pad_z_mid = (pad_z_top + P.tripod_pad_z_bottom_mm) / 2.0
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, pad_z_mid)):
            Box(P.tripod_pad_len_x_mm, P.tripod_pad_width_y_mm, pad_h)

        # Captive M3 rear bayonet lock boss on LEFT HORIZONTAL (-Y, Z = 0, X = -36.0..-27.0 flush w/ bayonet!)
        with Locations(Pos(-31.5, -(r_flange + 2.5), 0.0)):
            Box(9.0, 12.0, 12.0)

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

        # Re-clear central bores & rear spigot
        with Locations(Pos(-19.5, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_retainer_od, height=14.2, mode=Mode.SUBTRACT)
        with Locations(Pos(-28.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_spigot_in, height=4.0, mode=Mode.SUBTRACT)
        with Locations(Pos(-33.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=28.2, height=6.5, mode=Mode.SUBTRACT)

        # === CUT LIGHT-TIGHT STEPPED-LABYRINTH CARTRIDGE RECEIVER SLOT (X = -4.2..+4.2, entry from +Y) ===
        # Trim anything protruding past flat receiver face Y = +32.0 in cartridge zone
        with Locations(Pos(0.0, yr + 3.0, 0.0)):
            Box(17.0, 6.0, 56.0, mode=Mode.SUBTRACT)
        # Main cartridge body pocket
        with Locations(Pos(0.0, (yf + yr) / 2.0 + 0.5, 0.0)):
            Box(2 * xh, yr - yf + 1.0, 2 * zh, mode=Mode.SUBTRACT)
        # Narrower stepped labyrinth groove (4.0 mm wide, 2.0 mm deeper along +Z, -Z, -Y!)
        with Locations(Pos(0.0, (yf - step + yr) / 2.0 + 0.5, 0.0)):
            Box(4.0, yr - (yf - step) + 1.0, 2 * (zh + step), mode=Mode.SUBTRACT)
        # Stepped outer +Y face-seal recess (Y = +30.0..+32.0)
        with Locations(Pos(0.0, yr - 1.0, 0.0)):
            Box(12.0, 2.2, 2 * (zh + step), mode=Mode.SUBTRACT)

        # 1/4"-20 tripod bushing pocket
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, P.tripod_pad_z_bottom_mm + P.tripod_bushing_len_mm / 2.0)):
            Cylinder(radius=P.tripod_bushing_od_mm / 2.0, height=P.tripod_bushing_len_mm + 0.1, mode=Mode.SUBTRACT)

        # Captive M3 radial lock bore on left horizontal (-Y, R = 31.8..46.5)
        with Locations(Pos(-32.0, -39.0, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=2.3, height=16.0, mode=Mode.SUBTRACT)

    hub = bp.part
    hub.label = "Mod2_Aperture_Hub_LabyrinthBay_Tripod_Bayonet_PETG"
    hub.color = Color(0.14, 0.15, 0.18)

    # Cartridge A: SK23 All-Metal Iris Light-Tight Cartridge (installed at X = 0.0!)
    cart_sk23_bp = _build_labyrinth_cartridge_blank(with_lever_slot=True)
    with cart_sk23_bp:
        # Internal SK23 circular pocket (Ø 37.0 x 7.0 mm centered at X = 0.0)
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=P.sk23_thickness_mm, mode=Mode.SUBTRACT)
            # Clear front/rear optical bore Ø 28.0 mm (retains SK23 securely inside cartridge!)
            Cylinder(radius=14.0, height=2 * xh + 1.0, mode=Mode.SUBTRACT)
    cart_sk23 = cart_sk23_bp.part
    cart_sk23.label = "Mod2_CartridgeA_SK23_Iris_LightTight_PETG"
    cart_sk23.color = Color(0.30, 0.34, 0.40)

    # Cartridge B: Companion 3D-Printed Window-Mullion Gobo Cartridge (exact same focal datum X = 0.0!)
    cart_gobo_bp = _build_labyrinth_cartridge_blank(with_lever_slot=False)
    with cart_gobo_bp:
        # Front & rear 45-deg light clearance recesses leaving a crisp 1.2 mm thick gobo plate at X = 0.0!
        with Locations(Pos(2.6, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=13.5, height=4.0, mode=Mode.SUBTRACT)
        with Locations(Pos(-2.6, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=13.5, height=4.0, mode=Mode.SUBTRACT)
        # Cut 4-pane theatrical window gobo cutouts through the 1.2 mm focal-plane plate (X = -0.6..+0.6)
        for sy in (-4.8, 4.8):
            for sz in (-4.8, 4.8):
                with Locations(Pos(0.0, sy, sz)):
                    Box(3.0, 6.8, 6.8, mode=Mode.SUBTRACT)
    cart_gobo = cart_gobo_bp.part
    cart_gobo.label = "Mod2_CartridgeB_3DP_Gobo_WindowDemo_PETG"
    cart_gobo.color = Color(0.45, 0.35, 0.58)  # subtle violet-slate so gobo cartridge stands out in Exploded view!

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

    return [hub, cart_sk23, retainer, lock_knob, lock_ins], cart_gobo


def build_module_3a_rear_flush_cob_and_deck():
    """
    Module 3A (Rev 3):
      - Hybrid male bayonet + side chevron-vented COB chamber
      - Horizontal-fin heatsink cage (100% open +/-Y left/right exhausts, 1.8 mm top/bottom air gap)
      - Integrated anti-snag rear 50 mm fan safety shroud FLUSH at X = -94.0 mm!
      - Monolithic rugged Top Control Deck (X = -94.0..-36.5 mm, Z = +35..+84 mm) over a
        5.0 mm open thermal tunnel, housing rear-facing ZK-5KX (w/ ~10 mm open fan plenum &
        large front/top/bottom grilles!), slide-in NP-FZ100, stacked LM2577 + NTC PCB, & power switch!
    """
    r_spigot = P.flange_spigot_dia_mm / 2.0
    r_cham = P.mod3a_chamber_od_mm / 2.0      # 34.0
    hs_half = P.hs_height_z_mm / 2.0          # 25.0
    z_gap = hs_half + P.hs_air_gap_mm         # 26.8
    z_cage_out = P.hs_cage_z_outer_mm         # 30.0
    rear_x = P.rear_flush_x_mm                # -94.0
    shroud_t = P.fan_shroud_thick_mm          # 3.5 (X = -94.0..-90.5)
    shroud_x_mid = rear_x + shroud_t / 2.0    # -92.25

    # 1. Main COB Body + Horizontal-Fin Heatsink Cage + Rear-Flush Fan Safety Shroud + Thermal Tunnel Pillars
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

        # 3 keyed quarter-turn bayonet lugs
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

        # Side (+/-Y) chevron light-trap vent shrouds on COB chamber (matches horizontal airflow!)
        for sign_y in (1.0, -1.0):
            with Locations(Pos(-43.0, sign_y * (r_cham + 1.0), 0.0)):
                Box(12.0, 7.0, 32.0)

        # Top & Bottom horizontal heatsink cage plates (Z = ±26.8..±30.0, X = -94.0..-47.7)
        # Leaves LEFT (-Y) and RIGHT (+Y) horizontal heatsink fin exits 100% OPEN!
        cage_len_x = abs(rear_x) - 47.7       # 46.3
        cage_x_mid = -47.7 - cage_len_x / 2.0 # -70.85
        plate_t = z_cage_out - z_gap          # 3.2
        for sign_z in (1.0, -1.0):
            with Locations(Pos(cage_x_mid, 0.0, sign_z * (z_gap + plate_t / 2.0))):
                Box(cage_len_x, 56.0, plate_t)
            # Transition shoulder into circular COB chamber
            with Locations(Pos(-49.0, 0.0, sign_z * 28.0)):
                Box(9.0, 50.0, 5.0)

        # Rear protective fan intake duct walls (X = -94.0..-82.7, framing rear 50 mm fan cleanly)
        duct_len_x = abs(rear_x) - 82.7       # 11.3
        duct_x_mid = -82.7 - duct_len_x / 2.0 # -88.35
        for sign_y in (1.0, -1.0):
            with Locations(Pos(duct_x_mid, sign_y * 26.5, 0.0)):
                Box(duct_len_x, 3.0, 56.0)

        # === INTEGRATED ANTI-SNAG REAR FAN SAFETY SHROUD FLUSH AT X = -94.0 mm (>82% open!) ===
        with BuildPart(mode=Mode.PRIVATE) as shroud_bp:
            with Locations(Pos(shroud_x_mid, 0.0, 0.0)):
                Box(shroud_t, 56.0, 60.0)
            with Locations(Pos(shroud_x_mid, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=23.5, height=shroud_t + 1.0, mode=Mode.SUBTRACT)
                Cylinder(radius=17.4, height=2.8)
                Cylinder(radius=15.6, height=3.2, mode=Mode.SUBTRACT)
                Cylinder(radius=10.4, height=2.8)
                Cylinder(radius=8.6, height=3.2, mode=Mode.SUBTRACT)
                Cylinder(radius=5.5, height=2.8)
            for deg in range(0, 180, 30):
                with Locations(Pos(shroud_x_mid, 0.0, 0.0) * Rot(deg, 0, 0)):
                    Box(2.8, 49.0, 1.8)
        body_bp.part = body_bp.part + shroud_bp.part

        # === 4 MASSIVE SHEAR PILLARS SUPPORTING MONOLITHIC TOP DECK OVER 5.0 mm THERMAL AIR TUNNEL ===
        # Connects cage top (Z = +30.0) to top control deck floor (Z = +35.0) at 4 wide corners
        # (leaves wide 36 mm thermal air-gap tunnel across the whole top of the heatsink!)
        for px, plen in [(-88.5, 11.0), (-42.5, 12.0)]:
            for sign_y in (1.0, -1.0):
                with Locations(Pos(px, sign_y * 23.0, 32.5)):
                    Box(plen, 10.0, 5.0)
        # Forward center-bridge buttress tying COB cylinder top (Z=34) directly into top deck floor (Z=35)
        with Locations(Pos(-42.5, 0.0, 33.5)):
            Box(11.0, 26.0, 3.0)

        # 4 AIR-GAPPED CORNER LOCATOR RIBS (1.8 mm air gap on top/bottom; +/-Y fin exits 100% OPEN!)
        rib_len_x = P.hs_depth_x_mm
        rib_x_mid = -47.7 - rib_len_x / 2.0
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                # Corner top/bottom locator rib (Z = ±25.0..±26.8)
                with Locations(Pos(rib_x_mid, sign_y * 23.0, sign_z * (hs_half + P.hs_air_gap_mm / 2.0))):
                    Box(rib_len_x, 4.0, P.hs_air_gap_mm)
                # Tiny corner side lip (leaves center 42 mm +/-Y fin exits 100% OPEN!)
                with Locations(Pos(rib_x_mid, sign_y * 26.2, sign_z * 24.0)):
                    Box(rib_len_x, 2.4, 5.6)
                # Fan rear axial corner stops (between fan -82.7 and duct)
                with Locations(Pos(-84.2, sign_y * 23.5, sign_z * 23.5)):
                    Box(3.0, 6.6, 6.6)
                # Forward heatsink axial stop pad at X = -47.7
                with Locations(Pos(-46.5, sign_y * 23.5, sign_z * 23.5)):
                    Box(2.4, 6.0, 6.0)

        # Cut side (+/-Y) angled chevron light-trap vents in COB chamber
        for sign_y in (1.0, -1.0):
            for vx in (-45.5, -41.5):
                with Locations(Pos(vx, sign_y * 29.0, 0.0) * Rot(0, 0, -sign_y * 42.0)):
                    Box(2.0, 10.0, 22.0, mode=Mode.SUBTRACT)
                with Locations(Pos(vx - 1.5, sign_y * (r_cham + 2.8), 0.0) * Rot(0, 0, sign_y * 32.0)):
                    Box(1.8, 5.5, 22.0, mode=Mode.SUBTRACT)

        # Strictly clear heatsink & fan envelopes
        with Locations(Pos(-60.2, 0.0, 0.0)):
            Box(P.hs_depth_x_mm, P.hs_width_y_mm, P.hs_height_z_mm, mode=Mode.SUBTRACT)
        with Locations(Pos(-77.7, 0.0, 0.0)):
            Box(P.fan_thick_mm, P.fan_size_mm, P.fan_size_mm, mode=Mode.SUBTRACT)

    cob_body = body_bp.part
    cob_body.label = "Mod3A_Bayonet_COB_HorizFinCage_FanShroud_PETG"
    cob_body.color = Color(0.20, 0.22, 0.26)

    # 2. Monolithic Rugged Rear-Flush Top Control Deck (X = -94.0..-36.5, Z = +35.0..+84.0, Y = -71.5..+68.5)
    w = P.deck_wall_mm                                    # 3.2 mm rugged walls
    dx = P.deck_x_front_mm - P.deck_x_rear_mm             # 57.5 mm
    dx_mid = (P.deck_x_front_mm + P.deck_x_rear_mm) / 2.0 # -65.25
    dy = P.deck_y_right_mm - P.deck_y_left_mm             # 140.0 mm
    dy_mid = (P.deck_y_right_mm + P.deck_y_left_mm) / 2.0 # -1.5
    dz = P.deck_z_top_mm - P.deck_z_bottom_mm             # 49.0 mm
    dz_mid = (P.deck_z_top_mm + P.deck_z_bottom_mm) / 2.0 # +59.5

    # Bay Y layout inside monolithic top deck:
    #   Right bay (ZK-5KX 79 mm bezel / 75 mm cutout): Y = -11.7 .. +65.3 (interior 77.0 mm wide, centered Y = +26.8)
    #   Divider #1: Y = -14.7 .. -11.7 (3.0 mm)
    #   Center-Left bay (Stacked LM2577 + NTC PCB + Rear Power Switch): Y = -43.2 .. -14.7 (28.5 mm wide, centered Y = -28.95)
    #   Divider #2: Y = -45.6 .. -43.2 (2.4 mm)
    #   Left outer bay (Slide-in Sony NP-FZ100): Y = -68.3 .. -45.6 (22.7 mm wide, centered Y = -56.95)
    zk_y_mid = 26.8
    pcb_y_mid = -28.95
    batt_y_mid = -56.95

    with BuildPart() as deck_bp:
        # Outer monolithic rugged enclosure box
        with Locations(Pos(dx_mid, dy_mid, dz_mid)):
            Box(dx, dy, dz)
        # External protective top edge bumper rails
        for ry in (-68.0, 65.0):
            with Locations(Pos(dx_mid, ry, P.deck_z_top_mm + 0.8)):
                Box(dx - 4.0, 5.0, 1.6)

        # === BAY 1: ZK-5KX + DEDICATED ~10 mm OPEN COOLING PLENUM FOR BUILT-IN ZK FAN ===
        # Main internal chamber (X = -90.8..-39.7, Y = -11.7..+65.3, Z = +38.2..+80.8)
        with Locations(Pos(dx_mid, zk_y_mid, dz_mid)):
            Box(dx - 2 * w, 77.0, dz - 2 * w, mode=Mode.SUBTRACT)
        # Verified 75 x 39 mm rear (-X) panel cutout flush at X = -94.0 mm!
        with Locations(Pos(P.deck_x_rear_mm + w / 2.0, zk_y_mid, dz_mid)):
            Box(w + 1.0, P.zk5kx_cutout_y_mm, P.zk5kx_cutout_z_mm, mode=Mode.SUBTRACT)
        # HUGE FRONT (+X) FAN EXHAUST/INTAKE GRILLE directly opposite ZK-5KX's internal mini fan!
        for gz in range(44, 78, 6):
            with Locations(Pos(P.deck_x_front_mm - w / 2.0, zk_y_mid, gz)):
                Box(w + 1.5, 62.0, 3.4, mode=Mode.SUBTRACT)
        # TOP (+Z) & BOTTOM (-Z into 5 mm thermal tunnel) VENT SLOTS over ZK-5KX rear cooling plenum (X = -54..-40)!
        for gy in range(-4, 60, 8):
            with Locations(Pos(-47.0, gy, P.deck_z_top_mm - w / 2.0)):
                Box(14.0, 4.5, w + 1.5, mode=Mode.SUBTRACT)
            with Locations(Pos(-47.0, gy, P.deck_z_bottom_mm + w / 2.0)):
                Box(14.0, 4.5, w + 1.5, mode=Mode.SUBTRACT)
        # Side (+Y) cooling louvers aligned with ZK-5KX fan plenum
        for gz in range(44, 76, 7):
            with Locations(Pos(-46.5, P.deck_y_right_mm - w / 2.0, gz)):
                Box(13.0, w + 1.5, 3.8, mode=Mode.SUBTRACT)

        # === BAY 2: STACKED LM2577 + NTC/IRLZ24N PCB + REAR POWER ROCKER SWITCH ===
        with Locations(Pos(dx_mid, pcb_y_mid, dz_mid)):
            Box(dx - 2 * w, 28.5, dz - 2 * w, mode=Mode.SUBTRACT)
        # Rear (-X) Main Power Rocker Switch cutout flush at X = -94.0 (Y = -28.95, Z = +66.5)
        with Locations(Pos(P.deck_x_rear_mm + w / 2.0, pcb_y_mid, 66.5)):
            Box(w + 1.0, P.switch_cutout_y_mm, P.switch_cutout_z_mm, mode=Mode.SUBTRACT)
        # Top trimpot adjustment & ventilation slots over NTC / LM2577 bay
        for gx in (-78.0, -68.0, -58.0, -48.0):
            with Locations(Pos(gx, pcb_y_mid, P.deck_z_top_mm - w / 2.0)):
                Box(5.5, 18.0, w + 1.5, mode=Mode.SUBTRACT)

        # === BAY 3: REAR-LOADING SLIDE-IN SONY NP-FZ100 BATTERY SLOT (FLUSH AT X = -94.0!) ===
        # Open at rear -X = -94.0 back to X = -42.3 (length 51.7 mm + 0.3 mm seating margin -> 52.0 mm)
        with Locations(Pos(-68.5, batt_y_mid, dz_mid)):
            Box(52.5, P.batt_thick_y_mm, P.batt_height_z_mm, mode=Mode.SUBTRACT)
        # Thumb-pull extraction scallop on outer -Y rear wall
        with Locations(Pos(P.deck_x_rear_mm + 7.5, P.deck_y_left_mm + w / 2.0, dz_mid)):
            Box(15.0, w + 1.5, 22.0, mode=Mode.SUBTRACT)
        # Wire pass-through slot in floor of control deck into forward pillar toward COB/fan
        with Locations(Pos(-42.5, 0.0, P.deck_z_bottom_mm + w / 2.0)):
            Box(8.0, 14.0, w + 1.5, mode=Mode.SUBTRACT)

    deck = deck_bp.part
    deck.label = "Mod3A_Monolithic_RearFlush_TopControlDeck_PETG"
    deck.color = Color(0.24, 0.27, 0.31)

    return [cob_body, deck]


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

    # 2. SK23 All-Metal Mechanical Iris Proxy (Ø 37.0 x 7.0 mm inside Cartridge A, lever out +Y!)
    with BuildPart() as sk23_bp:
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=P.sk23_thickness_mm)
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0, height=P.sk23_thickness_mm + 0.5, mode=Mode.SUBTRACT)
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0 + 0.5, height=1.2)
            Cylinder(radius=P.sk23_demo_aperture_mm / 2.0, height=2.0, mode=Mode.SUBTRACT)
        # Actuation lever pointing cleanly out the +Y side of Cartridge A (+15 deg up from horizontal +Y)
        ang_deg = 15.0
        ang_rad = math.radians(ang_deg)
        lever_len = 32.0
        r_mid = P.sk23_od_mm / 2.0 + lever_len / 2.0 - 0.5
        ly = r_mid * math.cos(ang_rad)
        lz = r_mid * math.sin(ang_rad)
        # Rotate Z-axis cylinder to +Y then tilt +15 deg toward +Z -> Rot(-(90 - ang_deg), 0, 0)
        with Locations(Pos(0.0, ly, lz) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=P.sk23_lever_dia_mm / 2.0, height=lever_len)
        tip_r = P.sk23_od_mm / 2.0 + lever_len - 1.5
        with Locations(Pos(0.0, tip_r * math.cos(ang_rad), tip_r * math.sin(ang_rad)) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=3.2, height=5.0)
    sk23 = sk23_bp.part
    sk23.label = "HW_PROXY_SK23_Metal_Iris_37x7mm"
    sk23.color = Color(0.55, 0.60, 0.68)
    proxies.append(sk23)

    # 3. Shared Ø 37.5 mm Asymmetric Biconvex Condenser Proxy (exact thickness/focal length TBD!)
    r_c = P.condenser_od_mm / 2.0
    sag_rear = 2.4
    sag_front = 3.6
    R_rear = (r_c * r_c + sag_rear * sag_rear) / (2.0 * sag_rear)
    R_front = (r_c * r_c + sag_front * sag_front) / (2.0 * sag_front)
    x_rear_apex = P.condenser_x_rear_rim_mm - sag_rear    # -14.8
    x_front_apex = P.condenser_x_front_rim_mm + sag_front # -5.6 (1.4 mm clear behind cartridge X=-4.2!)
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

    # 5. Cut Pentium III Heatsink Proxy — ROTATED 90 DEG FOR HORIZONTAL FINS (+/-Y OPEN EXHAUSTS!)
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

    # 7. 50 x 50 x 10 mm Rear Axial Fan Proxy (X = -82.7..-72.7, protected by shroud at -94.0)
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

    # 8. Verified Hosyond ZK-5KX Proxy (79 x 43 x 48 mm) — FACING REARWARD (-X) FLUSH AT X = -94.0!
    dz_mid = (P.deck_z_top_mm + P.deck_z_bottom_mm) / 2.0  # +59.5
    zk_y_mid = 26.8
    with BuildPart() as zk_bp:
        # 45 mm internal body (X = -94.0..-49.0 -> leaves 9.3 mm open plenum before front grille!)
        with Locations(Pos(P.deck_x_rear_mm + P.zk5kx_body_depth_x_mm / 2.0, zk_y_mid, dz_mid)):
            Box(P.zk5kx_body_depth_x_mm, P.zk5kx_cutout_y_mm, P.zk5kx_cutout_z_mm)
        # 3 mm front bezel flush on rear face (X = -97.0..-94.0 -> total 48 mm depth!)
        with Locations(Pos(P.deck_x_rear_mm - 1.5, zk_y_mid, dz_mid)):
            Box(3.0, P.zk5kx_bezel_y_mm, P.zk5kx_bezel_z_mm)
        # Rotary dimmer encoder knob pointing rearward (-X) for operator right hand!
        with Locations(Pos(P.deck_x_rear_mm - 8.0, zk_y_mid + 24.0, dz_mid - 5.0) * Rot(0, 90, 0)):
            Cylinder(radius=6.0, height=10.0)
        # Visual proxy of ZK-5KX's own built-in mini cooling fan on its +X face (X = -49.0..-46.5, facing open plenum!)
        with Locations(Pos(-47.75, zk_y_mid - 14.0, dz_mid) * Rot(0, 90, 0)):
            Cylinder(radius=11.0, height=2.5)
    zk_body = zk_bp.part
    zk_body.label = "HW_PROXY_ZK5KX_79x43x48mm_WithInternalFan"
    zk_body.color = Color(0.11, 0.13, 0.16)
    proxies.append(zk_body)

    with BuildPart() as lcd_bp:
        with Locations(Pos(P.deck_x_rear_mm - 3.3, zk_y_mid - 9.0, dz_mid + 3.0)):
            Box(0.6, 38.0, 23.0)
    zk_lcd = lcd_bp.part
    zk_lcd.label = "HW_PROXY_ZK5KX_LCD_Screen"
    zk_lcd.color = Color(0.15, 0.68, 0.85)
    proxies.append(zk_lcd)

    # 9. Verified Official Sony NP-FZ100 Battery Proxy (51.7 x 38.7 x 22.7 mm, rear flush at X = -94.0!)
    batt_y_mid = -56.95
    with BuildPart() as batt_bp:
        with Locations(Pos(P.deck_x_rear_mm + P.batt_len_x_mm / 2.0, batt_y_mid, dz_mid)):
            Box(P.batt_len_x_mm, P.batt_thick_y_mm, P.batt_height_z_mm)
    batt = batt_bp.part
    batt.label = "HW_PROXY_Sony_NP_FZ100_51_7x38_7x22_7"
    batt.color = Color(0.16, 0.18, 0.22)
    proxies.append(batt)

    with BuildPart() as stripe_bp:
        with Locations(Pos(P.deck_x_rear_mm - 0.3, batt_y_mid, dz_mid + 8.0)):
            Box(0.6, P.batt_thick_y_mm - 2.0, 5.0)
    stripe = stripe_bp.part
    stripe.label = "HW_PROXY_NP_FZ100_Orange_Accent"
    stripe.color = Color(0.90, 0.42, 0.10)
    proxies.append(stripe)

    # 10. Main Power Rocker Switch Proxy (rear -X flush between NP-FZ100 & ZK-5KX!)
    pcb_y_mid = -28.95
    with BuildPart() as sw_bp:
        with Locations(Pos(P.deck_x_rear_mm + 4.5, pcb_y_mid, 66.5)):
            Box(9.0, P.switch_cutout_y_mm, P.switch_cutout_z_mm)
        with Locations(Pos(P.deck_x_rear_mm - 2.0, pcb_y_mid, 66.5)):
            Box(4.0, P.switch_cutout_y_mm + 2.0, P.switch_cutout_z_mm + 2.0)
    sw = sw_bp.part
    sw.label = "HW_PROXY_Main_Power_Rocker_Switch"
    sw.color = Color(0.80, 0.16, 0.16)
    proxies.append(sw)

    # 11. Stacked LM2577 Boost PCB (lower shelf, Z = 38.2..51.2) & NTC/IRLZ24N Fan PCB (upper shelf, Z = 56..69)
    # LM2577 sits flush on deck floor Z = 38.2 (X = -88..-42)
    with BuildPart() as lm_bp:
        with Locations(Pos(-65.0, pcb_y_mid, 38.2 + P.lm2577_height_z_mm / 2.0)):
            Box(P.lm2577_len_x_mm, P.lm2577_width_y_mm, P.lm2577_height_z_mm)
    lm_pcb = lm_bp.part
    lm_pcb.label = "HW_PROXY_LM2577_46x26x13mm_Boost_PCB"
    lm_pcb.color = Color(0.13, 0.52, 0.26)
    proxies.append(lm_pcb)

    # NTC/IRLZ24N Fan PCB sits against inner divider wall Y = -14.7 & forward of power switch (X = -72..-42)!
    with BuildPart() as ntc_bp:
        with Locations(Pos(-57.0, -14.7 - P.ntc_pcb_width_y_mm / 2.0, 56.0 + P.ntc_pcb_height_z_mm / 2.0)):
            Box(P.ntc_pcb_len_x_mm, P.ntc_pcb_width_y_mm, P.ntc_pcb_height_z_mm)
    ntc_pcb = ntc_bp.part
    ntc_pcb.label = "HW_PROXY_NTC_IRLZ24N_Fan_PCB"
    ntc_pcb.color = Color(0.15, 0.38, 0.68)
    proxies.append(ntc_pcb)

    return proxies


def build_concept_assembly(exploded=False):
    """Assemble Milestone 1 Rev 3 concept mockup (optionally exploded w/ swappable gobo cartridge demo!)."""
    mod1a_parts = build_module_1a_outer_barrel()
    mod1b_parts = build_module_1b_sliding_tube()
    mod2_parts, cart_gobo = build_module_2_aperture_hub_and_cartridges()
    mod3a_parts = build_module_3a_rear_flush_cob_and_deck()
    hw_proxies = build_hardware_proxies()

    if not exploded:
        all_parts = mod2_parts + mod1a_parts + mod1b_parts + mod3a_parts + hw_proxies
        return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v3", children=all_parts)

    shifted = []

    def _shift(items, dx=0.0, dy=0.0, dz=0.0):
        for it in items:
            c = it.moved(Pos(dx, dy, dz))
            c.label = it.label
            c.color = it.color
            shifted.append(c)

    # Module 2 anchored at X = 0
    _shift([mod2_parts[0], mod2_parts[3], mod2_parts[4]], 0, 0, 0)  # Hub + horizontal bayonet knob
    _shift([mod2_parts[1]], 0, 48, 0)                                # Cartridge A (SK23) pulled right (+Y) out of labyrinth slot!
    _shift([cart_gobo], 0, 96, 0)                                    # Cartridge B (3D-Printed Window Gobo) beside it for swap demo!
    _shift([mod2_parts[2]], -22, 0, 0)                               # Condenser retaining ring
    # Module 1A & 1B forward (+X)
    _shift(mod1a_parts, 38, 0, 0)
    _shift(mod1b_parts, 82, 0, 0)
    # Module 3A rearward (-X), Top Control Deck lifted up (+Z) to show 5 mm thermal tunnel & horizontal fins!
    _shift([mod3a_parts[0]], -48, 0, 0)
    _shift([mod3a_parts[1]], -48, 0, 26)

    proxy_shifts = {
        "HW_PROXY_Reflecta_90mm_Barrel": (118, 0, 0),
        "HW_PROXY_Reflecta_Front_Glass": (118, 0, 0),
        "HW_PROXY_SK23_Metal_Iris_37x7mm": (0, 48, 0),              # stays inside Cartridge A!
        "HW_PROXY_Condenser_37_5mm_Asym_Biconvex": (-12, 0, 0),
        "HW_PROXY_Tripod_1_4_20_Brass_Bushing": (0, 0, -14),
        "HW_PROXY_Pentium3_Cut_Heatsink_HorizFins_50x50x25": (-64, 0, 0),
        "HW_PROXY_COB_12_4W_Ceramic": (-58, 0, 0),
        "HW_PROXY_COB_12_4W_Phosphor_LES": (-58, 0, 0),
        "HW_PROXY_Fan_50mm_12V_RearIntake": (-82, 0, 0),
        "HW_PROXY_ZK5KX_79x43x48mm_WithInternalFan": (-76, 0, 26),
        "HW_PROXY_ZK5KX_LCD_Screen": (-76, 0, 26),
        "HW_PROXY_Sony_NP_FZ100_51_7x38_7x22_7": (-86, 0, 26),
        "HW_PROXY_NP_FZ100_Orange_Accent": (-86, 0, 26),
        "HW_PROXY_Main_Power_Rocker_Switch": (-68, 0, 26),
        "HW_PROXY_LM2577_46x26x13mm_Boost_PCB": (-48, 0, 44),
        "HW_PROXY_NTC_IRLZ24N_Fan_PCB": (-48, 0, 56),
    }
    for pr in hw_proxies:
        dx, dy, dz = proxy_shifts.get(pr.label, (0, 0, 0))
        _shift([pr], dx, dy, dz)

    return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v3_EXPLODED", children=shifted)


result = build_concept_assembly(exploded=False)
