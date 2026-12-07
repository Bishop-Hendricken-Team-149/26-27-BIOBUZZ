"""
Rebuild cad/LASER/package/ and cad/LASER/FTC149_laser_cut_acrylic_plates.zip
directly from the freshly generated cad/LASER/*.dxf + cad/LASER/CUT_SPEC.md + cad/out/laser_export.json.
"""
import json
import os
import shutil
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
LASER = os.path.join(HERE, "LASER")
PKG = os.path.join(LASER, "package")
ZIP_PATH = os.path.join(LASER, "FTC149_laser_cut_acrylic_plates.zip")
META = json.load(open(os.path.join(HERE, "out", "laser_export.json"), encoding="utf-8"))

PLATES = [
    ("cnc_turret_mounting_deck_plate_clean", "149_turret_deck_QTY1.dxf",
     "turret deck (sits on the robot frame)", 1),
    ("turret_side_plate_left_clean", "149_shooter_side_plate_LEFT_QTY2.dxf",
     "shooter side wall, left (1 + 1 spare: carries the flywheel bearings)", 2),
    ("turret_side_plate_right_clean", "149_shooter_side_plate_RIGHT_QTY2.dxf",
     "shooter side wall, right (1 + 1 spare)", 2),
    ("turret_outboard_double_shear_plate_left", "149_shear_plate_LEFT_QTY2.dxf",
     "outer bearing plate, left (1 + 1 spare)", 2),
    ("turret_outboard_double_shear_plate_right", "149_shear_plate_RIGHT_QTY2.dxf",
     "outer bearing plate, right (1 + 1 spare)", 2),
]


def _hole_summary(holes):
    by_d = {}
    for h in holes:
        d = round(float(h["d"]), 2)
        by_d[d] = by_d.get(d, 0) + 1
    parts = []
    for d in sorted(by_d, reverse=True):
        c = by_d[d]
        if abs(d - 14.1) < 0.05:
            lbl = "14.1 mm bearing bore (flanged bearing, slip fit)"
        elif abs(d - 4.5) < 0.05:
            lbl = "4.5 mm clearance (M4)"
        elif abs(d - 3.4) < 0.05:
            lbl = "3.4 mm clearance (M3)"
        elif abs(d - 3.3) < 0.05:
            lbl = "3.3 mm - hand-tap M4 x 0.7 after cutting"
        else:
            lbl = f"{d:.2f} mm hole (as drawn)"
        parts.append(f"{c}x {lbl}")
    return "; ".join(parts)


os.makedirs(PKG, exist_ok=True)
rows = []
total_parts = 0
area_m2 = 0.0
for src_name, pkg_dxf, desc, qty in PLATES:
    src_dxf = os.path.join(LASER, f"{src_name}.dxf")
    if not os.path.exists(src_dxf):
        raise FileNotFoundError(f"Missing DXF: {src_dxf}")
    shutil.copy2(src_dxf, os.path.join(PKG, pkg_dxf))
    info = META[src_name]
    w, h = float(info["outline_mm"][0]), float(info["outline_mm"][1])
    total_parts += qty
    area_m2 += qty * (w * h) / 1e6
    hsum = "; ".join(f"{c}x {k}" for k, c in info["by_kind"].items())
    rows.append(f"| `{pkg_dxf}` | {desc} | {qty} | {w:.1f} x {h:.1f} | {hsum} |")

shutil.copy2(os.path.join(LASER, "CUT_SPEC.md"), os.path.join(PKG, "CUT_SPEC_technical.md"))

order_md = "\n".join([
    "# FTC Team 149 - laser-cut parts order",
    "",
    "**Material:** cast acrylic, **1/4 in (6.35 mm)**, any colour (clear is fine). **Files:** DXF, units **mm**, origin at each part's lower-left corner.",
    "",
    "| File | Part | Qty | Size (mm) | Holes |",
    "|---|---|---|---|---|",
    *rows,
    "",
    f"Total: **{total_parts} parts**, about **{area_m2:.2f} m2** of parts (fits one 24 x 24 in sheet with room for nesting; the largest part, the deck, is 360 x 188 mm).",
    "",
    "**Please:**",
    "1. Cut the drawn lines as the part edges, with your kerf offset applied so **holes come out at the drawn size**.",
    "2. Test-cut a **14.1 mm** and a **4.5 mm** hole in scrap first. We will check that a 14 mm OD bearing slides into the 14.1 mm hole by hand.",
    "3. **Measure the sheet** with calipers and tell us the real thickness: the design assumes 6.35 mm; over 6.6 mm we need to adjust a gap.",
    "4. Leave the protective paper on. All inside corners have 3 mm tangent fillets (deck wire cutout has 2.5 mm corner radii): cut as drawn.",
    "5. Do not tap anything: the 3.3 mm holes are tapped M4 by the team after cutting.",
    "",
])
with open(os.path.join(PKG, "ORDER_SHEET.md"), "w", encoding="utf-8") as f:
    f.write(order_md)

