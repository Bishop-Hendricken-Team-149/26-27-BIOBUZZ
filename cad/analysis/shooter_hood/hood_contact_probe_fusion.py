import adsk.core as core, adsk.fusion as fusion, math
des = fusion.Design.cast(app.activeProduct); root = des.rootComponent; mm = app.measureManager
tb = fusion.TemporaryBRepManager.get()
P = lambda x, y, z: core.Point3D.create(x / 10, y / 10, z / 10)
up = next(root.occurrences.item(i) for i in range(root.occurrences.count) if root.occurrences.item(i).component.name.startswith("HIVE_QUEEN_v12"))
B = {b.name: b for b in up.bRepBodies}
def bb(b):
    x = b.boundingBox
    return [round(v * 10, 2) for v in (x.minPoint.x, x.minPoint.y, x.minPoint.z, x.maxPoint.x, x.maxPoint.y, x.maxPoint.z)]
res = {}
# 1. real nip gap: front wheel (Rhino on main shaft) vs counter-wheel, both visible COTS near Z 324
front, counter = [], []
for i in range(root.allOccurrences.count):
    o = root.allOccurrences.item(i)
    if not o.isVisible: continue
    p = o.fullPathName.lower()
    for j in range(o.bRepBodies.count):
        b = o.bRepBodies.item(j)
        if not (b.isVisible and b.isSolid): continue
        x = bb(b)
        if not (x[2] < 330 and x[5] > 318 and abs(x[1]) < 60 and abs(x[4]) < 60): continue
        if "rhino" in p or "steel_flywheel" in p or "flywheel" in p and x[0] > -30:
            front.append((o.fullPathName.split("+")[-1], b, x))
        elif "counter" in p:
            counter.append((o.fullPathName.split("+")[-1], b, x))
res["front_bodies"] = [[n, x] for n, b, x in front][:8]
res["counter_bodies"] = [[n, x] for n, b, x in counter][:8]
best = None
for n1, b1, x1 in front:
    for n2, b2, x2 in counter:
        d = mm.measureMinimumDistance(b1, b2).value * 10
        if best is None or d < best[0]: best = (round(d, 3), n1, n2)
res["nip_gap_min_dist"] = best
fx = min(x[0] for n, b, x in front if "rhino" in n.lower() or True)
cx = max(x[3] for n, b, x in counter)
res["front_surface_minX"], res["counter_surface_maxX"] = fx, cx
# 2. ball vs hood through the pitch range
hood = B["variable_pitch_exit_hood_full"]
res["hood_bbox"] = bb(hood)
HH = (-116.0, 382.0)
balls = {"pollen": 71.12 / 2, "nectar": 91.95 / 2}
fwx = -16.0
xc = {"pollen": (fx + cx) / 2.0, "nectar": fx - 91.95 / 2}
res["ball_centre_x"] = xc
out = {}
for a in (-8.0, -4.0, 0.0, 2.0):
    h = tb.copy(hood)
    m = core.Matrix3D.create(); m.setToRotation(math.radians(a), core.Vector3D.create(0, -1, 0), P(HH[0], 0.0, HH[1])); tb.transform(h, m)
    hb = h.boundingBox
    for nm, R in balls.items():
        first, maxpen = None, 0.0
        for z in range(326, 600, 3):
            sph = tb.createSphere(P(xc[nm], 0.0, z), R / 10)
            t = tb.copy(sph); tb.booleanOperation(t, tb.copy(h), fusion.BooleanTypes.IntersectionBooleanType)
            if t.volume > 1e-6:
                if first is None: first = z
                # penetration: shrink until no overlap
                k = 0.0
                while k < R:
                    k += 0.5
                    s2 = tb.createSphere(P(xc[nm], 0.0, z), (R - k) / 10)
                    t2 = tb.copy(s2); tb.booleanOperation(t2, tb.copy(h), fusion.BooleanTypes.IntersectionBooleanType)
                    if t2.volume <= 1e-6: break
                maxpen = max(maxpen, k)
        gap = None
        if first is None:   # find the air gap at its closest
            for k in [0.5 * i for i in range(1, 60)]:
                hit = False
                for z in range(326, 600, 3):
                    s3 = tb.createSphere(P(xc[nm], 0.0, z), (R + k) / 10)
                    t3 = tb.copy(s3); tb.booleanOperation(t3, tb.copy(h), fusion.BooleanTypes.IntersectionBooleanType)
                    if t3.volume > 1e-6: hit = True; break
                if hit: gap = k; break
        out[f"{nm}@{70 + a:.0f}deg"] = {"hits": first is not None, "first_contact_centre_z": first, "max_overlap_mm": maxpen, "air_gap_mm": gap,
                                       "hood_tip_xz": [round(hb.minPoint.x * 10, 1), round(hb.maxPoint.x * 10, 1), round(hb.maxPoint.z * 10, 1)]}
res["hood_contact"] = out
result = res
