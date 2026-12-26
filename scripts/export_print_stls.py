"""
REPRODUCIBLE STEP & BAMBU LAB A1 STL EXPORTER — Mini Leko Projector (Rev 19)

Generates from scripts/params_concept.py + scripts/build_concept_mockup.py:
  1. cad/CONCEPT_MOCKUP_milestone1_assembled.step  (36 solids)
  2. cad/CONCEPT_MOCKUP_milestone1_exploded.step   (40 solids)
  3. cad/CONCEPT_MOCKUP_milestone1_cutaway.step    (Y >= 0 half-section)
  4. cad/print_stls_rev19/01..16_*.stl             (16 print-ready Bambu Lab A1 PETG STLs, Z_min = 0.00 mm)
  5. cad/print_stls_rev19/test_slices/TS01a..TS03  (4 Phase-4 fit-check test slices, Z_min = 0.00 mm)

Run via GemCAD MCP (`cadquery_or_build123d_execute(script_path=..., skip_export=True)`)
or inside the GemCAD Python venv.
"""

import math
import os
import sys

_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO_DIR = os.path.dirname(_THIS_DIR)
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)

from build123d import (
    Box,
    BuildLine,
    BuildPart,
    BuildSketch,
    Compound,
    Cylinder,
    Line,
    Locations,
    Mode,
    Plane,
    Pos,
    Rot,
    export_step,
    export_stl,
    extrude,
    make_face,
)

import build_concept_mockup as bm
from params_concept import P

CAD_DIR = os.path.join(_REPO_DIR, "cad")
STL_DIR = os.path.join(CAD_DIR, "print_stls_rev19")
TS_DIR = os.path.join(STL_DIR, "test_slices")


def _drop_to_z0(shape, rot=None):
    """Optionally rotate shape, center X/Y roughly if desired, and seat exact bbox min Z at 0.00 mm."""
    s = shape.moved(rot) if rot is not None else shape
    bb = s.bounding_box()
    cx = 0.5 * (bb.min.X + bb.max.X)
    cy = 0.5 * (bb.min.Y + bb.max.Y)
    return s.moved(Pos(-cx, -cy, -bb.min.Z))


def _slice_x_slab(shape, x_min, x_max):
    """Extract an exact X-axis slab [x_min, x_max] from an assembly-coordinate solid."""
    with BuildPart(mode=Mode.PRIVATE) as cutter:
        with Locations(Pos(0.5 * (x_min + x_max), 0.0, 0.0)):
            Box(x_max - x_min, 160.0, 160.0)
    return shape & cutter.part


def _build_ts03_fit_block():
    """Phase-4 unified fit-check block (54 x 22 x 8 mm, 0.0 mm² overhang):
      - Ø 4.15 mm M3 brass heat-set insert pilot (6.5 mm deep)
      - Ø 2.60 mm heatsink brass retention pin socket (7.0 mm deep)
      - 2x 0.36 x 4.40 mm Faston melt-in slits at exact 5.00 mm C-to-C (4.0 mm deep)
      - 5.65 mm AF M3 hex-socket knob fit pocket (4.5 mm deep)
    """
    with BuildPart() as bp:
        with Locations(Pos(0.0, 0.0, 4.0)):
            Box(54.0, 22.0, 8.0)
        # 1. M3 heat-set insert pilot (Ø 4.15 mm, 6.5 mm deep from top Z=8.0)
        with Locations(Pos(-19.0, 0.0, 8.0 - 3.25)):
            Cylinder(
                radius=(P.m3_insert_od_mm + P.tol_m3_insert_undersize_mm) / 2.0,
                height=6.6,
                mode=Mode.SUBTRACT,
            )
        # 2. Heatsink brass pin socket (Ø 2.60 mm, 7.0 mm deep from top Z=8.0)
        with Locations(Pos(-7.0, 0.0, 8.0 - 3.5)):
            Cylinder(
                radius=(P.hs_pin_od_mm + P.tol_heatsink_pin_dia_mm) / 2.0,
                height=7.1,
                mode=Mode.SUBTRACT,
            )
        # 3. 2x Faston melt-in slits (0.36 x 4.40 mm, 5.00 mm C-to-C, 4.0 mm deep from top Z=8.0)
        for dy in (-P.batt_pin_spacing_y_mm / 2.0, P.batt_pin_spacing_y_mm / 2.0):
            with Locations(Pos(5.0, dy, 8.0 - 2.0)):
                Box(
                    P.batt_blade_width_x_mm,
                    P.batt_blade_thick_y_mm + P.tol_npfz100_meltin_slot_mm,
                    4.1,
                    mode=Mode.SUBTRACT,
                )
        # 4. Anti-rotation 5.65 mm AF M3 hex-socket test pocket (4.5 mm deep from top Z=8.0)
        r_corner = P.m3_hex_socket_af_mm / math.sqrt(3.0)
        with BuildPart(mode=Mode.PRIVATE) as hex_bp:
            with BuildSketch(Plane.XY.offset(8.0 - 4.5)):
                with BuildLine():
                    pts = [
                        (19.0 + r_corner * math.cos(math.radians(60.0 * k)),
                         r_corner * math.sin(math.radians(60.0 * k)))
                        for k in range(6)
                    ]
                    for i in range(6):
                        Line(pts[i], pts[(i + 1) % 6])
                make_face()
            extrude(amount=4.7)
        bp.part = bp.part - hex_bp.part
    part = bp.part
    part.label = "TS03_M3Insert_BrassPin_Faston_Hex_FitBlock"
    return part


