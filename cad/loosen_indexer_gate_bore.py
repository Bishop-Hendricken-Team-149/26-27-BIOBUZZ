"""
Loosen the REX bore of indexer_stopper_gate_3prong_fingers.3mf (team report: 8 mm REX shaft won't pass).

Measured bore in the shipped 3MF: 7.04 mm across flats / 8.20 mm corners, necking to ~6.9 mm at mid-length,
which is an interference fit on 8 mm REX (7.0 mm flats) once FDM shrinks it.
New bore (same orientation, same axis X -78.15 / Z 93.19 along Y): 7.30 mm across flats (0.15 mm per flat),
corner circle 8.30 mm. That matches the clearance of the printed REX pulleys/collars that already fit.

Writes cad/3MF/v12/indexer_stopper_gate_3prong_fingers.3mf (old copy -> cad/tmp/ir_pre_regen/).
Run: uv run -q --with trimesh --with manifold3d --with numpy --with lxml --with networkx --with scipy python cad/loosen_indexer_gate_bore.py
"""
import os
import shutil
import numpy as np
import trimesh
import manifold3d as m3d

REPO = "C:/Users/danu0/Downloads/26-27-BIOBUZZ"
F = f"{REPO}/cad/3MF/v12/indexer_stopper_gate_3prong_fingers.3mf"
BK = f"{REPO}/cad/tmp/ir_pre_regen/indexer_stopper_gate_3prong_fingers.3mf"
CX, CZ = -78.15, 93.19          # bore axis (parallel to Y)
APO, RC = 3.65, 4.15            # half across-flats, corner radius
FLAT_NORMALS_DEG = (0.0, 60.0, 120.0)   # existing hex: corners at 30 + k*60 deg in the XZ plane

os.makedirs(os.path.dirname(BK), exist_ok=True)
if not os.path.exists(BK):
    shutil.copy2(F, BK)
src = trimesh.load(BK, force="mesh")


def to_m3d(tm):
    return m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(tm.vertices, dtype=np.float32),
                                 tri_verts=np.asarray(tm.faces, dtype=np.uint32)))


hexp = None
for th in FLAT_NORMALS_DEG:
    slab = m3d.Manifold.cube([2 * APO, 80.0, 40.0]).translate([-APO, -40.0, -20.0]).rotate([0.0, -th, 0.0])
    hexp = slab if hexp is None else hexp ^ slab
cyl = m3d.Manifold.cylinder(80.0, RC, RC, 96).rotate([90.0, 0.0, 0.0]).translate([0.0, 40.0, 0.0])
bore = (hexp ^ cyl).translate([CX, 0.0, CZ])

out = to_m3d(src) - bore
mm = out.to_mesh()
tm = trimesh.Trimesh(np.asarray(mm.vert_properties, dtype=np.float64), np.asarray(mm.tri_verts, dtype=np.int64), process=False)
tm.fix_normals()
assert tm.is_watertight and len(tm.split(only_watertight=False)) == 1
assert np.allclose(tm.bounds, src.bounds, atol=0.05)

# verify the new bore at 3 stations
for y in (-20.0, 0.0, 20.0):
    s = tm.section(plane_origin=[0, y, 0], plane_normal=[0, 1, 0])
    pts = np.vstack(list(s.discrete))
    r = np.linalg.norm(pts[:, [0, 2]] - [CX, CZ], axis=1)
    rb = r[r < 4.5]
    print(f"  y={y:+.0f}: bore r {rb.min():.3f}..{rb.max():.3f} mm (REX needs > 3.50 flats / 4.00 corners)")
tm.export(F)
print(f"wrote {F}: vol {src.volume/1000:.3f} -> {tm.volume/1000:.3f} cm3, bounds unchanged")
