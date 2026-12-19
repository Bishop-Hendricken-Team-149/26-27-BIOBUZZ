"""
Independent physical-build review (v111426zf) — STAGED zero-purchase print fixes.

Writes NEW files only, to cad/out/ir_review/staged_3mf/ (nothing in cad/3MF/v12 or Fusion is touched):

  1. sprung_magazine_shroud_left_FIXED.3mf
       = current cad/3MF/v12/sprung_magazine_shroud_left.3mf with a D-flat cut on each of the 3 non-port
         standoff towers so no tower is closer than 11.9 mm to its sensor centre along the ear axis.
         (Live B-Rep: towers graze the REV case nose ends by 0.40-0.44 mm laterally.)
  2. lip_color_sensor_flipped_adapter_FIXED.3mf
       = current adapter with (a) the same 11.9 mm D-flat on its non-port tower (0.23 mm graze) and
         (b) its top-front corner trimmed to a R26 arc about the intake front-roller axis at rest
         (live B-Rep: the corner sits 3.5 mm inside TPU wheel 5 at rest = 36.6 mm3 overlap).
  3. rex_retention_collars_10x.3mf
       9x 8 mm-wide printed 8 mm-REX collars (OD 20, captive M3 nut + M3x6 set screw) + 1x 5 mm-wide nutless
       collar (2.5 mm pilot, M3x6 set screw self-taps into the plastic) for the 5.5 mm G407 right gap,
         for the shafts that currently have NO axial retention (see review report).

Coordinates: shroud cuts in robot frame (cad/tmp/sprung_magazine_shroud_left_robot.stl), adapter cuts in the
adapter's own print frame (robot X = x + 166.3, robot Y = z + 61.0, robot Z = y + 43.5).

Run:  uv run -q --with trimesh --with manifold3d --with numpy --with lxml --with networkx --with scipy python cad/ir_stage_fixes.py
"""
import os
import numpy as np
import trimesh
import manifold3d as m3d

REPO = "C:/Users/danu0/Downloads/26-27-BIOBUZZ"
OUT = f"{REPO}/cad/out/ir_review/staged_3mf"
os.makedirs(OUT, exist_ok=True)

CLR = 11.9          # min distance tower <-> sensor centre along ear axis (REV case nose half-length = 11.47 mm)


def to_m3d(tm):
    return m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(tm.vertices, dtype=np.float32),
                                 tri_verts=np.asarray(tm.faces, dtype=np.uint32)))


def to_tm(man):
    mm = man.to_mesh()
    tm = trimesh.Trimesh(vertices=np.asarray(mm.vert_properties, dtype=np.float64),
                         faces=np.asarray(mm.tri_verts, dtype=np.int64), process=False)
    tm.fix_normals()
    return tm


def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def check(tm, name):
    lumps = len(tm.split(only_watertight=False))
    assert tm.is_watertight, f"{name} not watertight"
    assert lumps == 1, f"{name} has {lumps} lumps"
    return lumps


# ---------------------------------------------------------------- 1. shroud (robot frame)
robot = trimesh.load(f"{REPO}/cad/tmp/sprung_magazine_shroud_left_robot.stl", force="mesh")
cur3mf = trimesh.load(f"{REPO}/cad/3MF/v12/sprung_magazine_shroud_left.3mf", force="mesh")
assert abs(robot.volume - cur3mf.volume) < 5.0, "robot STL does not match the current shroud 3MF"
sh = to_m3d(robot)
sensors = [("throatColor", -9.6, 127.1, "Z"), ("ballCount1", 55.8, 99.8, "X"), ("ballCount2", 121.8, 71.8, "X")]
for nm, cx, cz, ax in sensors:
    if ax == "Z":   # non-port tower at cz + 16
        sh = sh - box(cx - 7.0, cx + 7.0, 54.0, 69.5, cz + 4.0, cz + CLR)
    else:           # non-port tower at cx + 16
        sh = sh - box(cx + 4.0, cx + CLR, 54.0, 69.5, cz - 7.0, cz + 7.0)
