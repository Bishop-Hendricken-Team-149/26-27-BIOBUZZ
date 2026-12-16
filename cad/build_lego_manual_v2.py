"""
Build an AUTHENTIC LEGO-STYLE visual assembly manual for HIVE-QUEEN (FTC 149) v111426zf:
  1. docs/09_LEGO_ASSEMBLY_MANUAL.md          (all 30 dedicated annotated_step_01..30.png images!)
  2. docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf (34-page studio-grade LEGO booklet!)

Features:
  - Soft LEGO sky-blue canvas (#EBF4FF) + giant bold LEGO step numbers (1..30)
  - Dedicated 1:1 TRUE-SCALE Visual Hardware & Fastener Ruler (Page 2)
  - Authentic white rounded top-left LEGO PARTS BOX on every step page with:
      * Real 3D custom-part thumbnails pulled from cad/out/reprint_v111426zf/*.png
      * Drawn vector silhouettes of EVERY screw (proportional to length!), nylock,
        brass Ruthex heat-set insert, captive square nut, washer, and printed sleeve!
  - Huge 3D-annotated Fusion 360 step render (annotated_step_01..30.png) filling ~70% of the page
  - Compact 2-column bottom action strip (zero text walls, zero clipping!)

Run:
  uv run -q --with reportlab --with pillow python cad/build_lego_manual_v2.py
"""
import os
import re
import sys

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lego_manual_data import STEPS

ROOT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ"
IMG_DIR = os.path.join(ROOT, "docs", "assembly_images")
LEGO_IMG_DIR = os.path.join(IMG_DIR, "lego_steps")
THUMB_DIR = os.path.join(ROOT, "cad", "out", "reprint_v111426zf")
MD_OUT = os.path.join(ROOT, "docs", "09_LEGO_ASSEMBLY_MANUAL.md")
PDF_OUT = os.path.join(ROOT, "docs", "HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf")

PAGE_W, PAGE_H = landscape(letter)  # 792 x 612 pt

LEGO_SKY   = colors.HexColor("#EBF4FF")
LEGO_NAVY  = colors.HexColor("#0F172A")
LEGO_BLUE  = colors.HexColor("#1D4ED8")
LEGO_CARD  = colors.HexColor("#FFFFFF")
LEGO_BD    = colors.HexColor("#93C5FD")
SLATE      = colors.HexColor("#334155")
MUTED      = colors.HexColor("#64748B")
BORDER     = colors.HexColor("#CBD5E1")
RED_BG     = colors.HexColor("#FEE2E2")
RED_BD     = colors.HexColor("#DC2626")
RED_FG     = colors.HexColor("#991B1B")
AMBER_BG   = colors.HexColor("#FEF3C7")
AMBER_BD   = colors.HexColor("#D97706")
AMBER_FG   = colors.HexColor("#92400E")
GREEN_BG   = colors.HexColor("#DCFCE7")
GREEN_BD   = colors.HexColor("#16A34A")
GREEN_FG   = colors.HexColor("#166534")
PURPLE     = colors.HexColor("#7C3AED")
GOLD       = colors.HexColor("#EAB308")

STAGE_COLORS = {
    "STAGE 1": colors.HexColor("#1E40AF"),
    "STAGE 2": colors.HexColor("#0369A1"),
    "STAGE 3": colors.HexColor("#0F766E"),
    "STAGE 4": colors.HexColor("#15803D"),
    "STAGE 5": colors.HexColor("#B45309"),
    "STAGE 6": colors.HexColor("#7E22CE"),
    "STAGE 7": colors.HexColor("#BE123C"),
}

BONUS_DIAGRAM = {
    "3":  ("jchute_hanger_inserts_closeup.png", "Hanger & part3 Inserts"),
    "6":  ("exp_hub_square_nuts_closeup.png", "Captive M4 Sq Nuts"),
    "14": ("jchute_hanger_inserts_closeup.png", "6x M3x12 -> part3"),
    "18": ("screw_map_turret_deck.png", "Turret Deck Hole Map"),
    "19": ("screw_map_shooter_plates.png", "Side Plate Hole Map"),
    "30": ("exp_hub_square_nuts_closeup.png", "3x Washers Stackup"),
}

AVAILABLE_THUMBS = {}
if os.path.isdir(THUMB_DIR):
    for fn in os.listdir(THUMB_DIR):
        if fn.endswith(".png") and not fn.startswith("_"):
            AVAILABLE_THUMBS[fn[:-4]] = os.path.join(THUMB_DIR, fn)


