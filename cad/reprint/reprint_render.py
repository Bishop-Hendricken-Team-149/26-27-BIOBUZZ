import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from part_render_pv import render
from PIL import Image, ImageDraw, ImageFont
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")).replace("\\", "/") + "/"
OUT = R + "cad/out/reprint_" + os.environ.get("REPRINT_VER", "v111426zf") + "/"; os.makedirs(OUT, exist_ok=True)
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reprint_diff.json")))
changed_new = [c[0] for c in d["changed"]] + d["new"]
unchanged = sorted(f for f in os.listdir(R + "cad/3MF/v12") if f.endswith(".3mf") and f not in set(changed_new))
pulleys = [
    ("pulleys/htd5m_16t_9mm_rex8.3mf", "MUST PRINT (QTY 2: 1+1 spare) — 100% infill, 0.12-0.16 mm, backup for OOS 3417-4008-0016"),
    ("pulleys/htd3m_32t_6mm_rex8.3mf", "UNCHANGED (KEEP, QTY 2) — Stage-2 intake belt pulleys (258-3M-06), 100% infill"),
    ("pulleys/htd3m_33t_6mm_rex8.3mf", "UNCHANGED (KEEP, QTY 4) — Magazine gecko-1 & gecko-2 pulleys (288/294-3M-06), 100% infill"),
    ("pulleys/htd5m_20t_9mm_rex8.3mf", "UNCHANGED (KEEP, QTY 6) — M5/M6 flywheel + M7 intake + M8 mag pulleys, 100% infill"),
    ("pulleys/htd5m_32t_9mm_rex8.3mf", "UNCHANGED (KEEP, QTY 1) — Counter-wheel 2.0x overdrive pulley (245-5M-09), 100% infill"),
]
def fil(n):
    bn = os.path.basename(n)
    if bn.startswith(("turret_flywheel_motor_saddle", "m7_intake_motor_clamp_saddle", "m8_magazine_motor_clamp_saddle", "magazine_outboard_double_shear_plate", "htd3m_", "htd5m_")):
        return "PETG-CF (REQUIRED)"
    if bn.startswith("variable_pitch_exit_hood"):
        return "PETG-CF (REC)"
    if bn.startswith(("s1_servo_guard_cage", "main_power_switch_impact_guard_cage", "asymmetrical_funnel_wing", "g407_front_lip_blocker_gate", "floating_intake_swing_arm", "shooter_coaxial_swing_arm")):
        return "PETG / PLA+"
    if bn.startswith("floating_spoked_compliant_wheel"):
        return "TPU 95A (REQUIRED)"
    if bn.startswith("j_chute"):
        return "PLA+ / PLA OK (amber)"
    if bn.startswith("sprung_magazine_shroud"):
        return "PLA / PETG OK (violet)"
    if bn.startswith("g409"):
        return "PLA / PETG OK (blue)"
    if bn == "robot_sign_plate_149_red.3mf":
        return "PLA (AMS Red+White)"
    if bn == "robot_sign_plate_149_blue.3mf":
        return "PLA (AMS Blue+White)"
    return "PLA+ / PLA OK"
