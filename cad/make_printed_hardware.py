"""
Generate ready-to-print .3mf files for all printable standoffs/sleeves, spacers,
and cast-acrylic M4 washers (HIVE QUEEN v111426zf).

Outputs into cad/3MF/v12/printed_hardware/:
  - Individual .3mf files for every spacer/sleeve/washer
  - ALL_PRINTED_HARDWARE_KIT_PLATE.3mf (all 49 pieces laid out on 1 Bambu plate)

Run:
  uv run -q --with manifold3d --with trimesh --with numpy --with lxml --with networkx --with scipy python cad/make_printed_hardware.py
"""
import os
import math
import numpy as np
import manifold3d as m3d
import trimesh

OUT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/cad/3MF/v12/printed_hardware"
os.makedirs(OUT, exist_ok=True)


def make_tube(id_mm: float, od_mm: float, length_mm: float, segs: int = 64, chamfer: float = 0.35) -> m3d.Manifold:
    """Hollow cylinder resting on Z=0 with small outer end chamfers for clean elephant-foot tolerance."""
    r_out = od_mm / 2.0
    r_in = id_mm / 2.0
    ch = min(chamfer, (r_out - r_in) * 0.35, length_mm * 0.25)
    # Outer revolved profile with subtle end chamfers
    outer = m3d.Manifold.cylinder(length_mm, r_out, r_out, segs)
    if ch >= 0.15 and length_mm >= 3.0:
        # Chamfered outer solid: bottom frustum + mid cylinder + top frustum
        b = m3d.Manifold.cylinder(ch, r_out - ch, r_out, segs)
        m = m3d.Manifold.cylinder(length_mm - 2 * ch, r_out, r_out, segs).translate([0, 0, ch])
        t = m3d.Manifold.cylinder(ch, r_out, r_out - ch, segs).translate([0, 0, length_mm - ch])
        outer = b + m + t
    bore = m3d.Manifold.cylinder(length_mm + 2.0, r_in, r_in, segs).translate([0, 0, -1.0])
    return outer - bore


def to_trimesh(mf: m3d.Manifold) -> trimesh.Trimesh:
    mesh = mf.to_mesh()
    verts = np.asarray(mesh.vert_properties, dtype=np.float64)[:, :3]
    faces = np.asarray(mesh.tri_verts, dtype=np.int64)
    tm = trimesh.Trimesh(vertices=verts, faces=faces, process=True)
    tm.fix_normals()
    assert tm.is_watertight, "Generated mesh is not watertight!"
    return tm


PARTS = [
    # (filename, id_mm, od_mm, length_mm, qty, description, bolt_stack)
    ("shooter_spring_pin_sleeve_12mm.3mf", 4.3, 6.5, 12.0, 2,
     "Shooter spring fixed pin sleeves at (-76,300) [replaces 1501-0006-0120]",
     "M4x25 BH (or M4x25 SHCS) inboard -> 6.35 acrylic -> 12mm sleeve -> washer + M4 nylock outboard"),
    ("gecko1_spring_pin_sleeve_18mm.3mf", 3.3, 6.0, 18.0, 1,
     "Gecko 1 fixed spring pin sleeve on right shroud [replaces 1502-0006-0180]",
     "M3x25 SHCS + M3 washer -> 18mm sleeve -> 8.0mm blind M3 insert (6.5mm engagement)"),
    ("right_stop_plate_head_spacer_10mm.3mf", 4.3, 8.0, 10.0, 2,
     "External head spacer(s) under right intake stop-plate bolt(s) [replaces 1502-0006-0100]",
     "Front (172,136): M4x75 + 10mm spacer -> 56mm stack -> M4 nylock (9mm inboard, 7mm clear of arm)"),
    ("intake_upper_stop_sleeve_24mm.3mf", 4.3, 8.0, 24.0, 2,
     "Intake upper hard-stop sleeves at (140,136) [replaces 1516-4008-0240]",
     "Left: M4x40 + nylock (39.4mm stack). Right: M4x90 / M4 threaded rod + nylock through 56mm+24mm"),
    ("intake_lower_stop_sleeve_left_32mm.3mf", 4.3, 10.0, 32.0, 1,
     "Left intake lower hard-stop sleeve at (164,104) [replaces 1516-0320 + 2x 1522-0120]",
     "Left: M4x40 + nylock (2.5mm web + 32mm sleeve + 5mm nylock = 39.5mm -> flush at Y=95, 3mm clear of belt!)"),
    ("intake_lower_stop_sleeve_right_75mm.3mf", 4.3, 10.0, 75.0, 1,
     "Right intake lower hard-stop sleeve at (164,104) [replaces 1516-0430+0320+2808+1522]",
     "Right: M4x90 / M4 threaded rod (85mm cut) + nylock on BOTH ends (48mm upright + 27mm arm stop = 75mm)"),
    ("acrylic_m4_washer_1mm.3mf", 4.3, 9.0, 1.0, 40,
     "Cast-acrylic M4 load-spreading washers (27 acrylic + 6 left sign shims + 7 spares)",
     "Use on ALL cast acrylic holes & left-bottom sign shims ONLY (keep STEEL M4 washers on M5-M8 pinch bolts!)"),
]

plate_meshes = []
cx, cy = 0.0, 0.0
row_h = 0.0
MAX_ROW_W = 140.0
GAP = 4.0

print("=== GENERATING PRINTED HARDWARE .3MF FILES ===")
total_vol = 0.0
for fn, id_mm, od_mm, length_mm, qty, desc, stack in PARTS:
    mf = make_tube(id_mm, od_mm, length_mm)
    tm = to_trimesh(mf)
    out_p = os.path.join(OUT, fn)
    tm.export(out_p)
    vol_cm3 = tm.volume / 1000.0
    total_vol += vol_cm3 * qty
    print(f"  OK {fn:42s} | ID={id_mm:.1f} OD={od_mm:.1f} L={length_mm:4.1f}mm | qty={qty:2d} | {vol_cm3:.2f} cm3 ea | watertight={tm.is_watertight}")
    for q in range(qty):
        if cx + od_mm > MAX_ROW_W:
            cx = 0.0
            cy += row_h + GAP
            row_h = 0.0
        copy = tm.copy()
        copy.apply_translation([cx + od_mm / 2.0, cy + od_mm / 2.0, 0.0])
        plate_meshes.append((f"{fn[:-4]}_{q+1}", copy))
        cx += od_mm + GAP
        row_h = max(row_h, od_mm)

# Export single combined Bambu plate 3MF (centered around origin)
scene = trimesh.Scene()
all_b = np.vstack([m.bounds for _, m in plate_meshes])
mid_x = (all_b[:, 0].min() + all_b[:, 0].max()) / 2.0
mid_y = (all_b[:, 1].min() + all_b[:, 1].max()) / 2.0
for name, m in plate_meshes:
    m.apply_translation([-mid_x, -mid_y, 0.0])
    scene.add_geometry(m, node_name=name, geom_name=name)

plate_path = os.path.join(OUT, "ALL_PRINTED_HARDWARE_KIT_PLATE.3mf")
scene.export(plate_path)
ext = scene.extents
print(f"\nCOMBINED PLATE: {plate_path}")
print(f"  Pieces={len(plate_meshes)} | Footprint={ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm | Total solid vol={total_vol:.1f} cm3 (~{total_vol*1.30:.0f} g PETG-CF)")
