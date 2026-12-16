"""
CONCEPT MOCKUP GENERATOR (Rev 10 — CINEMA PL BREECH-LOCK RING + FULL AUDIT FIXES!)
Milestone 1 Mini Leko Projector

REV 10 MECHANICAL AUDIT FIXES (All mating tolerances held at EXACT NOMINAL 0.00 mm until final pass!):
  1. Cinema PL / Canon FD Captive Rotating Breech-Lock Ring (Mod2_Part2E, X=-36..-25, Ø77 mm):
       * 0° twist on Module 3A (and future Module 3B Godox iT32)! Slide straight onto keyed concentric spigot,
         twist ONLY the slim knurled PL ring 45° (+ captive M3 lock) -> ZERO Canopy/SK23/Tripod collision!
  2. Condenser Retainer Safe Bolt Circle (R = 23.2 mm, OD = Ø 51.2 mm):
       * +1.95 mm solid PETG wall around Ø 37.90 mm glass bore + 3 matching M3 brass-insert pockets cut in Mod 2!
  3. Module 1A <-> 1B Full 42.0 mm Stroke Clearance Fix:
       * Extended Mod 1B r=27 land & keyway to X=104.0 mm (16/16 mm full clamp grip & +10 mm key clear at full-IN!)
       * Trimmed Mod 1B rear start to X=33.5 mm (+0.5 mm clear of Mod 2 spigot at full-IN!)
  4. Module 3A DFA & Cooling Fixes:
       * Added 4x M3 tray-to-cage tie-down clearance holes & brass insert pockets at Z = 35.0 mm!
       * Relocated ZK-5KX bottom cooling vents to unblocked open-air tunnel zone (X = -74..-52 mm)!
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


def _make_npfz100_prism(x_c, y_c, z_bot, height, full_step=True):
    """
    Build exact reverse-polarity-proof Neewer/Sony NP-FZ100 vertical prism (long side along +Z):
      - Flat belly wall at X = x_c - 11.35 (-X rearward)
      - Symmetric 6.1 x 6.1 mm (45°) back bevels at X = x_c + 11.35 (+X forward)
      - Optional lower belly step (5.1 mm from flat belly, 30.1 mm wide vs 38.5 mm main body)
    """
    tx = P.batt_thick_x_mm / 2.0        # 11.35
    wy = P.batt_width_y_mm / 2.0        # 19.25
    bev = P.batt_bevel_mm               # 6.10
    sx = P.batt_belly_step_x_mm         # 5.10
    by = P.batt_belly_width_y_mm / 2.0  # 15.05

    x_belly = x_c - tx
    x_back = x_c + tx

    if full_step:
        pts_xy = [
            (x_belly, y_c - by),
            (x_belly + sx, y_c - by),
            (x_belly + sx, y_c - wy),
            (x_back - bev, y_c - wy),
            (x_back, y_c - wy + bev),
            (x_back, y_c + wy - bev),
            (x_back - bev, y_c + wy),
            (x_belly + sx, y_c + wy),
            (x_belly + sx, y_c + by),
            (x_belly, y_c + by),
        ]
    else:
        # Clean beveled envelope for chute pocket (still 100% reverse-polarity-proof via 45° bevels!)
        pts_xy = [
            (x_belly, y_c - wy),
            (x_back - bev, y_c - wy),
            (x_back, y_c - wy + bev),
            (x_back, y_c + wy - bev),
            (x_back - bev, y_c + wy),
            (x_belly, y_c + wy),
        ]

    with BuildPart() as bp:
        with BuildSketch(Plane.XY.offset(z_bot)):
            with BuildLine():
                for i in range(len(pts_xy)):
                    Line(pts_xy[i], pts_xy[(i + 1) % len(pts_xy)])
            make_face()
        extrude(amount=height)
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
    """Module 1A: Outer sleeve (X=10..82 mm) for locked 42 mm Reflecta focus stroke + SOLE top M3 focus lock."""
    r_out = P.mod1a_od_mm / 2.0
    r_bore = P.mod1a_bore_mm / 2.0
    r_spigot = P.mod2_front_spigot_od_mm / 2.0

    # Inner bore Ø 54.0 mm starts cleanly at X = 14.0 mm so Mod 1B (at X=32 mm mid-focus) can retract -18 mm to X=14.0 mm!
    pts = [
        (10.0, r_spigot),
        (15.0, r_spigot),
        (15.0, r_bore),
        (P.mod1a_x_front_mm, r_bore),
        (P.mod1a_x_front_mm, r_out),
        (16.0, r_out),
        (15.0, P.mod2_od_mm / 2.0),
        (10.0, P.mod2_od_mm / 2.0),
    ]
    body = _revolve_x_profile(pts)

    clamp_x_mid = P.mod1a_x_front_mm - P.mod1a_clamp_len_mm / 2.0  # 74.0
    bolt_z = r_out + 5.5

    with BuildPart() as bp:
        bp.part = body
        with Locations(Pos(clamp_x_mid, 0.0, r_out + 4.0)):
            Box(P.mod1a_clamp_len_mm, 17.0, 14.0)
        # Anti-rotation bottom key rib (X = 34..76 mm; stays engaged inside Mod 1B keyway across entire 42 mm stroke!)
        with Locations(Pos(55.0, 0.0, -(r_bore - P.mod1b_key_depth_mm / 2.0))):
            Box(42.0, P.mod1b_key_width_mm - 0.4, P.mod1b_key_depth_mm)
        # Split-collar vertical clamp slot & circumferential flex relief
        with Locations(Pos(clamp_x_mid - 0.5, 0.0, r_out)):
            Box(P.mod1a_clamp_len_mm + 2.5, 2.4, 24.0, mode=Mode.SUBTRACT)
        with Locations(Pos(P.mod1a_x_front_mm - P.mod1a_clamp_len_mm - 0.8, 0.0, r_out - 4.0)):
            Box(2.4, 34.0, 14.0, mode=Mode.SUBTRACT)
        with Locations(Pos(clamp_x_mid, 0.0, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=1.65, height=19.0, mode=Mode.SUBTRACT)
        with Locations(Pos(clamp_x_mid, 4.0, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=5.0, mode=Mode.SUBTRACT)

    part = bp.part
    part.label = "Mod1A_Outer_Optical_Barrel_42mmStroke_PETG"
    part.color = Color(0.18, 0.20, 0.23)
    return [part] + _make_focus_thumb_knob("Mod1A_FocusLock", clamp_x_mid, bolt_z)


def build_module_1b_sliding_tube():
    """
    Module 1B (VERIFIED REAL Reflecta 90 mm dimensions):
      - Baffle section (X = 32..48 mm): 3x 45° knife-edge macro baffles + 45° V-groove micro-ribs
      - Rear barrel seating stop at X = 48.0 mm (27.7 mm safely behind rear glass!)
      - Permanent Ø 42.25 mm bore (X = 48.0..115.5 mm) seating flush behind factory Ø 62.0 mm knurled head!
      - NO redundant printed front bezel needed!
    """
    r_land = P.mod1a_bore_mm / 2.0       # 27.0
    r_relief = r_land - 0.35             # 26.65
    r_lens = P.reflecta_od_mm / 2.0      # 21.125
    r_stop = r_lens - 2.0                # 19.125 (2.0 mm rear axial barrel stop lip)
    r_sleeve = 25.0

    pts = [
        # Anti-glare 45° macro baffles & V-grooves (X = 33.5 .. 48.0 mm -> +0.5 mm clear of Mod2 at full-IN!)
        (P.mod1b_x_rear_mm, 20.8),
        (34.0, 20.8),
        (35.3, 15.6),
        (35.9, 15.6),
        (37.7, 17.6),
        (37.7, 20.8),
        (38.5, 20.1),
        (39.3, 20.8),
        (40.1, 20.1),
        (40.9, 20.8),
        (40.9, 17.4),
        (42.2, 16.4),
        (42.8, 16.4),
        (44.4, 18.2),
        (44.4, 20.8),
        (45.2, 20.1),
        (46.0, 20.8),
        (46.8, 20.1),
        (47.4, 20.8),
        (48.0, r_stop),
        # Real Reflecta Ø 42.25 mm permanent barrel bore (X = 48.0 .. 115.5 mm)
        (48.0, r_lens),
        (P.mod1b_x_front_mm, r_lens),
        # Clean circular outer sleeve: FULL r_land (27.0 mm) to X = 104.0 mm -> 16/16 mm clamp grip across entire stroke!
        (P.mod1b_x_front_mm, r_sleeve),
        (107.0, r_sleeve),
        (P.mod1b_land_x_end_mm, r_land),
        (70.0, r_land),
        (69.0, r_relief),
        (45.0, r_relief),
        (44.0, r_land),
        (P.mod1b_x_rear_mm, r_land),
    ]
    body = _revolve_x_profile(pts)

    with BuildPart() as bp:
        bp.part = body
        # Bottom keyway slot (X = 33.5..104.0 mm -> +10 mm clearance at full-IN & 18.5 mm overlap at extreme full-OUT!)
        kw_len = P.mod1b_land_x_end_mm - P.mod1b_x_rear_mm
        kw_mid = (P.mod1b_land_x_end_mm + P.mod1b_x_rear_mm) / 2.0
        with Locations(Pos(kw_mid, 0.0, -(r_land - P.mod1b_key_depth_mm / 2.0))):
            Box(kw_len, P.mod1b_key_width_mm, P.mod1b_key_depth_mm + 0.4, mode=Mode.SUBTRACT)

    part = bp.part
    part.label = "Mod1B_SlidingTube_Baffles_RealReflecta42_25mm_PETG"
    part.color = Color(0.26, 0.29, 0.34)
    return [part]


def _build_flush_circular_cartridge(with_lever_slot=False):
    """
    Pro-telephoto FLUSH circular drop-in cartridge (curved R = 34.0 mm + 4-bounce labyrinth
    + true 88° SK23 arc slot + top/bottom PINCH-AND-PULL compliant PETG release arms!).
    Pinch both top & bottom tactile release tips inward (+/-Z) -> flexes the 24 mm leaf-spring arms
    (2.1x lever advantage!), disengaging both 0.75 mm click-detent bumps to slide straight out!
    """
    r_hub = P.mod2_od_mm / 2.0
    xh = P.cart_x_half_mm            # 4.2
    zh = P.cart_z_half_mm            # 28.0
    yf = P.cart_y_far_mm             # -22.5
    step = P.cart_labyrinth_step_mm  # 1.6
    z_lab = zh + step                # 29.6

    with BuildPart() as bp:
        with Locations(Pos(0.0, (yf + 36.0) / 2.0, 0.0)):
            Box(2 * xh, 36.0 - yf, 2 * zh)
        with Locations(Pos(0.0, (yf - step + 36.0) / 2.0, 0.0)):
            Box(4.0, 36.0 - (yf - step), 2 * z_lab)
        # Flush outer curved barrel trim (spans Z = -25.4..+25.4 cleanly between the two pinch-release arms!)
        with Locations(Pos(0.0, 32.75, 0.0)):
            Box(12.4, 6.5, 50.8)
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_hub, height=16.0, mode=Mode.INTERSECT)

        # TOP & BOTTOM ERGONOMIC PINCH-AND-PULL COMPLIANT RELEASE ARMS:
        # Root at Y = -3.5 -> Detent bump at Y = +8.0 -> Long reachable finger pinch pads out to Y = +35.0 mm!
        # (3.0x lever advantage + 14 mm open finger clearance around both ridged pads!)
        for sign_z in (1.0, -1.0):
            # Rounded +0.75 mm click-detent bump mid-span along labyrinth crest (Y = +8.0)
            with Locations(Pos(0.0, 8.0, sign_z * (z_lab - 0.75)) * Rot(0, 90, 0)):
                Cylinder(radius=1.50, height=4.0)
            # Extended cantilever arm bridge running straight out to reachable finger zone (Y = +13.0 .. +35.0 mm)
            with Locations(Pos(0.0, 24.0, sign_z * 28.0)):
                Box(2 * xh, 22.0, 2.8)
            # Ergonomic flared finger-pinch pad at outer end (Y = +25.0 .. +35.5 mm) w/ 4 crisp tactile grip ridges!
            with Locations(Pos(0.0, 30.25, sign_z * 28.6)):
                Box(2 * xh, 10.5, 3.6)
            for gy in (26.5, 29.0, 31.5, 34.0):
                with Locations(Pos(0.0, gy, sign_z * 30.6)):
                    Box(2 * xh - 1.2, 1.0, 0.8)
            # Open-ended cantilever flex-relief slot (Y = -3.5 all the way out past R = 34 barrel!)
            with Locations(Pos(0.0, 12.0, sign_z * 26.0)):
                Box(2 * xh + 1.0, 31.0, 1.3, mode=Mode.SUBTRACT)

        if with_lever_slot:
            # True 88.0° (-44° .. +44° around +Y) radial arc slot clearing REAL 85.3° SK23 sweep!
            half_a = math.radians(P.sk23_slot_half_deg)
            r_in, r_out = 18.0, 36.0
            with BuildPart(mode=Mode.PRIVATE) as slot_bp:
                with BuildSketch(Plane.YZ):
                    with BuildLine():
                        p1 = (r_in * math.cos(-half_a), r_in * math.sin(-half_a))
                        p2 = (r_out * math.cos(-half_a), r_out * math.sin(-half_a))
                        p3 = (r_out * math.cos(half_a), r_out * math.sin(half_a))
                        p4 = (r_in * math.cos(half_a), r_in * math.sin(half_a))
                        Line(p1, p2)
                        CenterArc((0.0, 0.0), r_out, -P.sk23_slot_half_deg, 2.0 * P.sk23_slot_half_deg)
                        Line(p3, p4)
                        CenterArc((0.0, 0.0), r_in, P.sk23_slot_half_deg, -2.0 * P.sk23_slot_half_deg)
                    make_face()
                extrude(amount=2.2, both=True)  # 4.4 mm axial slot width clearing Ø 3.8 mm extension stem!
            bp.part = bp.part - slot_bp.part
    return bp


def build_module_2_aperture_hub_and_cartridges():
    """
    Module 2 (Rev 7 — REAL Ø 37.90 mm Condenser Seat + Beveled Cradle Lips!):
      - Pure circular Ø 68 mm barrel with flush circular drop-in labyrinth bay at X = 0.0
      - 1-piece Print-Pause Flush Circular SK23 Cartridge A + companion 3DP Window Gobo Cartridge B
      - REAL Ø 37.90 x 13.01 mm condenser seat shifted to X = -14.24..-13.33 mm with 35° front &
        25° rear beveled circular cradle lips (zero sharp-step chipping on 0.91 mm rim; 1.80 mm clear of SK23!)
      - 1/4"-20 tripod base pad ONLY + hybrid rear bayonet w/ horizontal left (-Y) M3 lock
    """
    r_hub = P.mod2_od_mm / 2.0
    r_front_spigot = P.mod2_front_spigot_od_mm / 2.0
    r_pl_out = P.flange_od_mm / 2.0                  # 38.5 mm (clears R=39.5 canopy belly by +1.0 mm!)
    r_spigot_in = P.flange_spigot_dia_mm / 2.0       # 26.0 mm
    r_cond = P.condenser_od_mm / 2.0                 # 18.95 mm
    r_clear = P.condenser_clear_dia_mm / 2.0         # 17.40 mm
    r_retainer_od = P.condenser_retainer_od_mm / 2.0  # 25.60 mm (+1.95 mm PETG wall from inserts to glass!)
    r_ret_bolt = P.condenser_retainer_bolt_r_mm       # 23.20 mm
    r_journal = 32.50                                # Smooth rear bearing journal for Cinema PL Breech-Lock Ring
    r_thrust = 35.20                                 # 3x 70° rear thrust lugs capturing PL Ring axially
    xh = P.cart_x_half_mm
    zh = P.cart_z_half_mm
    yf = P.cart_y_far_mm
    step = P.cart_labyrinth_step_mm

    pts = [
        (-30.0, r_spigot_in),
        (-26.0, r_spigot_in),
        (-26.0, r_retainer_od),
        (P.condenser_x_rear_rim_mm, r_retainer_od),
        (P.condenser_x_rear_rim_mm, r_cond),
        (P.condenser_x_front_rim_mm, r_cond),
        # Gentle beveled front cradle lip (slope 0.85 < glass rim slope 1.096 -> ZERO glass interference!)
        (P.condenser_x_front_rim_mm + 1.83, r_clear),
        (-xh, r_clear),
        (15.0, 14.5),
        (15.0, r_front_spigot),
        (10.0, r_front_spigot),
        (10.0, r_hub),
        (-25.0, r_hub),
        (-25.0, r_journal),
        (-30.0, r_journal),
    ]
    hub_core = _revolve_x_profile(pts)

    with BuildPart() as bp:
        bp.part = hub_core

        # Sleek sculpted cinema tripod "hill" (pure XZ ∩ YZ tapered trapezoid strictly between
        # X = -24.5 mm [0.5 mm ahead of PL Ring!] and X = -6.5 mm [behind cartridge finger pocket!])
        with BuildPart(mode=Mode.PRIVATE) as hill_xz_bp:
            with BuildSketch(Plane.XZ):
                with BuildLine():
                    hill_xz = [
                        (-24.5, -29.5),
                        (-6.5, -29.5),
                        (-6.5, -33.5),                       # kisses R = 34.0 barrel bottom cleanly behind cartridge!
                        (-9.2, P.tripod_pad_z_bottom_mm),    # crisp 72° cinema ramp -> 14.3 mm flat base!
                        (-23.5, P.tripod_pad_z_bottom_mm),   # flat anti-twist tripod pad centered around X = -16.2
                        (-24.5, -36.5),                      # crisp rear taper cleanly ahead of PL Ring (X = -25.0)!
                    ]
                    for i in range(len(hill_xz)):
                        Line(hill_xz[i], hill_xz[(i + 1) % len(hill_xz)])
                make_face()
            extrude(amount=18.0, both=True)
        with BuildPart(mode=Mode.PRIVATE) as hill_yz_bp:
            with BuildSketch(Plane.YZ.offset(-25.0)):
                with BuildLine():
                    hill_yz = [
                        (-16.0, -29.5),                      # wider at top: merges 0.5 mm inside R=34 barrel (zero gap!)
                        (16.0, -29.5),
                        (11.5, P.tripod_pad_z_bottom_mm),    # tapers gracefully INWARD down to 23 mm flat base!
                        (-11.5, P.tripod_pad_z_bottom_mm),
                    ]
                    for i in range(len(hill_yz)):
                        Line(hill_yz[i], hill_yz[(i + 1) % len(hill_yz)])
                make_face()
            extrude(amount=19.0)                             # X = -25.0 .. -6.0
        bp.part = bp.part + (hill_xz_bp.part & hill_yz_bp.part)

        # Module 2 Rear Cinema PL Thrust Lugs (3x 70° radial thrust lugs at X = -30.0..-27.2, R = 32.5..35.2 mm)
        # PL Breech-Lock Ring slides on at service angle, then locks captive across 0°..45° operating sweep!
        with BuildPart(mode=Mode.PRIVATE) as thrust_bp:
            with Locations(Pos(-28.6, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=r_thrust, height=2.8)
                Cylinder(radius=r_journal - 0.5, height=3.2, mode=Mode.SUBTRACT)
            for deg in (90.0, 210.0, 330.0):
                with Locations(Pos(-28.6, 0.0, 0.0) * Rot(deg, 0, 0)):
                    with Locations(Pos(0.0, 34.0, 0.0)):
                        Box(3.4, 12.0, 29.0, mode=Mode.SUBTRACT)  # ~50° assembly cutout gaps!
        bp.part = bp.part + thrust_bp.part

        # Top (+Z) anti-rotation spigot keyway (X = -30.0..-26.0) -> Module 3A/3B slides in straight at 0° twist!
        with Locations(Pos(-28.0, 0.0, r_spigot_in + 1.0)):
            Box(4.2, 6.0, 3.0, mode=Mode.SUBTRACT)

        # Clear retaining ring bore strictly behind condenser_x_rear_rim_mm (-26.0 .. -14.24)
        ret_bore_len = P.condenser_x_rear_rim_mm - (-26.0)
        with Locations(Pos(-26.0 + ret_bore_len / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_retainer_od, height=ret_bore_len, mode=Mode.SUBTRACT)
        # 3x M3 BRASS-INSERT PILOT HOLES cut directly into Module 2 condenser shoulder at R = 23.2 mm!
        # (+1.95 mm solid PETG wall separating every hot brass insert from the Ø 37.90 mm glass pocket!)
        with Locations(Pos(P.condenser_x_rear_rim_mm + 2.5, 0.0, 0.0) * Rot(0, 90, 0)):
            for deg in (30, 150, 270):
                rad = math.radians(deg)
                with Locations(Pos(r_ret_bolt * math.cos(rad), r_ret_bolt * math.sin(rad), 0.0)):
                    Cylinder(radius=P.m3_insert_od_mm / 2.0, height=5.2, mode=Mode.SUBTRACT)
        with Locations(Pos(-28.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_spigot_in, height=4.1, mode=Mode.SUBTRACT)

        # Flush curved drop-in labyrinth slot (+Y entry) + click-detent dimples + finger pinch-release pockets!
        with Locations(Pos(0.0, (yf + 36.0) / 2.0, 0.0)):
            Box(2 * xh, 36.0 - yf, 2 * zh, mode=Mode.SUBTRACT)
        with Locations(Pos(0.0, (yf - step + 36.0) / 2.0, 0.0)):
            Box(4.0, 36.0 - (yf - step), 2 * (zh + step), mode=Mode.SUBTRACT)
        with Locations(Pos(0.0, 32.75, 0.0)):
            Box(12.4, 6.5, 50.8, mode=Mode.SUBTRACT)
        for sign_z in (1.0, -1.0):
            # Receiving dimple for +0.75 mm detent bump at Y = +8.0
            with Locations(Pos(0.0, 8.0, sign_z * (zh + step - 0.75)) * Rot(0, 90, 0)):
                Cylinder(radius=1.50, height=4.0, mode=Mode.SUBTRACT)
            # Open pinch-release finger pockets clearing the extended arm & grip pad (Y = +12.5..+36.0, Z = +/-26.5..35.1)
            with Locations(Pos(0.0, 24.25, sign_z * 30.8)):
                Box(2 * xh, 23.5, 8.6, mode=Mode.SUBTRACT)

        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, P.tripod_pad_z_bottom_mm + P.tripod_bushing_len_mm / 2.0)):
            Cylinder(radius=P.tripod_bushing_od_mm / 2.0, height=P.tripod_bushing_len_mm + 0.1, mode=Mode.SUBTRACT)

    hub = bp.part
    hub.label = "Mod2_PureCircular_FlushHub_CinemaPL_RealCondenser37_9mm_PETG"
    hub.color = Color(0.14, 0.15, 0.18)

    # PART 2E: CINEMA PL / CANON FD CAPTIVE ROTATING BREECH-LOCK RING (X = -36.0..-25.0, Ø 77.0 mm!)
    # 0° twist on Module 3A/3B! Slide straight onto spigot, twist ONLY this slim collar 45° + tighten M3 lock!
    with BuildPart() as pl_bp:
        # Main outer knurled collar (R_in = 35.20, R_out = 38.50 -> +1.0 mm clear of R=39.5 canopy belly!)
        with Locations(Pos(-30.5, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_pl_out, height=11.0)
            Cylinder(radius=r_thrust, height=11.4, mode=Mode.SUBTRACT)
        # Front captive capture hooks (X = -27.2..-25.0, R = 32.5..35.5) locked cleanly ahead of Mod 2 thrust lugs!
        with BuildPart(mode=Mode.PRIVATE) as fhook_bp:
            with Locations(Pos(-26.1, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=r_thrust + 0.3, height=2.2)
                Cylinder(radius=r_journal, height=2.6, mode=Mode.SUBTRACT)
            for deg in (90.0, 210.0, 330.0):
                with Locations(Pos(-26.1, 0.0, 0.0) * Rot(deg, 0, 0)):
                    with Locations(Pos(0.0, 34.0, 0.0)):
                        Box(2.8, 12.0, 44.0, mode=Mode.SUBTRACT)  # 3x ~40° front capture hooks @ 30/150/270°!
        pl_bp.part = pl_bp.part + fhook_bp.part
        # Rear breech-lock clamping lugs (X = -36.0..-33.2, R = 28.2..35.5) clamping behind Mod 3A ears @ 0/120/240°!
        with BuildPart(mode=Mode.PRIVATE) as rlug_bp:
            with Locations(Pos(-34.6, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=r_thrust + 0.3, height=2.8)
                Cylinder(radius=28.2, height=3.2, mode=Mode.SUBTRACT)
            for deg in (60.0, 180.0, 300.0):
                with Locations(Pos(-34.6, 0.0, 0.0) * Rot(deg, 0, 0)):
                    with Locations(Pos(0.0, 32.0, 0.0)):
                        Box(3.4, 14.0, 40.0, mode=Mode.SUBTRACT)  # 3x generous ~78° pass-through cutouts!
        pl_bp.part = pl_bp.part + rlug_bp.part
        # 2x low-profile horizontal cinema finger-turn wings at +Y (right) & -Y (left lock boss), strictly clear of canopy!
        with Locations(Pos(-30.5, r_pl_out + 2.5, 0.0)):
            Box(8.0, 6.0, 11.0)
        with Locations(Pos(-30.5, -(r_pl_out + 3.0), 0.0)):
            Box(9.0, 8.0, 12.0)
        # Subtle knurl flutes around outer collar (skipping wings)
        for deg in range(15, 360, 15):
            if abs((deg % 180) - 0) < 12 or abs((deg % 180) - 180) < 12:
                continue
            rad = math.radians(deg)
            with Locations(Pos(-30.5, (r_pl_out + 0.35) * math.cos(rad), (r_pl_out + 0.35) * math.sin(rad)) * Rot(0, 90, 0)):
                Cylinder(radius=0.85, height=9.0, mode=Mode.SUBTRACT)
        # Captive M3 lock insert bore on left (-Y) boss (threads radially onto Mod 2 journal!)
        with Locations(Pos(-30.5, -(r_pl_out + 1.0), 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=14.0, mode=Mode.SUBTRACT)
    pl_ring = pl_bp.part
    pl_ring.label = "Mod2_Part2E_CinemaPL_BreechLock_Ring_0degTwist_PETG"
    pl_ring.color = Color(0.28, 0.33, 0.40)

    # 1-PIECE PRINT-PAUSE FLUSH CIRCULAR SK23 CARTRIDGE (REAL 88° curved arc slot!)
    cart_sk23_bp = _build_flush_circular_cartridge(with_lever_slot=True)
    with cart_sk23_bp:
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=P.sk23_thickness_mm, mode=Mode.SUBTRACT)
            Cylinder(radius=14.0, height=2 * xh + 1.0, mode=Mode.SUBTRACT)
    cart_sk23 = cart_sk23_bp.part
    cart_sk23.label = "Mod2_CartridgeA_PrintPause_RealSK23_88degSlot_PETG"
    cart_sk23.color = Color(0.28, 0.32, 0.38)

    # 3D-Printed Slip-On Thumb Extension Sleeve for Removable SK23 Steel Pin (reaches R = 44 mm outside Ø68 barrel!)
    ang_deg = 12.0
    ang_rad = math.radians(ang_deg)
    with BuildPart() as ext_bp:
        # Stem (Ø 3.8 mm, R = 20.5 .. 34.5 mm inside 4.4 mm slot)
        stem_len = 14.0
        stem_r_mid = 20.5 + stem_len / 2.0
        with Locations(Pos(0.0, stem_r_mid * math.cos(ang_rad), stem_r_mid * math.sin(ang_rad)) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=1.90, height=stem_len)
        # Ergonomic outer thumb knob (Ø 8.0 mm, R = 34.5 .. 44.0 mm cleanly outside Module 2 barrel!)
        knob_len = 9.5
        knob_r_mid = 34.5 + knob_len / 2.0
        with Locations(Pos(0.0, knob_r_mid * math.cos(ang_rad), knob_r_mid * math.sin(ang_rad)) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=4.0, height=knob_len)
        # Internal blind socket matching real Ø 2.28 mm factory steel pin (R = 18.5..26.4 mm)!
        bore_len = 8.0
        bore_r_mid = 18.5 + bore_len / 2.0
        with Locations(Pos(0.0, bore_r_mid * math.cos(ang_rad), bore_r_mid * math.sin(ang_rad)) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=P.sk23_lever_dia_mm / 2.0, height=bore_len, mode=Mode.SUBTRACT)
    sk23_ext = ext_bp.part
    sk23_ext.label = "Mod2_SK23_Lever_Extension_Sleeve_PETG"
    sk23_ext.color = Color(0.88, 0.44, 0.12)

    # Companion Cartridge B: Flush Curved 3D-Printed Window-Mullion Gobo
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

    # Zero-Rattle Bolted Beveled Condenser Retaining Ring:
    # Inner 25° beveled lip extends forward to X = -14.24 mm to clamp the glass dome positively, while the
    # outer M3 bolt flange (R = 19.6..23.0 mm) is stepped 0.80 mm rearward (-15.04 mm) so 3x M3 screws NEVER
    # bottom out plastic-on-plastic before clamping the glass tight!
    clamp_gap = P.condenser_clamp_takeup_gap_mm  # 0.80 mm visible take-up gap
    ret_pts = [
        (P.condenser_retainer_x_rear_mm, r_clear),
        (P.condenser_x_rear_rim_mm - 1.20, r_clear),
        (P.condenser_x_rear_rim_mm, r_cond),
        (P.condenser_x_rear_rim_mm, r_cond + 0.65),
        (P.condenser_x_rear_rim_mm - clamp_gap, r_cond + 0.65),
        (P.condenser_x_rear_rim_mm - clamp_gap, r_retainer_od),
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
                with Locations(Pos(r_ret_bolt * math.cos(rad), r_ret_bolt * math.sin(rad), 0.0)):
                    Cylinder(radius=1.6, height=ret_len + 0.5, mode=Mode.SUBTRACT)
    retainer = ret_bp.part
    retainer.label = "Mod2_Condenser_ZeroRattle_BeveledClampRing_R23_2_PETG"
    retainer.color = Color(0.32, 0.35, 0.40)

    # Captive M3 Cinema PL ring lock thumb knob & brass insert on left horizontal (-Y, X = -30.5, Z = 0)
    with BuildPart() as lock_knob_bp:
        with Locations(Pos(-30.5, -52.5, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=P.thumb_knob_od_mm / 2.0, height=P.thumb_knob_len_mm)
        with Locations(Pos(-30.5, -42.5, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=1.5, height=12.0)
    lock_knob = lock_knob_bp.part
    lock_knob.label = "Mod2_PLRingLock_M3_ThumbKnob"
    lock_knob.color = Color(0.85, 0.45, 0.14)

    with BuildPart() as lock_ins_bp:
        with Locations(Pos(-30.5, -42.5, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=5.0)
            Cylinder(radius=1.5, height=5.5, mode=Mode.SUBTRACT)
    lock_ins = lock_ins_bp.part
    lock_ins.label = "Mod2_PLRingLock_Brass_M3_Insert"
    lock_ins.color = Color(0.83, 0.68, 0.22)

    return [hub, pl_ring, cart_sk23, sk23_ext, retainer, lock_knob, lock_ins], cart_gobo


def _make_canopy_outer_envelope():
    """Shared outer sculpted 85.4 mm dorsal canopy solid (clean stepped roofline, zero broken chamfer notches!)."""
    wy_half = P.canopy_width_y_mm / 2.0  # 42.7
    with BuildPart() as env_bp:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                pts_xz = [
                    (-94.0, 35.0),
                    (-36.5, 35.0),
                    (-36.5, 39.5),
                    (32.0, 39.5),
                    (32.0, 72.0),
                    (25.0, P.canopy_z_front_top_mm),  # 79.0 forward roofline
                    (-31.5, P.canopy_z_front_top_mm),
                    (-36.5, P.canopy_z_rear_top_mm),  # clean 45-deg step up to 84.0 rear roofline
                    (-94.0, P.canopy_z_rear_top_mm),
                ]
                for i in range(len(pts_xz)):
                    Line(pts_xz[i], pts_xz[(i + 1) % len(pts_xz)])
            make_face()
        extrude(amount=wy_half, both=True)

        # Concentric cylindrical belly (R = 39.5 mm) hugging Module 2 & Module 1A cleanly!
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.canopy_belly_radius_mm, height=74.0, mode=Mode.SUBTRACT)
        for sign_y in (1.0, -1.0):
            with Locations(Pos(-2.0, sign_y * 42.5, 39.5) * Rot(sign_y * 32.0, 0, 0)):
                Box(72.0, 12.0, 14.0, mode=Mode.SUBTRACT)
    return env_bp.part


def build_module_3a_buildable_subassembly():
    """
    Module 3A (Rev 7 — 100% Buildable DFA + REAL Reverse-Polarity-Proof Beveled NP-FZ100 Chute!):
      1. Part 3A-1 (Open-Rear Heatsink Cage): slide-in COB + Heatsink + Fan from -X + wire chimney
      2. Part 3A-2 (Bolt-On 4xM3 Rear Fan Safety Shroud Plate): >82% open concentric ring grille
      3. Part 3A-3A (Open-Top Dorsal Electronics Tray): solid rear ZK-5KX bezel + beveled vertical
         NP-FZ100 drop-in chute w/ real 5.0 mm C-to-C bottom blade slots + vertical PCB card-guide rails
      4. Part 3A-3B (Removable 4xM3 Top Canopy Lid): matching beveled NP-FZ100 vertical drop-in opening!
    """
    r_spigot = P.flange_spigot_dia_mm / 2.0
    r_cham = P.mod3a_chamber_od_mm / 2.0
    hs_half = P.hs_height_z_mm / 2.0
    z_gap = hs_half + P.hs_air_gap_mm         # 26.8
    z_cage_out = P.hs_cage_z_outer_mm         # 30.0
    rear_x = P.rear_flush_x_mm                # -94.0
    cage_rear_x = rear_x + P.fan_shroud_thick_mm  # -90.0

    # =========================================================================
    # PART 3A-1: OPEN-REAR COB CHAMBER + HORIZONTAL-FIN HEATSINK CAGE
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

        # 0°-TWIST CINEMA PL MOUNT FLANGE:
        # 1. Top (+Z) anti-rotation spigot key tab (X=-30..-26, Y=-3..+3, Z=25.5..28.5) -> slides straight into Mod 2!
        with Locations(Pos(-28.0, 0.0, r_spigot + 1.0)):
            Box(4.0, 6.0, 3.0)
        # 2. 3x outward PL flange ears (X=-33.2..-30.0, R=28.0..32.2, 38° span @ 0°, 120°, 240°)
        #    Locked dead-behind PL Ring's 0°/120°/240° rear breech lugs (X=-36.0..-33.2)!
        with BuildPart(mode=Mode.PRIVATE) as lugs_bp:
            with Locations(Pos(-31.6, 0.0, 0.0) * Rot(0, 90, 0)):
                Cylinder(radius=32.2, height=3.2)
                Cylinder(radius=27.8, height=3.6, mode=Mode.SUBTRACT)
            for deg in (60.0, 180.0, 300.0):
                with Locations(Pos(-31.6, 0.0, 0.0) * Rot(deg, 0, 0)):
                    with Locations(Pos(0.0, 30.5, 0.0)):
                        Box(3.8, 12.0, 42.0, mode=Mode.SUBTRACT)  # leaves 3x ~38° ears @ 0°, 120°, 240°!
        cage_bp.part = cage_bp.part + lugs_bp.part

        for sign_y in (1.0, -1.0):
            with Locations(Pos(-43.0, sign_y * (r_cham + 1.0), 0.0)):
                Box(12.0, 7.0, 32.0)

        cage_len_x = abs(cage_rear_x) - 47.7
        cage_x_mid = -47.7 - cage_len_x / 2.0
        plate_t = z_cage_out - z_gap
        for sign_z in (1.0, -1.0):
            with Locations(Pos(cage_x_mid, 0.0, sign_z * (z_gap + plate_t / 2.0))):
                Box(cage_len_x, 56.0, plate_t)
            with Locations(Pos(-49.0, 0.0, sign_z * 28.0)):
                Box(9.0, 50.0, 5.0)

        duct_len_x = abs(cage_rear_x) - 82.7
        duct_x_mid = -82.7 - duct_len_x / 2.0
        for sign_y in (1.0, -1.0):
            with Locations(Pos(duct_x_mid, sign_y * 26.5, 0.0)):
                Box(duct_len_x, 3.0, 60.0)
            for sign_z in (1.0, -1.0):
                with Locations(Pos(duct_x_mid, sign_y * 26.0, sign_z * 26.5)):
                    Box(duct_len_x, 7.0, 7.0)

        for px, plen in [(-86.0, 8.0), (-42.5, 12.0)]:
            for sign_y in (1.0, -1.0):
                with Locations(Pos(px, sign_y * 23.0, 32.5)):
                    Box(plen, 10.0, 5.0)
                # 4x M3 brass-insert pilot holes joining Open-Top Dorsal Tray securely to Heatsink Cage!
                with Locations(Pos(px, sign_y * 23.0, 32.5)):
                    Cylinder(radius=P.m3_insert_od_mm / 2.0, height=5.1, mode=Mode.SUBTRACT)
        # Central wire pass-through chimney (X = -47..-37, Z = 28..35)
        with Locations(Pos(-42.5, 0.0, 32.5)):
            Box(11.0, 26.0, 5.0)
        # Cut open 7 x 16 mm wire tunnel straight from COB/heatsink cavity into dorsal electronics tray!
        with Locations(Pos(-42.5, 0.0, 31.0)):
            Box(7.0, 16.0, 10.0, mode=Mode.SUBTRACT)
        # ZERO-LIGHT-LOSS COB + NTC TOP-BASEPLATE WIRE CHASE:
        # Recessed 8 mm wide top-center (+Z) chase from front heatsink baseplate (X = -47.7) into chimney (X = -41.5),
        # completely outside Ø 34.8 mm optical cone while staying 100% light-tight behind X = -47.7!
        with Locations(Pos(-44.6, 0.0, 26.0)):
            Box(6.2, 8.0, 13.0, mode=Mode.SUBTRACT)

        rib_len_x = P.hs_depth_x_mm + P.fan_thick_mm
        rib_x_mid = -47.7 - rib_len_x / 2.0
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                with Locations(Pos(rib_x_mid, sign_y * 23.0, sign_z * (hs_half + P.hs_air_gap_mm / 2.0))):
                    Box(rib_len_x, 4.0, P.hs_air_gap_mm)
                with Locations(Pos(rib_x_mid, sign_y * 26.2, sign_z * 24.0)):
                    Box(rib_len_x, 2.4, 5.6)
                with Locations(Pos(-46.5, sign_y * 23.5, sign_z * 23.5)):
                    Box(2.4, 6.0, 6.0)
                with Locations(Pos(-87.5, sign_y * 26.2, sign_z * 26.5) * Rot(0, 90, 0)):
                    Cylinder(radius=2.3, height=5.5, mode=Mode.SUBTRACT)

        for sign_y in (1.0, -1.0):
            for vx in (-45.5, -41.5):
                with Locations(Pos(vx, sign_y * 29.0, 0.0) * Rot(0, 0, -sign_y * 42.0)):
                    Box(2.0, 10.0, 22.0, mode=Mode.SUBTRACT)
                with Locations(Pos(vx - 1.5, sign_y * (r_cham + 2.8), 0.0) * Rot(0, 0, sign_y * 32.0)):
                    Box(1.8, 5.5, 22.0, mode=Mode.SUBTRACT)

        with Locations(Pos(-68.9, 0.0, 0.0)):
            Box(42.4, P.hs_width_y_mm, P.hs_height_z_mm, mode=Mode.SUBTRACT)

    cob_cage = cage_bp.part
    cob_cage.label = "Mod3A_Part1_OpenRear_HeatsinkCage_COB_PETG"
    cob_cage.color = Color(0.20, 0.22, 0.26)

    # =========================================================================
    # PART 3A-2: BOLT-ON 4-SCREW M3 REAR FAN SAFETY SHROUD PLATE
    # =========================================================================
    shroud_t = P.fan_shroud_thick_mm
    shroud_x_mid = rear_x + shroud_t / 2.0
    with BuildPart() as shroud_bp:
        with Locations(Pos(shroud_x_mid, 0.0, 0.0)):
            Box(shroud_t, 59.0, 60.0)
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                with Locations(Pos(-86.35, sign_y * 22.8, sign_z * 22.8)):
                    Box(7.3, 4.4, 4.4)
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
        for sign_y in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                with Locations(Pos(shroud_x_mid, sign_y * 26.2, sign_z * 26.5) * Rot(0, 90, 0)):
                    Cylinder(radius=1.65, height=shroud_t + 1.0, mode=Mode.SUBTRACT)
    fan_shroud = shroud_bp.part
    fan_shroud.label = "Mod3A_Part2_BoltOn_RearFan_SafetyShroud_PETG"
    fan_shroud.color = Color(0.32, 0.36, 0.42)

    # =========================================================================
    # PART 3A-3A & 3A-3B: OPEN-TOP DORSAL TRAY + REMOVABLE 4xM3 TOP LID
    # =========================================================================
    w = P.canopy_wall_mm
    wy_half = P.canopy_width_y_mm / 2.0  # 42.7
    outer_env = _make_canopy_outer_envelope()

    with BuildPart(mode=Mode.PRIVATE) as lid_zone_bp:
        with Locations(Pos(-62.5, 0.0, 86.5)):
            Box(52.0, 92.0, 6.0)    # X = -88.5..-36.5, Z = 83.5..89.5 (clears ZK 30x30 fan at Z = 83.03!)
        with Locations(Pos(-2.25, 0.0, 81.0)):
            Box(68.5, 92.0, 14.0)   # X = -36.5..+32.0, Z = 74.0..88.0
    lid_zone = lid_zone_bp.part

    # Battery vertical top-drop-in chute center (REAL 38.5 x 22.7 mm reverse-polarity-proof beveled prism!)
    batt_x_mid = 0.0
    batt_y_mid = -20.25  # spans Y = -39.50 .. -1.00 (38.50 mm width; solid 3.2 mm outer -Y wall!)
    chute_tray_cut = _make_npfz100_prism(batt_x_mid, batt_y_mid, 43.0, 33.0, full_step=False)
    chute_lid_cut = _make_npfz100_prism(batt_x_mid, batt_y_mid, 72.0, 16.0, full_step=False)

    # --- PART 3A-3A: OPEN-TOP DORSAL CHASSIS TRAY ---
    with BuildPart() as tray_bp:
        tray_bp.part = outer_env - lid_zone

        # Rear ZK-5KX bay + 9.7 mm open cooling plenum + 6.0 mm bottom wire-bend corridor under blue terminals!
        # Cavity: X = -90.8..-38.0 (exact 3.2 mm rear wall locks dead-on snap-clip tooth #3!), Z = 38.2..83.8
        with Locations(Pos(-64.4, 0.0, 61.0)):
            Box(52.8, 79.0, 45.6, mode=Mode.SUBTRACT)
        # Solid uncut rear REAL 71.45 x 38.85 mm snap-in panel cutout at X = -94.0, Z_center = 63.625!
        with Locations(Pos(-91.5, 0.0, P.zk5kx_z_center_mm)):
            Box(6.5, P.zk5kx_cutout_y_mm, P.zk5kx_cutout_z_mm, mode=Mode.SUBTRACT)
        for sign_y in (1.0, -1.0):
            for gz in range(46, 80, 6):
                with Locations(Pos(-44.0, sign_y * (wy_half - w / 2.0), gz)):
                    Box(11.0, w + 2.0, 3.6, mode=Mode.SUBTRACT)
        # Unblocked ZK-5KX bottom cooling vents cleanly over open-air 5 mm thermal tunnel (X = -74..-52 mm)!
        for vx in (-70.0, -58.0):
            for gy in range(-30, 34, 8):
                with Locations(Pos(vx, gy, 36.6)):
                    Box(8.0, 4.5, 4.5, mode=Mode.SUBTRACT)
        # 4x M3 bolt-down clearance bores through Dorsal Tray floor into Heatsink Cage brass inserts!
        for px in (-86.0, -42.5):
            for sign_y in (1.0, -1.0):
                with Locations(Pos(px, sign_y * 23.0, 36.6)):
                    Cylinder(radius=1.65, height=4.5, mode=Mode.SUBTRACT)
        with Locations(Pos(-42.5, 0.0, 36.6)):
            Box(8.0, 16.0, 4.5, mode=Mode.SUBTRACT)
        with Locations(Pos(-36.5, 18.0, 68.5)):
            Box(5.0, 20.0, 21.0, mode=Mode.SUBTRACT)

        # Forward-Left: REAL BEVELED VERTICAL TOP-DROP-IN NP-FZ100 CHUTE (reverse-polarity-proof!)
        tray_bp.part = tray_bp.part - chute_tray_cut
        # Open-top wiring & thin-blade solder access pockets behind (-34..-14) & ahead (+14..+28) of vertical chute
        with Locations(Pos(-24.0, batt_y_mid, 59.5)):
            Box(19.5, 36.0, 31.0, mode=Mode.SUBTRACT)
        with Locations(Pos(21.0, batt_y_mid, 59.5)):
            Box(14.0, 36.0, 31.0, mode=Mode.SUBTRACT)
        # Exact-width HEAT-SET / MELT-IN bottom contact blade retention slits at REAL +/-2.50 mm (5.0 mm C-to-C)
        # & 1.40 mm from flat belly! Exact blade width (0.35 mm) so heated brass blades weld securely into PETG
        # with zero wobble or stray-pin risk, plus rear solder-tail access straight into the open-top pocket!
        pin_x = batt_x_mid - P.batt_thick_x_mm / 2.0 + P.batt_pin_x_from_belly_mm  # -9.95 mm
        for sign_p in (-1.0, 1.0):
            py = batt_y_mid + sign_p * (P.batt_pin_spacing_y_mm / 2.0)  # -22.75 (+) and -17.75 (-)
            # Exact-width melt-in locator slit (X = -15.20..-8.85, Y = exact 0.35 mm, Z = 40.7..43.0 mm)
            with Locations(Pos(pin_x - 2.05, py, 41.85)):
                Box(6.35, P.batt_blade_thick_y_mm, 2.30, mode=Mode.SUBTRACT)

        # Forward-Right: 100% Open-Top Vertical Card-Guide Electronics Bay
        with Locations(Pos(-3.0, 19.35, 59.0)):
            Box(62.0, 40.3, 31.0, mode=Mode.SUBTRACT)
        with Locations(Pos(19.5, wy_half - w / 2.0, 57.5)):
            Box(P.switch_cutout_x_mm, w + 2.0, P.switch_cutout_z_mm, mode=Mode.SUBTRACT)

        # Molded vertical slide-in PCB card-guide rails on bay floor
        for gy, gx_mid, glen in [
            (0.4, -10.0, 46.0),
            (15.6, -10.0, 46.0),
            (19.9, -18.0, 30.0),
            (35.1, -18.0, 30.0),
        ]:
            with Locations(Pos(gx_mid, gy, 46.0)):
                Box(glen, 2.2, 5.0)

        # 4 corner M3 brass-insert pilot holes on tray rim for Removable Top Lid
        for lx, ly, lz in [(-85.0, -39.0, 80.75), (-85.0, 39.0, 80.75), (27.5, -39.0, 71.5), (27.5, 39.0, 71.5)]:
            with Locations(Pos(lx, ly, lz)):
                Cylinder(radius=2.3, height=5.5, mode=Mode.SUBTRACT)

    dorsal_tray = tray_bp.part
    dorsal_tray.label = "Mod3A_Part3A_OpenTop_DorsalTray_RealZK_BeveledFZ100_PETG"
    dorsal_tray.color = Color(0.22, 0.25, 0.29)

    # --- PART 3A-3B: REMOVABLE 4-SCREW M3 TOP CANOPY LID (w/ Matching Beveled NP-FZ100 Pass-Through!) ---
    with BuildPart() as lid_bp:
        lid_bp.part = outer_env & lid_zone
        lid_bp.part = lid_bp.part - chute_lid_cut
        for gy in range(-30, 34, 8):
            with Locations(Pos(-44.0, gy, 85.5)):
                Box(11.0, 4.5, 7.0, mode=Mode.SUBTRACT)
        for gx in (-26.0, -16.0, -6.0, 4.0):
            with Locations(Pos(gx, 18.0, 76.5)):
                Box(4.5, 28.0, 7.0, mode=Mode.SUBTRACT)
        for lx, ly, lz in [(-85.0, -39.0, 85.5), (-85.0, 39.0, 85.5), (27.5, -39.0, 76.5), (27.5, 39.0, 76.5)]:
            with Locations(Pos(lx, ly, lz)):
                Cylinder(radius=1.65, height=8.0, mode=Mode.SUBTRACT)

    top_lid = lid_bp.part
    top_lid.label = "Mod3A_Part3B_Removable_4xM3_CanopyTopLid_PETG"
    top_lid.color = Color(0.30, 0.34, 0.40)

    return [cob_cage, fan_shroud, dorsal_tray, top_lid]


def build_hardware_proxies():
    """Hardware proxies: Batch 1 REAL measured models (Reflecta 90mm, Ø37.9mm Condenser, NP-FZ100) + remaining placeholders."""
    proxies = []

    # 1. [VERIFIED REAL] Reflecta Agomar 90 mm f/2.8 MC Lens (Ø 42.25 x 67.5 + Ø 62.0 x 15.5 knurled head = 83.0 mm!)
    x_rear = P.reflecta_x_rear_mm                           # 48.0
    x_head_start = x_rear + P.reflecta_rear_barrel_len_mm   # 115.5
    x_head_end = x_head_start + P.reflecta_front_head_len_mm  # 131.0
    with BuildPart() as lens_bp:
        # Rear Ø 42.25 mm cylindrical barrel
        with Locations(Pos(x_rear + P.reflecta_rear_barrel_len_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_od_mm / 2.0, height=P.reflecta_rear_barrel_len_mm)
        # Giant factory Ø 62.0 x 15.5 mm knurled front head (natural push-pull focus grip!)
        with Locations(Pos(x_head_start + P.reflecta_front_head_len_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_front_head_od_mm / 2.0, height=P.reflecta_front_head_len_mm)
            # Subtle knurl grip grooves around Ø 62 mm head
            for a in range(0, 360, 15):
                rad = math.radians(a)
                with Locations(Pos((P.reflecta_front_head_od_mm / 2.0 + 0.3) * math.cos(rad),
                                   (P.reflecta_front_head_od_mm / 2.0 + 0.3) * math.sin(rad), 0.0)):
                    Cylinder(radius=0.65, height=P.reflecta_front_head_len_mm - 2.0, mode=Mode.SUBTRACT)
        # Front glass bezel recess & rear 27.7 mm recessed glass cavity
        with Locations(Pos(x_head_end - 2.2, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_glass_dia_mm / 2.0, height=4.6, mode=Mode.SUBTRACT)
        with Locations(Pos(x_rear + P.reflecta_rear_glass_recess_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=16.0, height=P.reflecta_rear_glass_recess_mm + 0.2, mode=Mode.SUBTRACT)
    lens_body = lens_bp.part
    lens_body.label = "HW_REAL_Reflecta_90mm_Barrel_42_25_Head62x15_5"
    lens_body.color = Color(0.24, 0.26, 0.30)
    proxies.append(lens_body)

    with BuildPart() as glass_bp:
        with Locations(Pos(x_head_end - 3.3, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_glass_dia_mm / 2.0, height=2.2)
    lens_glass = glass_bp.part
    lens_glass.label = "HW_REAL_Reflecta_Front_Glass"
    lens_glass.color = Color(0.35, 0.78, 0.92)
    proxies.append(lens_glass)

    # 2. [VERIFIED REAL] SK23 All-Metal Mechanical Iris (Ø 37.05 x 7.0 mm + removable Ø 2.28 x 7.84 mm steel pin!)
    with BuildPart() as sk23_bp:
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=P.sk23_thickness_mm)
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0, height=P.sk23_thickness_mm + 0.5, mode=Mode.SUBTRACT)
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0 + 0.5, height=1.2)
            Cylinder(radius=P.sk23_demo_aperture_mm / 2.0, height=2.0, mode=Mode.SUBTRACT)
        ang_deg = 12.0
        ang_rad = math.radians(ang_deg)
        lever_len = P.sk23_lever_overhang_mm  # REAL 7.84 mm factory overhang!
        r_mid = P.sk23_od_mm / 2.0 + lever_len / 2.0 - 0.3
        ly = r_mid * math.cos(ang_rad)
        lz = r_mid * math.sin(ang_rad)
        with Locations(Pos(0.0, ly, lz) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=P.sk23_lever_dia_mm / 2.0, height=lever_len + 0.6)
    sk23 = sk23_bp.part
    sk23.label = "HW_REAL_SK23_Metal_Iris_37_05x7mm_Pin7_84mm"
    sk23.color = Color(0.55, 0.60, 0.68)
    proxies.append(sk23)

    # 3. [VERIFIED REAL] Shared Ø 37.90 x 13.01 mm Asymmetric Biconvex Condenser (62.93 px/mm Circle-Fit!)
    r_c = P.condenser_od_mm / 2.0              # 18.95
    sag_rear = P.condenser_sag_rear_mm         # 4.77 (flatter -> COB)
    sag_front = P.condenser_sag_front_mm       # 7.33 (steeper -> SK23)
    R_rear = (r_c * r_c + sag_rear * sag_rear) / (2.0 * sag_rear)    # 40.06 mm
    R_front = (r_c * r_c + sag_front * sag_front) / (2.0 * sag_front)  # 28.16 mm
    x_rear_apex = P.condenser_x_rear_rim_mm - sag_rear    # -19.01 mm
    x_front_apex = P.condenser_x_front_rim_mm + sag_front  # -6.00 mm (1.80 mm clear of Cartridge A!)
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
    condenser.label = "HW_REAL_Condenser_37_9x13_0mm_Asym_Biconvex"
    condenser.color = Color(0.32, 0.84, 0.94)
    proxies.append(condenser)

    # 4. [PLACEHOLDER] 1/4"-20 Brass Tripod Bushing
    with BuildPart() as bush_bp:
        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, P.tripod_pad_z_bottom_mm + P.tripod_bushing_len_mm / 2.0)):
            Cylinder(radius=P.tripod_bushing_od_mm / 2.0, height=P.tripod_bushing_len_mm)
            Cylinder(radius=P.tripod_bore_dia_mm / 2.0, height=P.tripod_bushing_len_mm + 0.5, mode=Mode.SUBTRACT)
    bushing = bush_bp.part
    bushing.label = "HW_PLACEHOLDER_Tripod_1_4_20_Brass_Bushing"
    bushing.color = Color(0.84, 0.69, 0.22)
    proxies.append(bushing)

    # 5. [PLACEHOLDER] Cut Pentium III Heatsink (Horizontal Fins)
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
    heatsink.label = "HW_PLACEHOLDER_Pentium3_Cut_Heatsink_HorizFins_50x50x25"
    heatsink.color = Color(0.75, 0.79, 0.84)
    proxies.append(heatsink)

    # 6. 12.4 W COB LED
    with BuildPart() as cob_base_bp:
        with Locations(Pos(hs_x_front + P.cob_thick_mm / 2.0, 0.0, 0.0)):
            Box(P.cob_thick_mm, P.cob_size_mm, P.cob_size_mm)
    cob_base = cob_base_bp.part
    cob_base.label = "HW_COB_12_4W_Ceramic"
    cob_base.color = Color(0.95, 0.95, 0.92)
    proxies.append(cob_base)

    with BuildPart() as cob_die_bp:
        with Locations(Pos(P.cob_x_emit_mm + 0.25, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.cob_les_dia_mm / 2.0, height=0.5)
    cob_die = cob_die_bp.part
    cob_die.label = "HW_COB_12_4W_Phosphor_LES"
    cob_die.color = Color(0.98, 0.78, 0.10)
    proxies.append(cob_die)

    # 6B. NTC 10 kΩ Thermistor mounted directly on COB-side aluminum baseplate (fast thermal reaction, 0% light loss!)
    # Routed up the recessed top-center wire chase & hollow chimney straight into Open-Top Dorsal Tray!
    with BuildPart() as ntc_bead_bp:
        # Thermal-epoxy-covered NTC bead seated flush on front heatsink face (X = -47.7..-46.0, Z = +12.0 mm, outside COB!)
        with Locations(Pos(hs_x_front + 0.85, 0.0, 12.0)):
            Box(1.7, 3.0, 3.0)
        # Insulated NTC + COB wire bundle rising flush along front baseplate -> top wire chase -> up hollow chimney!
        with Locations(Pos(hs_x_front + 0.70, 0.0, 19.0)):
            Box(1.4, 2.6, 12.0)       # Z = 13.0 .. 25.0 (clears COB ceramic & stays behind optical cone!)
        with Locations(Pos(-44.75, 0.0, 24.3)):
            Box(5.9, 2.6, 1.4)        # X = -47.7 .. -41.8 inside top wire chase!
        with Locations(Pos(-42.5, 0.0, 32.5)):
            Box(1.4, 2.6, 17.8)       # Z = 23.6 .. 41.4 rising straight through hollow chimney into Dorsal Tray!
    ntc_sensor = ntc_bead_bp.part
    ntc_sensor.label = "HW_NTC_10k_Baseplate_Thermistor_And_WireChase"
    ntc_sensor.color = Color(0.95, 0.58, 0.12)
    proxies.append(ntc_sensor)

    # 7. [PLACEHOLDER] 50 x 50 x 10 mm Rear Axial Fan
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
    fan.label = "HW_PLACEHOLDER_Fan_50mm_12V_RearIntake"
    fan.color = Color(0.12, 0.13, 0.15)
    proxies.append(fan)

    # 8. [VERIFIED REAL] Hosyond ZK-5KX (Bezel 79.1x42.7x2.3; Cutout 71.45x38.85; Shell 23.7; Total Depth 46.3 mm!)
    zk_z = P.zk5kx_z_center_mm  # 63.625 (bottom of rear body at Z = 44.20 -> 6.0 mm clear above Z = 38.2 floor!)
    with BuildPart() as zk_bp:
        # Front bezel (X = -96.3 .. -94.0 mm)
        with Locations(Pos(P.canopy_x_rear_mm - P.zk5kx_bezel_thick_x_mm / 2.0, 0.0, zk_z)):
            Box(P.zk5kx_bezel_thick_x_mm, P.zk5kx_bezel_y_mm, P.zk5kx_bezel_z_mm)
        # Gray plastic rear housing shell (X = -94.0 .. -70.3 mm, exact 71.45 x 38.85 mm!)
        with Locations(Pos(P.canopy_x_rear_mm + P.zk5kx_shell_depth_x_mm / 2.0, 0.0, zk_z)):
            Box(P.zk5kx_shell_depth_x_mm, P.zk5kx_cutout_y_mm, P.zk5kx_cutout_z_mm)
        # Side (+/-Y) spring ratchet snap-clip tabs behind 3.2 mm rear wall (X = -90.8 .. -80.8, 11.9 mm tall!)
        for sign_y in (1.0, -1.0):
            with Locations(Pos(-85.8, sign_y * (P.zk5kx_cutout_y_mm / 2.0 + 0.9), zk_z)):
                Box(10.0, 1.8, 11.9)
        # Top-mounted 30 x 30 mm 5 V mini cooling fan (X = -70.3 .. -47.7 -> exact 46.3 mm rear depth!)
        with Locations(Pos(-59.0, 1.9, zk_z + 4.4)):
            Box(22.6, 30.0, 30.0)
        # Rear right-side copper toroid inductor (looking from front -> +Y left / looking from rear -> -Y right!)
        with Locations(Pos(-61.0, -21.0, zk_z + 1.0) * Rot(90, 0, 0)):
            Cylinder(radius=9.5, height=18.0)
        # Bottom-exit blue 4-pin screw terminal block (16.1 mm wide, X = -70.5..-63.5, bottom Z = 44.20!)
        with Locations(Pos(-67.0, 1.5, 44.20 + 4.0)):
            Box(7.0, 16.1, 8.0)
        # Real front silver knurled encoder knob (on RIGHT = -Y when viewing rear bezel facing +X!)
        with Locations(Pos(P.canopy_x_rear_mm - P.zk5kx_bezel_thick_x_mm - 5.0, -21.0, zk_z - 1.5) * Rot(0, 90, 0)):
            Cylinder(radius=6.2, height=10.0)
        # Real two blue push buttons (SW & U/I on LEFT = +Y!)
        for bz in (zk_z + 6.5, zk_z - 7.5):
            with Locations(Pos(P.canopy_x_rear_mm - P.zk5kx_bezel_thick_x_mm - 1.5, 29.0, bz) * Rot(0, 90, 0)):
                Cylinder(radius=2.6, height=3.0)
    zk_body = zk_bp.part
    zk_body.label = "HW_REAL_ZK5KX_79_1x42_7_Cut71_45x38_85_Depth46_3"
    zk_body.color = Color(0.14, 0.16, 0.20)
    proxies.append(zk_body)

    with BuildPart() as lcd_bp:
        with Locations(Pos(P.canopy_x_rear_mm - P.zk5kx_bezel_thick_x_mm - 0.3, 4.0, zk_z - 1.0)):
            Box(0.6, 32.0, 17.0)
    zk_lcd = lcd_bp.part
    zk_lcd.label = "HW_REAL_ZK5KX_LCD_Screen"
    zk_lcd.color = Color(0.10, 0.56, 0.85)
    proxies.append(zk_lcd)

    # 9. [VERIFIED REAL] Neewer/Sony NP-FZ100 Battery (38.5 x 22.7 x 51.6 mm w/ 45° bevels, belly step & 3 real pin slots!)
    wy_half = P.canopy_width_y_mm / 2.0
    batt_x_mid = 0.0
    batt_y_mid = -20.25  # spans Y = -39.50 .. -1.00
    batt_z_bot = 43.00   # bottom pin face seats at Z = 43.00 -> top at Z = 94.60 (15.6 mm proud of Z=79 lid!)
    batt_prism = _make_npfz100_prism(batt_x_mid, batt_y_mid, batt_z_bot, P.batt_height_z_mm, full_step=True)
    pin_x = batt_x_mid - P.batt_thick_x_mm / 2.0 + P.batt_pin_x_from_belly_mm  # -9.95 mm
    with BuildPart() as batt_bp:
        batt_bp.part = batt_prism
        # Cut the 3 REAL centered terminal slots (+, C, -) at -2.50, 0.0, +2.50 mm from centerline (1.05 x 4.90 mm)!
        for dy in (-2.50, 0.0, +2.50):
            with Locations(Pos(batt_x_mid - P.batt_thick_x_mm / 2.0 + 1.75, batt_y_mid + dy, batt_z_bot + P.batt_slot_depth_z_mm / 2.0)):
                Box(3.50, P.batt_slot_width_y_mm, P.batt_slot_depth_z_mm, mode=Mode.SUBTRACT)
    batt = batt_bp.part
    batt.label = "HW_REAL_Neewer_NP_FZ100_38_5x22_7x51_6mm_Beveled"
    batt.color = Color(0.16, 0.18, 0.22)
    proxies.append(batt)

    with BuildPart() as stripe_bp:
        # Accent top plate clearly showing the ~1/4 proud top grab face!
        with Locations(Pos(batt_x_mid + 1.5, batt_y_mid, batt_z_bot + P.batt_height_z_mm + 0.3)):
            Box(12.0, 22.0, 0.6)
    stripe = stripe_bp.part
    stripe.label = "HW_REAL_NP_FZ100_TopGrab_Accent"
    stripe.color = Color(0.18, 0.72, 0.36)  # Neewer green accent!
    proxies.append(stripe)

    # REAL Thin Vertical Contact Blades w/ L-shaped solder tail resting flush on tray floor (0.0 mm³ interference, 0 floating!)
    # Polarity verified 3D right-hand rule: flat belly (-X), beveled back (+X), pins down (-Z)
    # -> (+) at Y = batt_y_mid - 2.50 mm (-22.75), (-) at Y = batt_y_mid + 2.50 mm (-17.75)!
    for label, dy, col in [
        ("HW_REAL_NP_FZ100_PosBlade_RedCopper", -2.50, Color(0.86, 0.30, 0.16)),
        ("HW_REAL_NP_FZ100_NegBlade_Silver", +2.50, Color(0.76, 0.80, 0.85)),
    ]:
        with BuildPart() as bl_bp:
            # Vertical blade projecting +3.40 mm up into battery slot (Z = 41.2..46.4 mm; seats on slot floor Z = 40.7!)
            with Locations(Pos(pin_x, batt_y_mid + dy, 40.7 + (P.batt_blade_protrusion_z_mm + 2.3) / 2.0)):
                Box(P.batt_blade_width_x_mm, P.batt_blade_thick_y_mm, P.batt_blade_protrusion_z_mm + 2.3)
            # Horizontal solder tail projecting rearward inside floor slot (X = -14.75..-9.95, Z = 40.7..42.2)
            with Locations(Pos(pin_x - 2.4, batt_y_mid + dy, 41.45)):
                Box(4.8, P.batt_blade_thick_y_mm, 1.5)
        bl = bl_bp.part
        bl.label = label
        bl.color = col
        proxies.append(bl)

    # 10. [PLACEHOLDER] Side-by-Side VERTICAL Card-Guide PCBs
    with BuildPart() as lm_bp:
        with Locations(Pos(-10.0, 8.0, 43.5 + P.lm2577_height_z_mm / 2.0)):
            Box(P.lm2577_len_x_mm, P.lm2577_thick_y_mm, P.lm2577_height_z_mm)
    lm_pcb = lm_bp.part
    lm_pcb.label = "HW_PLACEHOLDER_LM2577_VerticalSlideIn_Boost_PCB"
    lm_pcb.color = Color(0.13, 0.52, 0.26)
    proxies.append(lm_pcb)

    with BuildPart() as ntc_bp:
        with Locations(Pos(-18.0, 27.5, 43.5 + P.ntc_pcb_height_z_mm / 2.0)):
            Box(P.ntc_pcb_len_x_mm, P.ntc_pcb_thick_y_mm, P.ntc_pcb_height_z_mm)
    ntc_pcb = ntc_bp.part
    ntc_pcb.label = "HW_PLACEHOLDER_NTC_IRLZ24N_VerticalSlideIn_Fan_PCB"
    ntc_pcb.color = Color(0.15, 0.38, 0.68)
    proxies.append(ntc_pcb)

    # 11. [PLACEHOLDER] Main Power Rocker Switch
    with BuildPart() as sw_bp:
        with Locations(Pos(19.5, wy_half - 4.5, 57.5)):
            Box(P.switch_cutout_x_mm, 9.0, P.switch_cutout_z_mm)
        with Locations(Pos(19.5, wy_half + 1.8, 57.5)):
            Box(P.switch_cutout_x_mm + 2.0, 3.6, P.switch_cutout_z_mm + 2.0)
    sw = sw_bp.part
    sw.label = "HW_PLACEHOLDER_Main_Power_Rocker_Switch"
    sw.color = Color(0.80, 0.16, 0.16)
    proxies.append(sw)

    return proxies


def build_concept_assembly(exploded=False):
    """Assemble Milestone 1 Rev 10 (Cinema PL Breech-Lock Ring + Full Audit Fixes + Real Batch 1/SK23/ZK5KX)."""
    mod1a_parts = build_module_1a_outer_barrel()
    mod1b_parts = build_module_1b_sliding_tube()
    mod2_parts, cart_gobo = build_module_2_aperture_hub_and_cartridges()
    mod3a_parts = build_module_3a_buildable_subassembly()
    hw_proxies = build_hardware_proxies()

    if not exploded:
        all_parts = mod2_parts + mod1a_parts + mod1b_parts + mod3a_parts + hw_proxies
        return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v10_CinemaPL_AuditFix", children=all_parts)

    shifted = []

    def _shift(items, dx=0.0, dy=0.0, dz=0.0):
        for it in items:
            c = it.moved(Pos(dx, dy, dz))
            c.label = it.label
            c.color = it.color
            shifted.append(c)

    # Module 2 anchored at X = 0 (mod2_parts = [hub, pl_ring, cart_sk23, sk23_ext, retainer, lock_knob, lock_ins])
    _shift([mod2_parts[0]], 0, 0, 0)
    _shift([mod2_parts[1], mod2_parts[5], mod2_parts[6]], -30, 0, 0)  # Cinema PL Breech-Lock Ring + M3 lock exploded!
    _shift([mod2_parts[2]], 0, 48, 0)         # 1-piece Print-Pause Cartridge A (SK23) pulled out +Y
    _shift([mod2_parts[3]], 0, 66, 0)         # Slip-on SK23 Lever Extension Sleeve exploded radially past pin!
    _shift([cart_gobo], 0, 108, 0)            # Companion 3D-printed Window Gobo cartridge
    _shift([mod2_parts[4]], -16, 0, 0)        # Zero-rattle beveled condenser clamp ring (R=23.2 mm safe bolt circle!)
    # Module 1A & real-Reflecta Module 1B forward (+X)
    _shift(mod1a_parts, 38, 0, 0)
    _shift(mod1b_parts, 82, 0, 0)
    # Module 3A REAL BENCH ASSEMBLY EXPLOSION (0°-twist straight-in onto Cinema PL spigot!):
    _shift([mod3a_parts[0]], -64, 0, 0)
    _shift([mod3a_parts[1]], -136, 0, 0)
    _shift([mod3a_parts[2]], -64, 0, 22)
    _shift([mod3a_parts[3]], -64, 0, 78)

    proxy_shifts = {
        "HW_REAL_Reflecta_90mm_Barrel_42_25_Head62x15_5": (118, 0, 0),
        "HW_REAL_Reflecta_Front_Glass": (118, 0, 0),
        "HW_REAL_SK23_Metal_Iris_37_05x7mm_Pin7_84mm": (0, 48, 0),
        "HW_REAL_Condenser_37_9x13_0mm_Asym_Biconvex": (-8, 0, 0),
        "HW_PLACEHOLDER_Tripod_1_4_20_Brass_Bushing": (0, 0, -14),
        "HW_PLACEHOLDER_Pentium3_Cut_Heatsink_HorizFins_50x50x25": (-88, 0, 0),
        "HW_COB_12_4W_Ceramic": (-82, 0, 0),
        "HW_COB_12_4W_Phosphor_LES": (-82, 0, 0),
        "HW_NTC_10k_Baseplate_Thermistor_And_WireChase": (-82, 0, 0),
        "HW_PLACEHOLDER_Fan_50mm_12V_RearIntake": (-112, 0, 0),
        "HW_REAL_ZK5KX_79_1x42_7_Cut71_45x38_85_Depth46_3": (-98, 0, 22),
        "HW_REAL_ZK5KX_LCD_Screen": (-98, 0, 22),
        "HW_REAL_Neewer_NP_FZ100_38_5x22_7x51_6mm_Beveled": (-64, 0, 112),
        "HW_REAL_NP_FZ100_TopGrab_Accent": (-64, 0, 112),
        "HW_REAL_NP_FZ100_PosBlade_RedCopper": (-64, 0, 22),
        "HW_REAL_NP_FZ100_NegBlade_Silver": (-64, 0, 22),
        "HW_PLACEHOLDER_LM2577_VerticalSlideIn_Boost_PCB": (-64, 0, 52),
        "HW_PLACEHOLDER_NTC_IRLZ24N_VerticalSlideIn_Fan_PCB": (-64, 0, 52),
        "HW_PLACEHOLDER_Main_Power_Rocker_Switch": (-64, 18, 22),
    }
    for pr in hw_proxies:
        dx, dy, dz = proxy_shifts.get(pr.label, (0, 0, 0))
        _shift([pr], dx, dy, dz)

    return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v10_CinemaPL_AuditFix_EXPLODED", children=shifted)


result = build_concept_assembly(exploded=False)
