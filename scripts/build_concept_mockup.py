"""
CONCEPT MOCKUP GENERATOR (Rev 4) — Milestone 1 Mini Leko Projector (Modules 1 + 2 + 3A)

WARNING — CONCEPT MOCKUP ONLY (NOT FOR FINAL PRINTING):
  - Standard COTS hardware proxies use verified datasheet dimensions:
      * Hosyond ZK-5KX: 79 x 43 x 48 mm (75 x 39 mm cutout, 45 mm behind-bezel + internal fan)
      * Sony NP-FZ100: 51.7 x 38.7 x 22.7 mm
      * SK23 Metal Iris: Ø 37.0 x 7.0 mm
      * Compact LM2577 Boost: 46 x 26 x 13 mm
  - Critical optical/lens/condenser/post-cut heatsink dimensions remain placeholders
    until physically measured in Phase 3 (docs/MEASUREMENTS.md stays strictly TBD).

Rev 4 Highlights:
  1. Permanent Reflecta 90 mm lens retention: clean, uninterrupted circular stepped
     cinema barrel (Module 1B) + sleek circular front retaining bezel ring — zero
     ugly front clamping lugs/screws! Only ONE ergonomic focus-lock knob on Module 1A.
  2. Flush pro-telephoto circular drop-in filter bay (Module 2): ZERO rectangle popping
     out! Cartridge A (SK23 iris) and Cartridge B (3D-printed window gobo) both have
     curved outer caps machined flush to R = 34.0 mm with a 4-bounce internal stepped
     labyrinth light trap at exact X = 0.0 mm.
  3. Ultra-slim 85 mm sculpted dorsal canopy (Module 3A) with chamfered roofline and a
     concentric R = 39.5 mm concave belly hugging the circular optical barrel cleanly
     (clears bayonet twist!). Rear-facing ZK-5KX sits flush with the 50 mm fan shroud
     (with 11 mm open cooling plenum + large vents); side-loading NP-FZ100 + stacked
     LM2577/NTC PCBs + side power switch live inside the tapered forward dorsal hood
     above the barrel — cutting width from 140 mm to 85 mm and centering CoM on tripod!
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

    clamp_x_mid = P.mod1a_x_front_mm - P.mod1a_clamp_len_mm / 2.0  # 68.0 (36 mm ahead of canopy nose!)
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
    r_land = P.mod1a_bore_mm / 2.0      # 27.0
    r_relief = r_land - 0.35            # 26.65
    r_lens = P.reflecta_od_mm / 2.0     # 21.25
    r_sleeve = 25.0                     # sleek circular OD 50.0 mm lens sleeve

    # Uninterrupted circular cinema barrel from X = 28..125 mm with 3 macro 45-deg baffles + V-grooves!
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
        (64.0, 20.8),                   # rear axial seating shoulder for Reflecta 90 mm lens
        (64.0, r_lens),                 # precision permanent lens seat (X = 64..125 mm)
        (P.mod1b_x_front_mm, r_lens),
        # Sleek stepped circular cinema exterior (NO clamping ears or slits!)
        (P.mod1b_x_front_mm, r_sleeve),
        (82.0, r_sleeve),
        (79.0, r_land),                 # crisp 45-deg step down to lens sleeve
        (62.0, r_land),
        (61.0, r_relief),
        (43.0, r_relief),
        (42.0, r_land),
        (28.0, r_land),
    ]
    body = _revolve_x_profile(pts)

    with BuildPart() as bp:
        bp.part = body
        # Subtle anti-rotation keyway slot along bottom (-Z)
        with Locations(Pos(55.0, 0.0, -(r_land - P.mod1b_key_depth_mm / 2.0))):
            Box(56.0, P.mod1b_key_width_mm, P.mod1b_key_depth_mm + 0.4, mode=Mode.SUBTRACT)

    part = bp.part
    part.label = "Mod1B_Sleek_Sliding_Tube_Baffles_PETG"
    part.color = Color(0.26, 0.29, 0.34)

    # Clean circular front retaining trim bezel ring (X = 125.0..133.5 mm — locks Reflecta front rim prettily!)
    r_rim = P.reflecta_front_rim_od_mm / 2.0  # 22.75
    bezel_pts = [
        (125.0, r_rim),
        (132.0, r_rim),
        (132.0, 20.0),          # sleek front chamfered retaining lip holding lens cleanly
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
    r_hub = P.mod2_od_mm / 2.0       # 34.0 exact outer barrel radius!
    xh = P.cart_x_half_mm            # 4.2
    zh = P.cart_z_half_mm            # 21.0
    yf = P.cart_y_far_mm             # -22.5
    step = P.cart_labyrinth_step_mm  # 2.0

    with BuildPart() as bp:
        # 1. Main internal sled body (X = -4.2..+4.2, Z = -21..+21, Y = -22.5..+36)
        with Locations(Pos(0.0, (yf + 36.0) / 2.0, 0.0)):
            Box(2 * xh, 36.0 - yf, 2 * zh)
        # 2. Stepped 4.0 mm 4-bounce light-trap labyrinth tongue on +Z, -Z, -Y inner edges!
        with Locations(Pos(0.0, (yf - step + 36.0) / 2.0, 0.0)):
            Box(4.0, 36.0 - (yf - step), 2 * (zh + step))
        # 3. Stepped outer curved face-seal shoulder (Y = +29.5..+36.0, X = -6.2..+6.2, Z = -23..+23)
        with Locations(Pos(0.0, 32.75, 0.0)):
            Box(12.4, 6.5, 2 * (zh + step))
        # INTERSECT with exact Module 2 cylinder (R = 34.0 mm) -> 100% FLUSH CURVED BARREL CAP!
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_hub, height=16.0, mode=Mode.INTERSECT)
        # Subtle recessed fingernail/thumb pull groove at top of curved cap (keeps cylinder 100% flush!)
        with Locations(Pos(0.0, r_hub - 0.3, 18.0)):
            Box(7.0, 2.2, 4.5, mode=Mode.SUBTRACT)

        if with_lever_slot:
            # Slim curved arc slot ONLY for the 3.5 mm SK23 iris lever pin on +Y side!
            with Locations(Pos(0.0, 26.0, 4.0)):
                Box(4.6, 20.0, 22.0, mode=Mode.SUBTRACT)
    return bp


def build_module_2_aperture_hub_and_cartridges():
    """
    Module 2 (Rev 4):
      - 100% PURE CIRCULAR Ø 68 mm barrel (ZERO rectangular box popping out!)
      - Flush curved drop-in labyrinth cartridge bay at exact X = 0.0 mm
      - Installed Cartridge A: SK23 metal iris (Ø 37 x 7 mm) flush at R = 34.0 mm
      - Companion Cartridge B (Exploded view): 3D-printed window-mullion gobo flush at R = 34.0 mm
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

        # Wide flat 1/4"-20 tripod base pad ONLY (NO Arca-Swiss rail; rear flush at X = -36.0)
        pad_z_top = -24.0
        pad_h = pad_z_top - P.tripod_pad_z_bottom_mm
        pad_z_mid = (pad_z_top + P.tripod_pad_z_bottom_mm) / 2.0
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, pad_z_mid)):
            Box(P.tripod_pad_len_x_mm, P.tripod_pad_width_y_mm, pad_h)

        # Captive M3 rear bayonet lock boss on LEFT HORIZONTAL (-Y, Z = 0, X = -36..-27)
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

        # Re-clear central bores
        with Locations(Pos(-19.5, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_retainer_od, height=14.2, mode=Mode.SUBTRACT)
        with Locations(Pos(-28.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_spigot_in, height=4.0, mode=Mode.SUBTRACT)
        with Locations(Pos(-33.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=28.2, height=6.5, mode=Mode.SUBTRACT)

        # === CUT FLUSH CURVED DROP-IN LABYRINTH RECEIVER SLOT (+Y entry, zero exterior bulge!) ===
        with Locations(Pos(0.0, (yf + 36.0) / 2.0, 0.0)):
            Box(2 * xh, 36.0 - yf, 2 * zh, mode=Mode.SUBTRACT)
        with Locations(Pos(0.0, (yf - step + 36.0) / 2.0, 0.0)):
            Box(4.0, 36.0 - (yf - step), 2 * (zh + step), mode=Mode.SUBTRACT)
        # Outer stepped curved light-seal shoulder recess (Y = +29.5..+36.0)
        with Locations(Pos(0.0, 32.75, 0.0)):
            Box(12.4, 6.5, 2 * (zh + step), mode=Mode.SUBTRACT)

        # 1/4"-20 tripod bushing pocket
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, P.tripod_pad_z_bottom_mm + P.tripod_bushing_len_mm / 2.0)):
            Cylinder(radius=P.tripod_bushing_od_mm / 2.0, height=P.tripod_bushing_len_mm + 0.1, mode=Mode.SUBTRACT)

        # Captive M3 bayonet lock bore (-Y horizontal)
        with Locations(Pos(-32.0, -39.0, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=2.3, height=16.0, mode=Mode.SUBTRACT)

    hub = bp.part
    hub.label = "Mod2_PureCircular_FlushFilterHub_Tripod_Bayonet_PETG"
    hub.color = Color(0.14, 0.15, 0.18)

    # Cartridge A: Flush Curved SK23 Iris Cartridge (R = 34.0 mm seamless!)
    cart_sk23_bp = _build_flush_circular_cartridge(with_lever_slot=True)
    with cart_sk23_bp:
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=P.sk23_thickness_mm, mode=Mode.SUBTRACT)
            Cylinder(radius=14.0, height=2 * xh + 1.0, mode=Mode.SUBTRACT)
    cart_sk23 = cart_sk23_bp.part
    cart_sk23.label = "Mod2_CartridgeA_FlushCircular_SK23_Iris_PETG"
    cart_sk23.color = Color(0.28, 0.32, 0.38)

    # Cartridge B: Companion Flush Curved 3D-Printed Window-Mullion Gobo Cartridge (exact X = 0.0!)
    cart_gobo_bp = _build_flush_circular_cartridge(with_lever_slot=False)
    with cart_gobo_bp:
        with Locations(Pos(2.6, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=13.5, height=4.0, mode=Mode.SUBTRACT)
        with Locations(Pos(-2.6, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=13.5, height=4.0, mode=Mode.SUBTRACT)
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

    return [hub, cart_sk23, retainer, lock_knob, lock_ins], cart_gobo


def build_module_3a_sculpted_dorsal_canopy():
    """
    Module 3A (Rev 4):
      - Hybrid male bayonet + side chevron-vented COB chamber
      - Horizontal-fin heatsink cage (+/-Y 100% open exhausts, 1.8 mm air-gapped corners)
      - Rear-flush 50 mm fan safety shroud (>82% open, X = -94.0 mm)
      - Ultra-slim 85.4 mm wide Sculpted Dorsal Canopy (concentric R = 39.5 mm curved belly!):
          * Rear bay (X = -94..-38): centered rear-facing ZK-5KX + 11 mm open fan plenum & grilles!
          * Solid thermal divider bulkhead (X = -38..-35)
          * Tapered forward hood (X = -35..+32, hugs barrel): side-loading Sony NP-FZ100 (-Y)
            + stacked LM2577 & NTC/IRLZ24N PCBs (+Y) + right-side red power switch!
    """
    r_spigot = P.flange_spigot_dia_mm / 2.0
    r_cham = P.mod3a_chamber_od_mm / 2.0
    hs_half = P.hs_height_z_mm / 2.0
    z_gap = hs_half + P.hs_air_gap_mm
    z_cage_out = P.hs_cage_z_outer_mm
    rear_x = P.rear_flush_x_mm
    shroud_t = P.fan_shroud_thick_mm
    shroud_x_mid = rear_x + shroud_t / 2.0

    # 1. COB Chamber + Horizontal-Fin Heatsink Cage + Rear-Flush Fan Safety Shroud + 4 Shear Pillars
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

        for sign_y in (1.0, -1.0):
            with Locations(Pos(-43.0, sign_y * (r_cham + 1.0), 0.0)):
                Box(12.0, 7.0, 32.0)

        cage_len_x = abs(rear_x) - 47.7
        cage_x_mid = -47.7 - cage_len_x / 2.0
        plate_t = z_cage_out - z_gap
        for sign_z in (1.0, -1.0):
            with Locations(Pos(cage_x_mid, 0.0, sign_z * (z_gap + plate_t / 2.0))):
                Box(cage_len_x, 56.0, plate_t)
            with Locations(Pos(-49.0, 0.0, sign_z * 28.0)):
                Box(9.0, 50.0, 5.0)

        duct_len_x = abs(rear_x) - 82.7
        duct_x_mid = -82.7 - duct_len_x / 2.0
        for sign_y in (1.0, -1.0):
            with Locations(Pos(duct_x_mid, sign_y * 26.5, 0.0)):
                Box(duct_len_x, 3.0, 56.0)

        # Integrated anti-snag rear 50 mm fan safety shroud flush at X = -94.0 mm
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

        # 4 heavy corner shear pillars + forward bridge supporting sculpted dorsal canopy over 5 mm thermal tunnel
        for px, plen in [(-88.5, 11.0), (-42.5, 12.0)]:
            for sign_y in (1.0, -1.0):
                with Locations(Pos(px, sign_y * 23.0, 32.5)):
                    Box(plen, 10.0, 5.0)
        with Locations(Pos(-42.5, 0.0, 33.5)):
            Box(11.0, 26.0, 3.0)

        # 4 air-gapped corner locator ribs (leaves +/-Y horizontal fin exits 100% OPEN!)
        rib_len_x = P.hs_depth_x_mm
        rib_x_mid = -47.7 - rib_len_x / 2.0
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                with Locations(Pos(rib_x_mid, sign_y * 23.0, sign_z * (hs_half + P.hs_air_gap_mm / 2.0))):
                    Box(rib_len_x, 4.0, P.hs_air_gap_mm)
                with Locations(Pos(rib_x_mid, sign_y * 26.2, sign_z * 24.0)):
                    Box(rib_len_x, 2.4, 5.6)
                with Locations(Pos(-84.2, sign_y * 23.5, sign_z * 23.5)):
                    Box(3.0, 6.6, 6.6)
                with Locations(Pos(-46.5, sign_y * 23.5, sign_z * 23.5)):
                    Box(2.4, 6.0, 6.0)

        for sign_y in (1.0, -1.0):
            for vx in (-45.5, -41.5):
                with Locations(Pos(vx, sign_y * 29.0, 0.0) * Rot(0, 0, -sign_y * 42.0)):
                    Box(2.0, 10.0, 22.0, mode=Mode.SUBTRACT)
                with Locations(Pos(vx - 1.5, sign_y * (r_cham + 2.8), 0.0) * Rot(0, 0, sign_y * 32.0)):
                    Box(1.8, 5.5, 22.0, mode=Mode.SUBTRACT)

        with Locations(Pos(-60.2, 0.0, 0.0)):
            Box(P.hs_depth_x_mm, P.hs_width_y_mm, P.hs_height_z_mm, mode=Mode.SUBTRACT)
        with Locations(Pos(-77.7, 0.0, 0.0)):
            Box(P.fan_thick_mm, P.fan_size_mm, P.fan_size_mm, mode=Mode.SUBTRACT)

    cob_body = body_bp.part
    cob_body.label = "Mod3A_Bayonet_COB_HorizFinCage_FanShroud_PETG"
    cob_body.color = Color(0.20, 0.22, 0.26)

    # 2. Ultra-Slim 85.4 mm Sculpted Dorsal Canopy (concentric R = 39.5 mm curved belly over circular barrel!)
    w = P.canopy_wall_mm                 # 3.2 mm
    wy = P.canopy_width_y_mm             # 85.4 mm (Y = -42.7..+42.7)
    wy_half = wy / 2.0                   # 42.7

    # Build sculpted side-elevation profile on Plane.XZ & extrude symmetrically across Y = -42.7..+42.7
    # Profile tapers smoothly from rear ZK deck (Z=84) down to sleek cinema hood (Z=77) + chamfered nose!
    with BuildPart() as canopy_bp:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                pts_xz = [
                    (-94.0, 35.0),     # Rear flush bottom (sits on 5 mm thermal tunnel pillars!)
                    (-36.5, 35.0),     # Ends behind Module 2 bayonet (-36.0)
                    (-36.5, 39.5),     # Steps up onto concentric barrel arch (R = 39.5 mm!)
                    (32.0, 39.5),      # Forward belly bottom (will be cut concentrically to R = 39.5!)
                    (32.0, 70.0),      # Sleek front nose vertical face
                    (25.0, 77.0),      # 45-deg cinema front nose bevel
                    (-29.5, 77.0),     # Forward dorsal hood roof
                    (-36.5, 84.0),     # 45-deg transition ramp up to rear ZK-5KX deck
                    (-94.0, 84.0),     # Rear ZK-5KX roofline
                ]
                for i in range(len(pts_xz)):
                    Line(pts_xz[i], pts_xz[(i + 1) % len(pts_xz)])
            make_face()
        extrude(amount=wy_half, both=True)

        # Sculpt longitudinal 45-deg top side chamfers (blends canopy visually into circular barrel!)
        for sign_y in (1.0, -1.0):
            with Locations(Pos(-65.0, sign_y * (wy_half - 1.5), 84.5) * Rot(sign_y * 45.0, 0, 0)):
                Box(62.0, 6.0, 6.0, mode=Mode.SUBTRACT)
            with Locations(Pos(-1.0, sign_y * (wy_half - 1.5), 77.5) * Rot(sign_y * 45.0, 0, 0)):
                Box(70.0, 6.0, 6.0, mode=Mode.SUBTRACT)

        # === SCULPTED CONCENTRIC CYLINDRICAL BELLY (R = 39.5 mm) HUGGING BARREL FOR X >= -36.5 ===
        # Gives seamless 5.5 mm circular halo gap over Module 2 (R=34) & Module 1A (R=32) + clears bayonet twist!
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.canopy_belly_radius_mm, height=74.0, mode=Mode.SUBTRACT)  # cuts X = -37..+37!
        # Trim outer lower corners of forward canopy gently so belly follows barrel curvature cleanly!
        for sign_y in (1.0, -1.0):
            with Locations(Pos(-2.0, sign_y * 42.5, 39.5) * Rot(sign_y * 32.0, 0, 0)):
                Box(72.0, 12.0, 14.0, mode=Mode.SUBTRACT)

        # === REAR BAY (X = -94.0..-38.0): CENTERED ZK-5KX + 11 mm OPEN COOLING PLENUM ===
        # Interior chamber: X = -90.8..-38.0 (52.8 mm), Y = -39.5..+39.5 (79.0 mm), Z = +38.2..+80.8 (42.6 mm)
        with Locations(Pos(-64.4, 0.0, 59.5)):
            Box(52.8, 79.0, 42.6, mode=Mode.SUBTRACT)
        # Rear (-X) verified 75 x 39 mm snap-in panel cutout flush at X = -94.0 mm!
        with Locations(Pos(-92.4, 0.0, 59.5)):
            Box(4.0, P.zk5kx_cutout_y_mm, P.zk5kx_cutout_z_mm, mode=Mode.SUBTRACT)
        # GENEROUS SIDE (+/-Y), TOP (+Z), & BOTTOM (-Z) LOUVER GRILLES OVER ZK-5KX's 11 mm COOLING PLENUM (X = -51..-39)!
        for sign_y in (1.0, -1.0):
            for gz in range(44, 77, 6):
                with Locations(Pos(-44.5, sign_y * (wy_half - w / 2.0), gz)):
                    Box(12.0, w + 2.0, 3.6, mode=Mode.SUBTRACT)
        for gy in range(-30, 34, 8):
            with Locations(Pos(-44.5, gy, 82.4)):
                Box(12.0, 4.5, 4.5, mode=Mode.SUBTRACT)
            with Locations(Pos(-44.5, gy, 36.6)):
                Box(12.0, 4.5, 4.5, mode=Mode.SUBTRACT)
        # Wire pass-through slot in floor into forward COB pillar
        with Locations(Pos(-42.5, 0.0, 36.6)):
            Box(8.0, 16.0, 4.5, mode=Mode.SUBTRACT)
        # Small internal wire passage through solid thermal bulkhead (X = -38..-35) on +Y side
        with Locations(Pos(-36.5, 22.0, 49.0)):
            Box(5.0, 12.0, 10.0, mode=Mode.SUBTRACT)

        # === FORWARD DORSAL HOOD (X = -35.0..+29.0): SIDE-LOADING NP-FZ100 + STACKED LM2577/NTC + SIDE SWITCH ===
        # Left Half: Side-loading (-Y) Sony NP-FZ100 Battery Slot (51.7 x 38.7 x 22.7 mm, X = -26.0..+25.7, Z = 44.0..66.7)
        with Locations(Pos(-0.15, -23.6, 55.35)):
            Box(P.batt_len_x_mm, P.batt_width_y_mm + 1.0, P.batt_height_z_mm, mode=Mode.SUBTRACT)
        # Subtle thumb-pull extraction scallop on top-left rear lip of battery slot
        with Locations(Pos(-18.0, -wy_half + 1.5, 68.0)):
            Box(16.0, 5.0, 6.0, mode=Mode.SUBTRACT)
        # Right Half: Stacked LM2577 + NTC/IRLZ24N PCB Bay (X = -34.0..+28.0, Y = -0.8..+39.5, Z = 43.5..73.8)
        with Locations(Pos(-3.0, 19.35, 58.65)):
            Box(62.0, 40.3, 30.3, mode=Mode.SUBTRACT)
        # Side (+Y) Red Main Power Rocker Switch cutout ahead of PCBs (X = +19.5, Y = +42.7, Z = +58.5)
        with Locations(Pos(19.5, wy_half - w / 2.0, 58.5)):
            Box(P.switch_cutout_x_mm, w + 2.0, P.switch_cutout_z_mm, mode=Mode.SUBTRACT)
        # Top trimpot adjustment & vent slots over stacked LM2577 / NTC bay (+Y side)
        for gx in (-24.0, -14.0, -4.0, 6.0):
            with Locations(Pos(gx, 16.0, 75.4)):
                Box(5.0, 22.0, 4.5, mode=Mode.SUBTRACT)

    canopy = canopy_bp.part
    canopy.label = "Mod3A_Sculpted_85mm_DorsalCanopy_PETG"
    canopy.color = Color(0.23, 0.26, 0.30)

    return [cob_body, canopy]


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

    # 2. SK23 All-Metal Mechanical Iris Proxy (Ø 37.0 x 7.0 mm inside Flush Cartridge A, pin out +Y!)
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

    # 5. Cut Pentium III Heatsink Proxy (Horizontal Fins -> +/-Y 100% open exhausts!)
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

    # 8. Verified Hosyond ZK-5KX Proxy (79 x 43 x 48 mm) — CENTERED ON Y = 0, FLUSH AT X = -94.0!
    with BuildPart() as zk_bp:
        with Locations(Pos(P.canopy_x_rear_mm + P.zk5kx_body_depth_x_mm / 2.0, 0.0, 59.5)):
            Box(P.zk5kx_body_depth_x_mm, P.zk5kx_cutout_y_mm, P.zk5kx_cutout_z_mm)
        with Locations(Pos(P.canopy_x_rear_mm - 1.5, 0.0, 59.5)):
            Box(3.0, P.zk5kx_bezel_y_mm, P.zk5kx_bezel_z_mm)
        with Locations(Pos(P.canopy_x_rear_mm - 8.0, 24.0, 54.5) * Rot(0, 90, 0)):
            Cylinder(radius=6.0, height=10.0)
        # Visual proxy of ZK-5KX's built-in mini cooling fan facing the 11 mm open cooling plenum!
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

    # 9. Verified Sony NP-FZ100 Battery Proxy (51.7 x 38.7 x 22.7 mm, flat side-loading on -Y of forward hood!)
    wy_half = P.canopy_width_y_mm / 2.0  # 42.7
    batt_y_mid = -wy_half + P.batt_width_y_mm / 2.0  # -23.35 (spans Y = -42.7..-4.0)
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

    # 10. Stacked LM2577 Boost PCB & NTC/IRLZ24N Fan PCB (forward-right bay, Y = -0.8..+39.5, Z = 43.5..73.8)
    with BuildPart() as lm_bp:
        # Seated flush on forward canopy floor Z = 43.5 (X = -33..+13, Y = +3..+29)
        with Locations(Pos(-10.0, 16.0, 43.5 + P.lm2577_height_z_mm / 2.0)):
            Box(P.lm2577_len_x_mm, P.lm2577_width_y_mm, P.lm2577_height_z_mm)
    lm_pcb = lm_bp.part
    lm_pcb.label = "HW_PROXY_LM2577_46x26x13mm_Boost_PCB"
    lm_pcb.color = Color(0.13, 0.52, 0.26)
    proxies.append(lm_pcb)

    with BuildPart() as ntc_bp:
        # Mounted cleanly above LM2577 against center divider Y = -0.8 (X = -33..-3, Z = 59.5..72.5)
        with Locations(Pos(-18.0, -0.8 + P.ntc_pcb_width_y_mm / 2.0, 59.5 + P.ntc_pcb_height_z_mm / 2.0)):
            Box(P.ntc_pcb_len_x_mm, P.ntc_pcb_width_y_mm, P.ntc_pcb_height_z_mm)
    ntc_pcb = ntc_bp.part
    ntc_pcb.label = "HW_PROXY_NTC_IRLZ24N_Fan_PCB"
    ntc_pcb.color = Color(0.15, 0.38, 0.68)
    proxies.append(ntc_pcb)

    # 11. Main Power Rocker Switch Proxy (right +Y wall of forward dorsal hood at X = +19.5, clear of LM2577!)
    with BuildPart() as sw_bp:
        with Locations(Pos(19.5, wy_half - 4.5, 58.5)):
            Box(P.switch_cutout_x_mm, 9.0, P.switch_cutout_z_mm)
        with Locations(Pos(19.5, wy_half + 1.8, 58.5)):
            Box(P.switch_cutout_x_mm + 2.0, 3.6, P.switch_cutout_z_mm + 2.0)
    sw = sw_bp.part
    sw.label = "HW_PROXY_Main_Power_Rocker_Switch"
    sw.color = Color(0.80, 0.16, 0.16)
    proxies.append(sw)

    return proxies


def build_concept_assembly(exploded=False):
    """Assemble Milestone 1 Rev 4 concept mockup (optionally exploded w/ flush circular gobo cartridge!)."""
    mod1a_parts = build_module_1a_outer_barrel()
    mod1b_parts = build_module_1b_sliding_tube()
    mod2_parts, cart_gobo = build_module_2_aperture_hub_and_cartridges()
    mod3a_parts = build_module_3a_sculpted_dorsal_canopy()
    hw_proxies = build_hardware_proxies()

    if not exploded:
        all_parts = mod2_parts + mod1a_parts + mod1b_parts + mod3a_parts + hw_proxies
        return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v4", children=all_parts)

    shifted = []

    def _shift(items, dx=0.0, dy=0.0, dz=0.0):
        for it in items:
            c = it.moved(Pos(dx, dy, dz))
            c.label = it.label
            c.color = it.color
            shifted.append(c)

    # Module 2 anchored at X = 0
    _shift([mod2_parts[0], mod2_parts[3], mod2_parts[4]], 0, 0, 0)
    _shift([mod2_parts[1]], 0, 48, 0)          # Flush curved Cartridge A (SK23) pulled right (+Y)!
    _shift([cart_gobo], 0, 96, 0)              # Flush curved Cartridge B (3D-Printed Window Gobo) beside it!
    _shift([mod2_parts[2]], -22, 0, 0)         # Condenser retaining ring
    # Module 1A & sleek permanent-lens Module 1B + front bezel forward (+X)
    _shift(mod1a_parts, 38, 0, 0)
    _shift([mod1b_parts[0]], 82, 0, 0)
    _shift([mod1b_parts[1]], 116, 0, 0)        # Front circular lens bezel ring
    # Module 3A rearward (-X), Sculpted 85 mm Dorsal Canopy lifted (+Z) to show curved barrel-hugging belly!
    _shift([mod3a_parts[0]], -48, 0, 0)
    _shift([mod3a_parts[1]], -48, 0, 28)

    proxy_shifts = {
        "HW_PROXY_Reflecta_90mm_Barrel": (104, 0, 0),
        "HW_PROXY_Reflecta_Front_Glass": (104, 0, 0),
        "HW_PROXY_SK23_Metal_Iris_37x7mm": (0, 48, 0),
        "HW_PROXY_Condenser_37_5mm_Asym_Biconvex": (-12, 0, 0),
        "HW_PROXY_Tripod_1_4_20_Brass_Bushing": (0, 0, -14),
        "HW_PROXY_Pentium3_Cut_Heatsink_HorizFins_50x50x25": (-64, 0, 0),
        "HW_PROXY_COB_12_4W_Ceramic": (-58, 0, 0),
        "HW_PROXY_COB_12_4W_Phosphor_LES": (-58, 0, 0),
        "HW_PROXY_Fan_50mm_12V_RearIntake": (-82, 0, 0),
        "HW_PROXY_ZK5KX_79x43x48mm_WithInternalFan": (-78, 0, 28),
        "HW_PROXY_ZK5KX_LCD_Screen": (-78, 0, 28),
        "HW_PROXY_Sony_NP_FZ100_51_7x38_7x22_7": (-48, -32, 28),
        "HW_PROXY_NP_FZ100_Orange_Accent": (-48, -32, 28),
        "HW_PROXY_LM2577_46x26x13mm_Boost_PCB": (-48, 0, 46),
        "HW_PROXY_NTC_IRLZ24N_Fan_PCB": (-48, 0, 62),
        "HW_PROXY_Main_Power_Rocker_Switch": (-48, 16, 28),
    }
    for pr in hw_proxies:
        dx, dy, dz = proxy_shifts.get(pr.label, (0, 0, 0))
        _shift([pr], dx, dy, dz)

    return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v4_EXPLODED", children=shifted)


result = build_concept_assembly(exploded=False)