def _make_cutaway(assembled_compound):
    """Slice away Y < 0.0 half-space to match the XZ section-cut STEP convention."""
    with BuildPart(mode=Mode.PRIVATE) as keep_bp:
        with Locations(Pos(10.0, 100.0, 25.0)):
            Box(320.0, 200.0, 220.0)
    keep = keep_bp.part
    cut_children = []
    for ch in assembled_compound.children:
        try:
            res = ch & keep
            solids = res.solids() if hasattr(res, "solids") else [res]
            for idx, s in enumerate(solids):
                if s.volume > 1e-3:
                    lbl = ch.label if idx == 0 else f"{ch.label}_{idx}"
                    s.label = lbl
                    s.color = ch.color
                    cut_children.append(s)
        except Exception:
            pass
    return Compound(label="MiniLeko_Milestone1_CONCEPT_MOCKUP_v19_CUTAWAY", children=cut_children)


def _export_stl_mesh(shape, path, linear_deflection=0.025, angular_deflection=0.10):
    export_stl(shape, path, tolerance=linear_deflection, angular_tolerance=angular_deflection)
    bb = shape.bounding_box()
    print(f"  Exported {os.path.relpath(path, _REPO_DIR)} | vol={shape.volume:.1f} mm3 | "
          f"H={bb.max.Z - bb.min.Z:.2f} mm | minZ={bb.min.Z:.3f}")


