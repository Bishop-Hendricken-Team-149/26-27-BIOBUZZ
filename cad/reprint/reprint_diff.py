"""Which printed parts changed since the last print run.
Usage (from the repo root):  uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy python cad/reprint/reprint_diff.py > cad/reprint/reprint_diff.json
BASE = the git commit the team last printed from (env REPRINT_BASE, default 6e47eb2 = CAD v111426n).
Flags a part when its volume changes > 0.05 % or any bbox extent > 0.05 mm."""
import subprocess, io, os, json, glob
import numpy as np, trimesh
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")).replace("\\", "/") + "/"
BASE = os.environ.get("REPRINT_BASE", "6e47eb2")
def git_files():
    out = subprocess.run(["git", "-C", R, "ls-tree", "--name-only", BASE, "cad/3MF/v12/"], capture_output=True, text=True).stdout.split()
    return {os.path.basename(p): p for p in out if p.endswith(".3mf")}
def load_head(p):
    b = subprocess.run(["git", "-C", R, "show", f"{BASE}:{p}"], capture_output=True).stdout
    return trimesh.load(io.BytesIO(b), file_type="3mf", force="mesh")
head = git_files()
cur = {os.path.basename(p): p for p in glob.glob(R + "cad/3MF/v12/*.3mf")}
res = {"changed": [], "new": sorted(set(cur) - set(head)), "removed": sorted(set(head) - set(cur)), "same": 0}
for n in sorted(set(cur) & set(head)):
    a = trimesh.load(cur[n], force="mesh"); b = load_head(head[n])
    dv = abs(a.volume - b.volume) / max(b.volume, 1e-9); de = float(np.abs(np.sort(a.extents) - np.sort(b.extents)).max())
    if dv > 0.0005 or de > 0.05:
        res["changed"].append([n, round(b.volume / 1000, 2), round(a.volume / 1000, 2), [round(x, 1) for x in np.sort(b.extents)], [round(x, 1) for x in np.sort(a.extents)]])
    else:
        res["same"] += 1
print(json.dumps(res, indent=1))
