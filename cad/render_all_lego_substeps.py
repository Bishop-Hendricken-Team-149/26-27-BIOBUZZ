"""
BATCH STUDIO LEGO SUBSTEP RENDERER (Runs inside live Fusion 360 via cad/fusion_cli.py).
Renders ALL 48 atomic substeps from cad/lego_substeps_catalog.py with:
  - Transparent viewport (isBackgroundTransparent=True, isAntiAliased=True)
  - CustomGraphicsSolidColorEffect (vivid unmistakable LEGO colors, ZERO timeline recomputes!)
  - Real 6-sided hexagonal prism nylocks, brass Ruthex inserts, captive M4 square nuts,
    1201 Quad Blocks, printed washers/sleeves, real copied exploded B-Rep parts, and dashed red axes!
  - Exact analytical orthographic 3D->2D projection (ZERO Windows DPI drift!)

Outputs:
  docs/assembly_images/lego_substeps/raw_<id>.png   (48 transparent RGBA renders)
  docs/assembly_images/lego_substeps/substeps_meta.json
"""
import json
import math
import os
import sys
import adsk.core as core
import adsk.fusion as fusion

CAD_DIR = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/cad"
if CAD_DIR not in sys.path:
    sys.path.insert(0, CAD_DIR)
import importlib
import lego_substeps_catalog as cat
importlib.reload(cat)

OUT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/docs/assembly_images/lego_substeps"
os.makedirs(OUT, exist_ok=True)

vp = app.activeViewport
design = fusion.Design.cast(app.activeProduct)
root = design.rootComponent
tb = fusion.TemporaryBRepManager.get()
W, H = 1400, 880


def P(x, y, z):
    return core.Point3D.create(x / 10.0, y / 10.0, z / 10.0)


def V(x, y, z):
    return core.Vector3D.create(x, y, z)


def solid_col(r, g, b):
    return fusion.CustomGraphicsSolidColorEffect.create(core.Color.create(r, g, b, 255))


COLORS = {
    "m4_blue":   solid_col(25, 99, 235),
    "m4_purple": solid_col(124, 58, 237),
    "m3_green":  solid_col(22, 163, 74),
    "steel":     solid_col(155, 168, 185),
    "nylock":    solid_col(45, 55, 72),
    "nylon":     solid_col(14, 195, 255),
    "amber":     solid_col(245, 140, 12),
    "brass":     solid_col(234, 179, 8),
    "red":       solid_col(225, 32, 32),
    "quad":      solid_col(85, 98, 118),
    "bearing":   solid_col(185, 196, 210),
    "dark":      solid_col(65, 74, 88),
}


def make_cyl(p0_mm, p1_mm, r_mm):
    return tb.createCylinderOrCone(P(*p0_mm), r_mm / 10.0, P(*p1_mm), r_mm / 10.0)


def add_body(cg, brep, col=None):
    n = cg.addBRepBody(brep)
    if col is not None:
        n.color = col
    return n


def add_dashed_axis(cg, p0_mm, p1_mm, col_key="red", dash_mm=3.8, gap_mm=2.4, r_mm=0.65):
    dx, dy, dz = p1_mm[0]-p0_mm[0], p1_mm[1]-p0_mm[1], p1_mm[2]-p0_mm[2]
    L = math.sqrt(dx*dx + dy*dy + dz*dz)
    if L < 1.0:
        return
    ux, uy, uz = dx/L, dy/L, dz/L
    col = COLORS[col_key]
    t = 0.0
    while t < L - 0.5:
        t2 = min(L, t + dash_mm)
        a = (p0_mm[0]+ux*t, p0_mm[1]+uy*t, p0_mm[2]+uz*t)
        b = (p0_mm[0]+ux*t2, p0_mm[1]+uy*t2, p0_mm[2]+uz*t2)
        add_body(cg, make_cyl(a, b, r_mm), col)
        t += dash_mm + gap_mm