# Regenerate 149_laser_plates_preview.png directly from the fresh DXFs so it never goes stale
try:
    import math
    import ezdxf
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 3, figsize=(15, 9), dpi=150)
    axes = axes.ravel()
    for idx, (src_name, pkg_dxf, desc, qty) in enumerate(PLATES):
        ax = axes[idx]
        doc = ezdxf.readfile(os.path.join(PKG, pkg_dxf))
        msp = doc.modelspace()
        xs, ys = [], []
        for e in msp:
            t = e.dxftype()
            if t == "LINE":
                x0, y0 = e.dxf.start.x, e.dxf.start.y
                x1, y1 = e.dxf.end.x, e.dxf.end.y
                ax.plot([x0, x1], [y0, y1], color="#0f172a", lw=1.2)
                xs += [x0, x1]; ys += [y0, y1]
            elif t == "CIRCLE":
                cx, cy_, r = e.dxf.center.x, e.dxf.center.y, e.dxf.radius
                th = [math.radians(a) for a in range(0, 361, 4)]
                px = [cx + r * math.cos(v) for v in th]
                py = [cy_ + r * math.sin(v) for v in th]
                col = "#dc2626" if abs(r * 2 - 3.3) < 0.08 else ("#2563eb" if abs(r * 2 - 14.1) < 0.1 else "#0f172a")
                ax.plot(px, py, color=col, lw=1.1)
                xs += [cx - r, cx + r]; ys += [cy_ - r, cy_ + r]
            elif t == "ARC":
                cx, cy_, r = e.dxf.center.x, e.dxf.center.y, e.dxf.radius
                a0, a1 = e.dxf.start_angle, e.dxf.end_angle
                if a1 < a0:
                    a1 += 360.0
                steps = max(8, int((a1 - a0) / 3))
                th = [math.radians(a0 + (a1 - a0) * k / steps) for k in range(steps + 1)]
                px = [cx + r * math.cos(v) for v in th]
                py = [cy_ + r * math.sin(v) for v in th]
                ax.plot(px, py, color="#0f172a", lw=1.2)
                xs += px; ys += py
            elif t == "LWPOLYLINE":
                pts = list(e.get_points("xy"))
                if e.closed and pts:
                    pts.append(pts[0])
                px = [p[0] for p in pts]; py = [p[1] for p in pts]
                ax.plot(px, py, color="#0f172a", lw=1.2)
                xs += px; ys += py
        w, h = META[src_name]["outline_mm"]
        ax.set_aspect("equal", adjustable="box")
        ax.set_title(f"{pkg_dxf}\nQTY {qty} | {w:.1f} x {h:.1f} mm", fontsize=9, fontweight="bold")
        ax.grid(True, linestyle=":", alpha=0.35)
        ax.tick_params(labelsize=7)
    axes[5].axis("off")
    axes[5].text(
        0.02, 0.85,
        "FTC Team 149 - Cast Acrylic 1/4 in (6.35 mm)\n"
        "CAD v111426zf | Total: 9 parts (~0.31 m2)\n\n"
        "Color key:\n"
        "  Blue  = 14.1 mm bearing bore (hand slip-fit)\n"
        "  Red   = 3.3 mm hole (team hand-taps M4)\n"
        "  Black = outline / M3 (3.4) / M4 (4.5) / 23.6\n\n"
        "All units mm; kerf-compensate holes to size.\n"
        "Leave protective paper on; do NOT tap.",
        fontsize=9.5, va="top", family="monospace"
    )
    fig.tight_layout()
    fig.savefig(os.path.join(PKG, "149_laser_plates_preview.png"), bbox_inches="tight")
    plt.close(fig)
except Exception as _e:
    print("WARN: preview render skipped:", _e)

with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for fn in sorted(os.listdir(PKG)):
        zf.write(os.path.join(PKG, fn), arcname=fn)

print(f"LASER PACKAGE OK: {len(os.listdir(PKG))} files -> {ZIP_PATH}")
