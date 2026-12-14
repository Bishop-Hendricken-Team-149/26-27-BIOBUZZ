import sys
import numpy as np, trimesh, pyvista as pv
FIL = {
    "PETG-CF (REQUIRED)": ("#374151", 1.0, "#d1d5db"),
    "PETG-CF (REC)": ("#475569", 1.0, "#cbd5e1"),
    "PETG / PLA+": ("#0EA5E9", 1.0, "#0c4a6e"),
    "PLA+ / PLA OK": ("#22C55E", 1.0, "#14532d"),
    "PLA+ / PLA OK (amber)": ("#F2A33A", 1.0, "#5a3a08"),
    "PLA / PETG OK (violet)": ("#A78BFA", 1.0, "#3b2a78"),
    "PLA / PETG OK (blue)": ("#8EC9EE", 0.78, "#1d4f73"),
    "PLA (AMS Red+White)": ("#DC2626", 1.0, "#7f1d1d"),
    "PLA (AMS Blue+White)": ("#2563EB", 1.0, "#1e3a8a"),
    "TPU 95A (REQUIRED)": ("#E5484D", 1.0, "#5c1215"),
    "PETG-CF (amber)": ("#F2A33A", 1.0, "#5a3a08"),
    "PETG (violet)": ("#A78BFA", 1.0, "#3b2a78"),
    "PETG (clear blue)": ("#8EC9EE", 0.7, "#1d4f73"),
    "PETG-CF": ("#4A5157", 1.0, "#c9d1d8"),
    "PETG": ("#94A3B8", 1.0, "#334155"),
    "PETG (cyan)": ("#22D3EE", 1.0, "#155E75"),
    "TPU": ("#E5484D", 1.0, "#5c1215"),
}
def render(path, fil, title, out):
    m = trimesh.load(path, force="mesh"); m.apply_translation(-m.bounds[0]); m.fix_normals()
    mesh = pv.PolyData(np.asarray(m.vertices), np.c_[np.full(len(m.faces), 3), m.faces].ravel())
    col, op, edge = FIL[fil]
    edges = mesh.extract_feature_edges(25, boundary_edges=True, non_manifold_edges=False, manifold_edges=False)
    p = pv.Plotter(off_screen=True, shape=(1, 2), window_size=(1400, 620), border=False, lighting="none")
    for i, v in enumerate(((1.0, -1.25, 0.85), (-1.1, 1.0, -0.55))):
        p.subplot(0, i); p.set_background("white")
        p.add_light(pv.Light(position=(v[0] * 5, v[1] * 5, 6), light_type="camera light", intensity=0.85))
        p.add_light(pv.Light(position=(-v[0] * 3, -v[1] * 2, 2), light_type="camera light", intensity=0.35))
        p.add_mesh(mesh, color=col, opacity=op, smooth_shading=False, ambient=0.32, diffuse=0.75, specular=0.3, specular_power=25)
        p.add_mesh(edges, color=edge, line_width=1.8)
        c = np.array(mesh.center); d = float(max(m.extents)) * 3
        p.camera_position = [tuple(c + np.array(v) * d), tuple(c), (0, 0, 1)]
        p.reset_camera(); p.camera.zoom(0.92)
        if i == 0:
            e = m.extents
            p.add_text(f"{title}   [{fil}]   {e[0]:.0f} x {e[1]:.0f} x {e[2]:.0f} mm", font_size=12, color="black", position="upper_left")
    p.screenshot(out); p.close()
if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
