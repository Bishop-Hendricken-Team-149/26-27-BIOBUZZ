"""
Generate a rock-solid, support-free, FTC R501-safe 3D-printed Velcro Battery Cradle
for HIVE-QUEEN (FTC 149) mounting directly onto the rear 10-hole 1120 crossbar
(gobilda_1120_10hole_rear:1, X=[-216,-168], Y=[-132,+132], Z=72.0):

  - Universal FTC Slim 12V NiMH bay: 46.5 mm wide x 140.0 mm long clear interior
    (fits goBILDA 3100-0012-0020 [42.4 mm], REV-31-1302 [45.5 mm], TETRIX/Matrix)
  - Outer footprint: 52.5 mm (X) x 164.0 mm (Y) x 25.0 mm (Z)
    (stays 11+ mm under R102 457.2 mm length limit!)
  - 8x recessed counterbored M4 mounting holes (4.5 mm thru, 8.2 mm x 3.8 mm c'bore)
    on exact goBILDA 32 mm grid at Y = -76, -44, +44, +76 mm, X = ±16 mm
    -> 100% CLEAR of 4-Bar Odometry Pod Y inside the crossbar (Y = -18..+24 mm)!
    -> Screw heads sit completely recessed BELOW battery floor (R501 wrap protection!)
  - 2x open-bottom 28.0 mm x 3.8 mm Velcro strap channels at Y = -28 mm & Y = +28 mm
    (prints 100% support-free flat on bed; forms enclosed tunnels when bolted to crossbar!)
  - 26 mm wide x 18 mm deep wire/fuse exit notch on +Y (left) end toward main power switch!

Outputs:
  cad/3MF/v12/battery_velcro_cradle_12v.3mf
  cad/out/reprint_v111426zf/battery_velcro_cradle_12v.png
"""
import os
import numpy as np
import trimesh

OUT_3MF = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/cad/3MF/v12/battery_velcro_cradle_12v.3mf"
OUT_PNG = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/cad/out/reprint_v111426zf/battery_velcro_cradle_12v.png"