def main():
    os.makedirs(STL_DIR, exist_ok=True)
    os.makedirs(TS_DIR, exist_ok=True)

    print("=== 1. Building Rev 19 Assemblies & Exporting STEPs ===")
    assembled = bm.build_concept_assembly(exploded=False)
    exploded = bm.build_concept_assembly(exploded=True)
    cutaway = _make_cutaway(assembled)

    export_step(assembled, os.path.join(CAD_DIR, "CONCEPT_MOCKUP_milestone1_assembled.step"))
    export_step(exploded, os.path.join(CAD_DIR, "CONCEPT_MOCKUP_milestone1_exploded.step"))
    export_step(cutaway, os.path.join(CAD_DIR, "CONCEPT_MOCKUP_milestone1_cutaway.step"))
    print(f"  assembled solids={len(assembled.solids())}, exploded solids={len(exploded.solids())}, "
          f"cutaway solids={len(cutaway.solids())}")

    print("\n=== 2. Building Print Parts & Exporting 16 Rev 19 STLs ===")
    mod1a_parts = bm.build_module_1a_outer_barrel()
    mod1b_parts = bm.build_module_1b_sliding_tube()
    mod1c_parts = bm.build_module_1c_chinon_50mm_pk_stub()
    mod2_parts, cart_gobo_kit = bm.build_module_2_aperture_hub_and_cartridges()
    mod3a_parts = bm.build_module_3a_buildable_subassembly()
    knobs = bm.build_printable_m3_knobs()

    # Rotate -X flat on build plate (+X becomes +Z): Rot(0, -90, 0)
    rot_x_up = Rot(0, -90, 0)
    # Orient SK23 lever extension sleeve KNOB-DOWN on build plate so Ø6.4 -> Ø5.0 step has 0.0 mm² overhang!
    # Built along +cos(12)Y + sin(12)Z from stem (R=19.2) to knob (R=42.5).
    # Rotating +78° around X maps (0, cos12, sin12) -> (0, 0, +1); adding +180° flips knob to Z=0!
    rot_sk23_knob_down = Rot(180.0 + 78.0, 0.0, 0.0)
    # Lid flipped upside-down so flat Z=88.0 roof rests directly on bed Z=0.00
    rot_lid_upside = Rot(180.0, 0.0, 0.0)

    stl_specs = [
        ("01_Mod1A_OuterBarrel_QuickSwap_PETG.stl", mod1a_parts[0], rot_x_up),
        ("02_Mod1B_SlidingTube_Reflecta90mm_PETG.stl", mod1b_parts[0], rot_x_up),
        ("03_Mod1C_Chinon50mm_PentaxK_Stub_PETG.stl", mod1c_parts[0], rot_x_up),
        ("04_Mod2_Hub_FrontBayonet_CinemaPL_PETG.stl", mod2_parts[0], rot_x_up),
        ("05_Mod2_Part2E_CinemaPL_LockRing_PETG.stl", mod2_parts[1], rot_x_up),
        ("06_Mod2_CondenserRetainer_37_9mm_PETG.stl", mod2_parts[4], rot_x_up),
        ("07_Mod2_CartridgeA_SK23_PAUSE_AT_LAYER_PETG.stl", mod2_parts[2], rot_x_up),
        ("08_Mod2_SK23_LeverExtensionSleeve_PETG.stl", mod2_parts[3], rot_sk23_knob_down),
        ("09_Mod2_CartridgeB_ReusableGoboHolder_PETG.stl", cart_gobo_kit[0], rot_x_up),
        ("10_Mod2_CartridgeB_GoboRetainerRing_PETG.stl", cart_gobo_kit[1], rot_x_up),
        ("11_Mod2_CartridgeB_DemoGobo_6Pane_34x1mm_PETG.stl", cart_gobo_kit[2], rot_x_up),
        ("12_Mod3A_Part1_HeatsinkMount_4Pin_COB_PETG.stl", mod3a_parts[0], rot_x_up),
        ("13_Mod3A_Part3A_DorsalElectronicsTray_PETG.stl", mod3a_parts[1], None),
        ("14_Mod3A_Part3B_CanopyTopLid_4xM3_PETG.stl", mod3a_parts[2], rot_lid_upside),
        ("15_Mod1A_FocusLock_M3x20_ThumbKnob_PETG.stl", knobs[0], None),
        ("16_Mod2_PLLock_M3x12_ThumbKnob_PETG.stl", knobs[1], None),
    ]
    for fname, shape, rot in stl_specs:
        _export_stl_mesh(_drop_to_z0(shape, rot), os.path.join(STL_DIR, fname))

    print("\n=== 3. Exporting 4 Phase-4 Fit-Check Test Slices ===")
    ts01a = _slice_x_slab(mod2_parts[0], 7.75, 18.0)
    ts01b = _slice_x_slab(mod1a_parts[0], 10.0, 23.5)
    ts02 = _slice_x_slab(mod1c_parts[0], 35.0, 43.76)
    ts03 = _build_ts03_fit_block()

    ts_specs = [
        ("TS01a_FrontBayonet_MaleSpigot_Mod2_TestSlice.stl", ts01a, rot_x_up),
        ("TS01b_FrontBayonet_FemaleCollar_Mod1_TestSlice.stl", ts01b, rot_x_up),
        ("TS02_PentaxK_MountRing_Chinon50mm_TestSlice.stl", ts02, rot_x_up),
        ("TS03_M3Insert_BrassPin_Faston_FitBlock.stl", ts03, None),
    ]
    for fname, shape, rot in ts_specs:
        _export_stl_mesh(_drop_to_z0(shape, rot), os.path.join(TS_DIR, fname))

    print("\n=== EXPORT COMPLETE ===")


if __name__ == "__main__":
    main()