def add_screw(cg, tip_mm, dir_head_to_tip, length_mm, dia_mm=4.0, color_key="m4_blue", explode_mm=22.0, button=False):
    dx, dy, dz = dir_head_to_tip
    L = math.sqrt(dx*dx + dy*dy + dz*dz)
    ux, uy, uz = dx/L, dy/L, dz/L
    shaft_tip = (tip_mm[0]-ux*explode_mm, tip_mm[1]-uy*explode_mm, tip_mm[2]-uz*explode_mm)
    head_base = (shaft_tip[0]-ux*length_mm, shaft_tip[1]-uy*length_mm, shaft_tip[2]-uz*length_mm)
    head_h = (dia_mm * 0.65) if button else (dia_mm * 1.05)
    head_r = (dia_mm * 1.05) if button else (dia_mm * 0.90)
    head_top = (head_base[0]-ux*head_h, head_base[1]-uy*head_h, head_base[2]-uz*head_h)
    add_body(cg, make_cyl(head_top, head_base, head_r), COLORS[color_key])
    add_body(cg, make_cyl(head_base, shaft_tip, dia_mm / 2.0), COLORS["steel"])
    if explode_mm > 3.0:
        add_dashed_axis(cg, shaft_tip, tip_mm, "red")


def add_hex_nylock(cg, seat_mm, dir_away, dia_mm=4.0, explode_mm=18.0):
    dx, dy, dz = dir_away
    L = math.sqrt(dx*dx + dy*dy + dz*dz)
    ux, uy, uz = dx/L, dy/L, dz/L
    nut_h = 3.8 if dia_mm >= 4 else 2.8
    ring_h = 1.8 if dia_mm >= 4 else 1.2
    af = 7.0 if dia_mm >= 4 else 5.5
    p0 = (seat_mm[0]+ux*explode_mm, seat_mm[1]+uy*explode_mm, seat_mm[2]+uz*explode_mm)
    p_mid = (p0[0]+ux*(nut_h/2.0), p0[1]+uy*(nut_h/2.0), p0[2]+uz*(nut_h/2.0))
    p1 = (p0[0]+ux*nut_h, p0[1]+uy*nut_h, p0[2]+uz*nut_h)
    p2 = (p1[0]+ux*ring_h, p1[1]+uy*ring_h, p1[2]+uz*ring_h)

    ref = (1, 0, 0) if abs(ux) < 0.8 else (0, 1, 0)
    v1x = uy*ref[2] - uz*ref[1]; v1y = uz*ref[0] - ux*ref[2]; v1z = ux*ref[1] - uy*ref[0]
    lv1 = math.sqrt(v1x*v1x + v1y*v1y + v1z*v1z)
    v1 = (v1x/lv1, v1y/lv1, v1z/lv1)
    v2 = (uy*v1[2]-uz*v1[1], uz*v1[0]-ux*v1[2], ux*v1[1]-uy*v1[0])

    hex_body = None
    for k in range(3):
        ang = k * math.pi / 3.0
        ca, sa = math.cos(ang), math.sin(ang)
        ax1 = V(ca*v1[0]+sa*v2[0], ca*v1[1]+sa*v2[1], ca*v1[2]+sa*v2[2])
        ax2 = V(-sa*v1[0]+ca*v2[0], -sa*v1[1]+ca*v2[1], -sa*v1[2]+ca*v2[2])
        slab = tb.createBox(core.OrientedBoundingBox3D.create(P(*p_mid), ax1, ax2, af/10.0, (af*1.4)/10.0, nut_h/10.0))
        if hex_body is None:
            hex_body = slab
        else:
            tb.booleanOperation(hex_body, slab, fusion.BooleanTypes.IntersectionBooleanType)
    bore = make_cyl((p0[0]-ux, p0[1]-uy, p0[2]-uz), (p2[0]+ux, p2[1]+uy, p2[2]+uz), (dia_mm*0.48)/2.0)
    tb.booleanOperation(hex_body, bore, fusion.BooleanTypes.DifferenceBooleanType)
    add_body(cg, hex_body, COLORS["nylock"])

    ring = make_cyl(p1, p2, af * 0.44)
    bore2 = make_cyl((p1[0]-ux, p1[1]-uy, p1[2]-uz), (p2[0]+ux, p2[1]+uy, p2[2]+uz), (dia_mm*0.48)/2.0)
    tb.booleanOperation(ring, bore2, fusion.BooleanTypes.DifferenceBooleanType)
    add_body(cg, ring, COLORS["nylon"])
    if explode_mm > 3.0:
        add_dashed_axis(cg, seat_mm, p0, "red")


