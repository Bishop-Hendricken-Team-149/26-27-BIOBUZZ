"""
Generate the fixed, full-height 360-deg Ø37.8 mm PETG-CF split-clamp saddle for M8
(cad/3MF/v12/m8_magazine_motor_clamp_saddle_right.3mf) + preview PNG.

Exact robot-frame coordinates:
  - Baseplate on right 17-hole rail: X=[82.0, 126.0], Y=[-178.0, -132.5], Z=[72.05, 88.0]
  - 4x bottom blind 5.60 mm x 8.5 mm Ruthex M4 heat-set insert holes at exact rail grid:
      (96, -140), (96, -172), (112, -148), (112, -164)
  - 360-deg cylindrical split-clamp collar around M8 Yellow Jacket sleeve (OD 37.5 mm):
      Center (X=104.0, Z=121.0), Y=[-160.0, -136.0] (24.0 mm axial width)
      ID = 37.8 mm (R=18.9), OD = 48.0 mm (R=24.0 -> X=[80.0, 128.0], 4 mm clear of right upright!)
  - Top pinch-bolt ears: X=[94.0, 114.0] (20.0 mm stack), Y=[-160.0, -136.0], Z=[138.0, 156.0]
      2.5 mm split slot at X=[102.75, 105.25]
      2x 4.5 mm pinch holes along X at (Y=-153.0, Z=148.5) & (Y=-143.0, Z=148.5)
      -> 2x M4x30 SHCS (heads on -X rear!) + 4x METAL M4 washers + 2x M4 Nylocks!
"""
import os
import numpy as np
import trimesh

OUT_3MF = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/cad/3MF/v12/m8_magazine_motor_clamp_saddle_right.3mf"
OUT_PNG = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/cad/out/reprint_v111426zf/m8_magazine_motor_clamp_saddle_right.png"


def box(x0, x1, y0, y1, z0, z1):
    m = trimesh.creation.box(extents=[x1 - x0, y1 - y0, z1 - z0])
    m.apply_translation([(x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0])
    return m


def cyl_axis(cx, cy, cz, r, length, axis="z", secs=64):
    m = trimesh.creation.cylinder(radius=r, height=length, sections=secs)
    if axis == "x":
        m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [0, 1, 0]))
    elif axis == "y":
        m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1, 0, 0]))
    m.apply_translation([cx, cy, cz])
    return m