why = {
 "sprung_magazine_shroud": "MUST PRINT: flange to |Y| 80 + M3 inserts (right: 8 mm deep gecko1 blind boss)",
 "turret_side_plate_foot_bracket": "MUST PRINT: 8 mm base out to |Y| 80, 3x M3 inserts, 2x deck screw holes",
 "turret_flywheel_motor_saddle": "MUST PRINT (NO PLA!): O36.4 mm split-clamp on hot M5/M6 1620 RPM motor",
 "m7_intake_motor_clamp_saddle": "MUST PRINT (NO PLA!): O36.4 mm split-clamp on hot M7 1150 RPM motor",
 "magazine_outboard_double_shear_plate": "MUST PRINT (NO PLA!): O36.4 mm split-clamp on hot M8 1150 RPM motor",
 "g409_sloped_deck_shed_shield": "MUST PRINT: 6.35 mm acrylic deck + solid 8.65 mm base for M3 inserts",
 "rev_main_power_switch_housing": "MUST PRINT: 6.35 mm deck + +1.5 mm +X wall; bottom M3 inserts clear cavity",
 "main_power_switch_impact_guard_cage": "MUST PRINT: R603.B exterior switch guard (0.35 mm base + moved holes)",
 "turret_ds_standoff_tube": "REWORK OK: cut/sand old v111426n tube 1.7 mm shorter (_50 -> _48)",
 "turret_servo_cradle_s6_hood": "MUST PRINT: 6.35 mm side plate + widened ear posts (>=1.25 mm wall)",
 "dfrobot_huskylens_mount_block": "REWORK OK: elongate top flange hole 1 mm (or use M3x20 + washer)",
 "j_chute_part4_front_hanger": "MUST PRINT (NEW): 4x M4x16+nylock to rail, ZERO inserts (3.4 mm clear holes)",
 "j_chute_part3_front_ramp": "MUST PRINT (NEW): front ramp — takes 6x Ruthex M3 inserts on side arms!",
 "j_chute_part": "MUST PRINT (NEW): bolted chute splice piece (PLA slides smoother!)",
 "rev_control_hub_mount_plate": "MUST PRINT: tower flanges raised Z>=112 (above quad blocks) + M4 inserts",
 "rev_expansion_hub_mount_plate": "MUST PRINT: rear tab Z>=110 + 2x M4 inserts + 2x captive sq-nut pockets",
 "variable_pitch_exit_hood": "MUST PRINT: stowable 159 mm ribbed hood + slip-fit REX bore (fallback PLA+ 5w)",
 "shooter_coaxial_swing_arm": "NO REPRINT (KEEP): identical to 6e47eb2, only rotated 3.85 deg in CAD pose",
 "odom_pod": "MUST PRINT: 9.5 mm tab above arm + 3x M4 inserts + pod swing clearance",
 "asymmetrical_funnel_wing": "REWORK OK: reuse 6e47eb2 5.6 mm holes w/ M4 + washer + nylock",
 "s1_servo_guard_cage": "MUST PRINT: fixes 1.27 mm ear error + adds 4 explicit upright holes",
 "s3_indexer_servo_bracket": "MUST PRINT: fixes 3/4 bad channel holes + widened flange & thicker ears",
 "intake_upright_bearing_and_stop_plate_left": "REWORK OK: reuse 6e47eb2 5.6 mm holes w/ M4 + washer + nylock",
 "floating_intake_swing_arm": "UNCHANGED (KEEP, QTY 1): floating stage-2 intake swing arm",
 "floating_spoked_compliant_wheel": "UNCHANGED (KEEP, QTY 5): TPU 95A external spool (NOT AMS!)",
 "g407_front_lip_blocker_gate": "UNCHANGED (KEEP, QTY 1): S1-driven G407 front lip blocker gate",
 "gecko1_coaxial_swing_arm": "UNCHANGED (KEEP, QTY 1): magazine stage-1 gecko swing arm on M8",
 "gecko2_coaxial_swing_arm": "UNCHANGED (KEEP, QTY 1): magazine stage-2 gecko swing arm",
 "indexer_stopper_gate_3prong_fingers": "UNCHANGED (KEEP, QTY 1): S3 3-prong ball indexer stopper gate",
 "intake_upright_bearing_and_stop_plate_right": "UNCHANGED (KEEP, QTY 1): reused w/ 10 mm external head spacers",
 "m8_magazine_motor_clamp_saddle": "UNCHANGED (KEEP, QTY 1 — NO PLA if fresh!): inboard M8 1150 RPM clamp",
 "pinpoint_v2_mount_plate": "UNCHANGED (KEEP, QTY 1): goBILDA Pinpoint v2 chassis mount plate",
 "robot_sign_plate_149_red": "UNCHANGED (KEEP, QTY 2): Red Alliance AMS sign (print 2: L+R)",
 "robot_sign_plate_149_blue": "UNCHANGED (KEEP, QTY 2): Blue Alliance AMS sign (R401 requires both!)",
 "robot_sign_": "UNCHANGED (KEEP, QTY 1): quick-swap alliance sign slide rail",
 "sign_rail_bolt_spacer": "UNCHANGED (KEEP, QTY 1): 45.5 mm left sign rail bolt spacer tube",
}
def build_sheet(entries, out_png, header_text):
    tiles = []
    for rel, forced_note in entries:
        bn = os.path.basename(rel)
        out = OUT + bn.replace(".3mf", ".png")
        f = fil(rel)
        render(R + "cad/3MF/v12/" + rel, f, bn.replace(".3mf", ""), out)
        w = forced_note if forced_note else next((v for k, v in why.items() if bn.startswith(k)), "")
        tiles.append((out, bn.replace(".3mf", ""), f, w))
        print("ok", rel)
    W, H, HDR = 700, 360, 56
    sheet = Image.new("RGB", (W * 3, HDR + H * ((len(tiles) + 2) // 3)), "white")
    dr = ImageDraw.Draw(sheet)
    try:
        ft = ImageFont.truetype("arial.ttf", 14)
        fh = ImageFont.truetype("arialbd.ttf", 22)
    except Exception:
        ft = ImageFont.load_default(); fh = ft
    dr.rectangle([0, 0, W * 3, HDR - 4], fill=(15, 23, 42))
    dr.text((18, 14), header_text, fill=(255, 255, 255), font=fh)
    for i, (p, n, f, w) in enumerate(tiles):
        im = Image.open(p).convert("RGB"); im.thumbnail((W, H - 40))
        x, y = (i % 3) * W, HDR + (i // 3) * H
        sheet.paste(im, (x, y + 4))
        dr.text((x + 8, y + H - 34), w, fill=(45, 55, 72), font=ft)
    sheet.save(out_png); print("SAVED SHEET:", out_png, len(tiles))

build_sheet([(n, None) for n in changed_new], OUT + "_REPRINT_SHEET.png",
            "HIVE-QUEEN v111426zf — Sheet 1 of 2: All 35 Changed / New Parts vs. v111426n (Color-Coded by Filament Tier)")
build_sheet([(n, None) for n in unchanged] + pulleys, OUT + "_UNCHANGED_AND_PULLEYS_SHEET.png",
            "HIVE-QUEEN v111426zf — Sheet 2 of 2: All 21 Unchanged Parts + All 5 Printed HTD Pulleys (Full 61/61 Coverage!)")