def add_insert(cg, seat_mm, dir_inward, dia_mm=3.0, explode_mm=18.0):
    dx, dy, dz = dir_inward
    L = math.sqrt(dx*dx + dy*dy + dz*dz)
    ux, uy, uz = dx/L, dy/L, dz/L
    h = 8.1 if dia_mm >= 4 else 5.7
    od = 6.2 if dia_mm >= 4 else 4.6
    p0 = (seat_mm[0]-ux*explode_mm, seat_mm[1]-uy*explode_mm, seat_mm[2]-uz*explode_mm)
    p1 = (p0[0]-ux*h, p0[1]-uy*h, p0[2]-uz*h)
    add_tube(cg, p1, p0, od, dia_mm * 0.85, "brass")
    if explode_mm > 2.0:
        add_dashed_axis(cg, p0, seat_mm, "red")


def add_sqnut(cg, center_mm, dir_away, explode_mm=20.0):
    dx, dy, dz = dir_away
    L = math.sqrt(dx*dx + dy*dy + dz*dz)
    ux, uy, uz = dx/L, dy/L, dz/L
    pc = (center_mm[0]+ux*explode_mm, center_mm[1]+uy*explode_mm, center_mm[2]+uz*explode_mm)
    ref = (1, 0, 0) if abs(ux) < 0.8 else (0, 1, 0)
    v1x = uy*ref[2] - uz*ref[1]; v1y = uz*ref[0] - ux*ref[2]; v1z = ux*ref[1] - uy*ref[0]
    lv1 = math.sqrt(v1x*v1x + v1y*v1y + v1z*v1z)
    v1 = V(v1x/lv1, v1y/lv1, v1z/lv1)
    v2 = V(uy*v1.z-uz*v1.y, uz*v1.x-ux*v1.z, ux*v1.y-uy*v1.x)
    box = tb.createBox(core.OrientedBoundingBox3D.create(P(*pc), v1, v2, 0.72, 0.72, 0.28))
    bore = make_cyl((pc[0]-ux*3, pc[1]-uy*3, pc[2]-uz*3), (pc[0]+ux*3, pc[1]+uy*3, pc[2]+uz*3), 1.8)
    tb.booleanOperation(box, bore, fusion.BooleanTypes.DifferenceBooleanType)
    add_body(cg, box, COLORS["red"])
    if explode_mm > 2.0:
        add_dashed_axis(cg, center_mm, pc, "red")


def add_quad_block(cg, center_mm):
    cx, cy, cz = center_mm
    qb = tb.createBox(core.OrientedBoundingBox3D.create(P(cx, cy, cz), V(1,0,0), V(0,1,0), 4.3, 4.3, 1.2))
    tb.booleanOperation(qb, make_cyl((cx, cy, cz-8), (cx, cy, cz+8), 7.0), fusion.BooleanTypes.DifferenceBooleanType)
    for d in (-8.0, 8.0):
        tb.booleanOperation(qb, make_cyl((cx+d, cy-24, cz), (cx+d, cy+24, cz), 2.1), fusion.BooleanTypes.DifferenceBooleanType)
        tb.booleanOperation(qb, make_cyl((cx-24, cy+d, cz), (cx+24, cy+d, cz), 2.1), fusion.BooleanTypes.DifferenceBooleanType)
    add_body(cg, qb, COLORS["quad"])


def add_tube(cg, p0_mm, p1_mm, od_mm, id_mm, col_key):
    outer = make_cyl(p0_mm, p1_mm, od_mm / 2.0)
    if id_mm > 0.3:
        dx, dy, dz = p1_mm[0]-p0_mm[0], p1_mm[1]-p0_mm[1], p1_mm[2]-p0_mm[2]
        L = math.sqrt(dx*dx + dy*dy + dz*dz)
        if L > 0.01:
            ux, uy, uz = dx/L, dy/L, dz/L
            bore = make_cyl((p0_mm[0]-ux, p0_mm[1]-uy, p0_mm[2]-uz), (p1_mm[0]+ux, p1_mm[1]+uy, p1_mm[2]+uz), id_mm / 2.0)
            tb.booleanOperation(outer, bore, fusion.BooleanTypes.DifferenceBooleanType)
    add_body(cg, outer, COLORS[col_key])


