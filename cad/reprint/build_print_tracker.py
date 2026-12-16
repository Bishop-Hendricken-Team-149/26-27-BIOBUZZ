"""
Build an interactive, self-contained HTML 3D-print tracker for HIVE-QUEEN v111426zf:
  cad/out/reprint_v111426zf/PRINT_TRACKER_V111426ZF.html

Covers ALL 61 robot & pulley .3mf files + the 49-piece printed hardware kit plate (62 cards total),
each with its real rendered PNG image, exact QTY counter, material tier, status vs v111426n,
localStorage persistence, filters, search, live remaining-filament meter, zoom modal, and JSON import/export.
"""
import json
import os
import shutil

ROOT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ"
OUT_DIR = os.path.join(ROOT, "cad", "out", "reprint_v111426zf")
OUT_HTML = os.path.join(OUT_DIR, "PRINT_TRACKER_V111426ZF.html")

# Ensure hardware kit preview image sits right next to the HTML so every img is a sibling ./file.png
hw_src = os.path.join(ROOT, "docs", "assembly_images", "printed_hardware_plate_preview.png")
hw_dst = os.path.join(OUT_DIR, "printed_hardware_plate_preview.png")
if os.path.exists(hw_src):
    shutil.copy2(hw_src, hw_dst)

pa = json.load(open(os.path.join(ROOT, "cad", "out", "print_audit.json"), encoding="utf-8"))
diff = json.load(open(os.path.join(ROOT, "cad", "reprint", "reprint_diff.json"), encoding="utf-8"))
changed_set = {c[0] for c in diff["changed"]}
new_set = set(diff["new"])

REWORK_PREFIXES = (
    "asymmetrical_funnel_wing",
    "turret_ds_standoff_tube",
    "dfrobot_huskylens_mount_block",
    "intake_upright_bearing_and_stop_plate_left",
)
NO_REPRINT_POSE = (
    "shooter_coaxial_swing_arm_left.3mf",
    "shooter_coaxial_swing_arm_right.3mf",
)

QTY_MAP = {
    "floating_spoked_compliant_wheel_1.3mf": 5,
    "htd5m_16t_9mm_rex8.3mf": 2,
    "htd3m_32t_6mm_rex8.3mf": 2,
    "htd3m_33t_6mm_rex8.3mf": 4,
    "htd5m_20t_9mm_rex8.3mf": 6,
    "htd5m_32t_9mm_rex8.3mf": 1,
    "robot_sign_plate_149_red.3mf": 2,
    "robot_sign_plate_149_blue.3mf": 2,
}

