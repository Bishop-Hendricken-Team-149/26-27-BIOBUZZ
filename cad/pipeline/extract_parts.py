"""
Extract the as-built v12 part list from the live Fusion document (runs inside Fusion).
Writes cad/out/v12_cad_parts.json: custom bodies (name, volume_cm3, bbox_mm) + visible COTS occurrence leaf names,
plus the odometry pod wheel centres for TeamCode RobotConstants.
"""
import json

up = None
for i in range(root.occurrences.count):
    o = root.occurrences.item(i)
    if o.isLightBulbOn and o.component.name == "HIVE_QUEEN_v12_Remediation":
        up = o.component
custom = []
for b in up.bRepBodies:
    bb = b.boundingBox
    custom.append({"name": b.name, "vol_cm3": round(b.volume, 3),
                   "bbox_mm": [round(v * 10, 2) for v in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)]})
cots = []


def walk(o, depth, path):
    if not o.isLightBulbOn or o.component.name == "HIVE_QUEEN_v12_Remediation":
        return
    p = path + "/" + o.name
    kids = [o.childOccurrences.item(i) for i in range(o.childOccurrences.count)]
    stage = o.name.endswith("_stage:1") or o.name in ("robot_base_core:1", "turret_launcher_assembly:1", "stinger_flower_capper_arm:1")
    if stage:
        for k in kids:
            walk(k, depth + 1, p)
    else:
        cots.append(p)


for i in range(root.occurrences.count):
    walk(root.occurrences.item(i), 0, "")
pods = {}
for path in cots:
    if "odometry_pod" in path:
        names = path.strip("/").split("/")
        o = root.occurrences.itemByName(names[0])
        for n in names[1:]:
            o = o.childOccurrences.itemByName(n)
        low = None
        stack = [o]
        while stack:
            q = stack.pop()
            for k in range(q.bRepBodies.count):
                b = q.bRepBodies.item(k)
                if b.isLightBulbOn:
                    bb = b.boundingBox
                    if low is None or bb.minPoint.z < low[2]:
                        low = (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)
            stack.extend(q.childOccurrences.item(k) for k in range(q.childOccurrences.count))
        pods[path] = {"wheel_center_xy_mm": [round((low[0] + low[3]) * 5, 2), round((low[1] + low[4]) * 5, 2)], "wheel_bbox_mm": [round(v * 10, 2) for v in low]}
data = {"custom": custom, "cots": cots, "pods": pods}
open("C:/Users/danu0/Downloads/26-27-BIOBUZZ/cad/out/v12_cad_parts.json", "w").write(json.dumps(data, indent=1))
result = {"n_custom": len(custom), "n_cots": len(cots), "pods": pods}