def find_part_thumb(part_desc: str):
    low = part_desc.lower()
    m = re.search(r"([a-z0-9_\-]+)\.3mf", low)
    if m and m.group(1) in AVAILABLE_THUMBS:
        return AVAILABLE_THUMBS[m.group(1)]
    kw_map = [
        ("part4", "j_chute_part4_front_hanger_left"),
        ("part1", "j_chute_part1_upper_wall"),
        ("part2", "j_chute_part2_bend_lower_ramp"),
        ("part3", "j_chute_part3_front_ramp"),
        ("control hub", "rev_control_hub_mount_plate_right"),
        ("expansion hub", "rev_expansion_hub_mount_plate_left"),
        ("pinpoint", "pinpoint_v2_mount_plate"),
        ("bearing_and_stop_plate_left", "intake_upright_bearing_and_stop_plate_left"),
        ("bearing_and_stop_plate_right", "intake_upright_bearing_and_stop_plate_right"),
        ("m7_intake_motor_clamp", "m7_intake_motor_clamp_saddle_left"),
        ("floating_intake_swing_arm", "floating_intake_swing_arm_left"),
        ("compliant_wheel", "floating_spoked_compliant_wheel_1"),
        ("funnel_wing_left", "asymmetrical_funnel_wing_left_long"),
        ("funnel_wing_right", "asymmetrical_funnel_wing_right_short"),
        ("s1_servo_guard", "s1_servo_guard_cage"),
        ("blocker_gate", "g407_front_lip_blocker_gate"),
        ("s3_indexer_servo_bracket", "s3_indexer_servo_bracket"),
        ("indexer_stopper", "indexer_stopper_gate_3prong_fingers"),
        ("magazine_shroud_left", "sprung_magazine_shroud_left"),
        ("magazine_shroud_right", "sprung_magazine_shroud_right"),
        ("m8_magazine_motor", "m8_magazine_motor_clamp_saddle_right"),
        ("double_shear_plate_right", "magazine_outboard_double_shear_plate_right"),
        ("gecko1", "gecko1_coaxial_swing_arm_on_m8"),
        ("gecko2", "gecko2_coaxial_swing_arm_left"),
        ("foot_bracket", "turret_side_plate_foot_bracket_left"),
        ("flywheel_motor_saddle", "turret_flywheel_motor_saddle_left_m5"),
        ("coaxial_swing_arm", "shooter_coaxial_swing_arm_left"),
        ("htd5m_16t", "htd5m_16t_9mm_rex8"),
        ("htd5m_20t", "htd5m_20t_9mm_rex8"),
        ("htd5m_32t", "htd5m_32t_9mm_rex8"),
        ("htd3m_32t", "htd3m_32t_6mm_rex8"),
        ("htd3m_33t", "htd3m_33t_6mm_rex8"),
        ("standoff_tube", "turret_ds_standoff_tube_left_-46"),
        ("s6_hood", "turret_servo_cradle_s6_hood"),
        ("exit_hood", "variable_pitch_exit_hood_full"),
        ("huskylens", "dfrobot_huskylens_mount_block"),
        ("switch_housing", "rev_main_power_switch_housing"),
        ("impact_guard_cage", "main_power_switch_impact_guard_cage"),
        ("shed_shield", "g409_sloped_deck_shed_shield_left"),
        ("sign slide rail", "robot_sign_left_slide_rail_bottom"),
        ("149 sign", "robot_sign_plate_149_red"),
        ("spacer_left", "sign_rail_bolt_spacer_left_-28_112"),
        ("sleeve", "printed_hardware_plate_preview"),
        ("washer", "printed_hardware_plate_preview"),
    ]
    for k, stem in kw_map:
        if k in low and stem in AVAILABLE_THUMBS:
            return AVAILABLE_THUMBS[stem]
    return None


def stage_color(stage_str: str):
    for k, col in STAGE_COLORS.items():
        if stage_str.startswith(k):
            return col
    return LEGO_BLUE