# Exact analytical orthographic projection
CUR_CAM = {}

def set_cam(dir_vec, target, ext_mm):
    dx, dy, dz = dir_vec
    L = math.sqrt(dx*dx + dy*dy + dz*dz)
    ex, ey, ez = dx/L, dy/L, dz/L
    tx, ty, tz = target
    cam = vp.camera
    cam.isSmoothTransition = False
    cam.cameraType = core.CameraTypes.OrthographicCameraType
    cam.target = P(tx, ty, tz)
    cam.eye = P(tx + 1500*ex, ty + 1500*ey, tz + 1500*ez)
    cam.upVector = V(0, 0, 1)
    cam.isFitView = False
    cam.viewExtents = ext_mm / 10.0
    vp.camera = cam
    vp.refresh()
    adsk.doEvents()

    c2 = vp.camera
    e = (c2.eye.x*10, c2.eye.y*10, c2.eye.z*10)
    t = (c2.target.x*10, c2.target.y*10, c2.target.z*10)
    u = (c2.upVector.x, c2.upVector.y, c2.upVector.z)
    ul = math.sqrt(u[0]**2 + u[1]**2 + u[2]**2)
    u = (u[0]/ul, u[1]/ul, u[2]/ul)
    vd = (t[0]-e[0], t[1]-e[1], t[2]-e[2])
    vl = math.sqrt(vd[0]**2 + vd[1]**2 + vd[2]**2)
    vd = (vd[0]/vl, vd[1]/vl, vd[2]/vl)
    rt = (vd[1]*u[2]-vd[2]*u[1], vd[2]*u[0]-vd[0]*u[2], vd[0]*u[1]-vd[1]*u[0])
    rl = math.sqrt(rt[0]**2 + rt[1]**2 + rt[2]**2)
    rt = (rt[0]/rl, rt[1]/rl, rt[2]/rl)
    tu = (rt[1]*vd[2]-rt[2]*vd[1], rt[2]*vd[0]-rt[0]*vd[2], rt[0]*vd[1]-rt[1]*vd[0])
    CUR_CAM.update(target=t, right=rt, up=tu, ext_mm=c2.viewExtents * 10.0)


def proj(pt):
    x, y, z = pt
    tx, ty, tz = CUR_CAM["target"]
    rx, ry, rz = CUR_CAM["right"]
    ux, uy, uz = CUR_CAM["up"]
    px_per_mm = float(min(W, H)) / CUR_CAM["ext_mm"]
    dx, dy, dz = x - tx, y - ty, z - tz
    return [round(W / 2.0 + (dx*rx + dy*ry + dz*rz) * px_per_mm, 1),
            round(H / 2.0 - (dx*ux + dy*uy + dz*uz) * px_per_mm, 1)]


def save_transp(path):
    opts = core.SaveImageFileOptions.create(path)
    opts.width = W
    opts.height = H
    opts.isAntiAliased = True
    opts.isBackgroundTransparent = True
    vp.refresh(); adsk.doEvents()
    vp.saveAsImageFileWithOptions(opts)
    adsk.doEvents()
    vp.saveAsImageFileWithOptions(opts)


# Index ALL visible bodies & occurrences for instant lookup & 100% clean restore!
rem_occ = root.occurrences.itemByName("HIVE_QUEEN_v12_Remediation:1")
CONTAINERS = {"robot_base_core:1", "strafer_chassis_stage:1", "gatekeeper_intake_stage:1",
              "sprung_magazine_stage:1", "turret_launcher_assembly:1"}
all_objs, orig_vis = [], []
body_lookup = {}

for i in range(rem_occ.bRepBodies.count):
    b = rem_occ.bRepBodies.item(i)
    orig_vis.append((b, b.isLightBulbOn))
    if b.isLightBulbOn:
        all_objs.append(("body", b, b.name))
        body_lookup[b.name] = [b]