sh_tm = to_tm(sh)
check(sh_tm, "shroud")
R_flat = trimesh.transformations.rotation_matrix(np.radians(90.0), [1, 0, 0])
pr = robot.copy(); pr.apply_transform(R_flat); off = -pr.bounds[0]
sh_print = sh_tm.copy(); sh_print.apply_transform(R_flat); sh_print.apply_translation(off)
assert np.allclose(sh_print.bounds, cur3mf.bounds, atol=0.05), (sh_print.bounds, cur3mf.bounds)
sh_print.export(f"{OUT}/sprung_magazine_shroud_left_FIXED.3mf")
print(f"1) shroud FIXED: vol {cur3mf.volume/1000:.3f} -> {sh_print.volume/1000:.3f} cm3, bounds unchanged {sh_print.extents.round(2).tolist()}")

# ---------------------------------------------------------------- 2. lip adapter (print frame)
ad0 = trimesh.load(f"{REPO}/cad/3MF/v12/lip_color_sensor_flipped_adapter.3mf", force="mesh")
assert np.allclose(ad0.bounds, [[-22, -11, 0], [22, 16, 20.8]], atol=0.05)
ad = to_m3d(ad0)
ad = ad - box(4.0, CLR, -7.0, 7.0, 4.0, 19.0)                         # D-flat on non-port tower (local X=+16)
wheel = m3d.Manifold.cylinder(30.0, 26.0, 26.0, 160).translate([198.94 - 166.3, 76.5 - 43.5, -2.0])
ad = ad - wheel                                                       # R26 clearance arc about roller axis
ad_tm = to_tm(ad)
check(ad_tm, "adapter")
ad_tm.export(f"{OUT}/lip_color_sensor_flipped_adapter_FIXED.3mf")
print(f"2) lip adapter FIXED: vol {ad0.volume/1000:.3f} -> {ad_tm.volume/1000:.3f} cm3, extents {ad_tm.extents.round(2).tolist()}")

# ---------------------------------------------------------------- 3. printed REX collars


def rex_collar(length, od=20.0, nut=True):
    seg = 96
    body = m3d.Manifold.cylinder(length, od / 2, od / 2, seg)
    # rounded-hex REX bore: 8 mm REX = 3.5 mm to flats, r4.0 corners; +0.08 mm/flat print clearance
    apo, rc = 3.58, 4.08
    hexp = None
    for k in range(3):
        slab = box(-apo, apo, -20, 20, -1, length + 1).rotate([0, 0, 60.0 * k])
        hexp = slab if hexp is None else hexp ^ slab
    bore = hexp ^ m3d.Manifold.cylinder(length + 2, rc, rc, seg).translate([0, 0, -1])
    body = body - bore
    zc = length / 2.0
    # radial hole along +X: M3 clearance (captive-nut version) or 2.5 mm self-tap pilot (nutless 5 mm collar)
    rh = 1.6 if nut else 1.25
    hole = m3d.Manifold.cylinder(od, rh, rh, 32).rotate([0, 90, 0]).translate([0, 0, zc])
    body = body - hole
    if not nut:
        return body
    # captive M3 hex nut slot (5.5 AF x 2.4) at r 5.4..7.9, open to the top face for drop-in
    nut_af, nut_t = 5.75, 2.5
    hexn = None
    for k in range(3):
        slab = box(-20, 20, -nut_af / 2, nut_af / 2, -20, 20).rotate([60.0 * k, 0, 0])
        hexn = slab if hexn is None else hexn ^ slab
    hexn = hexn ^ box(-nut_t / 2, nut_t / 2, -10, 10, -10, 10)
    slot = hexn.translate([6.65, 0, zc]) + box(6.65 - nut_t / 2, 6.65 + nut_t / 2, -nut_af / 2, nut_af / 2, zc, length + 1)
    body = body - slot
    return body


parts = []
for i in range(9):
    parts.append(rex_collar(8.0).translate([(i % 5) * 24.0, (i // 5) * 24.0, 0]))
parts.append(rex_collar(5.0, nut=False).translate([4 * 24.0, 24.0, 0]))
plate = parts[0]
for p in parts[1:]:
    plate = plate + p
pl_tm = to_tm(plate)
assert pl_tm.is_watertight
assert len(pl_tm.split(only_watertight=False)) == 10, "each collar must be ONE solid"
pl_tm.export(f"{OUT}/rex_retention_collars_10x.3mf")
print(f"3) collars: 10 pcs, plate extents {pl_tm.extents.round(1).tolist()}, {pl_tm.volume/1000:.2f} cm3 total, lumps={len(pl_tm.split(only_watertight=False))}")