NOTES = {
    "turret_flywheel_motor_saddle_left_m5": "Ø36.4 mm split-clamp on hot M5 1620 RPM motor (M4×30/35 + metal M4 washers + nylocks)",
    "turret_flywheel_motor_saddle_right_m6": "Ø36.4 mm split-clamp on hot M6 1620 RPM motor (M4×30/35 + metal M4 washers + nylocks)",
    "m7_intake_motor_clamp_saddle_left": "Ø36.4 mm split-clamp on hot M7 1150 RPM motor (bolt heads on -X rear side)",
    "magazine_outboard_double_shear_plate_right": "Ø36.4 mm split-clamp on hot M8 1150 RPM motor",
    "m8_magazine_motor_clamp_saddle_right": "Inboard clamp saddle for hot M8 1150 RPM motor",
    "htd5m_16t_9mm_rex8": "Backup for OOS goBILDA 3417-4008-0016 (print 1+1 spare, 100% infill, 0.12-0.16 mm, M3×6 set screws)",
    "htd3m_32t_6mm_rex8": "Stage-2 intake belt pulleys (Gates 258-3M-06), 100% infill",
    "htd3m_33t_6mm_rex8": "Magazine gecko-1 & gecko-2 belt pulleys (288/294-3M-06), 100% infill",
    "htd5m_20t_9mm_rex8": "M5/M6 flywheel + M7 intake + M8 mag primary pulleys (260/270/290-5M-09), 100% infill",
    "htd5m_32t_9mm_rex8": "Counter-wheel 2.0× overdrive pulley (245-5M-09), 100% infill",
    "variable_pitch_exit_hood_full": "Stowable 159 mm ribbed hood + slip-fit REX bore (fallback: PLA+ 5w/50% + 1 spare)",
    "s1_servo_guard_cage": "Front bumper zone — fixes 1.27 mm ear error + 4 explicit upright holes",
    "main_power_switch_impact_guard_cage": "R603.B exterior main switch guard (6.35 mm acrylic deck)",
    "asymmetrical_funnel_wing_left_long": "REWORK OK: reuse v111426n 5.6 mm holes w/ M4 + washer + nylock",
    "asymmetrical_funnel_wing_right_short": "REWORK OK: reuse v111426n 5.6 mm holes w/ M4 + washer + nylock",
    "shooter_coaxial_swing_arm_left": "Identical geometry to v111426n (only rotated 3.85° in CAD pose)",
    "shooter_coaxial_swing_arm_right": "Identical geometry to v111426n (only rotated 3.85° in CAD pose)",
    "j_chute_part1_upper_wall": "Bolted upper J-chute wall (PLA/PLA+ slides smoother than PETG-CF!)",
    "j_chute_part2_bend_lower_ramp": "Bolted J-chute bend + S3 gate groove (PLA/PLA+ slides smoother!)",
    "j_chute_part3_front_ramp": "Front ramp — takes 6× Ruthex M3 inserts on side arms for part4!",
    "j_chute_part4_front_hanger_left": "Front rail hanger — ZERO heat-set inserts! (4× M4×16+nylock to rail)",
    "j_chute_part4_front_hanger_right": "Front rail hanger — ZERO heat-set inserts! (4× M4×16+nylock to rail)",
    "sprung_magazine_shroud_left": "Translucent/violet PLA or PETG — closes gecko-2 slot top",
    "sprung_magazine_shroud_right": "Translucent/violet PLA or PETG — 8.0 mm blind M3 insert boss for gecko1 pin",
    "rev_control_hub_mount_plate_right": "Tower flanges raised Z>=112 (above quad blocks) + M4 inserts",
    "rev_expansion_hub_mount_plate_left": "Rear tab Z>=110 + 2× M4 inserts + 2× captive 2.8 mm M4 square-nut pockets",
    "g409_sloped_deck_shed_shield_left": "6.35 mm acrylic deck + 8.65 mm base for M3 inserts",
    "g409_sloped_deck_shed_shield_right": "Contains 2 bodies in one .3mf — 6.35 mm acrylic deck + M3 inserts",
    "turret_side_plate_foot_bracket_left": "8 mm base out to |Y|=80, 3× M3 inserts, 2× deck holes",
    "turret_side_plate_foot_bracket_right": "8 mm base out to |Y|=80, 3× M3 inserts, 2× deck holes",
    "turret_servo_cradle_s6_hood": "6.35 mm side plate + widened ear posts (>=1.25 mm insert wall)",
    "s3_indexer_servo_bracket": "Fixes 3/4 bad channel holes + widened flange & thicker ears",
    "odom_pod_left_x_rail_cradle": "SKIP — NOT NEEDED! goBILDA 3110-0001-0002 4-Bar Pod X bolts directly to rear 1120 crossbar front face (zero printed cradle!)",
    "odom_pod_center_y_strafe_rear_cradle": "SKIP — NOT NEEDED! goBILDA 3110-0001-0002 4-Bar Pod Y drops directly INSIDE open-bottom rear 1120 crossbar (zero printed cradle!)",
    "rev_main_power_switch_housing": "6.35 mm acrylic deck + +1.5 mm wall; bottom M3 inserts clear cavity",
    "turret_ds_standoff_tube_left_-46": "REWORK OK: cut/sand old 24.0 mm tube down to 22.3 mm",
    "turret_ds_standoff_tube_left_48": "REWORK OK: cut/sand old _left_50 tube down to 22.3 mm",
    "turret_ds_standoff_tube_right_-60": "REWORK OK: cut/sand old 29.0 mm tube down to 27.3 mm",
    "turret_ds_standoff_tube_right_48": "REWORK OK: cut/sand old _right_50 tube down to 27.3 mm",
    "dfrobot_huskylens_mount_block": "REWORK OK: elongate top flange hole 1 mm (or M3×20 + washer)",
    "intake_upright_bearing_and_stop_plate_left": "REWORK OK: reuse v111426n 5.6 mm holes w/ M4 + washer + nylock",
    "intake_upright_bearing_and_stop_plate_right": "Unchanged — reused with 10 mm external head spacers",
    "floating_spoked_compliant_wheel_1": "TPU 95A REQUIRED (external spool — NOT AMS!), print 5 wheels",
    "robot_sign_plate_149_red": "AMS Multi-Color PLA (Red + White) — print 2 (left + right)",
    "robot_sign_plate_149_blue": "AMS Multi-Color PLA (Blue + White) — print 2 (R401 requires both!)",
}


