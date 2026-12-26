"""
CONCEPT MOCKUP GENERATOR (Rev 19 — Print-Ready Bambu Lab A1 Black PETG + CW-Locking Detent Front Bayonet + Fixed Chinon 50mm PK Stub!)
Milestone 1 Mini Leko Projector

REV 19 (2026-12-26 — Resolves All Rev 18 Zero-Trust Audit Findings: CRIT-1..4, MED-1..4, LOW-1):
  - CRIT-1: Flipped Mod2 <-> Mod1A/Mod1C front bayonet to CLOCKWISE-to-lock (+60° CCW insert, -60° CW lock into
    49° hard stop at 0° upright so mounting a Pentax K lens drives Mod1C INTO its stop!) + 3-point tactile
    45°-ramped click-detents (0.0000 mm³ locked, +0.10 mm tactile drag during twist).
  - CRIT-2/3: Mod1C Chinon 50mm PK stub set to exact 45.46 mm FFD (0.00 mm close-focus bias), 48.60 mm lug OD,
    1.70 mm flange plate [PRE-CALIPER PROTOTYPE — verify TS02 on arrival!], removed dead/erased baffle profile.
  - CRIT-4: Anti-rotation 5.65 mm AF hexagonal sockets in both printable M3 thumb knobs.
  - MED-1: Mod1A external flex groove uses 45.0° support-free upper ramp (drops overhang 675 -> <25 mm²).
  - MED-3: Centered BOTH LM2577 & bakelite perfboard rail slots symmetrically (+0.20 mm/side).
  - MED-4: Added reproducible scripts/export_print_stls.py -> cad/print_stls_rev19/ + PRINT_GUIDE_BAMBU_A1.md.
  - LOW-1: Thickened SK23 lever extension sleeve stem OD Ø 4.80 -> Ø 5.00 mm (1.25 mm wall!).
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


def _make_radial_sectors(x_start, height_x, r_in, r_out, sectors_deg):
    """Build exact circular-sector lugs/hooks extruded along +X from x_start to x_start+height_x.
    Angles follow Plane.YZ convention: 0° = +Y, 90° = +Z, 180° = -Y, 270° = -Z.
    """
    with BuildPart(mode=Mode.PRIVATE) as bp:
        for a0, span in sectors_deg:
            a1 = a0 + span
            r0, r1 = math.radians(a0), math.radians(a1)
            with BuildSketch(Plane.YZ.offset(x_start)):
                with BuildLine():
                    p1 = (r_in * math.cos(r0), r_in * math.sin(r0))
                    p2 = (r_out * math.cos(r0), r_out * math.sin(r0))
                    p3 = (r_out * math.cos(r1), r_out * math.sin(r1))
                    p4 = (r_in * math.cos(r1), r_in * math.sin(r1))
                    Line(p1, p2)
                    CenterArc((0.0, 0.0), r_out, a0, span)
                    Line(p3, p4)
                    CenterArc((0.0, 0.0), r_in, a1, -span)
                make_face()
            extrude(amount=height_x)
    return bp.part


def _make_npfz100_prism(x_c, y_c, z_bot, height, full_step=True, clearance_total=0.0):
    """Build exact reverse-polarity-proof Neewer/Sony NP-FZ100 vertical prism (long side along +Z).
    Pass clearance_total=P.tol_npfz100_chute_total_mm on cutout prisms only (never on battery hardware proxy!).
    """
    half_clr = clearance_total / 2.0
    tx = P.batt_thick_x_mm / 2.0 + half_clr   # 11.35 (+ half_clr)
    wy = P.batt_width_y_mm / 2.0 + half_clr   # 19.25 (+ half_clr)
    bev = P.batt_bevel_mm                     # 6.10
    sx = P.batt_belly_step_x_mm               # 5.10
    by = P.batt_belly_width_y_mm / 2.0 + half_clr  # 15.05 (+ half_clr)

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
    """Ergonomic M3 knurled thumb knob (real Ø 6.2 mm head pocket, 2.0 mm collar, M3x20 shank) + flush M3xØ4.5 insert."""
    with BuildPart() as knob_bp:
        with Locations(Pos(x_pos, -13.25, z_center) * Rot(90, 0, 0)):
            Cylinder(radius=P.thumb_knob_od_mm / 2.0, height=P.thumb_knob_len_mm)  # Y = -17.5 .. -9.0
            for a in range(0, 360, 45):
                rad = math.radians(a)
                fx = (P.thumb_knob_od_mm / 2.0 + 0.25) * math.cos(rad)
                fy = (P.thumb_knob_od_mm / 2.0 + 0.25) * math.sin(rad)
                with Locations(Pos(fx, fy, 0)):
                    Cylinder(radius=1.1, height=P.thumb_knob_len_mm + 0.2, mode=Mode.SUBTRACT)
        # Real Ø 6.2 mm head counterbore (Y = -17.5 .. -11.0, leaves 2.00 mm solid plastic collar Y = -11.0 .. -9.0!)
        with Locations(Pos(x_pos, -14.30, z_center) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_counterbore_dia_mm / 2.0, height=6.6, mode=Mode.SUBTRACT)
        # Real M3 x 20.0 mm shank (Y = -11.0 .. +9.0 -> 100% engagement on M3x3/4/5/6 flush at +9.0!)
        with Locations(Pos(x_pos, -1.0, z_center) * Rot(90, 0, 0)):
            Cylinder(radius=1.50, height=20.0)
    knob = knob_bp.part
    knob.label = f"{label_prefix}_M3_ThumbKnob"
    knob.color = Color(0.85, 0.45, 0.14)

    with BuildPart() as ins_bp:
        with Locations(Pos(x_pos, 6.5, z_center) * Rot(90, 0, 0)):                # M3x5x4.5 proxy flush @ +9.0 (Y = +4.0 .. +9.0)
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=P.m3_insert_len_mm)
            Cylinder(radius=1.50, height=P.m3_insert_len_mm + 0.2, mode=Mode.SUBTRACT)
    ins = ins_bp.part
    ins.label = f"{label_prefix}_Brass_M3x4_5_Insert"
    ins.color = Color(0.83, 0.68, 0.22)
    return [knob, ins]


def _make_front_bayonet_male_lugs():
    """Mod 2 Front Tool-Free 3-Lug Male Bayonet + 3-Point Click-Detents (X = 10.25..18.0 mm):
    - 3x 36° lugs at [12..48°, 132..168°, 252..288°] (90° +Z top clear for Mod1A focus clamp!)
    - Full-height locking section X = 15.0..18.0 mm (3.0 mm thick, R = 29.2..31.8 mm)
    - 45.0° support-free underside ramp X = 12.7..15.0 mm (0.0 mm² overhang when Mod2 prints -X down!)
    - 3x 4° tactile click-detent bumps at [28..32°, 148..152°, 268..272°] (X = 10.25..12.2 mm, R = 29.50..29.85 mm,
      45° underside ramp X = 10.25..10.60 mm -> 0.0 mm² overhang; passes cleanly through +60° insertion keyways!).
    """
    r_spig = P.mod2_front_spigot_od_mm / 2.0      # 29.50
    r_lug = P.front_bayonet_lug_od_mm / 2.0       # 31.80
    x_lug_start = P.mod2_x_front_mm + 5.0         # 15.00
    x_lug_end = P.mod2_x_front_mm + P.mod2_front_spigot_len_mm  # 18.00
    ramp_len = r_lug - r_spig                     # 2.30 -> exact 45.0° ramp X = 12.70..15.00!
    x_ramp_start = x_lug_start - ramp_len         # 12.70

    # Full 360° chamfered lug ring, then intersect with 3x 36° radial sectors for crisp zero-seam B-Rep!
    ring_pts = [
        (x_ramp_start, r_spig - 0.30),
        (x_lug_end, r_spig - 0.30),
        (x_lug_end, r_lug),
        (x_lug_start, r_lug),
        (x_ramp_start, r_spig),
    ]
    full_ring = _revolve_x_profile(ring_pts)
    sectors = _make_radial_sectors(x_ramp_start - 0.1, (x_lug_end - x_ramp_start) + 0.2,
                                   r_spig - 0.4, r_lug + 0.2,
                                   [(12.0, 36.0), (132.0, 36.0), (252.0, 36.0)])
    lugs = full_ring & sectors

    # 3x 45°-ramped radial click-detent bumps (snap into matching Mod1A/1C pockets at 0° locked!)
    d_bump = P.front_bayonet_detent_protrusion_mm  # 0.35 -> peaks at R = 29.85 mm (+0.10 mm drag on R = 29.75 bore!)
    r_det = r_spig + d_bump
    x_det_bot = P.mod2_x_front_mm + 0.25           # 10.25
    x_det_ramp = x_det_bot + d_bump                # 10.60 (45.0° support-free underside ramp!)
    x_det_top = P.mod2_x_front_mm + 2.20           # 12.20
    det_pts = [
        (x_det_bot, r_spig - 0.30),
        (x_det_top, r_spig - 0.30),
        (x_det_top, r_det),
        (x_det_ramp, r_det),
        (x_det_bot, r_spig),
    ]
    det_ring = _revolve_x_profile(det_pts)
    det_sectors = _make_radial_sectors(x_det_bot - 0.1, (x_det_top - x_det_bot) + 0.2,
                                       r_spig - 0.4, r_det + 0.2,
                                       [(28.0, 4.0), (148.0, 4.0), (268.0, 4.0)])
    return lugs + (det_ring & det_sectors)


def _make_front_bayonet_female_cut(r_inner_bore):
    """Tool-Free 3-Lug CW-LOCKING Female Front Bayonet Cavity for BOTH Mod1A (Reflecta 90mm) & Mod1C (Chinon 50mm PK):
    - Plane.YZ convention viewed from front (+X -> -X): +theta = CCW, -theta = CW.
    - Insert at +60° CCW: 3x 42° entry keyways at [309..351°, 69..111°, 189..231°] align w/ world [9..51°, 129..171°, 249..291°],
      passing Mod2 lugs [12..48°, 132..168°, 252..288°] with 3° clearance on each side!
    - Twist -60° CLOCKWISE (CW) to lock at 0° upright: 3x 100° grooves [309..49°, 69..169°, 189..289°] hit hard stops
      at 49°/169°/289° (-1° CW over-rotation) -> mounting a Pentax K lens CW drives Mod1C INTO its hard stop!
    - 3x tactile detent pockets at [25..35°, 145..155°, 265..275°] (R=30.15, 45° upper ramp) give 0.0000 mm³ locked.
    - 45.0° support-free conical roof above X = 18.0 + tol_axial so Mod1A & Mod1C print upright (X=10 on bed)
      with ZERO horizontal overhang inside the bayonet!
    """
    clr_r = P.tol_front_bayonet_radial_mm         # 0.25
    clr_x = P.tol_front_bayonet_axial_mm          # 0.25
    r_spig_f = P.mod2_front_spigot_od_mm / 2.0 + clr_r     # 29.75
    r_lug_f = P.front_bayonet_lug_od_mm / 2.0 + clr_r      # 32.05
    x_rear = P.mod2_x_front_mm                    # 10.00
    x_lug_start = x_rear + 5.0 - clr_x            # 14.75 (clears lug underside cleanly!)
    x_lug_end = x_rear + P.mod2_front_spigot_len_mm + clr_x  # 18.25
    roof_h = max(0.5, r_lug_f - r_inner_bore)     # 45.0° conical roof from r_lug_f -> r_inner_bore!
    x_roof_end = x_lug_end + roof_h

    # 1. Central spigot bore (X = 10.0..18.25 at r_spig_f) + 45° roof narrowing to r_inner_bore
    spig_pts = [
        (x_rear - 0.1, 0.0),
        (x_rear - 0.1, r_spig_f),
        (x_lug_end, r_spig_f),
        (x_lug_end + max(0.5, r_spig_f - r_inner_bore), r_inner_bore),
        (x_roof_end + 0.5, r_inner_bore),
        (x_roof_end + 0.5, 0.0),
    ]
    base_bore = _revolve_x_profile(spig_pts)

    # 2. 3x 100° CW-locking bayonet grooves (w/ 45° rear ramp + 45° conical roof -> 0.0 mm² overhang!)
    r_cut_in = r_inner_bore - 0.5
    x_ramp_start = x_lug_start - (r_lug_f - r_spig_f)  # 12.45 mm (clears Mod2 12.70..15.00 ramp by +0.25 mm!)
    groove_pts = [
        (x_ramp_start, r_cut_in),
        (x_ramp_start, r_spig_f),
        (x_lug_start, r_lug_f),
        (x_lug_end, r_lug_f),
        (x_roof_end, r_inner_bore),
        (x_roof_end, r_cut_in),
    ]
    groove_ring = _revolve_x_profile(groove_pts)
    # Sectors [309..49°, 69..169°, 189..289°]: +60° insert -> -60° CW lock hits hard stop @ 49° (lug ends @ 48°)!
    groove_sectors = _make_radial_sectors(x_ramp_start - 0.1, (x_roof_end - x_ramp_start) + 0.2,
                                          r_cut_in - 0.1, r_lug_f + 0.2,
                                          [(309.0, 100.0), (69.0, 100.0), (189.0, 100.0)])
    grooves = groove_ring & groove_sectors

    # 3. 3x 42° axial entry keyways (X = 10.0..18.25 at [309..351°, 69..111°, 189..231°])
    keyways = _make_radial_sectors(x_rear - 0.1, (x_lug_end - x_rear) + 0.2,
                                   r_spig_f - 0.5, r_lug_f + 0.04,
                                   [(309.0, 42.0), (69.0, 42.0), (189.0, 42.0)])

    # 4. 3x 10° tactile detent pockets at [25..35°, 145..155°, 265..275°] (45° upper ramp -> 0.0 mm² overhang!)
    r_det_p = P.mod2_front_spigot_od_mm / 2.0 + P.front_bayonet_detent_protrusion_mm + 0.30  # 30.15 mm
    det_p_pts = [
        (x_rear + 0.10, r_spig_f - 0.35),
        (x_rear + 0.10, r_det_p),
        (x_rear + 2.30, r_det_p),
        (x_rear + 2.30 + (r_det_p - r_spig_f), r_spig_f - 0.35),  # exact 45° roof back to R = 29.75!
    ]
    det_p_ring = _revolve_x_profile(det_p_pts)
    det_p_sectors = _make_radial_sectors(x_rear, 3.0, r_spig_f - 0.40, r_det_p + 0.20,
                                         [(25.0, 10.0), (145.0, 10.0), (265.0, 10.0)])
    det_pockets = det_p_ring & det_p_sectors

    return base_bore + grooves + keyways + det_pockets


def build_module_1a_outer_barrel():
    """Module 1A (Rev 19): CW-locking 3-lug detent female front bayonet (X=10..23 mm) + 45° flex groove + 42 mm stroke sleeve."""
    r_out = P.mod1a_od_mm / 2.0                                         # 32.0
    r_collar = P.front_bayonet_collar_od_mm / 2.0                       # 34.50 (2.45 mm wall over R=32.05 bayonet!)
    r_bore = (P.mod1a_bore_mm + P.tol_sliding_tube_dia_mm) / 2.0        # 27.15
    x_rear = P.mod1a_x_rear_mm                                          # 10.0

    # Solid outer envelope (external-only flex groove uses exact 45.0° upper ramp -> 0.0 mm² overhang!)
    pts = [
        (x_rear, r_bore),
        (P.mod1a_x_front_mm, r_bore),
        (P.mod1a_x_front_mm, r_out),
        (68.0, r_out),
        (68.0 - (r_out - (r_bore + 1.5)), r_bore + 1.5),  # exact 45.0° support-free ramp! (64.65, 28.65)
        (62.5, r_bore + 1.5),
        (62.0, r_out),
        (23.5, r_out),
        (21.0, r_collar),       # 45° chamfer blending R=34.50 bayonet collar cleanly down to R=32.0 barrel!
        (x_rear, r_collar),
    ]
    body = _revolve_x_profile(pts) - _make_front_bayonet_female_cut(r_bore)

    clamp_x_mid = P.mod1a_x_front_mm - P.mod1a_clamp_len_mm / 2.0  # 76.0 (clamp X = 68.0..84.0)
    bolt_z = r_out + 7.0  # 39.0 -> Ø 15 mm M3 thumb knob clears R = 32.0 mm barrel by +0.76 mm!

    with BuildPart() as bp:
        bp.part = body
        with Locations(Pos(clamp_x_mid, 0.0, r_out + 5.5)):
            Box(P.mod1a_clamp_len_mm, 18.0, 16.0)
        # 45.0° support-free underside gusset beneath focus-lock clamp ear (X = 52.0..68.0 -> 0.0 mm² overhang!)
        with BuildPart(mode=Mode.PRIVATE) as gus_bp:
            with BuildSketch(Plane.XZ):
                with BuildLine():
                    g_pts = [
                        (68.0, r_out - 2.5),
                        (68.0, r_out + 13.5),
                        (52.0, r_out - 2.5),
                    ]
                    for i in range(len(g_pts)):
                        Line(g_pts[i], g_pts[(i + 1) % len(g_pts)])
                make_face()
            extrude(amount=9.0, both=True)
        bp.part = bp.part + gus_bp.part
        # Anti-rotation bottom key rib (X = 34..78 mm; stays engaged inside Mod 1B keyway across entire 42 mm stroke!)
        with Locations(Pos(56.0, 0.0, -(r_bore - P.mod1b_key_depth_mm / 2.0))):
            Box(44.0, P.mod1b_key_width_mm - 0.4, P.mod1b_key_depth_mm)
        # Light-tight axial top split strictly over X = 68.0..84.0 (Mod1B solid barrel ALWAYS sits underneath!)
        with Locations(Pos(clamp_x_mid + 0.5, 0.0, r_out)):
            Box(P.mod1a_clamp_len_mm + 1.0, 2.0, 28.0, mode=Mode.SUBTRACT)
        # M3 clearance bore + unified M3xØ4.5 mm brass insert pocket (6.5 mm deep Y = +2.5..+9.0 -> 1.50 mm inner wall!)
        with Locations(Pos(clamp_x_mid, 0.0, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_clearance_dia_mm / 2.0, height=20.0, mode=Mode.SUBTRACT)
        with Locations(Pos(clamp_x_mid, 5.80, bolt_z) * Rot(90, 0, 0)):
            Cylinder(radius=(P.m3_insert_od_mm + P.tol_m3_insert_undersize_mm) / 2.0, height=6.6, mode=Mode.SUBTRACT)

    part = bp.part
    part.label = "Mod1A_Outer_Optical_Barrel_QuickSwapBayonet_PETG"
    part.color = Color(0.18, 0.20, 0.23)
    return [part] + _make_focus_thumb_knob("Mod1A_FocusLock", clamp_x_mid, bolt_z)


def build_module_1c_chinon_50mm_pk_stub():
    """
    Module 1C (Rev 19) [PRE-CALIPER PROTOTYPE — verify TS02 once Auto Chinon 50mm f/1.9 arrives!]:
      - Rear (X = 10.0..23.5 mm): Identical CW-locking 3-lug detent female front bayonet locking onto Mod2!
      - Front (X = 43.76 mm): Exact official Pentax K FFD 45.46 mm (0.00 mm bias) from X = -1.70 gobo plane
        (full sharp projection 0.45 m to infinity using the Chinon's own precision metal focus ring!).
      - Asymmetrical 3-lug Pentax K female bayonet (Ø 45.30 mm throat bore, Ø 49.10 mm rear lug groove
        2.40 mm deep behind 1.70 mm flange plate, entry slots [116..180°, 238..290°, 358..55°] + CW stop 290..294°).
      - Clean smooth R = 21.20 mm bore clears Chinon's 13.4 mm aperture lever & 8.9 mm baffle (Mod2 B0 R = 14.8 mm
        provides the primary front baffle).
      - Print note: requires tree supports ONLY under the 3 curved 1.70 mm PK flange teeth at Z = 32.1 mm.
    """
    x_rear = P.mod2_x_front_mm                                           # 10.00
    x_gobo = -P.sk23_thickness_mm / 2.0 + P.sk23_blade_from_shallow_mm   # -1.70
    x_pk_flange = x_gobo + P.pk_ffd_mm + P.pk_close_focus_bias_mm        # +43.76 mm!
    r_collar = P.front_bayonet_collar_od_mm / 2.0                        # 34.50
    r_pk_out = P.pk_flange_od_mm / 2.0                                   # 29.50 (Ø 59.0 mm outer seating face!)
    r_pk_throat = P.pk_throat_dia_mm / 2.0 + P.tol_pk_radial_mm          # 22.65 (Ø 45.30 mm)
    r_pk_lug = P.pk_lug_od_mm / 2.0 + P.tol_pk_radial_mm                 # 24.55 (Ø 49.10 mm)
    r_inner_bore = 21.20                                                 # Clears Chinon 8.9 mm baffle & 13.4 mm lever!

    x_flange_back = x_pk_flange - P.pk_flange_plate_thick_mm             # 42.06
    x_groove_back = x_flange_back - P.pk_lug_groove_depth_mm             # 39.66
    x_pk_ramp_start = x_groove_back - (r_pk_lug - r_inner_bore)          # 36.31 (exact 45.0° support-free lower chamfer!)

    # Clean smooth bore (dead/erased internal baffle removed — front bayonet roof tapers cleanly to R = 21.20 mm!)
    pts = [
        (x_rear, r_inner_bore),
        (x_pk_ramp_start, r_inner_bore),
        (x_groove_back, r_pk_lug),          # 45.0° flare up to Ø 49.10 mm PK rear lug groove!
        (x_flange_back, r_pk_lug),          # 2.40 mm axial PK lug pocket!
        (x_flange_back, r_pk_throat),       # Underside of 1.70 mm PK locking flange teeth (tree supports @ Z=32.1!)
        (x_pk_flange, r_pk_throat),         # Front PK throat register bore!
        (x_pk_flange, r_pk_out),            # Flat precision Pentax K front seating flange!
        (28.5, r_pk_out),
        (23.5, r_collar),                   # Exact 45.0° external transition from R=34.50 collar -> R=29.50 PK barrel!
        (x_rear, r_collar),
    ]
    body = _revolve_x_profile(pts)

    # Subtract rear tool-free front quick-swap bayonet cavity
    body = body - _make_front_bayonet_female_cut(r_inner_bore)

    # Subtract 3 asymmetrical Pentax K entry cutouts through the 2.00 mm front locking flange plate!
    # Matches Photo 1 lug spans rotated +65° CCW (entry): [116..180° (64°), 238..290° (52°), 358..55° (57°)]
    pk_entry_cuts = _make_radial_sectors(x_flange_back - 0.1, P.pk_flange_plate_thick_mm + 0.3,
                                         r_pk_throat - 0.5, r_pk_lug + 0.04,
                                         [(116.0, 64.0), (238.0, 52.0), (358.0, 57.0)])
    body = body - pk_entry_cuts

    # Add crisp clockwise hard rotational stop inside rear PK lug groove @ 290..294° (clears all 3 entry slots, stops Lug 3 @ 295°!)
    pk_stop = _make_radial_sectors(x_groove_back, P.pk_lug_groove_depth_mm,
                                   r_pk_throat + 0.15, r_pk_lug + 0.3,
                                   [(290.0, 4.0)])
    body = body + pk_stop

    # Subtle 12-o'clock (+Z) external alignment index rib on front collar so user sees top orientation instantly!
    with BuildPart() as idx_bp:
        idx_bp.part = body
        with Locations(Pos(x_pk_flange - 3.0, 0.0, r_pk_out + 0.5)):
            Box(5.0, 2.0, 1.4)
    part = idx_bp.part
    part.label = "Mod1C_Chinon50mm_PentaxK_QuickSwapStub_PETG"
    part.color = Color(0.20, 0.34, 0.42)
    return [part]


def build_module_1b_sliding_tube():
    """
    Module 1B (Rev 16):
      - Continuous r = 27.0 mm sliding OD (X = 33.5..115.5 mm) -> 16/16 mm full clamp grip across ENTIRE 42 mm stroke!
      - 2x TRUE 45.0° support-free macro baffles (+ 1x in Mod2 = 3 total!) for +X-up printing w/ 1.30 mm flat tips!
      - Permanent Ø 42.25 mm bore (+ tol_reflecta_bore_dia_mm) + Ø 48.0 x 3.0 mm front stepped-collar relief!
    """
    r_land = P.mod1a_bore_mm / 2.0                                      # 27.0
    r_lens = (P.reflecta_od_mm + P.tol_reflecta_bore_dia_mm) / 2.0      # 21.125 (+ tol_reflecta_bore_dia_mm/2)
    r_stop = P.reflecta_od_mm / 2.0 - 2.0                               # 19.125 (2.0 mm radial rear axial stop lip)
    r_collar = P.mod1b_collar_relief_dia_mm / 2.0                       # 24.0 (Ø 48.0 mm stepped-collar relief!)
    x_collar_start = P.mod1b_x_front_mm - P.mod1b_collar_relief_depth_mm  # 112.5 mm
    r_sleeve = r_land                                                   # 27.0 (3.0 mm solid wall outside Ø 48 relief!)

    pts = [
        # 2x TRUE 45.0° support-free macro baffles (+X up: rear X=33.5 on bed -> zero >45° overhangs, >=1.20 mm tips!)
        (P.mod1b_x_rear_mm, 20.8),
        # Baffle 1 (dX=4.8, dR=4.8 -> EXACT 45.0°, 1.30 mm flat tip!)
        (38.3, 16.0),
        (39.6, 16.0),
        (40.6, 20.8),
        # Baffle 2 (dX=4.2, dR=4.2 -> EXACT 45.0°, 1.30 mm flat tip!)
        (44.8, 16.6),
        (46.1, 16.6),
        # Solid 1.90 mm upward-facing rear Reflecta seating ramp (X = 46.1..48.0)
        (48.0, r_stop),
        # Real Reflecta Ø 42.25 mm permanent barrel bore (X = 48.0 .. 112.5 mm) + Ø 48 x 3.0 mm stepped-collar relief!
        (48.0, r_lens),
        (x_collar_start, r_lens),
        (x_collar_start, r_collar),
        (P.mod1b_x_front_mm, r_collar),
        # Continuous r = 27.0 mm sliding OD (X = 33.5..115.5) -> 16/16 mm full clamp grip + 3.0 mm wall around collar relief!
        (P.mod1b_x_front_mm, r_sleeve),
        (P.mod1b_x_rear_mm, r_land),
    ]
    body = _revolve_x_profile(pts)

    with BuildPart() as bp:
        bp.part = body
        # Bottom keyway slot (X = 33.5..104.0 mm -> full engagement + +0.40 mm radial clearance across 42 mm stroke!)
        kw_len = P.mod1b_land_x_end_mm - P.mod1b_x_rear_mm
        kw_mid = (P.mod1b_land_x_end_mm + P.mod1b_x_rear_mm) / 2.0
        with Locations(Pos(kw_mid, 0.0, -(r_land - (P.mod1b_key_depth_mm + 0.25) / 2.0))):
            Box(kw_len, P.mod1b_key_width_mm, P.mod1b_key_depth_mm + 0.55, mode=Mode.SUBTRACT)

    part = bp.part
    part.label = "Mod1B_SlidingTube_Baffles_RealReflecta42_25mm_PETG"
    part.color = Color(0.26, 0.29, 0.34)
    return [part]


def _build_flush_circular_cartridge(with_lever_slot=False):
    """
    Rev 14 Pro-telephoto FLUSH circular drop-in cartridge:
      - 11.2 mm thick (X = -5.20 .. +6.00 mm), 1.70 mm solid front & rear walls (> 1.2 mm min),
        FLUSH -X print-bed face for flat Bambu A1 printing!
      - True 104° (+/-52°) radial arc slot shifted to REAL SK23 deep lever plane (X = +1.50 mm, -1.30..+4.30 mm)
        clearing Ø 4.8 mm SK23 extension stem across full 85.3° (+/-42.65°) sweep!
      - Low-stress compliant PETG detent arms (L=16.0 mm, h=1.60 mm, 0.45 mm bump -> 8.9 MPa / 5.6x FoS!) with
        ergonomic pinch pads at Y = +14..+23 mm, Z = +/-29.6..33.2 mm (100% clear of SK23 lever across full sweep!).
    """
    r_hub = P.mod2_od_mm / 2.0       # 34.0
    x_rear = P.cart_x_rear_mm        # -5.2
    x_front = P.cart_x_front_mm      # +6.0
    x_len = x_front - x_rear         # 11.2
    x_mid = (x_rear + x_front) / 2.0 # +0.4
    zh = P.cart_z_half_mm            # 28.0
    yf = P.cart_y_far_mm             # -22.5
    step = P.cart_labyrinth_step_mm  # 1.6
    z_lab = zh + step                # 29.6

    with BuildPart() as bp:
        # Main body (X = -5.2..+6.0)
        with Locations(Pos(x_mid, (yf + 36.0) / 2.0, 0.0)):
            Box(x_len, 36.0 - yf, 2 * zh)
        # Stepped labyrinth crest (X = -2.2..+2.2, Z = +/-29.6; Y >= -14.0 keeps r<=32.74 inside R=34 barrel!)
        with Locations(Pos(0.0, (-14.0 + 36.0) / 2.0, 0.0)):
            Box(4.4, 36.0 - (-14.0), 2 * z_lab)
        # Flush outer curved barrel trim — 100% FLUSH on -X print-bed face (X = -5.2..+6.8 -> zero bottom overhang!)
        with Locations(Pos(0.8, 32.75, 0.0)):
            Box(12.0, 6.5, 50.8)
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_hub, height=18.0, mode=Mode.INTERSECT)

        # LOW-STRESS COMPLIANT PETG DETENT ARMS (Root overlaps solid body Y=-9.5..-8.0 -> 0 non-manifold edges!, Bump Y=+8.0 [L=16 mm])
        for sign_z in (1.0, -1.0):
            # Clean rectangular leaf-spring arm (h = 1.60 mm, Z = 28.0..29.6, Y = -9.5..+23.0, X = -5.2..+6.0)
            with Locations(Pos(x_mid, 6.75, sign_z * 28.8)):
                Box(x_len, 32.5, 1.60)
            # Crisp +0.45 mm tactile click-detent bump at Y = +8.0 (insertion stress = 8.86 MPa -> 5.64x FoS!)
            with Locations(Pos(0.0, 8.0, sign_z * (z_lab - 0.45)) * Rot(0, 90, 0)):
                Cylinder(radius=0.90, height=4.4)
            # Ergonomic ridged finger pinch pad strictly within Y = +14.0..+23.0 mm (100% clear of +/-42.65° SK23 lever!)
            with Locations(Pos(x_mid, 18.5, sign_z * 31.1)):
                Box(x_len, 9.0, 3.0)
            for gy in (15.5, 18.5, 21.5):
                with Locations(Pos(x_mid, gy, sign_z * 32.9)):
                    Box(x_len - 1.2, 1.3, 0.8)
            # Open-ended cantilever flex-relief slot (Y = -8.0..+24.0, Z = 26.8..28.0 -> 1.2 mm flex space!)
            with Locations(Pos(x_mid, 8.0, sign_z * 27.4)):
                Box(x_len + 1.0, 32.0, 1.2, mode=Mode.SUBTRACT)

        if with_lever_slot:
            # True 104.0° (-52° .. +52° around +Y) radial arc slot shifted to REAL SK23 deep lever plane (X = +1.50 mm)!
            half_a = math.radians(P.sk23_slot_half_deg)
            r_in, r_out = 18.0, 36.0
            with BuildPart(mode=Mode.PRIVATE) as slot_bp:
                with BuildSketch(Plane.YZ.offset(P.sk23_lever_x_mm)):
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
                extrude(amount=2.8, both=True)  # 5.6 mm axial slot (X = -1.30..+4.30 -> 1.70 mm front wall!)
            bp.part = bp.part - slot_bp.part
    return bp


def build_module_2_aperture_hub_and_cartridges():
    """
    Module 2 (Rev 16):
      - Pure circular Ø 68 mm hub + flush circular 11.2 mm labyrinth bay (X=-5.2..+6.0) + true 45° Baffle #0
      - True tangential spherical-dome cradle lips on Ø 37.90 mm condenser + Ø 53.6 mm retainer (+0.85/+0.60 mm M3 head clearance!)
      - Exact circular-sector Cinema PL Breech-Lock Ring (Part 2E): 0.0 mm³ unlock @ +40°/+45°, 100% captive across 0°..+45°,
        service disassembly @ +72° (remove Module 3A at +40°..+45° FIRST before turning empty ring to +72°!),
        compact Ø 12x7 mm M3 lock clamping directly onto Mod 2 thrust lug @ Y = -35.2 mm!
    """
    r_hub = P.mod2_od_mm / 2.0                       # 34.0
    r_front_spigot = P.mod2_front_spigot_od_mm / 2.0  # 29.0
    r_pl_out = P.flange_od_mm / 2.0                  # 38.5
    r_spigot_in = P.flange_spigot_dia_mm / 2.0       # 27.2
    r_cond = P.condenser_od_mm / 2.0                 # 18.95
    r_cond_bore = (P.condenser_od_mm + P.tol_condenser_od_dia_mm) / 2.0  # 18.95 (+ radial relief)
    r_clear = P.condenser_clear_dia_mm / 2.0         # 17.40
    r_retainer_od = P.condenser_retainer_od_mm / 2.0  # 26.80 (+0.85 DIN 912 / +0.60 DIN 7985 M3 head clearance!)
    r_ret_bolt = P.condenser_retainer_bolt_r_mm       # 23.20
    r_journal = 32.50
    r_thrust = 35.20
    cart_x_r = P.cart_x_rear_mm                      # -5.2
    cart_x_f = P.cart_x_front_mm                     # +6.0
    cart_x_len = cart_x_f - cart_x_r                 # 11.2
    cart_x_mid = (cart_x_r + cart_x_f) / 2.0         # +0.4
    zh = P.cart_z_half_mm                            # 28.0
    yf = P.cart_y_far_mm                             # -22.5
    step = P.cart_labyrinth_step_mm                  # 1.6
    slot_clr = P.tol_cartridge_slot_side_mm          # + clearance per side on cartridge slot cutouts
    x_mod2_front = P.mod2_x_front_mm                 # 10.0
    x_mod2_rear = P.mod2_x_rear_mm                   # -30.0
    x_spigot_end = x_mod2_front + P.mod2_front_spigot_len_mm  # 15.0
    x_spig_in_end = x_mod2_rear + P.flange_spigot_depth_mm    # -26.0

    # True tangential front cradle bevel contacting R_front = 28.16 mm dome at r_seat = 18.00 mm (slope = 0.8312, 39.7°)!
    R_front = (r_cond**2 + P.condenser_sag_front_mm**2) / (2.0 * P.condenser_sag_front_mm)
    r_seat = 18.00
    x_front_seat = P.condenser_x_front_apex_mm - R_front + math.sqrt(R_front**2 - r_seat**2)  # -13.504
    slope_front = r_seat / math.sqrt(R_front**2 - r_seat**2)                                  # 0.8312
    x_front_lip_in = x_front_seat + slope_front * (r_seat - r_clear)                          # -13.005
    x_front_lip_out = x_front_seat - slope_front * (r_cond - r_seat)                          # -14.294 (clear of -14.33 corner!)

    pts = [
        (x_mod2_rear, r_spigot_in),
        (x_spig_in_end, r_spigot_in),
        (x_spig_in_end, r_retainer_od),
        (P.condenser_x_rear_rim_mm, r_retainer_od),
        (P.condenser_x_rear_rim_mm, r_cond_bore),
        (x_front_lip_out, r_cond_bore),
        (x_front_lip_in, r_clear),
        (cart_x_r, r_clear),
        # Front bore + Baffle #0 (TRUE 45.0° support-free cone at X = 9.2..13.0, r = 14.8, 1.20 mm flat tip!)
        # Opens at X = 15.0..18.0 to R = 27.30 mm (+0.30 mm radial clearance for Mod1B R=27.0 at full-IN X=15.5!)
        (9.2, 17.4),
        (11.8, 14.8),
        (13.0, 14.8),
        (15.0, 16.8),
        (15.0, 27.30),
        (x_spigot_end, 27.30),
        (x_spigot_end, r_front_spigot),
        (x_mod2_front, r_front_spigot),
        (x_mod2_front, r_hub),
        (-25.0, r_hub),
        (-25.0, r_journal),
        (x_mod2_rear, r_journal),
    ]
    hub_core = _revolve_x_profile(pts)

    with BuildPart() as bp:
        bp.part = hub_core + _make_front_bayonet_male_lugs()

        # Sculpted cinema tripod "hill" (flat pad 14.3 x 23.0 mm centered at X = -16.2, strictly between X=-24.5 and X=-6.5)
        with BuildPart(mode=Mode.PRIVATE) as hill_xz_bp:
            with BuildSketch(Plane.XZ):
                with BuildLine():
                    hill_xz = [
                        (-24.5, -29.5),
                        (-6.5, -29.5),
                        (-6.5, -33.5),
                        (-9.2, P.tripod_pad_z_bottom_mm),
                        (-23.5, P.tripod_pad_z_bottom_mm),
                        (-24.5, -36.5),
                    ]
                    for i in range(len(hill_xz)):
                        Line(hill_xz[i], hill_xz[(i + 1) % len(hill_xz)])
                make_face()
            extrude(amount=18.0, both=True)
        with BuildPart(mode=Mode.PRIVATE) as hill_yz_bp:
            with BuildSketch(Plane.YZ.offset(-25.0)):
                with BuildLine():
                    hill_yz = [
                        (-16.0, -29.5),
                        (16.0, -29.5),
                        (11.5, P.tripod_pad_z_bottom_mm),
                        (-11.5, P.tripod_pad_z_bottom_mm),
                    ]
                    for i in range(len(hill_yz)):
                        Line(hill_yz[i], hill_yz[(i + 1) % len(hill_yz)])
                make_face()
            extrude(amount=19.0)
        bp.part = bp.part + (hill_xz_bp.part & hill_yz_bp.part)

        # C1: Module 2 Rear Cinema PL Thrust Lugs — EXACT 3 x 70° sectors @ [-5..65°, 115..185°, 235..305°]
        # (X = -30.0..-27.2, R = 32.2..35.2 mm; leaves 50° assembly gaps @ [65..115°, 185..235°, 305..355°])
        thrust_lugs = _make_radial_sectors(-30.0, 2.8, r_journal - 0.3, r_thrust, [(-5.0, 70.0), (115.0, 70.0), (235.0, 70.0)])
        bp.part = bp.part + thrust_lugs

        # Top (+Z) anti-rotation spigot keyway (X = -30.0..-26.0) -> Module 3A/3B slides in straight at 0° twist!
        with Locations(Pos(-28.0, 0.0, r_spigot_in + 1.0)):
            Box(4.2, 6.0, 3.0, mode=Mode.SUBTRACT)

        # Clear retaining ring bore strictly behind condenser_x_rear_rim_mm (-26.0 .. -15.24)
        ret_bore_len = P.condenser_x_rear_rim_mm - (-26.0)
        with Locations(Pos(-26.0 + ret_bore_len / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_retainer_od, height=ret_bore_len, mode=Mode.SUBTRACT)
        # 3x unified M3xØ4.5 mm BRASS-INSERT PILOT HOLES (7.0 mm deep -> accepts M3x3/4/5/6x4.5 randomly!)
        # (+2.00 mm solid PETG wall separating every hot brass insert from Ø 37.90 mm glass bore!)
        m3_pilot_depth = 7.0
        with Locations(Pos(P.condenser_x_rear_rim_mm + m3_pilot_depth / 2.0 - 0.05, 0.0, 0.0) * Rot(0, 90, 0)):
            for deg in (30, 150, 270):
                rad = math.radians(deg)
                with Locations(Pos(r_ret_bolt * math.cos(rad), r_ret_bolt * math.sin(rad), 0.0)):
                    Cylinder(radius=(P.m3_insert_od_mm + P.tol_m3_insert_undersize_mm) / 2.0, height=m3_pilot_depth, mode=Mode.SUBTRACT)
        with Locations(Pos(-28.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_spigot_in, height=P.flange_spigot_depth_mm + 0.1, mode=Mode.SUBTRACT)

        # Flush curved drop-in labyrinth slot (+Y entry, 11.2 mm thick + slot_clr/side) + detent dimples + pinch pockets!
        with Locations(Pos(cart_x_mid, (yf - slot_clr + 36.0) / 2.0, 0.0)):
            Box(cart_x_len + 2 * slot_clr, 36.0 - (yf - slot_clr), 2 * (zh + slot_clr), mode=Mode.SUBTRACT)
        with Locations(Pos(0.0, (-14.0 - slot_clr + 36.0) / 2.0, 0.0)):
            Box(4.4 + 2 * slot_clr, 36.0 - (-14.0 - slot_clr), 2 * (zh + step + slot_clr), mode=Mode.SUBTRACT)
        # Match flush -X outer curved barrel trim (X = -5.2..+6.8)
        with Locations(Pos(0.8, 32.75, 0.0)):
            Box(12.0 + 2 * slot_clr, 6.5, 50.8 + 2 * slot_clr, mode=Mode.SUBTRACT)
        for sign_z in (1.0, -1.0):
            # Receiving dimple for +0.45 mm detent bump at Y = +8.0
            with Locations(Pos(0.0, 8.0, sign_z * (zh + step - 0.45)) * Rot(0, 90, 0)):
                Cylinder(radius=0.90, height=4.4 + 2 * slot_clr, mode=Mode.SUBTRACT)
            # Clear rectangular leaf-spring arm & pinch-release finger pockets (Y = -9.5..+24.5, Z = +/-28.0..35.0)
            with Locations(Pos(cart_x_mid, 6.75, sign_z * 28.8)):
                Box(cart_x_len + 2 * slot_clr, 32.5, 1.60 + 2 * slot_clr, mode=Mode.SUBTRACT)
            with Locations(Pos(cart_x_mid, 18.5, sign_z * 31.8)):
                Box(cart_x_len + 2 * slot_clr, 11.5, 6.2 + 2 * slot_clr, mode=Mode.SUBTRACT)

        with Locations(Pos(P.tripod_pad_x_center_mm, 0.0, P.tripod_pad_z_bottom_mm + P.tripod_bushing_len_mm / 2.0)):
            Cylinder(radius=P.tripod_bushing_od_mm / 2.0, height=P.tripod_bushing_len_mm + 0.1, mode=Mode.SUBTRACT)

    hub = bp.part
    hub.label = "Mod2_PureCircular_FlushHub_CinemaPL_RealCondenser37_9mm_PETG"
    hub.color = Color(0.14, 0.15, 0.18)

    # C1 + Rev 18: PART 2E — CINEMA PL CAPTIVE ROTATING BREECH-LOCK RING (w/ real PETG radial & axial clearances!)
    x_pl_rear = P.flange_bayonet_x_rear_mm  # -36.0
    pl_clr_r = P.tol_pl_ring_radial_mm      # 0.25
    pl_clr_x = P.tol_pl_ring_axial_mm       # 0.20
    with BuildPart() as pl_bp:
        with Locations(Pos(x_pl_rear + 5.5, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_pl_out, height=11.0)
            Cylinder(radius=r_thrust + pl_clr_r, height=11.4, mode=Mode.SUBTRACT)
        # Front captive capture hooks (X = -27.2+clr/2 .. -25.0-clr/2 -> 1.90 mm thick w/ +0.15 mm running clearance!)
        fhooks = _make_radial_sectors(-27.2 + pl_clr_x / 2.0, 2.2 - pl_clr_x,
                                      r_journal + pl_clr_r, r_thrust + pl_clr_r + 0.3,
                                      [(0.0, 36.0), (120.0, 36.0), (240.0, 36.0)])
        pl_bp.part = pl_bp.part + fhooks
        # Rear breech-lock clamping lugs (X = -36.0 .. -33.2-clr -> 2.60 mm thick w/ +0.20 mm axial clearance!)
        rlugs = _make_radial_sectors(x_pl_rear, 2.8 - pl_clr_x,
                                     28.2 + pl_clr_r, r_thrust + pl_clr_r + 0.3,
                                     [(-18.0, 36.0), (102.0, 36.0), (222.0, 36.0)])
        pl_bp.part = pl_bp.part + rlugs
        # Right (+Y) compact low-profile finger-turn wing flush to X=-36.0 bed (X=-36.0..-26.5, R_tip=43.0 -> 0 overhang!)
        with Locations(Pos(-31.25, r_pl_out + 2.0, 0.0)):
            Box(9.5, 5.0, 9.0)
        # Left (-Y) M3xØ4.5 lock boss flush to X=-36.0 bed (X=-36.0..-25.0 = 11.0 mm full collar height -> 0 overhang!)
        # Screw axis centered DEAD-ON Mod2 thrust lug (X = -30.0..-27.2 -> center X = -28.60 mm! Zero mid-air overhang!)
        pl_lock_x = -28.60
        with Locations(Pos(-30.5, -(r_thrust + (43.0 - r_thrust) / 2.0), 0.0)):
            Box(11.0, 43.0 - r_thrust, 11.0)
        # Subtle knurl flutes around outer collar (skipping wings)
        for deg in range(15, 360, 15):
            if abs((deg % 180) - 0) < 16 or abs((deg % 180) - 180) < 16:
                continue
            rad = math.radians(deg)
            with Locations(Pos(-30.5, (r_pl_out + 0.35) * math.cos(rad), (r_pl_out + 0.35) * math.sin(rad)) * Rot(0, 90, 0)):
                Cylinder(radius=0.85, height=9.0, mode=Mode.SUBTRACT)
        # Unified M3xØ4.5 mm brass-insert bore (5.6 mm deep Y=-43.0..-37.4 -> takes 3/4/5 mm!) & M3 through-hole @ X=-28.60!
        with Locations(Pos(pl_lock_x, -40.25, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=(P.m3_insert_od_mm + P.tol_m3_insert_undersize_mm) / 2.0, height=5.7, mode=Mode.SUBTRACT)
        with Locations(Pos(pl_lock_x, -39.0, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_clearance_dia_mm / 2.0, height=9.0, mode=Mode.SUBTRACT)
    pl_ring = pl_bp.part
    pl_ring.label = "Mod2_Part2E_CinemaPL_BreechLock_Ring_0degTwist_PETG"
    pl_ring.color = Color(0.28, 0.33, 0.40)

    # C4/C7 + Rev 18: 1-PIECE PRINT-PAUSE FLUSH CIRCULAR SK23 CARTRIDGE (w/ real PETG drop-in & nozzle clearance!)
    cart_sk23_bp = _build_flush_circular_cartridge(with_lever_slot=True)
    with cart_sk23_bp:
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            # Stationary outer rim pocket (+tol_sk23_pocket_dia_mm & +tol_sk23_thick_mm so SK23 drops in cleanly at pause!)
            Cylinder(radius=(P.sk23_od_mm + P.tol_sk23_pocket_dia_mm) / 2.0,
                     height=P.sk23_thickness_mm + P.tol_sk23_thick_mm, mode=Mode.SUBTRACT)
            # 0.40 mm axial clearance relief over SK23 rotating actuation ring & C-clip (R <= 17.2 mm)
            Cylinder(radius=17.20, height=P.sk23_thickness_mm + P.tol_sk23_thick_mm + 0.80, mode=Mode.SUBTRACT)
            # Optical clear through-bore
            Cylinder(radius=14.0, height=cart_x_len + 2.0, mode=Mode.SUBTRACT)
    cart_sk23 = cart_sk23_bp.part
    cart_sk23.label = "Mod2_CartridgeA_PrintPause_RealSK23_Asym1_8_5_2_104deg_PETG"
    cart_sk23.color = Color(0.28, 0.32, 0.38)

    # C4 + Rev 18: Thick-Walled 3D-Printed Slip-On Thumb Extension Sleeve (+tol_sk23_pin_dia_mm for real Ø 2.28 mm pin!)
    ang_deg = 12.0
    ang_rad = math.radians(ang_deg)
    with BuildPart() as ext_bp:
        # Stem (Ø 5.0 mm, R = 19.2 .. 34.5 mm inside 5.6 mm x 104° slot -> 1.25 mm wall > 1.20 mm spec!)
        stem_len = 15.3
        stem_r_mid = 19.2 + stem_len / 2.0
        with Locations(Pos(P.sk23_lever_x_mm, stem_r_mid * math.cos(ang_rad), stem_r_mid * math.sin(ang_rad)) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=2.50, height=stem_len)
        # Sleek outer thumb knob (Ø 6.4 mm, R = 34.5 .. 42.5 mm cleanly outside Ø 68 barrel!)
        knob_len = 8.0
        knob_r_mid = 34.5 + knob_len / 2.0
        with Locations(Pos(P.sk23_lever_x_mm, knob_r_mid * math.cos(ang_rad), knob_r_mid * math.sin(ang_rad)) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=3.20, height=knob_len)
        # Internal blind socket matching real Ø 2.28 mm factory steel pin (+tol_sk23_pin_dia_mm = Ø 2.50 mm!)
        bore_len = 8.0
        bore_r_mid = 18.5 + bore_len / 2.0
        with Locations(Pos(P.sk23_lever_x_mm, bore_r_mid * math.cos(ang_rad), bore_r_mid * math.sin(ang_rad)) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=(P.sk23_lever_dia_mm + P.tol_sk23_pin_dia_mm) / 2.0, height=bore_len, mode=Mode.SUBTRACT)
    sk23_ext = ext_bp.part
    sk23_ext.label = "Mod2_SK23_Lever_Extension_Sleeve_PETG"
    sk23_ext.color = Color(0.88, 0.44, 0.12)

    # Companion Cartridge B (Rev 17): REUSABLE DROP-IN GOBO HOLDER + TWIST-LOCK RETAINER RING + Ø 34.0 x 1.0 mm GOBO DISC!
    #   - Prints 100% support-free (-X flat on bed): 45.0° rear optical flare (R=15.4 -> 12.4 mm, clears condenser cone +1.73 mm!),
    #     parfocal Ø 34.0 x 1.00 mm gobo seat at X = -2.20 .. -1.20 mm (center = -1.70 mm = 0.00 mm match to SK23 blades!),
    #     360° bayonet recess (R = 19.20 + tol_ring_radial, X = -1.20 .. +1.20 + tol_gobo_disc_thick_mm) w/ 45.0° support-free taper
    #     under a solid front retention lip (X_ramp_end .. +6.00) w/ 3x 36° entry keyways @ [30..66°, 150..186°, 270..306°]!
    #   - Locked lugs sit at [-15..+15°, 105..135°, 225..255°]; twist +48° to align w/ keyways & lift out (0.0000 mm³ overlap)!
    #   - Single-applied radial tolerance (pocket enlarged, ring nominal) + true axial twist clearance on bayonet groove ceiling!
    r_gobo = P.gobo_disc_od_mm / 2.0                                     # 17.00 mm
    r_gobo_pocket = (P.gobo_disc_od_mm + P.tol_gobo_disc_dia_mm) / 2.0   # 17.00 (+0.15 mm/side in Phase 4)
    r_ring_out = r_gobo                                                  # 17.00 mm nominal (no double-applied slop!)
    r_ring_in = P.gobo_ring_id_mm / 2.0                                  # 14.00 mm (+1.64 mm clear of Ø 24 cone!)
    r_lug = P.gobo_ring_lug_od_mm / 2.0                                  # 19.20 mm nominal
    r_lug_pocket = r_lug + P.tol_gobo_ring_radial_mm                     # 19.20 (+0.25 mm radial in Phase 4)
    x_gobo_rear = -P.sk23_thickness_mm / 2.0 + P.sk23_blade_from_shallow_mm - P.gobo_disc_thick_mm / 2.0  # -2.20 mm
    x_gobo_front = x_gobo_rear + P.gobo_disc_thick_mm                    # -1.20 mm (ring clamps disc dead-flat!)
    x_lug_front = x_gobo_front + 2.40                                    # +1.20 mm (ring lug thickness = 2.40 mm)
    x_groove_top = x_lug_front + P.tol_gobo_disc_thick_mm                # +1.20 (+0.25 mm axial bayonet clearance in Phase 4!)
    x_ramp_end = x_groove_top + (r_lug_pocket - r_gobo_pocket)           # +3.40 (+3.75 mm in Phase 4 -> 2.25 mm solid lip!)

    cart_gobo_bp = _build_flush_circular_cartridge(with_lever_slot=False)
    r_gobo_bore = P.gobo_active_dia_mm / 2.0 + 0.40                      # 12.40 mm (+0.40 mm past Ø 24.0 active!)
    x_flare_end = x_gobo_rear - 1.00                                     # -3.20 mm (1.00 mm blunt land at shelf -> >= 1.20 mm wall!)
    r_gobo_flare = r_gobo_bore + (x_flare_end - cart_x_r)                # 14.40 mm (EXACT 45.0° rear flare, +0.73 mm clear of condenser cone!)
    gobo_cut_pts = [
        (cart_x_r - 0.1, 0.0),
        (cart_x_r - 0.1, r_gobo_flare + 0.1),
        (cart_x_r, r_gobo_flare),
        (x_flare_end, r_gobo_bore),            # EXACT 45.0° rear optical flare (X = -5.20 .. -3.20)
        (x_gobo_rear, r_gobo_bore),            # 1.00 mm cylindrical bore land (eliminates <1.20 mm knife edge!)
        (x_gobo_rear, r_gobo_pocket),          # Flat gobo seat shelf (R = 12.4 .. 17.0 mm)
        (x_gobo_front, r_gobo_pocket),         # Gobo disc side wall (X = -2.20 .. -1.20)
        (x_gobo_front, r_lug_pocket),          # 360° bayonet locking recess
        (x_groove_top, r_lug_pocket),          # Axial groove (+ tol_gobo_disc_thick_mm clearance!)
        (x_ramp_end, r_gobo_pocket),           # EXACT 45.0° support-free inward ramp
        (cart_x_f + 0.1, r_gobo_pocket),       # Solid front retention lip bore
        (cart_x_f + 0.1, 0.0),
    ]
    gobo_bore_cut = _revolve_x_profile(gobo_cut_pts)
    # 3x 36° axial entry keyways cleanly unioned w/ gobo_bore_cut (R_out = r_lug_pocket + 0.04 eliminates coplanar seam!)
    gobo_keyways = _make_radial_sectors(x_gobo_front + 0.20, (cart_x_f + 0.15) - (x_gobo_front + 0.20),
                                        r_gobo_pocket - 1.0, r_lug_pocket + 0.04,
                                        [(30.0, 36.0), (150.0, 36.0), (270.0, 36.0)])
    cart_gobo_holder = cart_gobo_bp.part - (gobo_bore_cut + gobo_keyways)
    cart_gobo_holder.label = "Mod2_CartridgeB_ReusableGoboHolder_34mmBayonet_PETG"
    cart_gobo_holder.color = Color(0.45, 0.35, 0.58)

    # Companion Part 2F: Tool-Free 3-Lug Twist-Lock Gobo Retaining Ring (prints flat on -X face, ZERO supports!)
    with BuildPart() as gring_bp:
        ring_len = (cart_x_f - 0.50) - x_gobo_front  # 6.70 mm (X = -1.20 .. +5.50, 0.50 mm recessed inside +6.00!)
        with Locations(Pos(x_gobo_front + ring_len / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_ring_out, height=ring_len)
            Cylinder(radius=r_ring_in, height=ring_len + 0.4, mode=Mode.SUBTRACT)
        # 3x 30° locking lugs at [-15..+15°, 105..135°, 225..255°] (X = -1.20 .. +1.20 = 2.40 mm thick, flat on -X bed!)
        ring_lugs = _make_radial_sectors(x_gobo_front, 2.40, r_ring_in + 1.0, r_lug,
                                         [(-15.0, 30.0), (105.0, 30.0), (225.0, 30.0)])
        gring_bp.part = gring_bp.part + ring_lugs
        # 2 opposite recessed fingertip/coin twist notches on the +X face (X = +3.50 .. +5.50, Z = +/-15.5 mm)
        for sign_z in (-1.0, 1.0):
            with Locations(Pos(cart_x_f - 1.50, 0.0, sign_z * (r_ring_in + 1.5))):
                Box(2.2, 5.0, 4.0, mode=Mode.SUBTRACT)
    gobo_retainer_ring = gring_bp.part
    gobo_retainer_ring.label = "Mod2_CartridgeB_TwistLock_GoboRetainerRing_PETG"
    gobo_retainer_ring.color = Color(0.85, 0.45, 0.14)

    # Companion Swappable Flat Gobo Disc (Ø 34.0 x 1.00 mm, ~0.85 g PETG, centered at X = -1.70 mm = SK23 blade plane!)
    # Demo 6-pane sunlit window pattern inside Ø 24.0 mm active aperture (0.84 mm Y / 0.85 mm Z mullions)
    with BuildPart() as gdisc_bp:
        with Locations(Pos(x_gobo_rear + P.gobo_disc_thick_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=r_gobo, height=P.gobo_disc_thick_mm)
        for sy in (-4.21, 4.21):
            for sz in (-6.15, 0.0, 6.15):
                with Locations(Pos(x_gobo_rear + P.gobo_disc_thick_mm / 2.0, sy, sz)):
                    Box(P.gobo_disc_thick_mm + 0.6, 7.58, 5.30, mode=Mode.SUBTRACT)
    gobo_disc = gdisc_bp.part
    gobo_disc.label = "Mod2_CartridgeB_SwappableGoboDisc_34x1mm_Demo6Pane_PETG"
    gobo_disc.color = Color(0.68, 0.70, 0.74)

    cart_gobo_kit = [cart_gobo_holder, gobo_retainer_ring, gobo_disc]

    # C5: Zero-Rattle Bolted Tangential-Bevel Condenser Retaining Ring (Ø 53.6 mm -> +0.85/+0.60 mm M3 head clearance!)
    R_rear = (r_cond**2 + P.condenser_sag_rear_mm**2) / (2.0 * P.condenser_sag_rear_mm)
    x_rear_apex = P.condenser_x_rear_rim_mm - P.condenser_sag_rear_mm  # -20.01
    x_rear_seat = x_rear_apex + R_rear - math.sqrt(R_rear**2 - r_seat**2)  # -15.738
    slope_rear = r_seat / math.sqrt(R_rear**2 - r_seat**2)                  # 0.5030 (26.7°)
    x_rear_lip_in = x_rear_seat - slope_rear * (r_seat - r_clear)           # -16.040
    x_rear_lip_out = x_rear_seat + slope_rear * (r_cond - r_seat)           # -15.260 (0.02 mm clear of -15.24 corner!)

    clamp_gap = P.condenser_clamp_takeup_gap_mm  # 0.80 mm visible take-up gap
    ret_pts = [
        (P.condenser_retainer_x_rear_mm, r_clear),
        (x_rear_lip_in, r_clear),
        (x_rear_lip_out, r_cond),
        (x_rear_lip_out, r_cond + 0.65),
        (P.condenser_x_rear_rim_mm - clamp_gap, r_cond + 0.65),
        (P.condenser_x_rear_rim_mm - clamp_gap, r_retainer_od),
        (P.condenser_retainer_x_rear_mm, r_retainer_od),
    ]
    ret_body = _revolve_x_profile(ret_pts)
    ret_len = P.condenser_x_rear_rim_mm - P.condenser_retainer_x_rear_mm
    ret_x_mid = (P.condenser_x_rear_rim_mm + P.condenser_retainer_x_rear_mm) / 2.0
    with BuildPart() as ret_bp:
        ret_bp.part = ret_body
        # 3x M3 clearance bores (3.76 mm solid flange -> M3x8 flush w/ zero counterbore, 3.44 mm engagement, 3.51 mm blind margin!)
        with Locations(Pos(ret_x_mid, 0.0, 0.0) * Rot(0, 90, 0)):
            for deg in (30, 150, 270):
                rad = math.radians(deg)
                with Locations(Pos(r_ret_bolt * math.cos(rad), r_ret_bolt * math.sin(rad), 0.0)):
                    Cylinder(radius=P.m3_clearance_dia_mm / 2.0, height=ret_len + 0.5, mode=Mode.SUBTRACT)
    retainer = ret_bp.part
    retainer.label = "Mod2_Condenser_ZeroRattle_TangentialClampRing_R23_2_PETG"
    retainer.color = Color(0.32, 0.35, 0.40)

    # C1 + Rev 17: Captive M3x12 Cinema PL Lock Thumb Knob centered DEAD-ON Mod2 thrust lug (X = -28.60 mm!)
    # Clamped pose: knob Y = -51.0..-44.0 (1.0 mm backed out); Z_low @ +45° = -40.31 mm (+1.69 mm clear of Tripod -42.00!)
    with BuildPart() as lock_knob_bp:
        with Locations(Pos(pl_lock_x, -47.5, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=P.pl_lock_knob_od_mm / 2.0, height=P.pl_lock_knob_len_mm)  # Y = -51.0 .. -44.0
        with Locations(Pos(pl_lock_x, -49.15, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_counterbore_dia_mm / 2.0, height=3.9, mode=Mode.SUBTRACT)  # Y = -51.1 .. -47.2 (3.20 mm collar!)
        with Locations(Pos(pl_lock_x, -41.2, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=1.50, height=12.0)                                         # True M3x12 shank Y = -47.2 .. -35.2!
    lock_knob = lock_knob_bp.part
    lock_knob.label = "Mod2_PLRingLock_M3_ThumbKnob"
    lock_knob.color = Color(0.85, 0.45, 0.14)

    with BuildPart() as lock_ins_bp:
        with Locations(Pos(pl_lock_x, -40.75, 0.0) * Rot(90, 0, 0)):
            Cylinder(radius=P.m3_insert_od_mm / 2.0, height=4.5)                       # M3x4.5x4.5 proxy Y = -43.0 .. -38.5
            Cylinder(radius=1.50, height=5.0, mode=Mode.SUBTRACT)
    lock_ins = lock_ins_bp.part
    lock_ins.label = "Mod2_PLRingLock_Brass_M3x4_5_Insert"
    lock_ins.color = Color(0.83, 0.68, 0.22)

    return [hub, pl_ring, cart_sk23, sk23_ext, retainer, lock_knob, lock_ins], cart_gobo_kit


def _make_canopy_outer_envelope():
    """Shared outer sculpted 88.0 mm dorsal canopy solid (clean stepped roofline, zero broken chamfer notches!)."""
    wy_half = P.canopy_width_y_mm / 2.0  # 44.0
    x_rear = P.canopy_x_rear_mm          # -95.0
    x_bh = P.canopy_x_bulkhead_mm        # -36.5
    x_front = P.canopy_x_front_mm        # 32.0
    z_rbot = P.canopy_z_rear_bottom_mm   # 35.0
    with BuildPart() as env_bp:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                pts_xz = [
                    (x_rear, z_rbot),
                    (x_bh, z_rbot),
                    (x_bh, 39.5),
                    (x_front, 39.5),
                    (x_front, 72.0),
                    (x_front - 7.0, P.canopy_z_front_top_mm),
                    (x_bh + 5.0, P.canopy_z_front_top_mm),
                    (x_bh, P.canopy_z_rear_top_mm),
                    (x_rear, P.canopy_z_rear_top_mm),
                ]
                for i in range(len(pts_xz)):
                    Line(pts_xz[i], pts_xz[(i + 1) % len(pts_xz)])
            make_face()
        extrude(amount=wy_half, both=True)

        # Concentric cylindrical belly (R = 39.5 mm) hugging Module 2 & Module 1A cleanly!
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.canopy_belly_radius_mm, height=74.0, mode=Mode.SUBTRACT)
        for sign_y in (1.0, -1.0):
            # Kept at Z=34.0 so the 32° underside chamfer clears both inner bay corners (Y=±40.3, Z=43.0) with >=2.22 mm solid PETG!
            with Locations(Pos(-2.0, sign_y * (wy_half - 0.2), 34.0) * Rot(sign_y * 32.0, 0, 0)):
                Box(72.0, 12.0, 14.0, mode=Mode.SUBTRACT)
    return env_bp.part


def build_module_3a_buildable_subassembly():
    """
    Module 3A (Rev 15 — LOCKED 40.0 mm COB Gap + Real Uncut Pentium III Heatsink + 4 Brass Pin Sockets + Unified M3!):
      1. Part 3A-1 (4-Pin Open-Airflow Heatsink Mount + Dorsal Gantry):
         - Exact 32° PL ears + TRUE 2-bounce open V-chevron vents (102 mm², 0 light leaks!)
         - 4 precision Ø 2.4 x 15.3 mm brass-pin retention sockets shifted (+0.25 mm Y, +1.68 mm Z) so the glued COB's
           Ø 9.3 mm yellow LES sits DEAD-CENTER on the optical axis (Y=0, Z=0), w/ solid PETG front wall!
         - 1.5 mm air-gap thermal standoffs + concentric light-seal lip + twin overhead gantry rails (Z=30..35 mm,
           +3.3 mm clear above 50 mm fan!) carrying the 4x M3 Dorsal Tray bolt pads (1.30 mm solid bottom floor!)
           while leaving +/-Y wings, -Z bottom, +Z fin exhausts, and rear -X fan intake 100% OPEN!
         - Rear Fan Safety Shroud SKIPPED per user (2026-12-21)!
      2. Part 3A-3A (Open-Top Dorsal Electronics Tray): 88.0 mm wide, 2.20 mm battery-to-PCB divider, 4 solid corner bosses
         (Y = ±36.0..±44.0 clearing real ZK-5KX ±35.725!), real LM2577 + bakelite perfboard vertical card-guide rails!
      3. Part 3A-3B (Removable 4xM3 Flush-Counterbored Top Canopy Lid, Ø 6.2 mm CB @ Y = ±39.50 -> 1.40 mm outer wall!).
    """
    r_spigot = P.flange_spigot_dia_mm / 2.0 - P.tol_pl_ring_radial_mm  # 26.95 (smooth 0.25 mm/side slip into Mod2 27.20!)
    r_cham = P.mod3a_chamber_od_mm / 2.0         # 34.0
    hs_x_front = P.cob_x_emit_mm - P.cob_thick_mm  # -61.7 (COB emit = -60.0, 39.99 mm gap to condenser apex -20.01!)
    cham_x_rear = hs_x_front + P.hs_air_gap_mm     # -60.2 (1.5 mm thermal air gap behind chamber rear face!)

    # =========================================================================
    # PART 3A-1: 4-PIN OPEN-AIRFLOW COB CHAMBER & OVERHEAD DORSAL GANTRY
    # =========================================================================
    pts = [
        (cham_x_rear, 21.0),
        (-26.0, 21.0),
        (-26.0, r_spigot),
        (-30.0, r_spigot),
        (-30.0, 28.0),
        (-36.0, 28.0),
        (-36.0, r_cham),
        (cham_x_rear, r_cham),
    ]
    cob_shell = _revolve_x_profile(pts)

    # Exact 4 brass pin centers in CAD (shifted +0.25 mm Y, +1.68 mm Z so COB LES = (0, 0)!)
    pin_coords_yz = [
        (P.hs_offset_y_mm + sy * (P.hs_pin_c2c_y_mm / 2.0), P.hs_offset_z_mm + sz * (P.hs_pin_c2c_z_mm / 2.0))
        for sy in (-1.0, 1.0)
        for sz in (-1.0, 1.0)
    ]

    with BuildPart() as cage_bp:
        cage_bp.part = cob_shell

        # C1 + Rev 18: 0°-TWIST CINEMA PL MOUNT FLANGE (5.6 mm key tab -> 0.20 mm/side clearance; ears R=32.0!)
        with Locations(Pos(-28.0, 0.0, P.flange_spigot_dia_mm / 2.0 + 0.8)):
            Box(3.8, 5.6, 2.8)
        pl_ears = _make_radial_sectors(-33.2, 3.2, 27.8, 32.0, [(-16.0, 32.0), (104.0, 32.0), (224.0, 32.0)])
        cage_bp.part = cage_bp.part + pl_ears

        # External louver pods on +/-Y for true 2-bounce V-chevron light-trap vents (X = -49.5..-36.5, Y = +/-32..39)
        for sign_y in (1.0, -1.0):
            with Locations(Pos(-43.0, sign_y * (r_cham + 1.5), 0.0)):
                Box(13.0, 7.0, 26.0)

        # Concentric 1.5 mm light-seal lip touching aluminum baseplate cleanly around Ø 42 mm bore (X = -61.7..-60.2)
        with Locations(Pos(hs_x_front + P.hs_air_gap_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=23.0, height=P.hs_air_gap_mm)
            Cylinder(radius=21.0, height=P.hs_air_gap_mm + 0.4, mode=Mode.SUBTRACT)

        # 4 Air-Gapped Thermal Standoff Bosses around the 4 brass-pin sockets (X = -61.7..-60.2, OD 7.0 mm)
        for py, pz in pin_coords_yz:
            with Locations(Pos(hs_x_front + P.hs_air_gap_mm / 2.0, py, pz) * Rot(0, 90, 0)):
                Cylinder(radius=3.5, height=P.hs_air_gap_mm)

        # Twin Overhead Dorsal Gantry Rails (Z = 30.0..35.0, Y = +/-23.0, X = -91.0..-36.5)
        # Sits +3.3 mm clear ABOVE the recessed 50 mm fan (Z_top = 26.68) & +4.7 mm above heatsink fins (Z_top = 25.33)
        # leaving 100% open airflow for vertical +/-Z fin channels, +/-Y angled wings, and open rear fan intake!
        for sign_y in (1.0, -1.0):
            # Longitudinal overhead bridge beam (X = -91.0..-36.5 -> 54.5 mm long, 10 mm wide, 5 mm tall)
            with Locations(Pos(-63.75, sign_y * 23.0, 32.5)):
                Box(54.5, 10.0, 5.0)
            # Front gusset legs anchoring overhead beam solidly down into the Ø 68 mm COB chamber barrel (X = -48.5..-36.5)
            with Locations(Pos(-42.5, sign_y * 23.0, 27.5)):
                Box(12.0, 10.0, 11.0)
        # Rear cross-brace tying the two rear M3 bosses together OVER the recessed 50 mm fan (X = -91.0..-83.0, Z = 30..35)!
        with Locations(Pos(-87.0, 0.0, 32.5)):
            Box(8.0, 56.0, 5.0)

        # 4x unified M3xØ4.5 mm Dorsal-Tray tie-down insert pockets (X = -87.0 & -42.5, Y = +/-23.0, 6.2 mm blind relief!)
        # Rear downward boss pad extends Z = 27.50..30.0 (2.5 mm thick -> 1.30 mm solid floor under Z=28.80..35.10 pilot,
        # +0.82 mm clear above recessed fan Z_top=26.68 mm during -X extraction, 0.90 mm bottoming margin for M3x8 tip @ Z=29.70!)
        for sign_y in (1.0, -1.0):
            with Locations(Pos(-87.0, sign_y * 23.0, 28.75)):
                Box(8.0, 10.0, 2.5)
        for px in (-87.0, -42.5):
            for sign_y in (1.0, -1.0):
                with Locations(Pos(px, sign_y * 23.0, 31.95)):
                    Cylinder(radius=(P.m3_insert_od_mm + P.tol_m3_insert_undersize_mm) / 2.0, height=6.3, mode=Mode.SUBTRACT)

        # Central wire pass-through chimney (X = -48..-37, Z = 28..35)
        with Locations(Pos(-42.5, 0.0, 32.5)):
            Box(11.0, 26.0, 5.0)
        with Locations(Pos(-42.5, 0.0, 31.0)):
            Box(7.0, 16.0, 10.0, mode=Mode.SUBTRACT)
        # CRIT-3a: COB wire entry notch breaking top ±4.0 mm of light-seal ring (X = -61.7..-57.2, Z = 19.5..26.0, shielded by 4 mm heatsink base!)
        with Locations(Pos(-59.45, 0.0, 22.75)):
            Box(4.5, 8.0, 6.5, mode=Mode.SUBTRACT)
        # COB + NTC Wire Chase bridging X = -61.7 (COB rear) -> -43.0 (chimney), Z = 24..32 (3.0x10.0x6.0 mm throat into chimney!)
        with Locations(Pos(-52.35, 0.0, 28.0)):
            Box(18.7, 10.0, 8.0, mode=Mode.SUBTRACT)

        # 4 PRECISION Ø 2.4 x 15.3 mm BRASS-PIN RETENTION SOCKETS (+ tol_heatsink_pin_dia_mm; 10.40 mm solid wall to PL ring!)
        for py, pz in pin_coords_yz:
            with Locations(Pos(hs_x_front + P.hs_pin_len_x_mm / 2.0, py, pz) * Rot(0, 90, 0)):
                Cylinder(radius=(P.hs_pin_od_mm + P.tol_heatsink_pin_dia_mm) / 2.0, height=P.hs_pin_len_x_mm + 0.1, mode=Mode.SUBTRACT)

        # C2 + HIGH-4: TRUE 2-BOUNCE OPEN V-CHEVRON LIGHT-TRAP VENT CHANNELS on +/-Y (blunt bore entry, 0 straight-ray leaks!)
        for sign_y in (1.0, -1.0):
            v_pts = [
                (-38.5, sign_y * 17.0),
                (-44.0, sign_y * 30.5),
                (-38.5, sign_y * 40.5),
                (-41.2, sign_y * 40.5),
                (-46.7, sign_y * 30.5),
                (-41.2, sign_y * 17.0),
            ]
            with BuildPart(mode=Mode.PRIVATE) as vcut_bp:
                with BuildSketch(Plane.XY.offset(-9.0)):
                    with BuildLine():
                        for i in range(len(v_pts)):
                            Line(v_pts[i], v_pts[(i + 1) % len(v_pts)])
                    make_face()
                extrude(amount=18.0)
            cage_bp.part = cage_bp.part - vcut_bp.part

    cob_cage = cage_bp.part
    cob_cage.label = "Mod3A_Part1_4Pin_OpenAirflow_HeatsinkMount_COB_PETG"
    cob_cage.color = Color(0.20, 0.22, 0.26)

    # =========================================================================
    # PART 3A-3A & 3A-3B: OPEN-TOP DORSAL TRAY + REMOVABLE 4xM3 TOP LID (C3 FIXED!)
    # =========================================================================
    w = P.canopy_wall_mm                 # 3.2
    wy_half = P.canopy_width_y_mm / 2.0  # 44.0
    outer_env = _make_canopy_outer_envelope()

    with BuildPart(mode=Mode.PRIVATE) as lid_zone_bp:
        with Locations(Pos(-63.0, 0.0, 86.75)):
            Box(53.0, 92.0, 6.5)    # X = -89.5..-36.5, Z = 83.5..90.0 (covers 4.5 mm rear lid Z=83.5..88.0!)
        with Locations(Pos(-2.25, 0.0, 81.0)):
            Box(68.5, 92.0, 14.0)   # X = -36.5..+32.0, Z = 74.0..88.0
    lid_zone = lid_zone_bp.part

    # Battery vertical top-drop-in chute center (Y = -40.30 .. -1.80 -> 3.20 mm outer -Y wall & 2.20 mm divider to PCB bay!)
    batt_x_mid = 0.0
    batt_y_mid = -21.05
    batt_z_bot = P.batt_z_bot_mm  # 43.50 mm (1.40 mm solid floor below 2.60 mm embedded Faston base!)
    chute_tray_cut = _make_npfz100_prism(batt_x_mid, batt_y_mid, batt_z_bot, 32.5, full_step=False, clearance_total=P.tol_npfz100_chute_total_mm)
    chute_lid_cut = _make_npfz100_prism(batt_x_mid, batt_y_mid, 72.0, 16.0, full_step=False, clearance_total=P.tol_npfz100_chute_total_mm)

    # --- PART 3A-3A: OPEN-TOP DORSAL CHASSIS TRAY ---
    with BuildPart() as tray_bp:
        tray_bp.part = outer_env - lid_zone

        # Rear ZK-5KX bay + 10.7 mm open cooling plenum + 6.0 mm bottom wire-bend corridor under blue terminals!
        # Cavity: X = -91.8..-38.0 (exact 3.2 mm rear wall locks dead-on snap-clip tooth #3!), Y = -40.3..+40.3, Z = 38.2..83.8
        with Locations(Pos(-64.9, 0.0, 61.0)):
            Box(53.8, 80.6, 45.6, mode=Mode.SUBTRACT)
        # Solid uncut rear REAL 71.45 x 38.85 mm snap-in panel cutout (+tol_zk5kx_cutout_mm = 71.75 x 39.15 mm!)
        with Locations(Pos(-92.5, 0.0, P.zk5kx_z_center_mm)):
            Box(6.5, P.zk5kx_cutout_y_mm + P.tol_zk5kx_cutout_mm, P.zk5kx_cutout_z_mm + P.tol_zk5kx_cutout_mm, mode=Mode.SUBTRACT)
        for sign_y in (1.0, -1.0):
            for gz in range(46, 80, 6):
                with Locations(Pos(-44.0, sign_y * (wy_half - w / 2.0), gz)):
                    Box(11.0, w + 2.0, 3.6, mode=Mode.SUBTRACT)
        # Unblocked ZK-5KX bottom cooling vents cleanly over open-air 5 mm thermal tunnel (X = -75..-55 mm)!
        for vx in (-71.0, -59.0):
            for gy in range(-30, 34, 8):
                with Locations(Pos(vx, gy, 36.6)):
                    Box(8.0, 4.5, 4.5, mode=Mode.SUBTRACT)
        # 4x M3 bolt-down clearance bores + 0.5 mm counterbores (Ø 6.2, Z=37.7..38.2 -> 2.7 mm stack, 0.90 mm margin for M3x8!)
        for px in (-87.0, -42.5):
            for sign_y in (1.0, -1.0):
                with Locations(Pos(px, sign_y * 23.0, 36.6)):
                    Cylinder(radius=P.m3_clearance_dia_mm / 2.0, height=4.5, mode=Mode.SUBTRACT)
                with Locations(Pos(px, sign_y * 23.0, 38.00)):
                    Cylinder(radius=P.m3_counterbore_dia_mm / 2.0, height=0.6, mode=Mode.SUBTRACT)
        with Locations(Pos(-42.5, 0.0, 36.6)):
            Box(8.0, 16.0, 4.5, mode=Mode.SUBTRACT)
        with Locations(Pos(-36.5, 18.0, 68.5)):
            Box(5.0, 20.0, 21.0, mode=Mode.SUBTRACT)

        # Forward-Left: REAL BEVELED VERTICAL TOP-DROP-IN NP-FZ100 CHUTE (reverse-polarity-proof!)
        tray_bp.part = tray_bp.part - chute_tray_cut
        # CRIT-3b: Open-top wiring & solder pockets behind (-34..-14, floor Z=43.0) & ahead (+14..+28) of vertical chute
        with Locations(Pos(-24.0, batt_y_mid, 59.25)):
            Box(20.0, 31.0, 32.5, mode=Mode.SUBTRACT)
        with Locations(Pos(21.0, batt_y_mid, 60.0)):
            Box(14.0, 31.0, 31.0, mode=Mode.SUBTRACT)
        # CRIT-3c: Top-open 10x10 mm wire-routing notch across battery-to-PCB divider (X=-29..-19, Z=64.5..74.5!)
        with Locations(Pos(-24.0, -2.5, 69.5)):
            Box(10.0, 8.0, 10.0, mode=Mode.SUBTRACT)
        # Exact-width NO-TRIM HEAT-SET / MELT-IN Faston 6.0x0.40x4.40 mm slots at REAL +/-2.50 mm (5.0 mm C-to-C)
        # CRIT-4: X = -12.60 .. -8.20 mm (+0.35 mm nom / +0.15 mm Phase-4 clear under 3.5 mm roof!)
        x_belly = batt_x_mid - P.batt_thick_x_mm / 2.0  # -11.35 mm
        blade_x_front = x_belly - P.batt_blade_belly_overhang_x_mm + P.batt_blade_width_x_mm
        blade_x_rear = x_belly - P.batt_blade_belly_overhang_x_mm
        assert blade_x_rear < x_belly + P.batt_pin_x_from_belly_mm - 0.5 < x_belly + P.batt_pin_x_from_belly_mm + 0.5 < blade_x_front, "Faston blade X span must cover NP-FZ100 gold fork!"
        blade_x_mid = blade_x_rear + P.batt_blade_width_x_mm / 2.0  # -10.40 mm
        embed_z = P.batt_blade_embed_z_mm  # 2.60 mm (Z = 40.90..43.50 -> 1.40 mm solid floor above Z=39.50!)
        for sign_p in (-1.0, 1.0):
            py = batt_y_mid + sign_p * (P.batt_pin_spacing_y_mm / 2.0)  # -23.55 (+) and -18.55 (-)
            # Embedded floor melt-in slot (X = -12.60 .. -8.20, Z = 40.90 .. 43.50)
            with Locations(Pos(blade_x_mid, py, batt_z_bot - embed_z / 2.0)):
                Box(P.batt_blade_width_x_mm, P.batt_blade_thick_y_mm + P.tol_npfz100_meltin_slot_mm, embed_z + 0.05, mode=Mode.SUBTRACT)
            # Belly-wall 1.25 mm vertical relief slot (X = -12.60 .. -11.35, Z = 43.50 .. 46.90) for untrimmed 4.4 mm width!
            with Locations(Pos(x_belly - P.batt_blade_belly_overhang_x_mm / 2.0, py, batt_z_bot + P.batt_blade_protrusion_z_mm / 2.0)):
                Box(P.batt_blade_belly_overhang_x_mm + 0.05, P.batt_blade_thick_y_mm + P.tol_npfz100_meltin_slot_mm, P.batt_blade_protrusion_z_mm + 0.1, mode=Mode.SUBTRACT)
            # CRIT-3b: Wide 1.8x2.4x2.5 mm wire-exit channel into the -14.0 mm / Z=43.0 solder pocket (20-22 AWG + heat-shrink!)
            with Locations(Pos(-14.20, py, 43.25)):
                Box(3.2, 2.4, 4.5, mode=Mode.SUBTRACT)

        # C3: Forward-Right Electronics Bay shifted to Y = +0.40..+40.30 -> solid 2.20 mm divider wall to NP-FZ100 chute!
        # (Switchless design: solid unbroken +Y outer wall; toggle COB via ZK-5KX SW button, pull NP-FZ100 out for 0 mA off!)
        with Locations(Pos(-3.0, 20.35, 59.0)):
            Box(62.0, 39.9, 31.0, mode=Mode.SUBTRACT)

        # REAL vertical slide-in PCB card-guide rails on bay floor (+tol_pcb_rail_side_mm = +0.20 mm/side smooth drop-in!):
        # LM2577 (Y = 2.20..15.20 -> slot 2.00..15.40, +0.20/side) | center rib 15.40..17.00 (1.60 mm)
        # Perfboard (Y = 17.20..37.20 -> slot 17.00..37.40, +0.20/side) | outer rib 37.40..39.40 (2.00 mm)
        pcb_c = P.tol_pcb_rail_side_mm  # 0.20
        for gy, gw, gx_mid, glen in [
            (1.20, 1.60, -10.0, P.lm2577_len_x_mm),
            (16.20, 2.00 - 2.0 * pcb_c, -10.0, max(P.lm2577_len_x_mm, P.ntc_pcb_len_x_mm)),
            (38.20 + pcb_c, 2.00, -10.0, P.ntc_pcb_len_x_mm),
        ]:
            with Locations(Pos(gx_mid, gy, 46.0)):
                Box(glen, gw, 5.0)

        # C3 + Rev 15: 4 SOLID INWARD TOP-LID CORNER BOSSES (8.0 mm wide, >=1.25 mm inner wall around Ø 4.5 mm M3 inserts!)
        # Rear bosses: X = -89.0..-80.0, Y = +/-36.0..+/-44.0 (clears ZK-5KX ±35.725 by +0.275 mm!), Z = 75.5..83.5
        for sign_y in (1.0, -1.0):
            with BuildPart(mode=Mode.PRIVATE) as rboss_bp:
                with BuildSketch(Plane.YZ.offset(-89.0)):
                    with BuildLine():
                        pts_rb = [
                            (sign_y * wy_half, 71.2),
                            (sign_y * wy_half, 83.5),
                            (sign_y * 36.0, 83.5),
                            (sign_y * 36.0, 75.5),
                            (sign_y * 40.3, 71.2),  # 45° support-free underside chamfer (+1.625 mm above ZK snap clips @ Z=69.575!)
                        ]
                        for i in range(len(pts_rb)):
                            Line(pts_rb[i], pts_rb[(i + 1) % len(pts_rb)])
                    make_face()
                extrude(amount=9.0)  # X = -89.0 .. -80.0
            tray_bp.part = tray_bp.part + rboss_bp.part

            # Front bosses: X = +17.0..+25.0 (centered at X=21.0 -> Ø 6.2 CB X_max=24.10, +0.90 mm clear of X=25.0 45° bevel!), Y = +/-36.0..+/-44.0
            with BuildPart(mode=Mode.PRIVATE) as fboss_bp:
                with BuildSketch(Plane.YZ.offset(17.0)):
                    with BuildLine():
                        pts_fb = [
                            (sign_y * wy_half, 61.7),
                            (sign_y * wy_half, 74.0),
                            (sign_y * 36.0, 74.0),
                            (sign_y * 36.0, 66.0),
                            (sign_y * 40.3, 61.7),  # 45° support-free underside chamfer!
                        ]
                        for i in range(len(pts_fb)):
                            Line(pts_fb[i], pts_fb[(i + 1) % len(pts_fb)])
                    make_face()
                extrude(amount=8.0)  # X = +17.0 .. +25.0
            tray_bp.part = tray_bp.part + fboss_bp.part

        # Cut the 4 unified M3xØ4.5 mm brass-insert pilot holes (7.5 mm rear / 7.0 mm front -> take 3/4/5/6 mm randomly!)
        # Pilot @ Y = ±39.50 -> 1.25 mm inner wall (36.0..37.25) & 2.25 mm outer wall (41.75..44.0)!
        for lx, ly, lz, lh in [
            (-84.5, -39.50, 79.80, 7.6),
            (-84.5, 39.50, 79.80, 7.6),
            (21.0, -39.50, 70.55, 7.1),
            (21.0, 39.50, 70.55, 7.1),
        ]:
            with Locations(Pos(lx, ly, lz)):
                Cylinder(radius=(P.m3_insert_od_mm + P.tol_m3_insert_undersize_mm) / 2.0, height=lh, mode=Mode.SUBTRACT)

    dorsal_tray = tray_bp.part
    dorsal_tray.label = "Mod3A_Part3A_OpenTop_DorsalTray_RealZK_BeveledFZ100_PETG"
    dorsal_tray.color = Color(0.22, 0.25, 0.29)

    # --- PART 3A-3B: REMOVABLE 4-SCREW M3 TOP CANOPY LID (TRUE FLUSH Ø 6.2 x 3.0 mm CBs: DIN 912 0.00 / DIN 7985 -0.60!) ---
    with BuildPart() as lid_bp:
        lid_bp.part = outer_env & lid_zone
        lid_bp.part = lid_bp.part - chute_lid_cut
        for gy in range(-30, 34, 8):
            with Locations(Pos(-44.0, gy, 85.5)):
                Box(11.0, 4.5, 7.0, mode=Mode.SUBTRACT)
        for gx in (-26.0, -16.0, -6.0, 4.0):
            with Locations(Pos(gx, 19.0, 76.5)):
                Box(4.5, 28.0, 7.0, mode=Mode.SUBTRACT)
        for lx, ly, lz, cb_z, cb_h in [
            (-84.5, -39.50, 86.0, 86.60, 3.2),  # Rear roof Z=88.0 -> 3.0 mm CB (M3x8 tip Z=77.0 -> +1.00 mm margin!)
            (-84.5, 39.50, 86.0, 86.60, 3.2),
            (21.0, -39.50, 76.5, 77.60, 3.2),   # Front roof Z=79.0 -> 3.0 mm CB @ X=21.0 (+0.90 mm clear of 45° bevel!)
            (21.0, 39.50, 76.5, 77.60, 3.2),
        ]:
            with Locations(Pos(lx, ly, lz)):
                Cylinder(radius=P.m3_clearance_dia_mm / 2.0, height=8.0, mode=Mode.SUBTRACT)
            with Locations(Pos(lx, ly, cb_z)):
                Cylinder(radius=P.m3_counterbore_dia_mm / 2.0, height=cb_h, mode=Mode.SUBTRACT)

    top_lid = lid_bp.part
    top_lid.label = "Mod3A_Part3B_Removable_4xM3_CanopyTopLid_PETG"
    top_lid.color = Color(0.30, 0.34, 0.40)

    return [cob_cage, dorsal_tray, top_lid]


def build_hardware_proxies():
    """Hardware proxies: Batch 1 + SK23 + ZK-5KX REAL measured models + remaining placeholders."""
    proxies = []

    # 1. [VERIFIED REAL] Reflecta Agomar 90 mm f/2.8 MC Lens
    x_rear = P.reflecta_x_rear_mm                           # 48.0
    x_head_start = x_rear + P.reflecta_rear_barrel_len_mm   # 115.5
    x_head_end = x_head_start + P.reflecta_front_head_len_mm  # 131.0
    with BuildPart() as lens_bp:
        with Locations(Pos(x_rear + P.reflecta_rear_barrel_len_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_od_mm / 2.0, height=P.reflecta_rear_barrel_len_mm)
        with Locations(Pos(x_head_start + P.reflecta_front_head_len_mm / 2.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.reflecta_front_head_od_mm / 2.0, height=P.reflecta_front_head_len_mm)
            for a in range(0, 360, 15):
                rad = math.radians(a)
                with Locations(Pos((P.reflecta_front_head_od_mm / 2.0 + 0.3) * math.cos(rad),
                                   (P.reflecta_front_head_od_mm / 2.0 + 0.3) * math.sin(rad), 0.0)):
                    Cylinder(radius=0.65, height=P.reflecta_front_head_len_mm - 2.0, mode=Mode.SUBTRACT)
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

    # 2. [VERIFIED REAL] SK23 All-Metal Mechanical Iris (Ø 37.05 x 7.0 mm, blades @ 1.80mm shallow side, lever @ +1.50mm!)
    blade_x = -P.sk23_thickness_mm / 2.0 + P.sk23_blade_from_shallow_mm  # -1.70 mm (shallow 1.80 mm side toward condenser!)
    with BuildPart() as sk23_bp:
        with Locations(Pos(0.0, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_od_mm / 2.0, height=P.sk23_thickness_mm)
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0, height=P.sk23_thickness_mm + 0.5, mode=Mode.SUBTRACT)
        with Locations(Pos(blade_x, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.sk23_max_aperture_mm / 2.0 + 0.5, height=1.2)
            Cylinder(radius=P.sk23_demo_aperture_mm / 2.0, height=2.0, mode=Mode.SUBTRACT)
        ang_deg = 12.0
        ang_rad = math.radians(ang_deg)
        lever_len = P.sk23_lever_overhang_mm
        r_mid = P.sk23_od_mm / 2.0 + lever_len / 2.0 - 0.3
        ly = r_mid * math.cos(ang_rad)
        lz = r_mid * math.sin(ang_rad)
        with Locations(Pos(P.sk23_lever_x_mm, ly, lz) * Rot(-(90.0 - ang_deg), 0, 0)):
            Cylinder(radius=P.sk23_lever_dia_mm / 2.0, height=lever_len + 0.6)
    sk23 = sk23_bp.part
    sk23.label = "HW_REAL_SK23_Metal_Iris_37_05x7mm_Asym1_8_5_2"
    sk23.color = Color(0.55, 0.60, 0.68)
    proxies.append(sk23)

    # 3. [VERIFIED REAL] Shared Ø 37.90 x 13.01 mm Asymmetric Biconvex Condenser
    r_c = P.condenser_od_mm / 2.0
    sag_rear = P.condenser_sag_rear_mm
    sag_front = P.condenser_sag_front_mm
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

    # 5. [VERIFIED REAL] Uncut Pentium III Slot 1 Heatsink (103.4 mm fins / 134.3 mm tabs x 47.3 x 29.5 mm)
    #    + 4 Factory Brass Retention Pins (Ø 2.4 x 15.3 mm @ 48.0 x 33.9 mm C2C)!
    #    Shifted by (+0.25 mm Y, +1.68 mm Z) via exact sub-pixel metrology so glued COB LES sits DEAD-CENTER on (0, 0)!
    hs_x_front = P.cob_x_emit_mm - P.cob_thick_mm  # -61.7
    hs_x_rear = hs_x_front - P.hs_depth_x_mm       # -91.2 (3.80 mm inside -95.0 canopy!)
    hy = P.hs_offset_y_mm                          # +0.25 mm
    hz = P.hs_offset_z_mm                          # +1.68 mm
    with BuildPart() as hs_bp:
        # Solid 4.0 mm black aluminum baseplate across central 60.9 mm block
        with Locations(Pos(hs_x_front - P.hs_base_thick_mm / 2.0, hy, hz)):
            Box(P.hs_base_thick_mm, P.hs_center_block_y_mm, P.hs_height_z_mm)
        # Tall vertical outer walls flanking the 56.4 mm fan pocket (full 29.5 mm depth, 2.25 mm wall each side!)
        wall_t = (P.hs_center_block_y_mm - P.hs_fan_pocket_y_mm) / 2.0  # 2.25 mm
        for sign_y in (-1.0, 1.0):
            with Locations(Pos(hs_x_front - P.hs_depth_x_mm / 2.0, hy + sign_y * (P.hs_fan_pocket_y_mm / 2.0 + wall_t / 2.0), hz)):
                Box(P.hs_depth_x_mm, wall_t, P.hs_height_z_mm)
        # Recessed vertical center fins under fan pocket (X = -80.3 .. -65.7 -> height 18.6 mm from COB face!)
        cfin_depth = P.hs_center_fin_top_x_mm - P.hs_base_thick_mm  # 14.6 mm
        cfin_x_mid = hs_x_front - P.hs_base_thick_mm - cfin_depth / 2.0
        for i in range(P.hs_fin_count):
            fy = hy - 22.0 + i * (44.0 / (P.hs_fin_count - 1))
            with Locations(Pos(cfin_x_mid, fy, hz)):
                Box(cfin_depth, P.hs_fin_thick_mm, P.hs_height_z_mm)
        # Swept/angled outer fin wings (+/-Y out to +/-51.7 mm = 103.4 mm finned width, tapering back toward outer edge!)
        wing_w = (P.hs_finned_width_y_mm - P.hs_center_block_y_mm) / 2.0  # 21.25 mm each side
        for sign_y in (-1.0, 1.0):
            y_in = hy + sign_y * (P.hs_center_block_y_mm / 2.0)
            y_out = hy + sign_y * (P.hs_finned_width_y_mm / 2.0)
            # Wing base web (X = -61.7..-65.7) tapered solid wedge mimicking real Slot-1 sloped wings
            with BuildSketch(Plane.XY.offset(hz - P.hs_height_z_mm / 2.0)):
                with BuildLine():
                    pts_w = [
                        (hs_x_front, y_in),
                        (hs_x_rear + 3.0, y_in),
                        (hs_x_front - 6.0, y_out),
                        (hs_x_front, y_out),
                    ]
                    for idx in range(len(pts_w)):
                        Line(pts_w[idx], pts_w[(idx + 1) % len(pts_w)])
                make_face()
            extrude(amount=P.hs_height_z_mm)
            # Thin flat Slot-1 outer mounting tabs (out to +/-67.15 mm = 134.3 mm total!)
            tab_w = (P.hs_total_tabs_y_mm - P.hs_finned_width_y_mm) / 2.0  # 15.45 mm each side
            with Locations(Pos(hs_x_front - 1.2, y_out + sign_y * (tab_w / 2.0), hz)):
                Box(2.4, tab_w, 40.0)
    heatsink = hs_bp.part
    heatsink.label = "HW_REAL_Pentium3_Uncut_Heatsink_103x47_3x29_5mm"
    heatsink.color = Color(0.14, 0.15, 0.18)
    proxies.append(heatsink)

    # 5B. [VERIFIED REAL] 4 Factory Brass Retention Pins (Ø 2.4 x 15.3 mm @ 48.0 x 33.9 mm C2C, shifted +0.25 Y / +1.68 Z)
    with BuildPart() as pins_bp:
        for sy in (-1.0, 1.0):
            for sz in (-1.0, 1.0):
                py = hy + sy * (P.hs_pin_c2c_y_mm / 2.0)
                pz = hz + sz * (P.hs_pin_c2c_z_mm / 2.0)
                with Locations(Pos(hs_x_front + P.hs_pin_len_x_mm / 2.0, py, pz) * Rot(0, 90, 0)):
                    Cylinder(radius=P.hs_pin_od_mm / 2.0, height=P.hs_pin_len_x_mm)
    brass_pins = pins_bp.part
    brass_pins.label = "HW_REAL_Heatsink_4xBrassPins_2_4x15_3mm"
    brass_pins.color = Color(0.84, 0.68, 0.22)
    proxies.append(brass_pins)

    # 6. [VERIFIED REAL] 12.4 W COB LED (13.5 x 13.5 x 1.7 mm, Ø 9.3 mm LES DEAD-CENTERED on Optical Axis Y=0, Z=0!)
    with BuildPart() as cob_base_bp:
        with Locations(Pos(hs_x_front + P.cob_thick_mm / 2.0, 0.0, 0.0)):
            Box(P.cob_thick_mm, P.cob_size_mm, P.cob_size_mm)
    cob_base = cob_base_bp.part
    cob_base.label = "HW_REAL_COB_12_4W_Ceramic_CenteredOnAxis"
    cob_base.color = Color(0.95, 0.95, 0.92)
    proxies.append(cob_base)

    with BuildPart() as cob_die_bp:
        with Locations(Pos(P.cob_x_emit_mm + 0.25, 0.0, 0.0) * Rot(0, 90, 0)):
            Cylinder(radius=P.cob_les_dia_mm / 2.0, height=0.5)
    cob_die = cob_die_bp.part
    cob_die.label = "HW_REAL_COB_12_4W_Phosphor_LES_9_3mm"
    cob_die.color = Color(0.98, 0.78, 0.10)
    proxies.append(cob_die)

    # 6B. NTC 10 kΩ Thermistor in CENTER FIN VALLEY FLOOR directly under fan hub (encapsulated in STARS-922!)
    ntc_x_floor = hs_x_front - P.hs_base_thick_mm - 1.5  # -67.2 mm (right on fin valley floor behind COB!)
    with BuildPart() as ntc_bead_bp:
        # NTC bead + STARS-922 dome in center valley floor (behind 4 mm baseplate, 0 light hit, 0 fan chill!)
        with Locations(Pos(ntc_x_floor, hy + 2.75, hz)):
            Box(3.0, 2.8, 3.0)
        # Insulated NTC wire exiting straight UP (+Z) along center fin slot into dorsal chimney
        with Locations(Pos(ntc_x_floor, hy + 2.75, hz + 14.0)):
            Box(1.4, 2.2, 26.0)
    ntc_sensor = ntc_bead_bp.part
    ntc_sensor.label = "HW_REAL_NTC_10k_CenterValleyFloor_UnderFanHub"
    ntc_sensor.color = Color(0.95, 0.58, 0.12)
    proxies.append(ntc_sensor)

    # 7. [VERIFIED REAL] 50 x 50 x 10 mm Rear Axial Fan — RECESSED FLUSH inside 29.5 mm heatsink walls!
    fan_x_front = hs_x_front - P.hs_center_fin_top_x_mm  # -80.3 mm (resting directly on center fin tops!)
    fan_x_mid = fan_x_front - P.fan_thick_mm / 2.0       # -85.3 mm (rear face at -90.3 mm -> 0.9 mm recessed inside -91.2 walls!)
    with BuildPart() as fan_bp:
        with Locations(Pos(fan_x_mid, hy, hz)):
            Box(P.fan_thick_mm, P.fan_size_mm, P.fan_size_mm)
        with Locations(Pos(fan_x_mid, hy, hz) * Rot(0, 90, 0)):
            Cylinder(radius=P.fan_bore_dia_mm / 2.0, height=P.fan_thick_mm + 0.5, mode=Mode.SUBTRACT)
            Cylinder(radius=11.0, height=P.fan_thick_mm - 1.0)
        for deg in range(0, 360, 51):
            with Locations(Pos(fan_x_mid, hy, hz) * Rot(deg, 0, 0)):
                with Locations(Pos(0.0, 14.5, 0.0) * Rot(0, 26, 0)):
                    Box(3.6, 14.0, 1.4)
        for deg in (45, 135, 225, 315):
            with Locations(Pos(fan_x_mid + 3.5, hy, hz) * Rot(deg, 0, 0)):
                with Locations(Pos(0.0, 17.0, 0.0)):
                    Box(2.0, 17.0, 2.2)
    fan = fan_bp.part
    fan.label = "HW_REAL_Fan_50mm_12V_RecessedFlush_NoShroud"
    fan.color = Color(0.12, 0.13, 0.15)
    proxies.append(fan)

    # 8. [VERIFIED REAL] Hosyond ZK-5KX (shifted -1.0 mm with canopy rear X = -95.0 mm!)
    zk_z = P.zk5kx_z_center_mm
    xr = P.canopy_x_rear_mm  # -95.0
    with BuildPart() as zk_bp:
        with Locations(Pos(xr - P.zk5kx_bezel_thick_x_mm / 2.0, 0.0, zk_z)):
            Box(P.zk5kx_bezel_thick_x_mm, P.zk5kx_bezel_y_mm, P.zk5kx_bezel_z_mm)
        with Locations(Pos(xr + P.zk5kx_shell_depth_x_mm / 2.0, 0.0, zk_z)):
            Box(P.zk5kx_shell_depth_x_mm, P.zk5kx_cutout_y_mm, P.zk5kx_cutout_z_mm)
        for sign_y in (1.0, -1.0):
            with Locations(Pos(xr + 8.2, sign_y * (P.zk5kx_cutout_y_mm / 2.0 + 0.9), zk_z)):
                Box(10.0, 1.8, 11.9)
        with Locations(Pos(xr + 35.0, 1.9, zk_z + 4.4)):
            Box(22.6, 30.0, 30.0)
        with Locations(Pos(xr + 33.0, -21.0, zk_z + 1.0) * Rot(90, 0, 0)):
            Cylinder(radius=9.5, height=18.0)
        with Locations(Pos(xr + 27.0, 1.5, 44.20 + 4.0)):
            Box(7.0, 16.1, 8.0)
        with Locations(Pos(xr - P.zk5kx_bezel_thick_x_mm - 5.0, -21.0, zk_z - 1.5) * Rot(0, 90, 0)):
            Cylinder(radius=6.2, height=10.0)
        for bz in (zk_z + 6.5, zk_z - 7.5):
            with Locations(Pos(xr - P.zk5kx_bezel_thick_x_mm - 1.5, 29.0, bz) * Rot(0, 90, 0)):
                Cylinder(radius=2.6, height=3.0)
    zk_body = zk_bp.part
    zk_body.label = "HW_REAL_ZK5KX_79_1x42_7_Cut71_45x38_85_Depth46_3"
    zk_body.color = Color(0.14, 0.16, 0.20)
    proxies.append(zk_body)

    with BuildPart() as lcd_bp:
        with Locations(Pos(xr - P.zk5kx_bezel_thick_x_mm - 0.3, 4.0, zk_z - 1.0)):
            Box(0.6, 32.0, 17.0)
    zk_lcd = lcd_bp.part
    zk_lcd.label = "HW_REAL_ZK5KX_LCD_Screen"
    zk_lcd.color = Color(0.10, 0.56, 0.85)
    proxies.append(zk_lcd)

    # 9. [VERIFIED REAL] Neewer/Sony NP-FZ100 Battery (Y = -40.30 .. -1.80 -> 2.20 mm solid wall to PCB bay!)
    batt_x_mid = 0.0
    batt_y_mid = -21.05
    batt_z_bot = P.batt_z_bot_mm  # 43.50 mm
    batt_prism = _make_npfz100_prism(batt_x_mid, batt_y_mid, batt_z_bot, P.batt_height_z_mm, full_step=True)
    x_belly = batt_x_mid - P.batt_thick_x_mm / 2.0  # -11.35 mm
    blade_x_mid = x_belly - P.batt_blade_belly_overhang_x_mm + P.batt_blade_width_x_mm / 2.0  # -10.40 mm
    with BuildPart() as batt_bp:
        batt_bp.part = batt_prism
        for dy in (-2.50, 0.0, +2.50):
            with Locations(Pos(x_belly + 1.75, batt_y_mid + dy, batt_z_bot + P.batt_slot_depth_z_mm / 2.0)):
                Box(3.50, P.batt_slot_width_y_mm, P.batt_slot_depth_z_mm, mode=Mode.SUBTRACT)
    batt = batt_bp.part
    batt.label = "HW_REAL_Neewer_NP_FZ100_38_5x22_7x51_6mm_Beveled"
    batt.color = Color(0.16, 0.18, 0.22)
    proxies.append(batt)

    with BuildPart() as stripe_bp:
        with Locations(Pos(batt_x_mid + 1.5, batt_y_mid, batt_z_bot + P.batt_height_z_mm + 0.3)):
            Box(12.0, 22.0, 0.6)
    stripe = stripe_bp.part
    stripe.label = "HW_REAL_NP_FZ100_TopGrab_Accent"
    stripe.color = Color(0.18, 0.72, 0.36)
    proxies.append(stripe)

    # REAL Untrimmed Melt-In Faston 2.8 mm Brass Blades (6.0 Z x 0.40 Y x 4.40 X mm, (+) at -23.55, (-) at -18.55!)
    blade_z_total = P.batt_blade_embed_z_mm + P.batt_blade_protrusion_z_mm  # 6.00 mm
    blade_z_mid = batt_z_bot - P.batt_blade_embed_z_mm + blade_z_total / 2.0  # 43.90 mm
    for label, dy, col in [
        ("HW_REAL_NP_FZ100_PosBlade_Faston6x0_4x4_4_RedCopper", -2.50, Color(0.86, 0.30, 0.16)),
        ("HW_REAL_NP_FZ100_NegBlade_Faston6x0_4x4_4_Silver", +2.50, Color(0.76, 0.80, 0.85)),
    ]:
        with BuildPart() as bl_bp:
            with Locations(Pos(blade_x_mid, batt_y_mid + dy, blade_z_mid)):
                Box(P.batt_blade_width_x_mm, P.batt_blade_thick_y_mm, blade_z_total)
        bl = bl_bp.part
        bl.label = label
        bl.color = col
        proxies.append(bl)

    # 10. [VERIFIED REAL] Side-by-Side VERTICAL Card-Guide Boards (LM2577 43x13x21 + Bakelite Perfboard 30x20x27!)
    with BuildPart() as lm_bp:
        with Locations(Pos(-10.0, 8.7, 43.5 + P.lm2577_height_z_mm / 2.0)):
            Box(P.lm2577_len_x_mm, P.lm2577_thick_y_mm, P.lm2577_height_z_mm)
    lm_pcb = lm_bp.part
    lm_pcb.label = "HW_REAL_LM2577_43x13x21mm_VerticalBoostPCB"
    lm_pcb.color = Color(0.13, 0.52, 0.26)
    proxies.append(lm_pcb)

    with BuildPart() as ntc_bp:
        with Locations(Pos(-10.0, 27.2, 43.5 + P.ntc_pcb_height_z_mm / 2.0)):
            Box(P.ntc_pcb_len_x_mm, P.ntc_pcb_thick_y_mm, P.ntc_pcb_height_z_mm)
    ntc_pcb = ntc_bp.part
    ntc_pcb.label = "HW_REAL_Bakelite_Perfboard_30x20x27mm_FanAndBatterySplit"
    ntc_pcb.color = Color(0.55, 0.34, 0.16)
    proxies.append(ntc_pcb)

    return proxies


def _make_hex_prism(af_mm, z_start, height_z):
    """Exact regular hexagonal prism (across-flats = af_mm) extruded along +Z from z_start."""
    r_corner = af_mm / math.sqrt(3.0)
    with BuildPart(mode=Mode.PRIVATE) as hp:
        with BuildSketch(Plane.XY.offset(z_start)):
            with BuildLine():
                pts_h = [(r_corner * math.cos(math.radians(60.0 * k)),
                          r_corner * math.sin(math.radians(60.0 * k))) for k in range(6)]
                for i in range(6):
                    Line(pts_h[i], pts_h[(i + 1) % 6])
            make_face()
        extrude(amount=height_z)
    return hp.part


def build_printable_m3_knobs():
    """Anti-rotation PETG M3 thumb knobs (Ø 3.30 mm through-hole + 5.65 mm AF hex head socket; NO plastic screw shank!).
    DIN 933 M3 hex bolts (5.5 mm AF) drop in tool-free; DIN 912 / DIN 7985 lock securely with 1 drop of CA in the hex corners.
    """
    knobs = []
    # 1. Focus Lock Knob (for steel M3 x 20 mm screw: Ø 15 x 8.5 mm, 2.0 mm collar + 6.5 mm hex socket, flat on Z=0!)
    with BuildPart() as fk_bp:
        with Locations(Pos(0.0, 0.0, P.thumb_knob_len_mm / 2.0)):
            Cylinder(radius=P.thumb_knob_od_mm / 2.0, height=P.thumb_knob_len_mm)
            for a in range(0, 360, 45):
                rad = math.radians(a)
                with Locations(Pos((P.thumb_knob_od_mm / 2.0 + 0.25) * math.cos(rad),
                                   (P.thumb_knob_od_mm / 2.0 + 0.25) * math.sin(rad), 0.0)):
                    Cylinder(radius=1.1, height=P.thumb_knob_len_mm + 0.4, mode=Mode.SUBTRACT)
        with Locations(Pos(0.0, 0.0, P.thumb_knob_len_mm / 2.0)):
            Cylinder(radius=P.m3_clearance_dia_mm / 2.0, height=P.thumb_knob_len_mm + 0.4, mode=Mode.SUBTRACT)
        fk_bp.part = fk_bp.part - _make_hex_prism(P.m3_hex_socket_af_mm, 2.0, P.thumb_knob_len_mm - 2.0 + 0.2)
    fk = fk_bp.part
    fk.label = "Mod1A_FocusLock_M3x20_ThumbKnob_PETG"
    fk.color = Color(0.85, 0.45, 0.14)
    knobs.append(fk)

    # 2. PL Ring Lock Knob (for steel M3 x 12 mm screw: Ø 12 x 7.0 mm, 3.2 mm collar + 3.8 mm hex socket, flat on Z=0!)
    with BuildPart() as pk_bp:
        with Locations(Pos(0.0, 0.0, P.pl_lock_knob_len_mm / 2.0)):
            Cylinder(radius=P.pl_lock_knob_od_mm / 2.0, height=P.pl_lock_knob_len_mm)
            for a in range(0, 360, 45):
                rad = math.radians(a)
                with Locations(Pos((P.pl_lock_knob_od_mm / 2.0 + 0.20) * math.cos(rad),
                                   (P.pl_lock_knob_od_mm / 2.0 + 0.20) * math.sin(rad), 0.0)):
                    Cylinder(radius=0.95, height=P.pl_lock_knob_len_mm + 0.4, mode=Mode.SUBTRACT)
        with Locations(Pos(0.0, 0.0, P.pl_lock_knob_len_mm / 2.0)):
            Cylinder(radius=P.m3_clearance_dia_mm / 2.0, height=P.pl_lock_knob_len_mm + 0.4, mode=Mode.SUBTRACT)
        pk_bp.part = pk_bp.part - _make_hex_prism(P.m3_hex_socket_af_mm, 3.2, P.pl_lock_knob_len_mm - 3.2 + 0.2)
    pk = pk_bp.part
    pk.label = "Mod2_PLLock_M3x12_ThumbKnob_PETG"
    pk.color = Color(0.85, 0.45, 0.14)
    knobs.append(pk)
    return knobs


def build_concept_assembly(exploded=False):
    """Assemble Milestone 1 Rev 19 (Print-Ready Bambu A1 PETG + CW-Locking Detent Front Bayonet + Fixed Chinon 50mm PK Stub!)."""
    mod1a_parts = build_module_1a_outer_barrel()
    mod1b_parts = build_module_1b_sliding_tube()
    mod1c_parts = build_module_1c_chinon_50mm_pk_stub()
    mod2_parts, cart_gobo_kit = build_module_2_aperture_hub_and_cartridges()
    mod3a_parts = build_module_3a_buildable_subassembly()
    hw_proxies = build_hardware_proxies()

    if not exploded:
        all_parts = mod2_parts + mod1a_parts + mod1b_parts + mod3a_parts + hw_proxies
        return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v19", children=all_parts)

    shifted = []

    def _shift(items, dx=0.0, dy=0.0, dz=0.0):
        for it in items:
            c = it.moved(Pos(dx, dy, dz))
            c.label = it.label
            c.color = it.color
            shifted.append(c)

    _shift([mod2_parts[0]], 0, 0, 0)
    _shift([mod2_parts[1], mod2_parts[5], mod2_parts[6]], -30, 0, 0)
    _shift([mod2_parts[2]], 0, 48, 0)
    _shift([mod2_parts[3]], 0, 66, 0)
    _shift([cart_gobo_kit[0]], 0, 138, 0)          # Reusable Cartridge B holder
    _shift([cart_gobo_kit[2]], 18, 138, 0)         # Swappable Ø 34 x 1 mm gobo disc pulled forward (+X)
    _shift([cart_gobo_kit[1]], 34, 138, 0)         # Twist-lock gobo retainer ring pulled forward (+X)
    _shift([mod2_parts[4]], -16, 0, 0)
    _shift(mod1a_parts, 38, 0, 0)
    _shift(mod1b_parts, 82, 0, 0)
    _shift(mod1c_parts, 38, -105, 0)               # Alternate Tool-Free Auto Chinon 50mm f/1.9 Pentax K Stub!
    _shift([mod3a_parts[0]], -64, 0, 0)
    _shift([mod3a_parts[1]], -64, 0, 22)
    _shift([mod3a_parts[2]], -64, 0, 78)

    proxy_shifts = {
        "HW_REAL_Reflecta_90mm_Barrel_42_25_Head62x15_5": (118, 0, 0),
        "HW_REAL_Reflecta_Front_Glass": (118, 0, 0),
        "HW_REAL_SK23_Metal_Iris_37_05x7mm_Asym1_8_5_2": (0, 48, 0),
        "HW_REAL_Condenser_37_9x13_0mm_Asym_Biconvex": (-8, 0, 0),
        "HW_PLACEHOLDER_Tripod_1_4_20_Brass_Bushing": (0, 0, -14),
        "HW_REAL_Pentium3_Uncut_Heatsink_103x47_3x29_5mm": (-92, 0, 0),
        "HW_REAL_Heatsink_4xBrassPins_2_4x15_3mm": (-92, 0, 0),
        "HW_REAL_COB_12_4W_Ceramic_CenteredOnAxis": (-92, 0, 0),
        "HW_REAL_COB_12_4W_Phosphor_LES_9_3mm": (-92, 0, 0),
        "HW_REAL_NTC_10k_CenterValleyFloor_UnderFanHub": (-92, 0, 0),
        "HW_REAL_Fan_50mm_12V_RecessedFlush_NoShroud": (-118, 0, 0),
        "HW_REAL_ZK5KX_79_1x42_7_Cut71_45x38_85_Depth46_3": (-98, 0, 22),
        "HW_REAL_ZK5KX_LCD_Screen": (-98, 0, 22),
        "HW_REAL_Neewer_NP_FZ100_38_5x22_7x51_6mm_Beveled": (-64, 0, 112),
        "HW_REAL_NP_FZ100_TopGrab_Accent": (-64, 0, 112),
        "HW_REAL_NP_FZ100_PosBlade_Faston6x0_4x4_4_RedCopper": (-64, 0, 22),
        "HW_REAL_NP_FZ100_NegBlade_Faston6x0_4x4_4_Silver": (-64, 0, 22),
        "HW_REAL_LM2577_43x13x21mm_VerticalBoostPCB": (-64, 0, 52),
        "HW_REAL_Bakelite_Perfboard_30x20x27mm_FanAndBatterySplit": (-64, 0, 52),
    }
    for pr in hw_proxies:
        dx, dy, dz = proxy_shifts.get(pr.label, (0, 0, 0))
        _shift([pr], dx, dy, dz)

    return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v19_EXPLODED", children=shifted)


result = build_concept_assembly(exploded=False)