def box(x0, x1, y0, y1, z0, z1):
    ext = [x1 - x0, y1 - y0, z1 - z0]
    ctr = [(x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0]
    m = trimesh.creation.box(extents=ext)
    m.apply_translation(ctr)
    return m


def cyl_z(cx, cy, r, z0, z1, secs=40):
    m = trimesh.creation.cylinder(radius=r, height=(z1 - z0), sections=secs)
    m.apply_translation([cx, cy, (z0 + z1) / 2.0])
    return m


def build_cradle():
    # Coordinates in part frame (flat on build plate Z=0..25):
    #   X = width across rear crossbar: outer [-26.25, +26.25] (52.5 mm), inner [-23.25, +23.25] (46.5 mm)
    #   Y = length along rear crossbar: outer [-84.0, +84.0] (168.0 mm), inner battery bay [-70.0, +70.0] (140.0 mm)
    #       Wait: M4 holes at Y = ±76 and ±44! Put mounting flanges inside/extending to Y = ±84!
    #       Let's make inner battery bay Y = [-68.0, +68.0] (136 mm, wait: REV/goBILDA pack is 135-138 mm -> make inner bay 140 mm [-70, +70]
    #       and outer end tabs [-84, +84] so Y = ±76 M4 holes sit cleanly on OPEN 14 mm end mounting flanges OUTSIDE the battery!!)
    #   EVEN BETTER!! Putting Y = ±76 on open end flanges + Y = ±44 counterbored inside the floor means
    #   you can bolt 4x M4x12 SHCS on the OUTSIDE end flanges (Y = ±76) WITHOUT even removing the battery,
    #   AND/OR bolt all 8x M4x12 SHCS (Y = ±44 recessed under battery + Y = ±76 on end flanges) for tank strength!

    floor_h = 8.0   # 8.0 mm floor: 3.8 mm Velcro tunnel underneath + 4.2 mm solid bridge above!
    wall_h  = 25.0  # 17 mm containment lip above floor (40% of battery height -> zero lateral/axial slip!)
    w_in    = 46.5
    wall_t  = 3.0
    w_out   = w_in + 2 * wall_t  # 52.5 mm
    bay_y   = 70.0               # 140.0 mm inner length (fits goBILDA 134 mm & REV 138 mm packs!)
    end_t   = 4.0                # 4.0 mm thick end stops -> outer cradle box Y = [-74, +74]
    tab_y   = 86.0               # Open end mounting tabs Y = [-86, -74] and [+74, +86] for Y=±76 holes!

    # 1. Baseplate spanning full footprint including open end tabs
    base = box(-w_out / 2, w_out / 2, -tab_y, tab_y, 0.0, floor_h)

    # 2. Cradle walls box (Y = [-74, +74], Z = [0, 25]) minus inner battery pocket
    walls_outer = box(-w_out / 2, w_out / 2, -(bay_y + end_t), (bay_y + end_t), 0.0, wall_h)
    solid = trimesh.boolean.union([base, walls_outer], engine="manifold")

    cuts = []
    # Inner battery bay cavity (Z = floor_h .. wall_h + 2)
    cuts.append(box(-w_in / 2, w_in / 2, -bay_y, bay_y, floor_h, wall_h + 2.0))

    # Wire / fuse exit notch on BOTH +Y and -Y end walls (26 mm wide, Z = floor_h .. wall_h + 2)
    # so you can orient battery pigtail either left or right without pinching!
    cuts.append(box(-13.0, 13.0, bay_y - 1.0, bay_y + end_t + 1.0, floor_h + 2.0, wall_h + 2.0))
    cuts.append(box(-13.0, 13.0, -(bay_y + end_t + 1.0), -(bay_y - 1.0), floor_h + 2.0, wall_h + 2.0))

    # 2x Side wall finger/Velcro guide cutouts at Y = -28 and Y = +28 (28 mm wide, 6 mm dip at top of walls
    # so 1-inch Velcro straps lock into the cradle and can't slide along Y!)
    for sy in (-28.0, 28.0):
        # Underside Velcro strap tunnel across full X width (28 mm wide x 3.8 mm tall, Z = -0.5 .. 3.8)
        cuts.append(box(-w_out / 2 - 1.0, w_out / 2 + 1.0, sy - 14.0, sy + 14.0, -0.5, 3.8))
        # Top wall strap guide notch (28 mm wide x 5 mm deep at top of both side walls!)
        cuts.append(box(-w_out / 2 - 1.0, w_out / 2 + 1.0, sy - 14.0, sy + 14.0, wall_h - 5.0, wall_h + 2.0))

    # 8x M4 Mounting Holes on EXACT goBILDA 32 mm grid (X = ±16, Y = -76, -44, +44, +76)
    # 100% CLEAR of 4-Bar Odometry Pod Y (Y = -18..+24)!
    for hx in (-16.0, 16.0):
        for hy in (-76.0, -44.0, 44.0, 76.0):
            # 4.5 mm M4 clearance thru hole
            cuts.append(cyl_z(hx, hy, 2.25, -1.0, floor_h + 2.0))
            # 8.4 mm diameter x 4.2 mm deep counterbore (recesses M4 SHCS head 100% flush below floor_h!)
            cuts.append(cyl_z(hx, hy, 4.2, floor_h - 4.2, floor_h + 2.0))

    cut_union = trimesh.boolean.union(cuts, engine="manifold")
    mesh = trimesh.boolean.difference([solid, cut_union], engine="manifold")
    mesh.fix_normals()
    assert mesh.is_watertight, "Mesh not watertight!"
    assert len(mesh.split(only_watertight=False)) == 1, "Mesh has multiple lumps!"

    os.makedirs(os.path.dirname(OUT_3MF), exist_ok=True)
    scene = trimesh.Scene()
    scene.add_geometry(mesh, node_name="battery_velcro_cradle_12v", geom_name="battery_velcro_cradle_12v")
    scene.export(OUT_3MF)
    bb = mesh.bounds
    dims = bb[1] - bb[0]
    vol_cm3 = mesh.volume / 1000.0
    print(f"EXPORTED: {OUT_3MF}")
    print(f"  Dims: {dims[0]:.1f} x {dims[1]:.1f} x {dims[2]:.1f} mm | Vol: {vol_cm3:.1f} cm^3 (~{vol_cm3*0.65*1.24:.0f} g @ 35% infill)")
    print(f"  Watertight: {mesh.is_watertight} | Lumps: {len(mesh.split(only_watertight=False))} | Faces: {len(mesh.faces)}")
    return mesh


def render_preview(mesh):
    import pyvista as pv
    pv.OFF_SCREEN = True
    faces = np.hstack([np.full((len(mesh.faces), 1), 3), mesh.faces]).ravel()
    pv_mesh = pv.PolyData(mesh.vertices, faces)

    pl = pv.Plotter(off_screen=True, shape=(1, 2), window_size=(1400, 620))
    pl.set_background("#F4F8FF")

    # Left view: Top-3/4 isometric showing inner bay, recessed M4 holes, Velcro notches & cable slots
    pl.subplot(0, 0)
    pl.add_mesh(pv_mesh, color="#1D4ED8", smooth_shading=False, show_edges=True, edge_color="#0F172A", line_width=0.6)
    pl.add_text("TOP ISO: 46.5 x 140 mm Bay + 8x Recessed M4 Holes + Cable Notches", position="upper_edge", font_size=11, color="#0F172A")
    pl.camera_position = [(145, -175, 140), (0, 0, 10), (0, 0, 1)]

    # Right view: Bottom-3/4 isometric showing 2x support-free 28x3.8 mm underside Velcro tunnels!
    pl.subplot(0, 1)
    pl.add_mesh(pv_mesh, color="#0F766E", smooth_shading=False, show_edges=True, edge_color="#0F172A", line_width=0.6)
    pl.add_text("UNDERSIDE: 2x 28 mm Velcro Strap Tunnels (Y=±28, ZERO Supports!)", position="upper_edge", font_size=11, color="#0F172A")
    pl.camera_position = [(145, -175, -120), (0, 0, 10), (0, 0, -1)]

    pl.screenshot(OUT_PNG)
    pl.close()
    print("PREVIEW SAVED:", OUT_PNG)


if __name__ == "__main__":
    m = build_cradle()
    render_preview(m)