def classify(fn):
    bn = os.path.basename(fn)
    # Tier
    if bn.startswith((
        "turret_flywheel_motor_saddle", "m7_intake_motor_clamp_saddle",
        "m8_magazine_motor_clamp_saddle", "magazine_outboard_double_shear_plate",
        "htd3m_", "htd5m_",
    )):
        tier, mat = "T1", "PETG-CF (REQUIRED — NO PLA)"
    elif bn.startswith("variable_pitch_exit_hood"):
        tier, mat = "T2", "PETG-CF (STRONGLY REC)"
    elif bn.startswith((
        "s1_servo_guard_cage", "main_power_switch_impact_guard_cage",
        "asymmetrical_funnel_wing", "g407_front_lip_blocker_gate",
        "floating_intake_swing_arm", "shooter_coaxial_swing_arm",
    )):
        tier, mat = "T2", "PETG or PLA+ (Impact)"
    elif bn.startswith("floating_spoked_compliant_wheel"):
        tier, mat = "T4", "TPU 95A (REQUIRED — Ext. Spool)"
    elif bn == "robot_sign_plate_149_red.3mf":
        tier, mat = "T3", "PLA (AMS Red+White)"
    elif bn == "robot_sign_plate_149_blue.3mf":
        tier, mat = "T3", "PLA (AMS Blue+White)"
    else:
        tier, mat = "T3", "PLA+ / PLA OK"

    # Status vs v111426n
    if bn == "htd5m_16t_9mm_rex8.3mf":
        status = "MUST_PRINT"
        status_label = "MUST PRINT (NEW BACKUP)"
        rel_3mf = f"cad/3MF/v12/pulleys/{bn}"
    elif bn.startswith(("htd3m_", "htd5m_")):
        status = "UNCHANGED"
        status_label = "UNCHANGED (KEEP)"
        rel_3mf = f"cad/3MF/v12/pulleys/{bn}"
    else:
        rel_3mf = f"cad/3MF/v12/{bn}"
        if bn in ("odom_pod_left_x_rail_cradle.3mf", "odom_pod_center_y_strafe_rear_cradle.3mf"):
            status = "UNCHANGED"
            status_label = "SKIP (NOT NEEDED)"
        elif bn in NO_REPRINT_POSE:
            status = "UNCHANGED"
            status_label = "NO REPRINT (POSE ONLY)"
        elif bn.startswith(REWORK_PREFIXES):
            status = "REWORK"
            status_label = "REWORK OK"
        elif bn in new_set:
            status = "MUST_PRINT"
            status_label = "MUST PRINT (NEW)"
        elif bn in changed_set:
            status = "MUST_PRINT"
            status_label = "MUST PRINT (CHANGED)"
        else:
            status = "UNCHANGED"
            status_label = "UNCHANGED (KEEP)"

    return tier, mat, status, status_label, rel_3mf


items = []
for r in pa["rows"]:
    fn = r["file"]
    bn = os.path.basename(fn)
    stem = bn.replace(".3mf", "")
    tier, mat, status, status_label, rel_3mf = classify(fn)
    img = f"{stem}.png"
    assert os.path.exists(os.path.join(OUT_DIR, img)), f"Missing image: {img}"
    items.append({
        "id": stem,
        "name": stem,
        "file": rel_3mf,
        "img": img,
        "tier": tier,
        "mat": mat,
        "status": status,
        "statusLabel": status_label,
        "qty": QTY_MAP.get(bn, 1),
        "vol": round(float(r["vol_cm3"]), 1),
        "dims": " × ".join(f"{x:.0f}" for x in r["extents_mm"]) + " mm",
        "note": NOTES.get(stem, "Unchanged from v111426n — keep existing print or print fresh if starting from scratch"),
    })

# Add the 49-piece Printed Hardware Kit plate as card #62!
items.append({
    "id": "ALL_PRINTED_HARDWARE_KIT_PLATE",
    "name": "ALL_PRINTED_HARDWARE_KIT_PLATE (49 pcs)",
    "file": "cad/3MF/v12/printed_hardware/ALL_PRINTED_HARDWARE_KIT_PLATE.3mf",
    "img": "printed_hardware_plate_preview.png",
    "tier": "T3",
    "mat": "PLA+ or PETG-CF (100% Infill)",
    "status": "MUST_PRINT",
    "statusLabel": "NEW (SAVES $28.67)",
    "qty": 1,
    "vol": 12.0,
    "dims": "139 × 62 × 75 mm",
    "note": "All 9 standoff/spacer sleeves + 40 acrylic M4 washers pre-arranged on 1 plate (~16 g, ~25 min). Keep metal washers on motor clamps!",
})