def walk_cots(occ):
    if occ.name == "HIVE_QUEEN_v12_Remediation:1":
        return
    if occ.name in CONTAINERS:
        for i in range(occ.childOccurrences.count):
            walk_cots(occ.childOccurrences.item(i))
        return
    orig_vis.append((occ, occ.isLightBulbOn))
    if occ.isLightBulbOn:
        all_objs.append(("occ", occ, occ.name))
        # Collect visible BRep bodies inside this occurrence for explode_copy!
        bs = []
        def collect_b(o):
            for j in range(o.bRepBodies.count):
                bb = o.bRepBodies.item(j)
                if bb.isVisible:
                    bs.append(bb)
            for j in range(o.childOccurrences.count):
                collect_b(o.childOccurrences.item(j))
        collect_b(occ)
        body_lookup[occ.name] = bs


for i in range(root.occurrences.count):
    walk_cots(root.occurrences.item(i))


def show_prefixes(prefixes):
    for kind, obj, name in all_objs:
        want = any(name == p or name.startswith(p) for p in prefixes)
        if obj.isLightBulbOn != want:
            obj.isLightBulbOn = want
    adsk.doEvents()


def add_explode_part(cg, name, delta_mm, col_key):
    dx, dy, dz = delta_mm
    m = core.Matrix3D.create()
    m.translation = core.Vector3D.create(dx / 10.0, dy / 10.0, dz / 10.0)
    col = COLORS[col_key] if col_key else None
    for b in body_lookup.get(name, []):
        cp = tb.copy(b)
        tb.transform(cp, m)
        add_body(cg, cp, col)


orig_cam = vp.camera
cgs = []

def clear_cgs():
    while cgs:
        g = cgs.pop()
        try: g.deleteMe()
        except Exception: pass
    vp.refresh(); adsk.doEvents()


meta = {}

try:
    total = len(cat.SUBSTEPS)
    for idx, sub in enumerate(cat.SUBSTEPS, 1):
        sid = sub["id"]
        slug = sid.replace(".", "_")
        show_prefixes(sub["vis"])
        cg = root.customGraphicsGroups.add()
        cgs.append(cg)

        for op in sub["ops"]:
            kind = op[0]
            if kind == "screw":
                _, tip, dr, ln, dia, ck, ex, btn = op
                add_screw(cg, tip, dr, ln, dia, ck, ex, btn)
            elif kind == "nylock":
                _, seat, dr, dia, ex = op
                add_hex_nylock(cg, seat, dr, dia, ex)
            elif kind == "insert":
                _, seat, dr, dia, ex = op
                add_insert(cg, seat, dr, dia, ex)
            elif kind == "sqnut":
                _, ctr, dr, ex = op
                add_sqnut(cg, ctr, dr, ex)
            elif kind == "quad":
                _, ctr = op
                add_quad_block(cg, ctr)
            elif kind in ("washer", "tube"):
                _, p0, p1, od, idm, ck = op
                add_tube(cg, p0, p1, od, idm, ck)
            elif kind == "axis":
                _, p0, p1 = op
                add_dashed_axis(cg, p0, p1, "red")
            elif kind == "explode":
                _, pname, delta, ck = op
                add_explode_part(cg, pname, delta, ck)

        dir_v, tgt, ext = sub["cam"]
        set_cam(dir_v, tgt, ext)
        raw_path = f"{OUT}/raw_{slug}.png"
        save_transp(raw_path)

        lbl_pts = []
        for ltxt, lpt3, lcol in sub["labels"]:
            lbl_pts.append({"text": ltxt, "xy": proj(lpt3), "color": lcol})
        meta[sid] = {"raw": f"raw_{slug}.png", "labels": lbl_pts}

        clear_cgs()
        if idx % 8 == 0 or idx == total:
            print(f"[{idx:02d}/{total}] rendered {sid} -> {raw_path}")

    with open(f"{OUT}/substeps_meta.json", "w", encoding="utf-8") as fp:
        json.dump(meta, fp, indent=2)
    print(f"ALL {total} STUDIO SUBSTEP TRANSPARENT RENDERS COMPLETE!")
finally:
    clear_cgs()
    for obj, was_on in orig_vis:
        try: obj.isLightBulbOn = was_on
        except Exception: pass
    try:
        vp.camera = orig_cam
        vp.refresh()
        adsk.doEvents()
    except Exception:
        pass
