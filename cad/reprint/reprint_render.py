import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from part_render_pv import render
from PIL import Image, ImageDraw, ImageFont
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")).replace("\\", "/") + "/"
OUT = R + "cad/out/reprint_" + os.environ.get("REPRINT_VER", "current") + "/"; os.makedirs(OUT, exist_ok=True)
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reprint_diff.json")))
files = [c[0] for c in d["changed"]] + d["new"]
def fil(n):
    if n.startswith("j_chute"): return "PETG-CF (amber)"
    if n.startswith("sprung_magazine_shroud"): return "PETG (violet)"
    if n.startswith("g409"): return "PETG (clear blue)"
    if n.startswith(("rev_control_hub_mount_plate", "rev_expansion_hub_mount_plate")): return "PETG"
    if n.startswith("variable_pitch_exit_hood"): return "PETG (cyan)"
    return "PETG-CF"
why = {
 "sprung_magazine_shroud": "flange to |Y| 80 + 2 M3 inserts (foot screws), bridge closing the gecko-2 slot top",
 "turret_side_plate_foot_bracket": "8 mm base out to |Y| 80, 3 inserts for the side plate, 2 deck screw holes",
 "turret_flywheel_motor_saddle": "now the motor mount: gearbox sleeve + 4x M4 x 10",
 "g409_sloped_deck_shed_shield": "0.35 mm thicker deck + solid 8.65 mm base for M3 inserts (left: rear strip removed)",
 "rev_main_power_switch_housing": "0.35 mm deck + +1.5 mm +X wall; bottom M3 inserts clear of cavity",
 "main_power_switch_impact_guard_cage": "0.35 mm off the base; joint holes moved",
 "turret_ds_standoff_tube": "REWORK OK: cut/sand printed tube 1.7 mm shorter (_50 -> _48)",
 "turret_servo_cradle_s6_hood": "0.35 mm thicker side plate + widened ear posts (>=1.25 mm insert wall)",
 "dfrobot_huskylens_mount_block": "REWORK OK: elongate top flange hole 1 mm (or use M3x20 + washer)",
 "j_chute_part4_front_hanger": "new: widened X 148-172 + 4 explicit miter-clear rail holes + 1.5 mm axle recess",
 "j_chute_part": "new: chute pieces with screwed splices (part 2: gate-shaft groove)",
 "rev_control_hub_mount_plate": "tower flanges raised Z>=112 (above quad blocks & hub nylock), M4 inserts",
 "rev_expansion_hub_mount_plate": "rear tab Z>=110 + 2x M4 top-tab inserts + 2x captive sq-nut pockets (sign rail)",
 "variable_pitch_exit_hood": "MUST PRINT: stowable 159 mm offset flat hood (dn=+4, s=-14..+145) on existing hinge",
 "shooter_coaxial_swing_arm": "NO REPRINT: identical part to 6e47eb2, only rotated 3.85 deg in assembly pose",
 "odom_pod": "9.5 mm tab above the arm, 3 M4 inserts on the channel holes",
 "asymmetrical_funnel_wing": "REWORK OK: use 6e47eb2 5.6 mm through-holes w/ M4 + washer + nylock",
 "s1_servo_guard_cage": "MUST PRINT: 6e47eb2 had 1.27 mm ear error; v111426zc adds 4 explicit upright holes",
 "s3_indexer_servo_bracket": "MUST PRINT: 6e47eb2 had 3/4 bad channel holes; widened flange X -26 & thicker ears",
 "intake_upright_bearing": "REWORK OK: use 6e47eb2 5.6 mm through-holes w/ M4 + washer + nylock",
}
tiles = []
for n in files:
    out = OUT + n.replace(".3mf", ".png")
    render(R + "cad/3MF/v12/" + n, fil(n), n.replace(".3mf", ""), out)
    w = next((v for k, v in why.items() if n.startswith(k)), "")
    tiles.append((out, n.replace(".3mf", ""), fil(n), w))
    print("ok", n)
W, H = 700, 360
sheet = Image.new("RGB", (W * 3, H * ((len(tiles) + 2) // 3)), "white")
dr = ImageDraw.Draw(sheet)
try: ft = ImageFont.truetype("arial.ttf", 15)
except Exception: ft = ImageFont.load_default()
for i, (p, n, f, w) in enumerate(tiles):
    im = Image.open(p).convert("RGB"); im.thumbnail((W, H - 40))
    x, y = (i % 3) * W, (i // 3) * H
    sheet.paste(im, (x, y + 4))
    dr.text((x + 8, y + H - 34), w, fill=(60, 60, 60), font=ft)
sheet.save(OUT + "_REPRINT_SHEET.png"); print(OUT + "_REPRINT_SHEET.png", len(tiles))