# Sort logically: MUST_PRINT first, then REWORK, then UNCHANGED; inside each by Tier (T1->T2->T3->T4), then name
STATUS_ORDER = {"MUST_PRINT": 0, "REWORK": 1, "UNCHANGED": 2}
TIER_ORDER = {"T1": 0, "T2": 1, "T3": 2, "T4": 3}
items.sort(key=lambda x: (STATUS_ORDER[x["status"]], TIER_ORDER[x["tier"]], x["name"]))

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>HIVE-QUEEN (FTC 149) — Interactive 3D-Print Tracker (v111426zf)</title>
<style>
  :root {{
    --bg: var(--background, #0f172a);
    --panel: var(--card, #1e293b);
    --fg: var(--foreground, #f1f5f9);
    --muted: var(--muted-foreground, #94a3b8);
    --bd: var(--border, #334155);
    --acc: var(--accent, #3b82f6);
    --t1: #ef4444;
    --t2: #f59e0b;
    --t3: #22c55e;
    --t4: #ec4899;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
    color: var(--fg);
    margin: 0;
    padding: 12px 14px 28px;
    line-height: 1.35;
  }}
  .topbar {{
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
    gap: 10px; margin-bottom: 12px; padding-bottom: 10px; border-bottom: 1px solid var(--bd);
  }}
  .title h1 {{ margin: 0; font-size: 1.25rem; font-weight: 800; letter-spacing: -0.01em; }}
  .title p {{ margin: 2px 0 0; font-size: 0.82rem; color: var(--muted); }}
  .actions {{ display: flex; flex-wrap: wrap; gap: 6px; }}
  button {{
    background: var(--panel); color: var(--fg); border: 1px solid var(--bd);
    border-radius: 7px; padding: 6px 10px; font-size: 0.78rem; font-weight: 600;
    cursor: pointer; transition: 0.14s ease;
  }}
  button:hover {{ border-color: var(--acc); transform: translateY(-1px); }}
  button.primary {{ background: #2563eb; border-color: #2563eb; color: #fff; }}
  button.primary:hover {{ background: #1d4ed8; }}
  button.active {{ background: #2563eb; border-color: #2563eb; color: #fff; }}
  .stats {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 8px; margin-bottom: 10px;
  }}
  .stat {{
    background: var(--panel); border: 1px solid var(--bd); border-radius: 9px; padding: 9px 11px;
  }}
  .stat .lbl {{ font-size: 0.72rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }}
  .stat .val {{ font-size: 1.15rem; font-weight: 800; margin-top: 2px; }}
  .stat .sub {{ font-size: 0.72rem; color: var(--muted); }}
  .bar-wrap {{
    width: 100%; height: 10px; background: var(--bd); border-radius: 999px;
    overflow: hidden; margin-bottom: 12px;
  }}
  .bar-fill {{
    height: 100%; width: 0%; background: linear-gradient(90deg, #22c55e, #3b82f6);
    transition: width 0.25s ease;
  }}
  .controls {{
    display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-bottom: 12px;
  }}
  .chip-group {{ display: flex; flex-wrap: wrap; gap: 5px; }}
  input[type="search"] {{
    flex: 1 1 200px; min-width: 170px; background: var(--panel); color: var(--fg);
    border: 1px solid var(--bd); border-radius: 7px; padding: 6px 10px; font-size: 0.82rem;
  }}
  .grid {{
    display: grid; grid-template-columns: repeat(auto-fill, minmax(275px, 1fr)); gap: 10px;
  }}
  .card {{
    background: var(--panel); border: 1.5px solid var(--bd); border-radius: 10px;
    overflow: hidden; display: flex; flex-direction: column; transition: 0.16s ease;
    position: relative;
  }}
  .card.done {{
    border-color: #22c55e; opacity: 0.68;
  }}
  .card.done .img-wrap::after {{
    content: "✓ PRINTED";
    position: absolute; top: 8px; right: 8px;
    background: #16a34a; color: #fff; font-size: 0.7rem; font-weight: 800;
    padding: 3px 8px; border-radius: 999px; box-shadow: 0 2px 6px rgba(0,0,0,0.3);
  }}
  .img-wrap {{
    position: relative; background: #ffffff; cursor: zoom-in;
    border-bottom: 1px solid var(--bd); aspect-ratio: 1400 / 620;
    display: flex; align-items: center; justify-content: center; overflow: hidden;
  }}
  .img-wrap img {{ width: 100%; height: 100%; object-fit: contain; display: block; }}
  .body {{ padding: 9px 11px 10px; display: flex; flex-direction: column; gap: 6px; flex: 1; }}
  .badges {{ display: flex; flex-wrap: wrap; gap: 4px; }}
  .badge {{
    font-size: 0.66rem; font-weight: 800; padding: 2px 6px; border-radius: 5px;
    letter-spacing: 0.02em; text-transform: uppercase;
  }}
  .b-T1 {{ background: #fee2e2; color: #991b1b; }}
  .b-T2 {{ background: #fef3c7; color: #92400e; }}
  .b-T3 {{ background: #dcfce7; color: #166534; }}
  .b-T4 {{ background: #fce7f3; color: #9d174d; }}
  .b-MUST_PRINT {{ background: #dbeafe; color: #1e40af; }}
  .b-REWORK {{ background: #ffedd5; color: #9a3412; }}
  .b-UNCHANGED {{ background: #e2e8f0; color: #334155; }}
  .part-name {{
    font-size: 0.84rem; font-weight: 700; word-break: break-word; line-height: 1.2;
  }}
  .meta {{ font-size: 0.72rem; color: var(--muted); }}
  .note {{ font-size: 0.74rem; color: var(--fg); opacity: 0.88; flex: 1; }}
  .foot {{
    display: flex; align-items: center; justify-content: space-between; gap: 6px;
    margin-top: 4px; padding-top: 7px; border-top: 1px solid var(--bd);
  }}
  .chk-btn {{
    display: flex; align-items: center; gap: 6px; padding: 5px 9px;
    font-size: 0.76rem; font-weight: 700; border-radius: 6px;
  }}
  .chk-btn.checked {{ background: #16a34a; border-color: #16a34a; color: #fff; }}
  .qty-ctrl {{ display: flex; align-items: center; gap: 4px; font-size: 0.76rem; font-weight: 700; }}
  .qty-ctrl button {{ padding: 2px 7px; font-size: 0.8rem; }}
  .copy-btn {{
    padding: 4px 8px; font-size: 0.72rem; font-weight: 700; color: var(--fg);
    background: var(--panel); border: 1px solid var(--bd); border-radius: 6px;
    text-decoration: none; display: inline-flex; align-items: center; gap: 4px;
    transition: 0.14s ease;
  }}
  .copy-btn:hover {{ border-color: var(--acc); color: #60a5fa; transform: translateY(-1px); }}
  .modal {{
    display: none; position: fixed; inset: 0; background: rgba(2,6,23,0.86);
    z-index: 999; align-items: center; justify-content: center; padding: 18px;
  }}
  .modal.open {{ display: flex; }}
  .modal-inner {{
    background: #fff; color: #0f172a; border-radius: 12px; max-width: 960px; width: 100%;
    padding: 12px; box-shadow: 0 20px 50px rgba(0,0,0,0.5);
  }}
  .modal-inner img {{ width: 100%; height: auto; display: block; border-radius: 6px; }}
  .modal-hdr {{
    display: flex; justify-content: space-between; align-items: center; gap: 10px;
    margin-bottom: 8px; font-size: 0.9rem; font-weight: 800;
  }}
  .sync-pill {{
    font-size: 0.72rem; font-weight: 700; padding: 3px 9px; border-radius: 999px;
    background: var(--panel); border: 1px solid var(--bd); color: var(--muted);
    display: inline-flex; align-items: center; gap: 5px; margin-left: 6px;
  }}
  .sync-pill.synced {{ border-color: #22c55e; color: #4ade80; }}
  .sync-pill.dirty {{ border-color: #f59e0b; color: #fbbf24; }}
  .modal-inner label {{ display: block; font-size: 0.78rem; font-weight: 700; margin: 10px 0 4px; color: #334155; }}
  .modal-inner input[type="text"], .modal-inner input[type="password"] {{
    width: 100%; padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 6px;
    font-size: 0.85rem; color: #0f172a; background: #f8fafc;
  }}
  .modal-inner .help {{ font-size: 0.76rem; color: #475569; margin-top: 6px; line-height: 1.45; }}
  .modal-actions {{ display: flex; justify-content: flex-end; gap: 8px; margin-top: 14px; }}
  .toast {{
    position: fixed; bottom: 16px; right: 16px; background: #0f172a; color: #fff;
    border: 1px solid #334155; padding: 8px 14px; border-radius: 8px; font-size: 0.8rem;
    opacity: 0; pointer-events: none; transition: opacity 0.2s; z-index: 1000;
  }}
  .toast.show {{ opacity: 1; }}
</style>
</head>
<body>
<div class="topbar">
  <div class="title">
    <h1>HIVE-QUEEN (FTC 149) — Interactive 3D-Print Tracker <span class="sync-pill" id="syncPill">Local only</span></h1>
    <p>v111426zf · All 61 Robot &amp; Pulley .3MF Files + 49-Piece Printed Hardware Kit · Syncs via <code>print_progress.json</code></p>
  </div>
  <div class="actions">
    <button class="primary" id="syncBtn" onclick="syncToGitHub()">☁ Sync to GitHub</button>
    <button onclick="pullFromGitHub(true)">↻ Pull Latest</button>
    <button onclick="openTokenModal()">🔑 GitHub Token</button>
    <button onclick="markUnchangedDone()">✓ Mark Unchanged Done</button>
    <button onclick="exportState()">Export JSON</button>
    <button onclick="importState()">Import JSON</button>
    <button onclick="resetAll()">Reset All</button>
  </div>
</div>

<div class="stats" id="stats"></div>
<div class="bar-wrap"><div class="bar-fill" id="barFill"></div></div>

<div class="controls">
  <div class="chip-group" id="statusFilters">
    <button class="active" data-s="ALL">All (62)</button>
    <button data-s="TODO">Remaining</button>
    <button data-s="MUST_PRINT">Must Print</button>
    <button data-s="REWORK">Rework OK</button>
    <button data-s="UNCHANGED">Unchanged</button>
    <button data-s="DONE">Done</button>
  </div>
  <div class="chip-group" id="tierFilters">
    <button class="active" data-t="ALL">All Materials</button>
    <button data-t="T1">Tier 1: PETG-CF Req</button>
    <button data-t="T2">Tier 2: Hood/Impact</button>
    <button data-t="T3">Tier 3: PLA+ OK</button>
    <button data-t="T4">Tier 4: TPU 95A</button>
  </div>
  <input type="search" id="searchBox" placeholder="Search part name, pulley, chute, M5...">
</div>

<div class="grid" id="grid"></div>

<div class="modal" id="modal" onclick="closeModal()">
  <div class="modal-inner" onclick="event.stopPropagation()">
    <div class="modal-hdr">
      <span id="modalTitle"></span>
      <button onclick="closeModal()">✕ Close</button>
    </div>
    <img id="modalImg" src="" alt="">
  </div>
</div>

<div class="modal" id="tokenModal" onclick="closeTokenModal()">
  <div class="modal-inner" style="max-width:520px;" onclick="event.stopPropagation()">
    <div class="modal-hdr">
      <span>🔑 GitHub Sync Setup (Stored Locally in Your Browser Only)</span>
      <button onclick="closeTokenModal()">✕ Close</button>
    </div>
    <label for="ghUser">Your Name / Initials (shown in commit message)</label>
    <input type="text" id="ghUser" placeholder="e.g. Danu">
    <label for="ghToken">Fine-Grained GitHub Token (<code>Contents: Read &amp; Write</code> on <code>26-27-BIOBUZZ</code>)</label>
    <input type="password" id="ghToken" placeholder="github_pat_...">
    <div class="help">
      <b>One-time setup (30 sec):</b> GitHub → Settings → Developer settings → Personal access tokens → <b>Fine-grained tokens</b> → Generate new token → Only select repository <code>Bishop-Hendricken-Team-149/26-27-BIOBUZZ</code> → Repository permissions → <b>Contents: Read and write</b>.<br>
      <i>Your token is saved ONLY in this browser's localStorage and is never committed to git. Without a token, you can still use Export/Import JSON + GitHub Desktop!</i>
    </div>
    <div class="modal-actions">
      <button onclick="clearToken()">Clear Token</button>
      <button class="primary" onclick="saveTokenModal()">Save &amp; Pull Latest</button>
    </div>
  </div>
</div>
<div class="toast" id="toast"></div>

<script>
const ITEMS = {json.dumps(items, ensure_ascii=False)};
const GH_REPO = "Bishop-Hendricken-Team-149/26-27-BIOBUZZ";
const GH_BRANCH = "master";
const GH_PATH = "cad/out/reprint_v111426zf/print_progress.json";
const GH_API = `https://api.github.com/repos/${{GH_REPO}}/contents/${{GH_PATH}}`;
const STORAGE_KEY = "hive_queen_v111426zf_print_tracker_v2";
const TOKEN_KEY = "hive_queen_gh_token";
const USER_KEY = "hive_queen_gh_user";

// State: {{ counts: {{id: n}}, updated_at: iso, updated_by: str, dirty: bool }}
let state = {{ counts: {{}}, updated_at: "", updated_by: "", dirty: false }};
try {{
  const saved = localStorage.getItem(STORAGE_KEY) || localStorage.getItem("hive_queen_v111426zf_print_tracker_v1");
  if (saved) {{
    const p = JSON.parse(saved);
    state = p.counts ? p : {{ counts: p, updated_at: "", updated_by: "", dirty: false }};
  }}
}} catch (e) {{}}

let statusFilter = "ALL";
let tierFilter = "ALL";
let query = "";

function save(markDirty = false) {{
  if (markDirty) {{
    state.dirty = true;
    state.updated_at = new Date().toISOString();
    state.updated_by = localStorage.getItem(USER_KEY) || "local";
  }}
  try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); }} catch (e) {{}}
  updateSyncPill();
}}
function getCount(it) {{ return Math.min(it.qty, Math.max(0, Number((state.counts || {{}})[it.id] || 0))); }}
function isDone(it) {{ return getCount(it) >= it.qty; }}

function updateSyncPill(extraText) {{
  const el = document.getElementById("syncPill");
  if (!el) return;
  el.classList.remove("synced", "dirty");
  if (extraText) {{ el.textContent = extraText; return; }}
  if (state.dirty) {{
    el.classList.add("dirty");
    el.textContent = "● Unsynced local changes";
  }} else if (state.updated_at && state.updated_by && state.updated_by !== "initial") {{
    el.classList.add("synced");
    const d = new Date(state.updated_at);
    const ts = isNaN(d) ? "" : " · " + d.toLocaleTimeString([], {{hour:"2-digit", minute:"2-digit"}});
    el.textContent = `✓ Synced (${{state.updated_by}}${{ts}})`;
  }} else {{
    el.textContent = "Ready · print_progress.json";
  }}
}}

function toast(msg) {{
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(window._tt);
  window._tt = setTimeout(() => el.classList.remove("show"), 2600);
}}

function toggleItem(id) {{
  const it = ITEMS.find(x => x.id === id);
  state.counts[id] = isDone(it) ? 0 : it.qty;
  save(true); render();
}}

function stepQty(id, delta) {{
  const it = ITEMS.find(x => x.id === id);
  state.counts[id] = Math.min(it.qty, Math.max(0, getCount(it) + delta));
  save(true); render();
}}

function markUnchangedDone() {{
  ITEMS.forEach(it => {{ if (it.status === "UNCHANGED") state.counts[it.id] = it.qty; }});
  save(true); render();
  toast("Marked all 27 unchanged v111426n parts as Done! Click ☁ Sync to GitHub to share.");
}}

function resetAll() {{
  if (!confirm("Reset all print checkboxes back to 0?")) return;
  state.counts = {{}};
  save(true); render();
  toast("Reset all print progress.");
}}

function copyPath(path) {{
  if (navigator.clipboard) navigator.clipboard.writeText(path).then(() => toast("Copied: " + path));
  else toast(path);
}}

function buildPayload() {{
  return {{
    version: "v111426zf",
    updated_at: new Date().toISOString(),
    updated_by: localStorage.getItem(USER_KEY) || "team149",
    counts: state.counts || {{}},
  }};
}}

function exportState() {{
  const blob = new Blob([JSON.stringify(buildPayload(), null, 2) + "\\n"], {{type: "application/json"}});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "print_progress.json";
  a.click();
  toast("Saved print_progress.json (drop into cad/out/reprint_v111426zf/ & commit!)");
}}

function importState() {{
  const inp = document.createElement("input");
  inp.type = "file"; inp.accept = ".json";
  inp.onchange = e => {{
    const f = e.target.files[0]; if (!f) return;
    f.text().then(t => {{
      const p = JSON.parse(t);
      state.counts = p.counts || p;
      state.updated_at = p.updated_at || new Date().toISOString();
      state.updated_by = p.updated_by || "imported";
      state.dirty = false;
      save(false); render();
      toast("Imported print_progress.json!");
    }}).catch(() => toast("Invalid JSON file"));
  }};
  inp.click();
}}

function openTokenModal() {{
  document.getElementById("ghUser").value = localStorage.getItem(USER_KEY) || "";
  document.getElementById("ghToken").value = localStorage.getItem(TOKEN_KEY) || "";
  document.getElementById("tokenModal").classList.add("open");
}}
function closeTokenModal() {{ document.getElementById("tokenModal").classList.remove("open"); }}
function clearToken() {{
  localStorage.removeItem(TOKEN_KEY);
  document.getElementById("ghToken").value = "";
  toast("Cleared GitHub token from this browser.");
}}
function saveTokenModal() {{
  const u = document.getElementById("ghUser").value.trim();
  const t = document.getElementById("ghToken").value.trim();
  if (u) localStorage.setItem(USER_KEY, u);
  if (t) localStorage.setItem(TOKEN_KEY, t);
  closeTokenModal();
  toast("Saved locally! Pulling latest from GitHub...");
  pullFromGitHub(true);
}}

async function pullFromGitHub(manual = false) {{
  if (manual && state.dirty && !confirm("You have unsynced local changes. Overwrite them with the latest GitHub progress?")) return;
  const token = localStorage.getItem(TOKEN_KEY) || "";
  const headers = {{ "Accept": "application/vnd.github+json" }};
  if (token) headers["Authorization"] = "Bearer " + token;
  let remote = null;
  // 1. Try GitHub Contents API first (bypasses CDN cache, works for private repos w/ token)
  try {{
    const res = await fetch(`${{GH_API}}?ref=${{GH_BRANCH}}&t=${{Date.now()}}`, {{ headers }});
    if (res.ok) {{
      const j = await res.json();
      remote = JSON.parse(decodeURIComponent(escape(atob(j.content.replace(/\\n/g, "")))));
    }}
  }} catch (e) {{}}
  // 2. Fallback to sibling ./print_progress.json (works on GitHub Pages without token)
  if (!remote && location.protocol.startsWith("http")) {{
    try {{
      const res = await fetch(`./print_progress.json?t=${{Date.now()}}`);
      if (res.ok) remote = await res.json();
    }} catch (e) {{}}
  }}
  if (!remote) {{
    if (manual) toast("Could not reach GitHub (check internet or add 🔑 GitHub Token if repo is private).");
    return;
  }}
  const rTime = Date.parse(remote.updated_at || 0) || 0;
  const lTime = Date.parse(state.updated_at || 0) || 0;
  if (manual || (!state.dirty && rTime >= lTime)) {{
    state.counts = remote.counts || {{}};
    state.updated_at = remote.updated_at || "";
    state.updated_by = remote.updated_by || "github";
    state.dirty = false;
    save(false); render();
    if (manual) toast("✓ Pulled latest progress from GitHub!");
  }}
}}

async function syncToGitHub() {{
  const token = localStorage.getItem(TOKEN_KEY) || "";
  if (!token) {{
    openTokenModal();
    toast("Add your fine-grained GitHub token once to enable 1-click cloud sync!");
    return;
  }}
  const btn = document.getElementById("syncBtn");
  btn.disabled = true; btn.textContent = "☁ Syncing...";
  try {{
    const headers = {{
      "Accept": "application/vnd.github+json",
      "Authorization": "Bearer " + token,
      "Content-Type": "application/json",
    }};
    // Get current SHA
    let sha = undefined;
    const getRes = await fetch(`${{GH_API}}?ref=${{GH_BRANCH}}&t=${{Date.now()}}`, {{ headers }});
    if (getRes.ok) {{
      const cur = await getRes.json();
      sha = cur.sha;
    }}
    const payload = buildPayload();
    const doneCards = ITEMS.filter(isDone).length;
    const contentB64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2) + "\\n")));
    const putBody = {{
      message: `Update 3D print progress (${{doneCards}}/${{ITEMS.length}} done) by ${{payload.updated_by}}`,
      content: contentB64,
      branch: GH_BRANCH,
    }};
    if (sha) putBody.sha = sha;
    const putRes = await fetch(GH_API, {{ method: "PUT", headers, body: JSON.stringify(putBody) }});
    if (!putRes.ok) {{
      const err = await putRes.json().catch(() => ({{}}));
      throw new Error(err.message || ("HTTP " + putRes.status));
    }}
    state.updated_at = payload.updated_at;
    state.updated_by = payload.updated_by;
    state.dirty = false;
    save(false);
    toast(`✓ Synced to GitHub (${{doneCards}}/${{ITEMS.length}} done)!`);
  }} catch (e) {{
    toast("Sync failed: " + e.message);
  }} finally {{
    btn.disabled = false; btn.textContent = "☁ Sync to GitHub";
  }}
}}

function openModal(img, title) {{
  document.getElementById("modalImg").src = img;
  document.getElementById("modalTitle").textContent = title;
  document.getElementById("modal").classList.add("open");
}}
function closeModal() {{ document.getElementById("modal").classList.remove("open"); }}

function render() {{
  let doneCards = 0, totalPcs = 0, donePcs = 0;
  let remPetgCf = 0, remPla = 0, remMustPrint = 0;
  ITEMS.forEach(it => {{
    const c = getCount(it);
    totalPcs += it.qty;
    donePcs += c;
    if (c >= it.qty) doneCards++;
    else {{
      const remQty = it.qty - c;
      if (it.tier === "T1" || it.id === "variable_pitch_exit_hood_full") remPetgCf += it.vol * remQty;
      else if (it.tier === "T2" || it.tier === "T3") remPla += it.vol * remQty;
      if (it.status === "MUST_PRINT") remMustPrint++;
    }}
  }});
  const pct = Math.round((donePcs / totalPcs) * 100);
  document.getElementById("barFill").style.width = pct + "%";
  document.getElementById("stats").innerHTML = `
    <div class="stat"><div class="lbl">Parts Done</div><div class="val">${{doneCards}} / ${{ITEMS.length}}</div><div class="sub">${{donePcs}} / ${{totalPcs}} physical pieces (${{pct}}%)</div></div>
    <div class="stat"><div class="lbl">Must-Print Left</div><div class="val">${{remMustPrint}}</div><div class="sub">Changed / New vs. v111426n</div></div>
    <div class="stat"><div class="lbl">PETG-CF Left</div><div class="val">${{remPetgCf.toFixed(0)}} cm³</div><div class="sub">~${{(remPetgCf * 0.85).toFixed(0)}} g printed (Tier 1 + Hood)</div></div>
    <div class="stat"><div class="lbl">PLA+ / PETG Left</div><div class="val">${{remPla.toFixed(0)}} cm³</div><div class="sub">~${{(remPla * 0.72).toFixed(0)}} g printed (Tier 2B + Tier 3)</div></div>
  `;

  const q = query.trim().toLowerCase();
  const filtered = ITEMS.filter(it => {{
    if (statusFilter === "TODO" && isDone(it)) return false;
    if (statusFilter === "DONE" && !isDone(it)) return false;
    if (["MUST_PRINT","REWORK","UNCHANGED"].includes(statusFilter) && it.status !== statusFilter) return false;
    if (tierFilter !== "ALL" && it.tier !== tierFilter) return false;
    if (q && !(it.name + " " + it.mat + " " + it.note + " " + it.statusLabel).toLowerCase().includes(q)) return false;
    return true;
  }});

  document.getElementById("grid").innerHTML = filtered.map(it => {{
    const c = getCount(it);
    const done = c >= it.qty;
    return `
      <div class="card ${{done ? 'done' : ''}}">
        <div class="img-wrap" onclick="openModal('${{it.img}}', '${{it.name}} — ${{it.mat}} (${{it.dims}})')">
          <img src="${{it.img}}" loading="lazy" alt="${{it.name}}">
        </div>
        <div class="body">
          <div class="badges">
            <span class="badge b-${{it.status}}">${{it.statusLabel}}</span>
            <span class="badge b-${{it.tier}}">${{it.mat}}</span>
          </div>
          <div class="part-name">${{it.name}}</div>
          <div class="meta">QTY ${{it.qty}} · ${{it.dims}} · ${{it.vol}} cm³ ea</div>
          <div class="note">${{it.note}}</div>
          <div class="foot">
            <button class="chk-btn ${{done ? 'checked' : ''}}" onclick="toggleItem('${{it.id}}')">
              ${{done ? '✓ Printed' : '☐ Mark Done'}}
            </button>
            ${{it.qty > 1 ? `
              <div class="qty-ctrl">
                <button onclick="stepQty('${{it.id}}', -1)">−</button>
                <span>${{c}}/${{it.qty}}</span>
                <button onclick="stepQty('${{it.id}}', 1)">+</button>
              </div>` : ''}}
            <a class="copy-btn" href="https://github.com/${{GH_REPO}}/blob/${{GH_BRANCH}}/${{encodeURI(it.file)}}" target="_blank" rel="noopener noreferrer" title="Open ${{it.file}} on GitHub">↗ .3mf</a>
          </div>
        </div>
      </div>`;
  }}).join("");
}}

document.querySelectorAll("#statusFilters button").forEach(b => b.onclick = () => {{
  document.querySelectorAll("#statusFilters button").forEach(x => x.classList.remove("active"));
  b.classList.add("active"); statusFilter = b.dataset.s; render();
}});
document.querySelectorAll("#tierFilters button").forEach(b => b.onclick = () => {{
  document.querySelectorAll("#tierFilters button").forEach(x => x.classList.remove("active"));
  b.classList.add("active"); tierFilter = b.dataset.t; render();
}});
document.getElementById("searchBox").oninput = e => {{ query = e.target.value; render(); }};
document.addEventListener("keydown", e => {{ if (e.key === "Escape") {{ closeModal(); closeTokenModal(); }} }});

render();
updateSyncPill();
pullFromGitHub(false);
</script>
</body>
</html>
"""

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html)
print(f"BUILT INTERACTIVE TRACKER: {OUT_HTML} ({len(items)} cards, {os.path.getsize(OUT_HTML):,} bytes)")
