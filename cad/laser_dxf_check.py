"""Check laser-cut DXFs: per-hole ligament (to the outline, cut-outs and other holes) and sharp inside corners.
Run: uv run --with ezdxf --with shapely python cad/laser_dxf_check.py [folder]  (default cad/LASER)"""
import ezdxf, math, glob, os, sys
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import polygonize, unary_union
for f in sorted(glob.glob(os.path.join(sys.argv[1] if len(sys.argv) > 1 else "C:/Users/danu0/Downloads/26-27-BIOBUZZ/cad/LASER", "*.dxf"))):
    doc = ezdxf.readfile(f); msp = doc.modelspace()
    circles = []; segs = []
    for e in msp:
        t = e.dxftype()
        if t == "CIRCLE": circles.append((e.dxf.center.x, e.dxf.center.y, e.dxf.radius))
        elif t == "LINE": segs.append(LineString([(e.dxf.start.x, e.dxf.start.y), (e.dxf.end.x, e.dxf.end.y)]))
        elif t == "ARC":
            c, r, a0, a1 = e.dxf.center, e.dxf.radius, e.dxf.start_angle, e.dxf.end_angle
            if a1 < a0: a1 += 360
            n = max(8, int((a1 - a0) / 3)); segs.append(LineString([(c.x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c.y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]))
        elif t in ("LWPOLYLINE", "POLYLINE"):
            from ezdxf import path as _path
            pts = [(v.x, v.y) for v in _path.make_path(e).flattening(0.05)]      # follows bulge arcs, not chords
            if e.closed and pts[0] != pts[-1]: pts.append(pts[0])
            segs.append(LineString(pts))
        elif t == "SPLINE":
            pts = [tuple(p[:2]) for p in e.flattening(0.1)]; segs.append(LineString(pts))
    polys = sorted(polygonize(unary_union(segs)), key=lambda p: -p.area)
    outer = polys[0]; inner = [p for p in polys[1:] if outer.contains(p.representative_point())]
    # inner loops that are not circles = cutouts/slots
    print("==", os.path.basename(f), "outline", [round(v, 1) for v in outer.bounds], "circles", len(circles), "cutouts", len(inner))
    rows = []
    for (x, y, r) in circles:
        p = Point(x, y)
        d_edge = outer.exterior.distance(p) - r
        d_cut = min([c.exterior.distance(p) - r for c in inner] + [99])
        d_hole = min([math.hypot(x - x2, y - y2) - r - r2 for (x2, y2, r2) in circles if (x2, y2) != (x, y)] + [99])
        rows.append((round(min(d_edge, d_cut, d_hole), 2), round(2 * r, 2), round(x, 1), round(y, 1), round(d_edge, 2), round(d_cut, 2), round(d_hole, 2)))
    for r in sorted(rows)[:8]: print("   lig %5.2f  dia %5.2f at (%7.1f,%7.1f)  edge %5.2f cut %5.2f hole %5.2f" % r)
    # sharp inside corners on cutouts and the outline (reflex vertices with < 1 mm radius)
    def sharp(poly, outerloop):
        cs = list(poly.exterior.coords)[:-1]; n = len(cs); out = []
        ccw = poly.exterior.is_ccw
        for i in range(n):
            a, b, c = cs[i - 1], cs[i], cs[(i + 1) % n]
            v1 = (b[0] - a[0], b[1] - a[1]); v2 = (c[0] - b[0], c[1] - b[1])
            l1, l2 = math.hypot(*v1), math.hypot(*v2)
            if l1 < 0.8 or l2 < 0.8: continue
            cross = v1[0] * v2[1] - v1[1] * v2[0]; ang = math.degrees(math.asin(max(-1, min(1, cross / (l1 * l2)))))
            # for the outline, a reflex (concave) vertex is a right turn on a CCW loop; for a hole loop, any convex turn is an inside corner of the material
            concave = (cross < 0) if ccw else (cross > 0)
            if (outerloop and concave and abs(ang) > 20) or ((not outerloop) and (not concave) and abs(ang) > 20):
                out.append((round(b[0], 1), round(b[1], 1)))
        return out
    sc = sharp(outer, True)
    for c in inner:
        if abs(c.area - math.pi * (c.length / (2 * math.pi)) ** 2) / c.area > 0.02:
            sc += sharp(c, False)
    print("   sharp inside corners:", len(sc), sc[:12])