def build_m8_saddle():
    # 1. Rail baseplate (Z = 72.05 .. 88.0, Y = -178.0 .. -132.5)
    base = box(82.0, 126.0, -178.0, -132.5, 72.05, 88.0)
    # 2. Vertical structural pedestal FLUSH with Y = -132.5 (Y = -156.5 .. -132.5 -> ZERO overhang on print bed!)
    ped = box(82.0, 126.0, -156.5, -132.5, 82.0, 121.0)
    # 3. Full 360-deg cylindrical outer clamp ring FLUSH with Y = -132.5 (OD 48.0 mm, width 24.0 mm)
    ring = cyl_axis(104.0, -144.5, 121.0, 24.0, 24.0, axis="y", secs=96)
    # 4. Top split-clamp pinch-bolt ear block FLUSH with Y = -132.5 (20.0 mm across X, Z=138..156)
    ears = box(94.0, 114.0, -156.5, -132.5, 138.0, 156.0)

    solid = trimesh.boolean.union([base, ped, ring, ears], engine="manifold")

    cuts = []
    # Bore for Ø37.5 mm Yellow Jacket motor sleeve -> Ø37.8 mm (+0.3 mm slip-fit!)
    cuts.append(cyl_axis(104.0, -144.5, 121.0, 18.9, 30.0, axis="y", secs=96))
    # 2.5 mm top split slot from bore up through ears
    cuts.append(box(102.75, 105.25, -160.0, -130.0, 138.0, 158.0))
    # 2x Ø4.5 mm pinch-bolt holes through ears along X (centered cleanly in Y = -156.5..-132.5!)
    for hy in (-149.5, -139.5):
        cuts.append(cyl_axis(104.0, hy, 148.5, 2.25, 26.0, axis="x", secs=40))
    # 4x bottom blind Ø5.60 mm x 8.5 mm Ruthex M4 heat-set insert holes (exact rail pattern!)
    for hx, hy in ((96.0, -140.0), (96.0, -172.0), (112.0, -148.0), (112.0, -164.0)):
        cuts.append(cyl_axis(hx, hy, 72.05 + 4.25, 2.80, 9.0, axis="z", secs=40))

    cut_union = trimesh.boolean.union(cuts, engine="manifold")
    mesh = trimesh.boolean.difference([solid, cut_union], engine="manifold")
    mesh.fix_normals()
    assert mesh.is_watertight, "Not watertight!"
    assert len(mesh.split(only_watertight=False)) == 1, "Multiple lumps!"

    # Pre-orient for Bambu Studio: rotate +90 deg around X so the 100% FLUSH Y = -132.5 face sits FLAT on Z = 0!
    # (Y = -132.5 -> Z = 0; Y = -178.0 -> Z = +45.5 mm; entire baseplate + clamp ring + ears on Layer 1 -> ZERO supports!)
    bed_mesh = mesh.copy()
    R = trimesh.transformations.rotation_matrix(-np.pi / 2.0, [1, 0, 0])
    bed_mesh.apply_transform(R)
    # After -90 deg around X: (x, y, z) -> (x, z, -y), so y=-132.5 -> z=+132.5 (min Z!) and y=-178 -> z=+178 (max Z!)
    # Shift cleanly to sit on Z = 0 centered in X/Y!
    b0 = bed_mesh.bounds[0]
    bed_mesh.apply_translation([-b0[0], -b0[1], -b0[2]])

    scene = trimesh.Scene()
    scene.add_geometry(bed_mesh, node_name="m8_magazine_motor_clamp_saddle_right",
                       geom_name="m8_magazine_motor_clamp_saddle_right")
    scene.export(OUT_3MF)
    dims = bed_mesh.bounds[1] - bed_mesh.bounds[0]
    vol = bed_mesh.volume / 1000.0
    # Verify bottom face Z=0 spans full X (48 mm) AND full Y (83.95 mm) -> BOTH baseplate AND ring sit on Layer 1!
    z0_verts = bed_mesh.vertices[bed_mesh.vertices[:, 2] < 0.05]
    z0_span = z0_verts.max(axis=0) - z0_verts.min(axis=0)
    print(f"EXPORTED ZERO-SUPPORT FLUSH 3MF: {OUT_3MF}")
    print(f"  Bed Dims (X x Y x Z): {dims[0]:.1f} x {dims[1]:.1f} x {dims[2]:.1f} mm | Vol: {vol:.1f} cm^3 (~{vol*0.75*1.29:.0f} g PETG-CF)")
    print(f"  Layer-1 (Z=0) contact footprint: {z0_span[0]:.1f} x {z0_span[1]:.1f} mm (100% FLAT BASE + RING + EARS!)")
    return bed_mesh


def render_preview(mesh):
    import pyvista as pv
    pv.OFF_SCREEN = True
    faces = np.hstack([np.full((len(mesh.faces), 1), 3), mesh.faces]).ravel()
    pv_mesh = pv.PolyData(mesh.vertices, faces)
    pl = pv.Plotter(off_screen=True, window_size=(900, 700))
    pl.set_background("#F4F8FF")
    pl.add_mesh(pv_mesh, color="#DC2626", show_edges=True, edge_color="#0F172A", line_width=0.6)
    pl.add_text("FIXED M8 Full-Height 360-deg Split-Clamp Saddle (PETG-CF, Ø37.8 mm Bore)", position="upper_edge", font_size=11, color="#0F172A")
    ctr = mesh.bounds.mean(axis=0)
    pl.camera_position = [(ctr[0]+110, ctr[1]-110, ctr[2]+75), ctr, (0, 0, 1)]
    pl.screenshot(OUT_PNG)
    pl.close()
    print("PREVIEW SAVED:", OUT_PNG)


if __name__ == "__main__":
    m = build_m8_saddle()
    render_preview(m)