def wrap_text(c, text, font_name, font_size, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if c.stringWidth(test, font_name, font_size) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_image_fit(c, path, x, y, w, h, border=True, radius=6):
    if not os.path.exists(path):
        c.setFillColor(colors.HexColor("#F1F5F9"))
        c.roundRect(x, y, w, h, radius, fill=1, stroke=1)
        return
    with PILImage.open(path) as im:
        iw, ih = im.size
    scale = min((w - 4) / iw, (h - 4) / ih)
    dw, dh = iw * scale, ih * scale
    dx = x + (w - dw) / 2.0
    dy = y + (h - dh) / 2.0
    c.setFillColor(colors.white)
    c.setStrokeColor(LEGO_BD if border else colors.white)
    c.setLineWidth(1.2 if border else 0)
    c.roundRect(x, y, w, h, radius, fill=1, stroke=1 if border else 0)
    c.drawImage(path, dx, dy, dw, dh, preserveAspectRatio=True, mask="auto")


def draw_screw_silhouette(c, x, y, screw_type, note=""):
    st = screw_type.lower()
    nt = note.lower()
    m_len = re.search(r"x(\d+)", st)
    length_mm = int(m_len.group(1)) if m_len else 16
    shaft_w = max(8.0, min(26.0, 5.5 + length_mm * 0.30))

    c.saveState()
    if "insert" in st:
        c.setFillColor(GOLD)
        c.setStrokeColor(AMBER_FG)
        c.setLineWidth(0.9)
        c.roundRect(x + 8, y + 2, 16, 10, 1.5, fill=1, stroke=1)
        c.setLineWidth(0.6)
        for kx in (11, 15, 19):
            c.line(x + kx, y + 2, x + kx + 3, y + 12)
            c.line(x + kx + 3, y + 2, x + kx, y + 12)
    elif "nut" in st and "m4x" not in st and "m3x" not in st:
        c.setFillColor(RED_BD)
        c.setStrokeColor(LEGO_NAVY)
        c.setLineWidth(0.9)
        c.rect(x + 12, y + 1, 12, 12, fill=1, stroke=1)
        c.setFillColor(colors.white)
        c.circle(x + 18, y + 7, 3, fill=1, stroke=1)
    elif "sleeve" in st:
        c.setFillColor(colors.HexColor("#F59E0B"))
        c.setStrokeColor(AMBER_FG)
        c.setLineWidth(0.9)
        c.roundRect(x + 4, y + 2.5, 22, 9, 2, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#38BDF8"))
        c.setStrokeColor(LEGO_BLUE)
        c.ellipse(x + 28, y + 2, x + 38, y + 12, fill=1, stroke=1)
    elif "rod" in st:
        c.setFillColor(colors.HexColor("#94A3B8"))
        c.setStrokeColor(LEGO_NAVY)
        c.setLineWidth(0.8)
        c.rect(x + 4, y + 5, 32, 4, fill=1, stroke=1)
        for nx in (x + 2, x + 33):
            c.setFillColor(SLATE)
            c.rect(nx, y + 2.5, 5, 9, fill=1, stroke=1)
    elif "bh" in st:
        c.setFillColor(PURPLE)
        c.setStrokeColor(LEGO_NAVY)
        c.setLineWidth(0.8)
        c.wedge(x + 1, y + 2, x + 9, y + 12, 90, 180, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#C4B5FD"))
        c.rect(x + 5, y + 5, shaft_w, 4, fill=1, stroke=1)
    elif "set" in st:
        c.setFillColor(LEGO_NAVY)
        c.setStrokeColor(LEGO_NAVY)
        c.rect(x + 10, y + 4.5, 12, 5, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#CBD5E1"))
        c.rect(x + 24, y + 3, 6, 8, fill=1, stroke=1)
    elif "m3" in st:
        c.setFillColor(GREEN_BD)
        c.setStrokeColor(LEGO_NAVY)
        c.setLineWidth(0.8)
        c.roundRect(x + 2, y + 3, 4.5, 8, 1, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#86EFAC"))
        c.rect(x + 6.5, y + 5.2, shaft_w, 3.6, fill=1, stroke=1)
    else:
        c.setFillColor(LEGO_BLUE)
        c.setStrokeColor(LEGO_NAVY)
        c.setLineWidth(0.8)
        c.roundRect(x + 2, y + 2, 5.5, 10, 1, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#93C5FD"))
        c.rect(x + 7.5, y + 4.8, shaft_w, 4.4, fill=1, stroke=1)

    rx = min(x + 34, x + 7.5 + shaft_w + 1.5)
    if "nylock" in nt:
        c.setFillColor(SLATE)
        c.setStrokeColor(LEGO_NAVY)
        c.setLineWidth(0.7)
        c.rect(rx, y + 3, 4.5, 8, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#38BDF8"))
        c.rect(rx + 3.2, y + 3.5, 1.8, 7, fill=1, stroke=0)
    elif "insert" in nt and "insert" not in st:
        c.setFillColor(GOLD)
        c.setStrokeColor(AMBER_FG)
        c.setLineWidth(0.7)
        c.rect(rx, y + 3.2, 5.5, 7.6, fill=1, stroke=1)
    elif ("square" in nt or "sq nut" in nt or "captive" in nt) and "nut" not in st:
        c.setFillColor(RED_BD)
        c.setStrokeColor(LEGO_NAVY)
        c.setLineWidth(0.7)
        c.rect(rx, y + 3, 5.5, 8, fill=1, stroke=1)
    c.restoreState()


def build_markdown():
    L = []
    A = L.append
    A("# HIVE-QUEEN (FTC 149) — Visual LEGO-Style Step-by-Step Assembly Manual (`v111426zf`)")
    A("")
    A("**30 Dedicated Visual Steps · Every Step Has Its Own Annotated Fusion 360 Render With Exact Screw, Nylock, Insert & Sleeve Callouts!**")
    A("")
    A("> **Printable Studio-Grade LEGO Booklet:** Open **`docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf`** (34 landscape pages with 1:1 true-scale screw ruler, real 3D part thumbnails in every top-left LEGO Parts Box, drawn hardware silhouettes, and 30 dedicated annotated 3D step pages!).")
    A("")
    A("![HIVE-QUEEN v111426zf Completed Robot](assembly_images/step_00_hero_front_right.png)")
    A("")
    A("## Step 0 — Bench Prep, Filament Tiers & Printed-Sleeve Guide")
    A("")
    A("1. **Ruthex Heat-Set Inserts (Printed Parts ONLY — NEVER in acrylic!):** M4×8.1 into `5.6 mm` holes (`33×` total — 6 fewer now that 4-Bar Odometry Pods bolt straight to the rear crossbar with zero cradles!); M3×5.7 into `4.0 mm` holes (`45×` total). Iron `250–260 °C` in PETG-CF / `200–210 °C` in PLA+.")
    A("2. **Cast Acrylic Deck Tapping:** Hand-tap the `9× 3.3 mm` deck holes **M4 × 0.7** with **soapy water ONLY** (NEVER petroleum oil or Loctite — both craze and crack cast acrylic!).")
    A("3. **Filament Tiers (1-Spool PETG-CF Budget):** **MUST BE PETG-CF/PETG (`5` parts):** M5/M6/M7/M8 motor split-clamps + `htd5m_16t_9mm_rex8.3mf`. **PREFER PETG-CF / PETG / PLA+ (`5` parts):** exit hood + S1/Switch cages + funnel wings. **PLA / PLA+ IS 100% FINE:** all 5 J-Chute pieces, shrouds, hub plates, sheds, mounts, signs & 49-pc printed hardware kit. *(5× intake wheels stay TPU 95A; both old odometry cradles are NO LONGER NEEDED!)*")
    A("")
    A("![Printed Sleeves and Washers Explainer](assembly_images/printed_sleeves_and_washers_explainer.png)")
    A("")
    A("---")
    A("")

    for st in STEPS:
        n = int(st["num"])
        A(f"## Step {n} — {st['title']}")
        A(f"*{st['stage']} · {st['subtitle']}*")
        A("")
        if st["warning"]:
            kind, msg = st["warning"]
            tag = "STOP — ORDER TRAP" if kind == "TRAP" else ("WARNING" if kind == "WARN" else "PRO TIP")
            A(f"> **{tag}:** {msg}")
            A("")
        A(f"![Step {n} Annotated 3D Render](assembly_images/lego_steps/annotated_step_{n:02d}.png)")
        A("")
        if st["num"] in BONUS_DIAGRAM:
            bfn, bcap = BONUS_DIAGRAM[st["num"]]
            A(f"![{bcap}](assembly_images/{bfn})")
            A("")
        A("### Parts & Fasteners for Step " + st["num"])
        A("| Qty | Part |")
        A("|---:|---|")
        for q, p in st["parts"]:
            A(f"| **{q}×** | {p} |")
        A("")
        if st["screws"]:
            A("| Fastener | Qty | Tool | Where It Goes | Nut / Insert |")
            A("|---|---:|---|---|---|")
            for typ, q, tool, where, nut in st["screws"]:
                A(f"| **`{typ}`** | **{q}×** | {tool} | {where} | {nut} |")
            A("")
        for i, line in enumerate(st["steps"], 1):
            A(f"{i}. {line}")
        A("")
        A("---")
        A("")

    with open(MD_OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print(f"MARKDOWN BUILT OK: {MD_OUT} ({len(L)} lines, {len(STEPS)} dedicated steps)")


def draw_cover_page(c, total_pages):
    c.setFillColor(LEGO_NAVY)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(LEGO_BLUE)
    c.rect(0, PAGE_H - 96, PAGE_W, 96, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 25)
    c.drawString(28, PAGE_H - 46, "HIVE-QUEEN (FTC 149)  —  LEGO ASSEMBLY MANUAL")
    c.setFont("Helvetica-Bold", 11.5)
    c.setFillColor(colors.HexColor("#BFDBFE"))
    c.drawString(28, PAGE_H - 72, "30 Dedicated Visual Step Pages  ·  Real 3D Part Thumbnails  ·  Drawn Screws, Nylocks, Inserts & Sleeves  ·  v111426zf")

    draw_image_fit(c, os.path.join(IMG_DIR, "step_00_hero_front_right.png"), 28, 108, 495, PAGE_H - 224, border=True, radius=10)

    rx, rw = 540, PAGE_W - 568
    c.setFillColor(colors.HexColor("#1E293B"))
    c.setStrokeColor(LEGO_BLUE)
    c.setLineWidth(1.5)
    c.roundRect(rx, 108, rw, PAGE_H - 224, 10, fill=1, stroke=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(rx + 14, PAGE_H - 140, "BUILD AT A GLANCE")
    facts = [
        ("CAD Master", "HIVE QUEEN v111426zf (v7)"),
        ("Visual Steps", "30 Dedicated 3D Pages (1/Step)"),
        ("Mass / Envelope", "12.44 kg | 444 x 448 x 442 mm"),
        ("Odometry Pods", "2x goBILDA 4-Bar (Zero Cradles!)"),
        ("Heat-Set Inserts", "33x M4 (5.6mm) | 45x M3 (4.0mm)"),
        ("Cast Acrylic", "9 Plates (6.35mm) — Tap w/ Soap!"),
        ("Printed Kit", "49-pc Sleeves & Acrylic Washers"),
        ("Hex Drivers", "3.0 mm (M4) | 2.5 mm (M3/BH)"),
    ]
    y = PAGE_H - 168
    for k, v in facts:
        c.setFillColor(colors.HexColor("#93C5FD"))
        c.setFont("Helvetica-Bold", 8.5)
        c.drawString(rx + 14, y, k.upper())
        c.setFillColor(colors.white)
        c.setFont("Helvetica", 9.8)
        c.drawString(rx + 14, y - 13, v)
        y -= 38

    c.setFillColor(colors.HexColor("#1E293B"))
    c.roundRect(28, 22, PAGE_W - 56, 70, 8, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(42, 72, "HOW TO READ THIS MANUAL (COLOR-CODED FASTENERS ON EVERY SINGLE STEP IMAGE):")
    legend = [
        (42,  LEGO_BLUE, "BLUE = M4 SHCS (3mm hex)"),
        (205, PURPLE,    "PURPLE = M4 Button-Head (2.5mm)"),
        (398, GREEN_BD,  "GREEN = M3 SHCS (2.5mm)"),
        (555, GOLD,      "GOLD = Ruthex Insert / Orange = Sleeve"),
    ]
    for lx, lcol, ltxt in legend:
        c.setFillColor(lcol)
        c.circle(lx + 5, 46, 5, fill=1, stroke=0)
        c.setFillColor(colors.HexColor("#E2E8F0"))
        c.setFont("Helvetica-Bold", 8.8)
        c.drawString(lx + 15, 43, ltxt)
    c.setFillColor(colors.HexColor("#94A3B8"))
    c.setFont("Helvetica", 8)
    c.drawRightString(PAGE_W - 38, 30, f"Page 1 of {total_pages}")
    c.showPage()


def draw_hardware_ruler_page(c, total_pages):
    c.setFillColor(LEGO_SKY)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(LEGO_NAVY)
    c.rect(0, PAGE_H - 54, PAGE_W, 54, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 16.5)
    c.drawString(24, PAGE_H - 34, "VISUAL HARDWARE GUIDE  —  1:1 TRUE-SCALE SCREW RULER, NUTS & INSERTS")
    c.setFont("Helvetica", 9.5)
    c.setFillColor(colors.HexColor("#93C5FD"))
    c.drawRightString(PAGE_W - 24, PAGE_H - 33, f"Page 2 of {total_pages}")

    MM = 72.0 / 25.4
    c.setFillColor(colors.white)
    c.setStrokeColor(LEGO_BD)
    c.setLineWidth(1.4)
    c.roundRect(20, 22, 470, PAGE_H - 92, 8, fill=1, stroke=1)
    c.setFillColor(LEGO_NAVY)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(34, PAGE_H - 92, "1:1 TRUE-SCALE SCREW LENGTH RULER (Print at 100% — Hold Screws Over Bars!)")

    screws_1to1 = [
        ("M3x6 Set Screw",  6,  "set",     "14x Printed HTD Pulleys (1.5mm hex)"),
        ("M3x8 SHCS",       8,  "m3_shcs", "lipColor V3 on J-chute part3"),
        ("M3x12 SHCS",      12, "m3_shcs", "J-chute seams & part3 arms, S1/S3/S6, sensors"),
        ("M3x20 SHCS",      20, "m3_shcs", "REV Control & Expansion Hub corners (+ nylock)"),
        ("M3x25 SHCS",      25, "m3_shcs", "gecko1 18mm printed sleeve -> shroud M3 insert"),
        ("M4x6 SHCS",       6,  "m4_shcs", "Both 4-Bar Odometry Pods (included in box!)"),
        ("M4x10 BH",        10, "m4_bh",   "Motor faces, hub plates, Pinpoint, chute collar"),
        ("M4x12 SHCS",      12, "m4_shcs", "Tower walls, 1209 battery mount, Pinpoint spacer"),
        ("M4x14 SHCS",      14, "m4_shcs", "Mecanum hubs, S1 guard cage, switch guard cage"),
        ("M4x16 SHCS",      16, "m4_shcs", "Chassis joints, part4 hangers, wings, deck"),
        ("M4x20 SHCS",      20, "m4_shcs", "Pinpoint overhang corners, left stop plate rear"),
        ("M4x25 SHCS",      25, "m4_shcs", "M5/M6 flywheel saddles + 12mm shooter sleeves"),
        ("M4x30 SHCS",      30, "m4_shcs", "8x M5-M8 motor pinch bolts (+ METAL washers)"),
        ("M4x40 SHCS",      40, "m4_shcs", "Left 24mm & 32mm printed intake stop sleeves"),
        ("M4x45 BH",        45, "m4_bh",   "Left acrylic shear plate standoffs (INBOARD!)"),
        ("M4x50 BH",        50, "m4_bh",   "Right acrylic shear plate standoffs (INBOARD!)"),
        ("M4x60 SHCS",      60, "m4_shcs", "Left sign rails (+ 3x printed washers bottom)"),
        ("M4x75 SHCS",      75, "m4_shcs", "Right stop plate front (+ 10mm head spacer)"),
        ("90mm M4 Rod",     90, "rod",     "Right 24mm & 75mm sleeves (2808-0004-0090)"),
    ]
    y = PAGE_H - 115
    for name, lmm, kind, where in screws_1to1:
        c.setFillColor(LEGO_NAVY)
        c.setFont("Helvetica-Bold", 8.2)
        c.drawString(32, y + 2, name)
        sx = 112
        bar_w = lmm * MM
        if kind == "m4_bh":
            c.setFillColor(PURPLE)
            c.wedge(sx - 6, y + 0.5, sx + 4, y + 9.5, 90, 180, fill=1, stroke=0)
            c.setFillColor(colors.HexColor("#A78BFA"))
            c.rect(sx, y + 2.8, bar_w, 4.4, fill=1, stroke=0)
        elif kind == "m3_shcs":
            c.setFillColor(GREEN_BD)
            c.rect(sx - 6, y + 1.5, 6, 7, fill=1, stroke=0)
            c.setFillColor(colors.HexColor("#4ADE80"))
            c.rect(sx, y + 3.2, bar_w, 3.6, fill=1, stroke=0)
        elif kind == "set":
            c.setFillColor(LEGO_NAVY)
            c.rect(sx, y + 3.2, bar_w, 3.6, fill=1, stroke=0)
        elif kind == "rod":
            c.setFillColor(SLATE)
            c.rect(sx, y + 2.8, bar_w, 4.4, fill=1, stroke=0)
        else:
            c.setFillColor(LEGO_BLUE)
            c.rect(sx - 7.5, y + 0.8, 7.5, 8.4, fill=1, stroke=0)
            c.setFillColor(colors.HexColor("#60A5FA"))
            c.rect(sx, y + 2.8, bar_w, 4.4, fill=1, stroke=0)
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 7.3)
        txt = f"{lmm}mm" if (sx + bar_w + 6) > 362 else f"{lmm}mm · {where[:38]}"
        c.drawString(min(sx + bar_w + 6, 376), y + 2, txt)
        y -= 25.0

    rx, rw = 504, PAGE_W - 524
    c.setFillColor(colors.white)
    c.setStrokeColor(LEGO_BD)
    c.roundRect(rx, 22, rw, PAGE_H - 92, 8, fill=1, stroke=1)
    c.setFillColor(LEGO_NAVY)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(rx + 14, PAGE_H - 92, "NUTS, INSERTS, WASHERS & SLEEVES")

    cards = [
        ("Ruthex M4 x 8.1 Brass Insert", "33x total -> press into 5.6 mm holes in printed parts ONLY (NEVER acrylic!). Iron: 250-260C PETG-CF / 205C PLA+.", "insert", ""),
        ("Ruthex M3 x 5.7 Brass Insert", "45x total -> press into 4.0 mm holes (part3 arms, shrouds, foot brackets, sheds, switch housing).", "insert", ""),
        ("M4 & M3 Nylock Lock Nuts", "Blue nylon locking ring faces OUTWARD (last thread engages nylon). Used on ALL through-bolts!", "m4_shcs", "nylock"),
        ("Captive 2.8mm M4 Square Nut", "2x ONLY -> drop & tape into left Expansion Hub plate pockets in Step 6 BEFORE mounting plate!", "nut", "square"),
        ("METAL vs. PRINTED M4 Washers", "METAL (16x, 2801-0004-0008): ONLY on 8x motor clamps. PRINTED (40x): ALL acrylic holes & sign shims!", "sleeve", ""),
        ("Printed Hard-Stop Sleeves", "100% infill tubes sliding OVER full-length steel M4 screws / 90mm rods (steel carries 100% of load!).", "rod", ""),
    ]
    cy = PAGE_H - 122
    for title, desc, kind, nt in cards:
        c.setFillColor(colors.HexColor("#F8FAFC"))
        c.setStrokeColor(BORDER)
        c.roundRect(rx + 12, cy - 58, rw - 24, 68, 6, fill=1, stroke=1)
        draw_screw_silhouette(c, rx + 18, cy - 14, kind, nt)
        c.setFillColor(LEGO_NAVY)
        c.setFont("Helvetica-Bold", 9.0)
        c.drawString(rx + 64, cy - 4, title)
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 7.8)
        for li, ln in enumerate(wrap_text(c, desc, "Helvetica", 7.8, rw - 40)):
            c.drawString(rx + 18, cy - 24 - li * 10.5, ln)
        cy -= 78

    c.showPage()


def draw_prep_page(c, total_pages):
    c.setFillColor(LEGO_SKY)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(LEGO_NAVY)
    c.rect(0, PAGE_H - 54, PAGE_W, 54, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 17)
    c.drawString(24, PAGE_H - 34, "STEP 0  —  BENCH PREP, FILAMENT TIERS & PRINTED SLEEVES")
    c.setFillColor(colors.HexColor("#93C5FD"))
    c.setFont("Helvetica", 9.5)
    c.drawRightString(PAGE_W - 24, PAGE_H - 33, f"Page 3 of {total_pages}")

    y_bar = PAGE_H - 118
    tiers = [
        (20, 244, RED_BG, RED_BD, "#991B1B", "MUST BE PETG-CF / PETG (NO PLA — 5 parts)",
         "M5/M6/M7/M8 motor split-clamps + 16T backup pulley (hot motor cans creep PLA!)"),
        (272, 244, AMBER_BG, AMBER_BD, "#92400E", "PREFER PETG-CF / PETG / PLA+ (5 parts)",
         "Exit hood (PETG-CF best; PLA+ 5w/50% fallback) + S1/Switch cages + Funnel wings"),
        (524, 248, GREEN_BG, GREEN_BD, "#166534", "PLA / PLA+ IS 100% FINE (Everything Else!)",
         "5x J-Chute (slides better!), shrouds, hub plates, mounts, sheds & 49-pc kit (NO odom cradles!)"),
    ]
    for tx, tw, bg, bd, fg, hdr, body in tiers:
        c.setFillColor(bg)
        c.setStrokeColor(bd)
        c.setLineWidth(1.2)
        c.roundRect(tx, y_bar, tw, 54, 6, fill=1, stroke=1)
        c.setFillColor(colors.HexColor(fg))
        c.setFont("Helvetica-Bold", 7.8)
        c.drawString(tx + 8, y_bar + 40, hdr)
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 7.3)
        for li, ln in enumerate(wrap_text(c, body, "Helvetica", 7.3, tw - 16)):
            c.drawString(tx + 8, y_bar + 28 - li * 9.5, ln)

    draw_image_fit(c, os.path.join(IMG_DIR, "printed_sleeves_and_washers_explainer.png"),
                   20, 22, PAGE_W - 40, y_bar - 30, border=True, radius=8)
    c.showPage()


def draw_lego_step_page(c, st, page_num, total_pages):
    n = int(st["num"])
    scol = stage_color(st["stage"])

    c.setFillColor(LEGO_SKY)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

    top_h = 48
    c.setFillColor(LEGO_NAVY)
    c.rect(0, PAGE_H - top_h, PAGE_W, top_h, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.roundRect(14, PAGE_H - 42, 46, 36, 6, fill=1, stroke=0)
    c.setFillColor(LEGO_NAVY)
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(37, PAGE_H - 33, str(n))
    st_short = st["stage"].split("—")[0].strip()
    c.setFillColor(scol)
    c.roundRect(68, PAGE_H - 36, 56, 20, 4, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(96, PAGE_H - 29, st_short)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 14.2)
    c.drawString(132, PAGE_H - 24, st["title"][:68])
    c.setFillColor(colors.HexColor("#93C5FD"))
    c.setFont("Helvetica", 8.6)
    c.drawString(132, PAGE_H - 39, st["subtitle"][:95])
    c.setFillColor(colors.HexColor("#CBD5E1"))
    c.setFont("Helvetica-Bold", 8.8)
    c.drawRightString(PAGE_W - 16, PAGE_H - 28, f"Page {page_num} / {total_pages}")

    warn_h = 26 if st["warning"] else 0
    foot_h = 78
    main_y0 = 14 + foot_h + (warn_h + 6 if warn_h else 0)
    main_h = PAGE_H - top_h - main_y0 - 10

    box_x, box_w = 14, 226
    c.setFillColor(LEGO_CARD)
    c.setStrokeColor(LEGO_BD)
    c.setLineWidth(1.8)
    c.roundRect(box_x, main_y0, box_w, main_h, 8, fill=1, stroke=1)

    c.setFillColor(scol)
    c.roundRect(box_x, main_y0 + main_h - 22, box_w, 22, 6, fill=1, stroke=0)
    c.rect(box_x, main_y0 + main_h - 22, box_w, 8, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9.0)
    c.drawString(box_x + 10, main_y0 + main_h - 15, f"STEP {n} PARTS & FASTENERS BOX")

    cur_y = main_y0 + main_h - 30
    for q, pname in st["parts"]:
        if cur_y < main_y0 + 135:
            break
        thumb = find_part_thumb(pname)
        lines = wrap_text(c, pname, "Helvetica", 7.3, box_w - (68 if thumb else 34))
        row_h = max(23 if thumb else 13, len(lines[:2]) * 9.0 + 5)
        c.setFillColor(LEGO_NAVY)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(box_x + 8, cur_y - 10, f"{q}x")
        tx = box_x + 28
        if thumb:
            draw_image_fit(c, thumb, tx, cur_y - row_h + 2, 34, row_h - 2, border=True, radius=3)
            tx += 38
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 7.3)
        for li, ln in enumerate(lines[:2]):
            c.drawString(tx, cur_y - 8 - li * 8.8, ln)
        cur_y -= (row_h + 3)

    c.setStrokeColor(BORDER)
    c.setLineWidth(0.9)
    c.line(box_x + 8, cur_y + 2, box_x + box_w - 8, cur_y + 2)
    cur_y -= 9
    c.setFillColor(LEGO_BLUE)
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(box_x + 10, cur_y, "HARDWARE (DRAWN SILHOUETTES):")
    cur_y -= 15

    n_sc = max(1, len(st["screws"]))
    avail_sc = max(30, cur_y - main_y0 - 4)
    card_h = min(31.0, max(22.0, (avail_sc / n_sc) - 3.0))
    for typ, q, tool, where, nut in st["screws"]:
        if cur_y - card_h + 11 < main_y0 + 3:
            break
        c.setFillColor(colors.HexColor("#F8FAFC"))
        c.setStrokeColor(BORDER)
        c.setLineWidth(0.6)
        c.roundRect(box_x + 6, cur_y - card_h + 11, box_w - 12, card_h, 4, fill=1, stroke=1)
        c.setFillColor(LEGO_NAVY)
        c.setFont("Helvetica-Bold", 10.0)
        c.drawString(box_x + 10, cur_y - 2, f"{q}x")
        draw_screw_silhouette(c, box_x + 30, cur_y - 6, typ, nut)
        c.setFillColor(LEGO_NAVY)
        c.setFont("Helvetica-Bold", 7.8)
        c.drawString(box_x + 76, cur_y + 1, f"{typ} ({tool})")
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 6.6)
        short_note = f"{nut} · {where}"
        if len(short_note) > 36:
            short_note = short_note[:35] + "…"
        c.drawString(box_x + 76, cur_y - 9.5, short_note)
        cur_y -= (card_h + 3)

    vis_x = box_x + box_w + 10
    vis_w = PAGE_W - vis_x - 14
    ann_path = os.path.join(LEGO_IMG_DIR, f"annotated_step_{n:02d}.png")

    if st["num"] in BONUS_DIAGRAM:
        bfn, bcap = BONUS_DIAGRAM[st["num"]]
        bpath = os.path.join(IMG_DIR, bfn)
        top_img_h = main_h * 0.67
        bot_img_h = main_h - top_img_h - 6
        draw_image_fit(c, ann_path, vis_x, main_y0 + bot_img_h + 6, vis_w, top_img_h, border=True, radius=8)
        draw_image_fit(c, bpath, vis_x, main_y0, vis_w, bot_img_h, border=True, radius=6)
        c.setFillColor(LEGO_NAVY)
        c.setFont("Helvetica-Bold", 7.2)
        c.drawString(vis_x + 8, main_y0 + bot_img_h - 11, f"DETAIL: {bcap}")
    else:
        draw_image_fit(c, ann_path, vis_x, main_y0, vis_w, main_h, border=True, radius=8)

    if st["warning"]:
        kind, msg = st["warning"]
        bg, bd, fg = (RED_BG, RED_BD, RED_FG) if kind == "TRAP" else ((AMBER_BG, AMBER_BD, AMBER_FG) if kind == "WARN" else (GREEN_BG, GREEN_BD, GREEN_FG))
        wy = 14 + foot_h + 5
        c.setFillColor(bg)
        c.setStrokeColor(bd)
        c.setLineWidth(1.3)
        c.roundRect(14, wy, PAGE_W - 28, warn_h, 5, fill=1, stroke=1)
        c.setFillColor(fg)
        c.setFont("Helvetica-Bold", 7.8)
        tag = "STOP · ORDER TRAP: " if kind == "TRAP" else ("WARNING: " if kind == "WARN" else "TIP: ")
        for li, ln in enumerate(wrap_text(c, tag + msg, "Helvetica-Bold", 7.6, PAGE_W - 44)[:2]):
            c.drawString(22, wy + warn_h - 10 - li * 9.5, ln)

    c.setFillColor(colors.white)
    c.setStrokeColor(LEGO_BD)
    c.setLineWidth(1.2)
    c.roundRect(14, 12, PAGE_W - 28, foot_h, 7, fill=1, stroke=1)
    steps_list = st["steps"]
    mid = (len(steps_list) + 1) // 2
    col_w = (PAGE_W - 56) / 2.0
    for col_i, chunk in enumerate([steps_list[:mid], steps_list[mid:]]):
        cx = 22 + col_i * (col_w + 12)
        sy = 12 + foot_h - 13
        for idx_in_col, sline in enumerate(chunk):
            snum = idx_in_col + 1 + (0 if col_i == 0 else mid)
            wls = wrap_text(c, sline, "Helvetica", 7.2, col_w - 20)
            c.setFillColor(scol)
            c.circle(cx + 6, sy + 2.5, 6.0, fill=1, stroke=0)
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 7.4)
            c.drawCentredString(cx + 6, sy - 0.3, str(snum))
            c.setFillColor(LEGO_NAVY)
            c.setFont("Helvetica", 7.2)
            for li, ln in enumerate(wls[:3]):
                c.drawString(cx + 16, sy - li * 8.6, ln)
            sy -= (min(3, len(wls)) * 8.6 + 4.5)

    c.showPage()


def draw_signoff_page(c, total_pages):
    c.setFillColor(LEGO_SKY)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(LEGO_NAVY)
    c.rect(0, PAGE_H - 54, PAGE_W, 54, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 17)
    c.drawString(24, PAGE_H - 34, "FINAL PRE-MATCH BENCH SIGN-OFF  —  HIVE-QUEEN (FTC 149)")
    c.setFillColor(colors.HexColor("#93C5FD"))
    c.setFont("Helvetica", 9.5)
    c.drawRightString(PAGE_W - 24, PAGE_H - 33, f"Page {total_pages} of {total_pages}")

    draw_image_fit(c, os.path.join(IMG_DIR, "step_15_signs_final_front_left.png"), 20, 195, 370, PAGE_H - 265, border=True, radius=8)
    draw_image_fit(c, os.path.join(IMG_DIR, "step_15b_final_rear_left.png"), 402, 195, 370, PAGE_H - 265, border=True, radius=8)

    c.setFillColor(colors.white)
    c.setStrokeColor(LEGO_BD)
    c.roundRect(20, 20, PAGE_W - 40, 162, 8, fill=1, stroke=1)
    c.setFillColor(LEGO_NAVY)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(34, 164, "FINAL COMPETITION CHECKLIST (INITIAL BEFORE LEAVING THE PIT)")
    checks = [
        "[ ] R102 Sizing Box: S6 hood stowed at 24 deg -> passes 18\" x 18\" x 18\" (444 x 448 x 442 mm) easily",
        "[ ] Drivetrain X-Rollers: All 4 mecanum wheels form an X viewed from TOP; M1-M4 encoders count positive forward",
        "[ ] 4-Bar Odometry Pods: Both 3110-0001-0002 wheels spring-loaded on tiles (Pod X front face, Pod Y inside crossbar)",
        "[ ] Zero I2C Clashes: CH Bus1=Pinpoint, Bus2=HuskyLens, Bus3=throatColor | EH Bus0=lipColor, Bus1=Dist1, Bus2=Dist2",
        "[ ] 7-Belt Free Spin: All 7 HTD belts track centered; 16T PETG-CF M3x6 set screws recessed below belt teeth",
        "[ ] Acrylic & Clamps: Printed washers on ALL acrylic holes (NO Loctite!); METAL washers on 8x M5-M8 pinch bolts",
        "[ ] Safety & Signs: R603.B guarded power switch works; both Red & Blue 149 sign sets packed (R401-R403)",
    ]
    cy = 144
    c.setFont("Helvetica", 8.8)
    c.setFillColor(SLATE)
    for chk in checks:
        c.drawString(36, cy, chk)
        cy -= 18
    c.showPage()


def build_pdf():
    total_pages = 3 + len(STEPS) + 1
    c = canvas.Canvas(PDF_OUT, pagesize=landscape(letter))
    c.setTitle("HIVE-QUEEN (FTC 149) — Authentic LEGO-Style Visual Assembly Manual (v111426zf)")
    c.setAuthor("FTC Team 149 — Bishop Hendricken")

    draw_cover_page(c, total_pages)
    draw_hardware_ruler_page(c, total_pages)
    draw_prep_page(c, total_pages)
    for idx, st in enumerate(STEPS, 4):
        draw_lego_step_page(c, st, idx, total_pages)
    draw_signoff_page(c, total_pages)

    c.save()
    print(f"LEGO PDF BUILT OK: {PDF_OUT} ({os.path.getsize(PDF_OUT):,} bytes, {total_pages} pages)")


if __name__ == "__main__":
    build_markdown()
    build_pdf()
