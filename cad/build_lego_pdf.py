"""
Generate a polished, landscape LEGO-Technic-style printable PDF assembly booklet:
  docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf
from the deterministic Fusion 360 renders in docs/assembly_images/.

Run:
  uv run -q --with reportlab --with pillow python cad/build_lego_pdf.py
"""
import os
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from PIL import Image

ROOT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ"
IMG_DIR = os.path.join(ROOT, "docs", "assembly_images")
OUT_PDF = os.path.join(ROOT, "docs", "HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf")

PAGE_W, PAGE_H = landscape(letter)  # 792 x 612 pt (11 x 8.5 in)

# LEGO-Technic-inspired palette
NAVY = colors.HexColor("#0F172A")
BLUE = colors.HexColor("#1D4ED8")
LIGHT_BLUE = colors.HexColor("#EFF6FF")
BORDER_BLUE = colors.HexColor("#BFDBFE")
AMBER_BG = colors.HexColor("#FEF3C7")
AMBER_BD = colors.HexColor("#F59E0B")
RED_BG = colors.HexColor("#FEE2E2")
RED_BD = colors.HexColor("#DC2626")
GREEN_BG = colors.HexColor("#DCFCE7")
GREEN_BD = colors.HexColor("#16A34A")
SLATE = colors.HexColor("#334155")
MUTED = colors.HexColor("#64748B")
BG_LIGHT = colors.HexColor("#F8FAFC")


def wrap_text(c, text, font, size, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if c.stringWidth(cand, font, size) <= max_w:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_image_fit(c, img_path, x, y, w, h, border=True):
    im = Image.open(img_path)
    iw, ih = im.size
    scale = min(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    dx = x + (w - dw) / 2.0
    dy = y + (h - dh) / 2.0
    if border:
        c.setFillColor(colors.white)
        c.setStrokeColor(colors.HexColor("#CBD5E1"))
        c.setLineWidth(0.8)
        c.roundRect(x, y, w, h, 6, fill=1, stroke=1)
    c.drawImage(ImageReader(img_path), dx, dy, width=dw, height=dh, preserveAspectRatio=True, mask="auto")


def draw_header(c, step_num, title, subtitle, page_no, total_pages):
    # Top navy bar
    c.setFillColor(NAVY)
    c.rect(0, PAGE_H - 52, PAGE_W, 52, fill=1, stroke=0)
    # LEGO Step Badge
    c.setFillColor(BLUE)
    c.roundRect(22, PAGE_H - 44, 72, 36, 6, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(58, PAGE_H - 21, "STEP")
    c.setFont("Helvetica-Bold", 17)
    c.drawCentredString(58, PAGE_H - 39, str(step_num))
    # Title & subtitle
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(108, PAGE_H - 27, title)
    c.setFillColor(colors.HexColor("#93C5FD"))
    c.setFont("Helvetica", 9.5)
    c.drawString(108, PAGE_H - 42, subtitle)
    # Footer
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 8)
    c.drawString(24, 14, "FTC Team 149 (Bishop Hendricken)  |  HIVE-QUEEN v111426zf  |  LEGO-Style CAD Assembly Manual")
    c.drawRightString(PAGE_W - 24, 14, f"Page {page_no} / {total_pages}")


def draw_cover(c, total_pages):
    c.setFillColor(NAVY)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    # Accent stripe
    c.setFillColor(colors.HexColor("#F59E0B"))
    c.rect(0, PAGE_H - 12, PAGE_W, 12, fill=1, stroke=0)
    # Left title block
    c.setFillColor(colors.HexColor("#F59E0B"))
    c.setFont("Helvetica-Bold", 12)
    c.drawString(36, PAGE_H - 64, "FTC TEAM 149  |  2026-2027 BIOBUZZ")
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 36)
    c.drawString(36, PAGE_H - 110, "HIVE-QUEEN")
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(colors.HexColor("#93C5FD"))
    c.drawString(36, PAGE_H - 138, "Step-by-Step Assembly Manual")
    c.setFont("Helvetica", 11)
    c.setFillColor(colors.HexColor("#CBD5E1"))
    c.drawString(36, PAGE_H - 162, "CAD Master: HIVE QUEEN v111426zf (Production Release)")

    # Key specs box
    c.setFillColor(colors.HexColor("#1E293B"))
    c.setStrokeColor(colors.HexColor("#334155"))
    c.roundRect(36, 70, 290, 340, 8, fill=1, stroke=1)
    specs = [
        ("ROBOT SPECS", None),
        ("Mass / CG:", "12.44 kg (27.4 lb) | 42.7% / 57.3% F/R"),
        ("Stowed (R102):", "444.0 x 447.6 x 441.6 mm (< 457.2 mm)"),
        ("Expanded (R105):", "470.6 x 447.6 x 530.9 mm"),
        ("Drivetrain:", "4x 312 RPM 5203 -> 1:1 miters -> 96 mm"),
        ("Shooter:", "2x 1620 RPM 5203 | 67.5 mm nip | PETG-CF hood"),
        ("Intake / Mag:", "2x 1150 RPM 5203 | 5x TPU + 2x 72 mm Gecko"),
        ("Servos (6V):", "3x goBILDA Dual Mode on 3125 Injector"),
        ("Sensors:", "Pinpoint v2, HuskyLens, 2x Color V3, 2x 2m ToF"),
        ("", None),
        ("BEFORE YOU START (STEP 0)", None),
        ("1. Inserts:", "Press Ruthex M3/M4 ONLY into printed parts."),
        ("2. Acrylic Tap:", "Tap 9x 3.3 mm deck holes M4 w/ SOAPY WATER."),
        ("3. NO Loctite:", "Never let Loctite/oil/CA touch cast acrylic!"),
        ("4. Pulleys:", "Drop 2x M3 hex nuts + M3x6 set screws first."),
        ("5. Build Order:", "Watch all 4 RED ORDER TRAP callouts inside!"),
    ]
    yy = 388
    for k, v in specs:
        if v is None:
            if k:
                c.setFillColor(colors.HexColor("#F59E0B"))
                c.setFont("Helvetica-Bold", 10)
                c.drawString(50, yy, k)
            yy -= 17
        else:
            c.setFillColor(colors.HexColor("#93C5FD"))
            c.setFont("Helvetica-Bold", 8.5)
            c.drawString(50, yy, k)
            c.setFillColor(colors.white)
            c.setFont("Helvetica", 8.5)
            c.drawString(130, yy, v)
            yy -= 17

    # Hero image on right
    draw_image_fit(c, os.path.join(IMG_DIR, "step_00_hero_front_right.png"), 346, 70, 412, 470, border=True)
    c.setFillColor(colors.HexColor("#94A3B8"))
    c.setFont("Helvetica", 8)
    c.drawString(36, 26, "15 Progressive Build Steps  |  22 Deterministic Fusion 360 CAD Views  |  Zero Unverified Assumptions")
    c.drawRightString(PAGE_W - 36, 26, f"Page 1 / {total_pages}")
    c.showPage()


def draw_step_page(c, step, page_no, total_pages):
    draw_header(c, step["num"], step["title"], step["subtitle"], page_no, total_pages)

    left_x = 22
    left_w = 278
    right_x = 314
    right_w = PAGE_W - right_x - 20
    top_y = PAGE_H - 66
    bot_y = 28

    # 1. Parts Box (LEGO style light-blue rounded card)
    parts = step["parts"]
    parts_h = 22 + len(parts) * 13.5 + 8
    parts_y = top_y - parts_h
    c.setFillColor(LIGHT_BLUE)
    c.setStrokeColor(BORDER_BLUE)
    c.setLineWidth(1.0)
    c.roundRect(left_x, parts_y, left_w, parts_h, 6, fill=1, stroke=1)
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(left_x + 10, top_y - 15, "PARTS NEEDED FOR THIS STEP")
    py = top_y - 30
    for qty, desc in parts:
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 8.2)
        c.drawString(left_x + 10, py, f"{qty}x")
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 8.0)
        # truncate softly if needed
        txt = desc
        while c.stringWidth(txt, "Helvetica", 8.0) > left_w - 42 and len(txt) > 10:
            txt = txt[:-4] + "..."
        c.drawString(left_x + 34, py, txt)
        py -= 13.5

    cur_y = parts_y - 10

    # 2. Optional Warning / Order Trap Box
    if step.get("warning"):
        w_kind, w_text = step["warning"]
        bg, bd, fg = (RED_BG, RED_BD, colors.HexColor("#991B1B")) if w_kind == "TRAP" else (AMBER_BG, AMBER_BD, colors.HexColor("#92400E"))
        wlines = wrap_text(c, w_text, "Helvetica-Bold", 8.0, left_w - 18)
        wh = 12 + len(wlines) * 10.5
        wy = cur_y - wh
        c.setFillColor(bg)
        c.setStrokeColor(bd)
        c.setLineWidth(1.2)
        c.roundRect(left_x, wy, left_w, wh, 5, fill=1, stroke=1)
        c.setFillColor(fg)
        c.setFont("Helvetica-Bold", 8.0)
        ty = cur_y - 12
        for wl in wlines:
            c.drawString(left_x + 9, ty, wl)
            ty -= 10.5
        cur_y = wy - 10

    # 3. Numbered Assembly Instructions
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(left_x + 2, cur_y - 2, "ASSEMBLY STEPS")
    cur_y -= 16
    for idx, instr in enumerate(step["steps"], 1):
        lines = wrap_text(c, instr, "Helvetica", 8.2, left_w - 22)
        if cur_y - len(lines) * 10.5 < bot_y:
            break
        # small step circle
        c.setFillColor(BLUE)
        c.circle(left_x + 8, cur_y + 2.5, 6, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 7.5)
        c.drawCentredString(left_x + 8, cur_y, str(idx))
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 8.2)
        for li, ln in enumerate(lines):
            c.drawString(left_x + 19, cur_y - li * 10.5, ln)
        cur_y -= len(lines) * 10.5 + 6

    # 4. Right side CAD Image(s)
    imgs = step["images"]
    avail_h = top_y - bot_y
    if len(imgs) == 1:
        draw_image_fit(c, os.path.join(IMG_DIR, imgs[0][0]), right_x, bot_y + 14, right_w, avail_h - 14)
        c.setFillColor(MUTED)
        c.setFont("Helvetica-Oblique", 8.2)
        c.drawCentredString(right_x + right_w / 2.0, bot_y + 2, imgs[0][1])
    else:
        gap = 22
        h1 = (avail_h - gap - 14) * 0.54
        h2 = (avail_h - gap - 14) * 0.46
        draw_image_fit(c, os.path.join(IMG_DIR, imgs[0][0]), right_x, top_y - h1, right_w, h1)
        c.setFillColor(MUTED)
        c.setFont("Helvetica-Oblique", 8.0)
        c.drawCentredString(right_x + right_w / 2.0, top_y - h1 - 11, imgs[0][1])
        draw_image_fit(c, os.path.join(IMG_DIR, imgs[1][0]), right_x, bot_y + 12, right_w, h2)
        c.drawCentredString(right_x + right_w / 2.0, bot_y + 1, imgs[1][1])

    c.showPage()


def draw_wiring_bench_page(c, page_no, total_pages):
    draw_header(c, "REF", "Full Wiring Map & Final Pre-Match Sign-Off", "6 Distinct I2C Buses  |  3 Servos on 6V 3125 Injector  |  R102 / R203 / R605 Checks", page_no, total_pages)

    # Wiring table (top half)
    y = PAGE_H - 72
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(24, y, "1. VERIFIED HUB PORT & I2C BUS MAP (ZERO ADDRESS CONFLICTS)")
    y -= 16

    cols = [(24, 90, "Subsystem"), (116, 175, "Device / Config Name"), (293, 210, "Hub & Port"), (505, 263, "Cable & Critical Notes")]
    c.setFillColor(NAVY)
    c.rect(24, y - 4, 744, 16, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.2)
    for cx, _, lbl in cols:
        c.drawString(cx + 4, y + 1, lbl)
    y -= 16

    rows = [
        ("Power (12V)", "Battery -> Switch -> Exp -> Ctrl -> 3125", "XT30 chain + RS485 (Exp <-> Ctrl)", "3x 50 cm XT30 (REV-31-1394-PK2), 50 cm RS485"),
        ("Motors (Left)", "fl (M1), bl (M2), shooterFront (M5), intake (M7)", "Expansion Hub Motors 0, 1, 2, 3", "Encoders REQUIRED on M5 & M7 (300 mm); drive opt."),
        ("Motors (Right)", "fr (M3), br (M4), shooterRear (M6), magazine (M8)", "Control Hub Motors 0, 1, 2, 3", "Encoders REQUIRED on M6 (600 mm) & M8 (300 mm)"),
        ("Servos (6V)", "lipGate (S1), indexerGate (S3), hoodPitch (S6)", "Exp Hub Servos 0, 1, 2 -> 3125 Out 1, 2, 3", "600 / 300 / 900 mm ext + 3x 300 mm input leads"),
        ("I2C (Ctrl Hub)", "pinpoint (0x31)  |  huskylens (0x32)", "Control Hub I2C 1  |  Control Hub I2C 2", "Bus 0 = internal IMU. RE-PIN 100 cm HuskyLens cable!"),
        ("I2C (Exp Hub)", "lipColor (0x52)  |  throatColor (0x52)", "Expansion Hub I2C 0  |  Expansion Hub I2C 1", "50 cm REV-31-1408  |  30 cm REV-31-1407"),
        ("I2C (Exp Hub)", "ballCount1 (0x29)  |  ballCount2 (0x29)", "Expansion Hub I2C 2  |  Expansion Hub I2C 3", "30 cm REV-31-1407  |  50 cm REV-31-1408"),
        ("Odometry", "Left X-Pod  |  Rear Y-Pod", "Pinpoint v2 X & Y encoder ports", "2x 600 mm JST-PH to XH (3801-0709-0600)"),
    ]
    for i, r in enumerate(rows):
        c.setFillColor(BG_LIGHT if i % 2 == 0 else colors.white)
        c.rect(24, y - 4, 744, 16, fill=1, stroke=0)
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 8.0)
        for (cx, _, _), val in zip(cols, r):
            c.drawString(cx + 4, y + 1, val)
        y -= 16

    # Bench checks (bottom half)
    y -= 18
    c.setFillColor(GREEN_BG)
    c.setStrokeColor(GREEN_BD)
    c.setLineWidth(1.0)
    c.roundRect(24, 34, 744, y - 34, 8, fill=1, stroke=1)
    c.setFillColor(colors.HexColor("#166534"))
    c.setFont("Helvetica-Bold", 11)
    c.drawString(38, y - 20, "2. FINAL PRE-MATCH BENCH SIGN-OFF CHECKLIST")

    checks = [
        "[  ] R605 Electrical Isolation: Multimeter confirms open circuit (OL) between battery GND and aluminum chassis.",
        "[  ] R102 Starting Cube: With S6 hood stowed at 24 deg, robot fits cleanly inside 18 in (457.2 mm) sizing box.",
        "[  ] R203 Power-Off Removal: With power OFF, confirm every ball can be pulled out by hand without tools.",
        "[  ] HiveQueenHardwareTest: All 8 motor directions verified; M5/M6/M7/M8 encoders report RPM; Pinpoint X/Y counts match push.",
        "[  ] Servo Limits: S1 (lipGate), S3 (indexerGate), S6 (hoodPitch 24-80 deg) move smoothly without hitting hard stops.",
        "[  ] Ball Sensors & HuskyLens: 1-4 POLLEN count exact; NECTAR classified; HuskyLens sees overhead tags at 0.75-1.25 m.",
        "[  ] Shooter Calibration: Verify POLLEN (78.0 deg) & NECTAR (80.0 deg) across 0.75 / 1.00 / 1.25 / 1.50 m on a real HIVE CELL.",
        "[  ] Driver Station OpMode: Select 'HIVE-QUEEN TeleOp' / 'HIVE-QUEEN Auto Red/Blue' (NOT legacy 'Into The Deep 24-25').",
    ]
    cy = y - 40
    c.setFillColor(NAVY)
    c.setFont("Helvetica", 8.8)
    for chk in checks:
        c.drawString(42, cy, chk)
        cy -= 19.5

    c.showPage()


STEPS = [
    {
        "num": "1",
        "title": "Base Chassis Frame & Front Chute Hangers",
        "subtitle": "Strafer 17-Hole Rails  |  Crossbars & Towers  |  Pre-Install Front J-Chute Hangers",
        "parts": [
            ("2", "17-Hole U-Channel Rails (1120-0017-0432)"),
            ("3", "10-Hole Crossbars (1120-0010-0264)"),
            ("4", "5-Hole Vertical Towers (1120-0005-0144)"),
            ("4", "Quad Block Mounts (1201-0043-0002)"),
            ("2", "j_chute_part4_front_hanger_left/right.3mf"),
            ("24+", "M4x12 SHCS + M4 Nylock (frame joints)"),
            ("8", "M4x16 SHCS + M4 Nylock (front hangers)"),
        ],
        "warning": ("TRAP", "ORDER TRAP #1: Bolt BOTH j_chute_part4 front hangers inside the front rails NOW before installing front axles & miter gears!"),
        "steps": [
            "Join the two 17-hole rails (Y=+-156) with the rear (X=-192) and mid (X=-24) crossbars using M4x12 + nylocks. Check diagonals for squareness.",
            "Mount 4x 1201 quad blocks on top of the rails at X=-144 (rear) and X=-12 (mid), then bolt the 4x 5-hole vertical towers onto them.",
            "Tie the two rear towers together across the top (Z=192) with the third 10-hole crossbar.",
            "Bolt j_chute_part4_front_hanger_left/right to the INNER rail walls at (152,32), (160,40), (160,56), (168,32) with 4x M4x16 + nylock per side.",
        ],
        "images": [("step_01_chassis_hangers.png", "Step 1 — Base chassis frame with front J-chute hangers pre-installed inside the rails")],
    },
    {
        "num": "2",
        "title": "4-Wheel Miter-Gear Mecanum Drivetrain",
        "subtitle": "4x 312 RPM 5203 Motors  |  1:1 Miter Bevels + Thrust Bearings  |  96 mm Mecanum X-Pattern",
        "parts": [
            ("4", "5203 312 RPM Drive Motors (5203-2402-0019)"),
            ("4", "Quad Block Mounts inside rails (1201-0043-0002)"),
            ("8", "30T Steel Miter Gears, 8mm REX (2315-4008-0030)"),
            ("4", "8mm Thrust Bearings (1613-0516-0008)"),
            ("8", "8mm REX Flanged Bearings (1611-0514-4008)"),
            ("4", "96 mm Mecanum Wheels (2L + 2R, X-pattern)"),
            ("32", "M4x8 SHCS + Blue Loctite on motor faces"),
        ],
        "warning": ("WARN", "CABLE EXIT: Orient all 4 drive motors so rear power/encoder ports face DOWN out of the rail's open bottom (19.2 mm center gap)."),
        "steps": [
            "Bolt each M1-M4 motor to a 1201 quad block (4x M4x8 + blue Loctite) and mount inside the 17-hole rails (4x M4x8).",
            "Slide a 2315 miter pinion onto each motor's REX shaft (leave pinch screw loose for phasing).",
            "Seat 2x 1611 flanged bearings per axle at X=+168 (front) and X=-144 (rear). Slide REX axles through with the axle 2315 miter + 1613 thrust bearing nested in its dished rear face.",
            "Phase each gear mesh by hand for zero bind, torque 2315 clamps with blue Loctite, and mount the 4x 96 mm mecanum wheels in an X roller pattern from above.",
        ],
        "images": [
            ("step_02_drivetrain.png", "Step 2 — Complete 4-wheel mecanum drivetrain"),
            ("step_02b_miter_closeup.png", "Detail (Underside) — 2315 miter bevel + 1613 thrust bearing clearing front chute hanger"),
        ],
    },
    {
        "num": "3",
        "title": "Lower Electronics, Odometry Pods & Battery Bay",
        "subtitle": "REV Hubs on Insulating Plates  |  Pinpoint v2 + 2x 4-Bar Pods  |  1209 Battery Mount",
        "parts": [
            ("1", "REV Control Hub (R) + rev_control_hub_mount_plate_right"),
            ("1", "REV Expansion Hub (L) + rev_expansion_hub_mount_plate_left"),
            ("2", "M4 Square Nuts (2803-0007-0007, sand 0.2mm -> 2.8mm)"),
            ("1", "Pinpoint v2 + pinpoint_v2_mount_plate.3mf"),
            ("2", "4-Bar Odometry Pods + Left-X / Rear-Y Cradles"),
            ("1", "1209 Nested Battery Mount + 12V NiMH Battery"),
            ("8+", "8x M3x20 + M3 Nylock (hubs), M4x10 BH, M4x12/20"),
        ],
        "warning": ("TRAP", "ORDER TRAP #2: Bolt BOTH REV hubs to their printed plates AND drop/tape the 2x sanded M4 square nuts into the left plate's captive pockets BEFORE bolting plates to the towers!"),
        "steps": [
            "Sand 2x 2803-0007-0007 M4 square nuts to 2.8 mm, drop into the left Expansion Hub plate's pockets at (-28,112)/(4,112), and tape in place.",
            "Bolt Control Hub (right) and Expansion Hub (left) to their printed plates with 4x M3x20 + M3 nylock each (R605 insulation), then bolt plates to the towers (M4x10 BH from inside towers).",
            "Mount Pinpoint v2 on its spacer over the mid cross-channel (3x M4x12 + 2x M4x20 + 2x M4x10 BH into PETG pilots).",
            "Clamp both 4-bar odometry pods into their left-X (-95,+110) and rear-Y (-146.2,0) cradles (M4x10 BH), and bolt the 1209 battery mount to the rear crossbar (4x M4x12 + nylock).",
        ],
        "images": [
            ("step_03_electronics_battery.png", "Step 3 — REV hubs, Pinpoint v2, and rear 12V battery bay"),
            ("step_03b_odom_underside.png", "Detail (Underside) — Left X-pod and rear-center Y-pod in printed cradles"),
        ],
    },
    {
        "num": "4",
        "title": "Intake Uprights, Bearing/Stop Plates & Hard Stops",
        "subtitle": "4-Hole Uprights  |  Blind-Tapped 1516 REX Hard Stops  |  External 1502-0006-0100 Spacers",
        "parts": [
            ("2", "4-Hole Intake Uprights (1120-0004-0120)"),
            ("2", "intake_upright_bearing_and_stop_plate_left/right"),
            ("2", "1516-4008-0240 (24 mm REX upper stops, 9mm blind tap)"),
            ("2+1", "2x 1516-4008-0320 + 1x 1516-4008-0430 (lower stops)"),
            ("1", "2808-0004-0020 Stud (TRIM 4mm -> 16mm + Loctite)"),
            ("4+2", "4x 1522-0010-0120 Spacers + 2x 1502-0006-0100 (10mm)"),
            ("—", "2x M4x75, M4x20, M4x16, 2x M4x12, 7x M4 Washers"),
        ],
        "warning": ("WARN", "BLIND-TAPPED 1516 STANDOFFS (9.0 mm deep): Use the exact head spacers & washers below so no screw bottoms out!"),
        "steps": [
            "Bolt both 4-hole uprights to the front rails at X=+156 (4x M4x12 + nylock/side). Seat 1611 bearings into both printed plates.",
            "LEFT plate: front M4x16 + nylock; rear (140,136) M4x20 + 2x M4 washers -> 8.0 mm into 1516-4008-0240 upper stop.",
            "RIGHT plate: 2x M4x75 with a 1502-0006-0100 (10 mm) spacer under BOTH bolt heads outside the web! Front gets nylock (7 mm clear of arm); rear adds 1x M4 washer -> 8.2 mm into 1516-4008-0240.",
            "LOWER stops at (164,104): M4x12 + 2x M4 washers each (7.9 mm in). Left = -0320; Right = -0430 + -0320 joined with trimmed 16 mm 2808 stud + Loctite. Sleeve each with 2x 1522-0010-0120.",
        ],
        "images": [("step_04_intake_uprights_stops.png", "Step 4 — Front intake uprights, bearing/stop plates & anchored 1516 REX hard stops")],
    },
    {
        "num": "5",
        "title": "Floating Compliant Intake, M7 Motor & HTD-5M Belts",
        "subtitle": "5x Spoked TPU 95A Wheels  |  M7 1150 RPM Cylindrical Split-Clamp  |  2-Stage Belt Drive",
        "parts": [
            ("1", "5203 1150 RPM Intake Motor M7 (5203-2402-0005)"),
            ("1", "m7_intake_motor_clamp_saddle_left.3mf (PETG-CF!)"),
            ("2", "floating_intake_swing_arm_left/right.3mf"),
            ("5", "Spoked TPU 95A Compliant Wheels (47 mm)"),
            ("4", "Printed HTD-5M 20T Pulleys (8 mm REX)"),
            ("1+1", "215 mm (3412-0009-0215) & 260 mm (260-5M-9) Belts"),
            ("4+2", "4x M4x10 BH (rail) + 2x M4x30 + washers + nylock (pinch)"),
        ],
        "warning": ("WARN", "M7 PINCH BOLTS: Insert the 2x M4x30 pinch bolt heads on the -X (REAR) side for unobstructed 3 mm hex-driver clearance!"),
        "steps": [
            "Bolt m7_intake_motor_clamp_saddle_left onto the left rail using 4x M4x10 BH low-profile screws (clears M1 drive motor inside rail).",
            "Slide M7 (1150 RPM) into the 36.4 mm cylindrical split-clamp collar (10..31 mm from face) and tighten 2x M4x30 + washers + nylocks.",
            "Load the 5x spoked TPU wheels + 20T pulley onto the front REX shaft and seat between the two swing arms (4x 1611 bearings).",
            "Install pivot stub shafts + 20T pulleys while looping the 215 mm stage-1 belt (Y=61.6) and 260 mm stage-2 belt (Y=92.0). Verify free float between stops.",
        ],
        "images": [("step_05_intake_roller_m7.png", "Step 5 — Floating 5-wheel TPU intake, M7 cylindrical split-clamp & 2-stage HTD-5M belts")],
    },
    {
        "num": "6",
        "title": "Funnel Wings, S1 Servo Guard & G407 Lip Blocker",
        "subtitle": "Asymmetrical Entry Funnels  |  S1 Guard Cage  |  G407 4-Ball Blocker Gate",
        "parts": [
            ("2", "asymmetrical_funnel_wing_left_long/right_short.3mf"),
            ("1", "s1_servo_guard_cage.3mf"),
            ("1", "goBILDA Dual Mode Servo S1 (2000-0025-0002)"),
            ("1", "4001-0025-4008 Servo-to-REX Coupler"),
            ("1", "g407_front_lip_blocker_gate.3mf + 2x 1611 Bearings"),
            ("4+4", "4x M3x8 (S1 ears), 4x M4x12 + nylock (cage to upright)"),
            ("4", "M4x16 + M4 Nylock (funnel wings to rail fronts)"),
        ],
        "warning": ("WARN", "SERVO COUPLER: Leave S1's 4001 REX coupler clamp slightly loose until powered servo calibration in Step 12!"),
        "steps": [
            "Bolt asymmetrical_funnel_wing_left_long (X_max=228) and right_short (X_max=222) onto the front rail ends (M4x16 + nylock).",
            "Fasten S1 (lipGate) inside s1_servo_guard_cage with 4x M3x8 into ear inserts, then bolt the cage to the front face of the left intake upright (4x M4x12 + nylock).",
            "Seat the G407 pivot bearings at (156,168), mount g407_front_lip_blocker_gate on its REX stubs, and slide the 4001 coupler onto S1's spline.",
        ],
        "images": [("step_06_funnel_s1_blocker.png", "Step 6 — Asymmetrical funnel wings, S1 impact guard cage & G407 front lip blocker")],
    },
    {
        "num": "7",
        "title": "S3 Indexer Servo & 5-Piece Bolted J-Chute",
        "subtitle": "Pre-Mount S3 Under Bend  |  Bench-Assemble Parts 1-3 + Lip Color V3  |  3-Prong Gate",
        "parts": [
            ("1", "s3_indexer_servo_bracket.3mf + S3 Servo + 4001 Coupler"),
            ("3", "j_chute_part1_upper_wall, part2_bend, part3_front_ramp"),
            ("1", "REV Color Sensor V3 (lipColor, REV-31-1557)"),
            ("1", "indexer_stopper_gate_3prong_fingers.3mf + REX Shaft"),
            ("12+", "4x M3x10 (S3), 12x M3x12 (seams/hangers), 2x M3x8 (lip)"),
            ("8+", "4x M4x16 + nylock (S3 & saddle), M4x10 BH (rear collar)"),
        ],
        "warning": ("TRAP", "ORDER TRAP #3: Mount s3_indexer_servo_bracket + S3 servo onto the mid cross-channel BEFORE dropping the J-chute in!"),
        "steps": [
            "Mount S3 (indexerGate) into s3_indexer_servo_bracket (4x M3x10) and bolt the bracket onto the mid cross-channel (4x M4x16 + nylock).",
            "On the bench, join j_chute_part1 + part2 + part3 using 4x M3x12 into inserts at Seam A and 4x M3x12 at Seam B. Bolt lipColor V3 onto part3's left pad (2x M3x8).",
            "Drop the J-chute into the chassis: lap part3 onto Step 1's pre-mounted part4 hangers (M3x12), bolt the rear collar (M4x10 BH) and mid saddle (M4x16 + nylock).",
            "Install the 3-prong indexer gate on its REX shaft beneath part2 (fingers aligned in floor slits) and fit S3's 4001 coupler (leave loose for Step 12).",
        ],
        "images": [("step_07_s3_jchute.png", "Step 7 — S3 indexer servo under bend + assembled 5-piece J-chute & 3-prong gate")],
    },
    {
        "num": "8",
        "title": "Magazine Shrouds, Gecko 1 & 2, Springs & M8 Drive",
        "subtitle": "Violet Shrouds + Anchored Gecko 1 Pin  |  M8 1150 RPM Split-Clamp  |  3x HTD-3M Belts",
        "parts": [
            ("2", "sprung_magazine_shroud_left/right.3mf (Violet PETG)"),
            ("2", "72 mm Gecko Wheels (3612-4008-0072) + 3x Swing Arms"),
            ("1", "1502-0006-0180 (6x18mm) + M3x25 + M3 Washer (Gecko1 pin)"),
            ("1+1", "Gecko 1 Extension Spring + Gecko 2 Torsion Spring"),
            ("1", "5203 1150 RPM M8 + Rail Saddle + Right DS Split-Clamp"),
            ("4+2", "4x HTD-3M 33T + 2x HTD-3M 32T Printed Pulleys"),
            ("2+1", "2x 213-3M-06 + 1x 258-3M-06 Gates Belts (6 mm)"),
            ("4+2", "4x M4x10 BH (rail) + 2x M4x30 + washers + nylock (pinch)"),
        ],
        "warning": ("WARN", "GECKO 1 FIXED PIN: Use M3x25 + 7mm OD M3 flat washer + 1502-0006-0180 into the 8mm deep blind M3 insert on the right shroud (6.5 mm engagement)."),
        "steps": [
            "Anchor gecko1_spring_fixed_pin into sprung_magazine_shroud_right's 8 mm blind M3 boss (M3x25 + M3 washer + 1502-0006-0180). Mount both shrouds & J2 bearings.",
            "Mount M8 (1150 RPM) in its rail saddle (4x M4x10 BH) and clamp magazine_outboard_double_shear_plate_right's 36.4 mm collar onto M8's gearbox (2x M4x30 + washers + nylocks).",
            "Install the 3 exact HTD-3M belts on the right: Lane Y=-59.8 -> B1 (M8 33T->G1 33T, 213mm) & B3 (J2 33T->G2 33T, 213mm); Lane Y=-75.2 -> B2 (M8 32T->J2 32T, 258mm).",
            "Hook the Gecko 1 extension spring and seat the Gecko 2 torsion spring on J2's outboard stub. Verify smooth lift for 92 mm NECTAR & firm snap-back for 71 mm POLLEN.",
        ],
        "images": [
            ("step_08_magazine_geckos_m8.png", "Step 8 — Magazine shrouds, Gecko 1 & 2 swing arms, and M8 split-clamp drive"),
            ("step_08b_magazine_belts_closeup.png", "Detail (Right Side, wheel/hub hidden) — 3-belt HTD-3M stack & Gecko 1/2 springs"),
        ],
    },
    {
        "num": "9",
        "title": "Cast Acrylic Turret Deck & Under-Deck 3125 Injector",
        "subtitle": "Pre-Mount 3125 Servo Power Module Underneath  |  Flat Washers on All Acrylic Holes",
        "parts": [
            ("1", "149_turret_deck_QTY1 (1/4 in Cast Acrylic, 9 holes tapped M4)"),
            ("1", "goBILDA Servo Power Injector (3125-0001-0001)"),
            ("4", "M4x14 SHCS + 4x M4 Washers (3125 -> tapped deck)"),
            ("7", "M4x16 SHCS + 14x M4 Washers + 7x M4 Nylock (open)"),
            ("5", "M4x8 SHCS (up from inside channels into tapped deck)"),
        ],
        "warning": ("TRAP", "ORDER TRAP #4 & ACRYLIC RULE: Bolt the 3125 Injector UNDER the deck BEFORE mounting the deck on the towers! NEVER use Loctite/oil near cast acrylic; washers under every screw & nut, snug only!"),
        "steps": [
            "Confirm all 9x 3.3 mm holes in the acrylic turret deck were cleanly hand-tapped M4x0.7 with soapy water only (rinsed & dried).",
            "Mount the 3125-0001-0001 Servo Power Injector to the UNDERSIDE of the deck at (6/-26, 82.2/114.2) using 4x M4x14 + 4x M4 washers (dry, snug only).",
            "Set the deck onto the 4 vertical towers (Z=216..222.35) and secure with M4x16 + M4 washers + nylocks at open clearance holes and M4x8 upward from inside channels into tapped holes.",
        ],
        "images": [("step_09_deck_injector.png", "Step 9 — Cast acrylic turret deck mounted with under-deck 3125 servo injector")],
    },
    {
        "num": "10",
        "title": "Acrylic Shooter Side Plates, Feet & M5/M6 Motors",
        "subtitle": "Recut v111426zf Side Plates  |  Anchored Spring Pins  |  2x 1620 RPM Split-Clamps",
        "parts": [
            ("2", "149_shooter_side_plate_LEFT/RIGHT_QTY2 (RECUT!)"),
            ("2", "turret_side_plate_foot_bracket_left/right.3mf"),
            ("6", "8mm REX Flanged Bearings (1611, slip-fit by hand!)"),
            ("2", "1501-0006-0120 Standoffs (spring pins at -76, 300)"),
            ("2+2", "2x M4x12 BH (inboard) + 2x M4x6 BH (outboard) + washers"),
            ("2", "M5 & M6 Cylindrical Split-Clamp Saddles (PETG-CF!)"),
            ("2", "5203 1620 RPM Shooter Motors (5203-2402-0003)"),
            ("—", "6x M3x12, 4x M3x20 + M3 washers; 5x M4x25, 3x M4x14, 4x M4x30"),
        ],
        "warning": ("WARN", "OUTBOARD SPRING PIN KEEPER: MUST use M4x6 BH + washer OUTBOARD (not M4x10!) so inboard M4x12 BH + outboard M4x6 BH clear inside 1501-0006-0120 (10.05 < 12 mm)."),
        "steps": [
            "Slip 3x 1611 flanged bearings by hand into each acrylic side plate (never hammer! Wrap 1 layer Kapton tape if loose, never CA glue).",
            "Bolt each acrylic side plate to its printed foot (3x M3x12 + M3 washers from inside box) and bolt feet through deck into shroud inserts (2x M3x20 + M3 washers/side).",
            "Install 1501-0006-0120 at (-76,300) on each side plate: M4x12 BH + washer INBOARD, M4x6 BH + washer OUTBOARD.",
            "Bolt M5/M6 saddles to the deck (5x M4x25 + washers + nylocks, 3x M4x14 + washers into tapped holes), slide in 1620 RPM M5/M6, and torque 2x M4x30 pinch bolts/saddle.",
        ],
        "images": [("step_10_turret_walls_m5m6.png", "Step 10 — Cast acrylic shooter walls, anchored spring pins & 1620 RPM M5/M6 motors")],
    },
    {
        "num": "11",
        "title": "Flywheel Shaft, Counter-Wheel Arms, Springs & Belts",
        "subtitle": "Dual-Steel Flywheel Inertia Stacks  |  67.5 mm Rest Nip  |  1:1 Left & 2:1 Right Drives",
        "parts": [
            ("1+1", "96 mm Rhino Wheel + 72 mm Counter-Wheel"),
            ("2+4", "2x 1313 Hubs (DRILL holes 4.2mm!) + 4x 3628 Steel Plates"),
            ("2", "shooter_coaxial_swing_arm_left/right + 4x 1611 Bearings"),
            ("2", "Shooter Return Springs (30-32 mm free length, ~4-8 N/side)"),
            ("4", "Pulleys: 2x 20T (L), 1x 32T (M6), 1x 16T (PETG-CF backup)"),
            ("1+1", "260-5M-9 (left 1:1) & 3412-0009-0245 (right 2:1) Belts"),
            ("8", "M4x16 SHCS + M4 Nylock (flywheel stacks) + REX Shafts"),
        ],
        "warning": ("WARN", "16T BACKUP PULLEY CHECK: If using printed htd5m_16t_9mm_rex8.3mf, verify both M3x6 set-screw tips sit recessed below the tooth groove root before wrapping the 245 mm belt!"),
        "steps": [
            "Drill the 4 tapped M4 holes in each 1313-1632-4008 hub to 4.2 mm. Stack 2x 3628 steel plates per side with counterbores OUTWARD (clocked 45 deg) and bolt flush (4x M4x16 + nylock/side).",
            "Install the main REX shaft at (32,324) with centered 96 mm Rhino wheel + both steel flywheel stacks + inner spacers.",
            "Install the 72 mm counter-wheel on coaxial swing arms (pivoting on M6's axis for 0 belt stretch) riding through the enlarged arc slots at 67.5 mm rest nip.",
            "Loop left 260-5M-9 (20T->20T) and right 245 mm (32T->16T) belts. Hook both 30-32 mm return springs onto the (-76,300) pins and reinstall the outboard M4x6 BH keepers.",
        ],
        "images": [
            ("step_11_flywheels_counter_belts.png", "Step 11 — Dual-steel flywheels, 96 mm Rhino, counter-wheel & HTD-5M belts"),
            ("step_11b_shooter_right_closeup.png", "Detail (Right Side) — M6 32T->16T overdrive belt, concentric slot & spring"),
        ],
    },
    {
        "num": "12",
        "title": "Double-Shear Plates, PETG-CF Hood & S6 Servo",
        "subtitle": "FLIPPED Button-Head Standoff Bolts  |  Stowable 159 mm PETG-CF Hood  |  Servo Calibration",
        "parts": [
            ("2", "149_shear_plate_LEFT (reused) & RIGHT (RECUT!)"),
            ("4", "Standoff Tubes (2x 22.3 mm Left, 2x 27.3 mm Right)"),
            ("2", "8mm REX Flanged Bearings (1611, hand slip-fit)"),
            ("2+2", "2x M4x45 BH (L) + 2x M4x50 BH (R) + 8x Washers + 4x Nylock"),
            ("1", "variable_pitch_exit_hood_full.3mf (PETG-CF!) + REX Stubs"),
            ("1", "turret_servo_cradle_s6_hood + S6 Servo + 4001 Coupler"),
            ("4+3", "4x M3x10 (S6 ears), 3x M3x12 + M3 Washers (cradle->plate)"),
        ],
        "warning": ("WARN", "FLIPPED BOLTS: Drive M4x45/50 BH + washer from INSIDE the shooter box OUTWARD so low-profile button heads clear 92 mm NECTAR balls; put washer + nylock OUTSIDE!"),
        "steps": [
            "Slip one 1611 bearing by hand into each acrylic shear plate. Place the 4 standoff tubes and mount both plates using FLIPPED M4x45 BH (L) / M4x50 BH (R) + washers + nylocks.",
            "Slide the PETG-CF twin-ribbed hood onto its REX hinge stubs at (-116,382) — its +0.16 mm slip-fit bore installs cleanly without cracking the boss.",
            "Mount S6 (hoodPitch) in turret_servo_cradle_s6_hood (4x M3x10) and bolt cradle to the right side plate (3x M3x12 + M3 washers).",
            "Power HiveQueenHardwareTest, command S1/S3/S6 to calibrated rest stops (hood STOWED at 24 deg inside 18 in box; verify 24-80 deg sweep), and lock all three 4001 couplers with blue Loctite.",
        ],
        "images": [("step_12_shear_hood_s6.png", "Step 12 — Double-shear plates, PETG-CF ribbed stowable hood & S6 pitch servo")],
    },
    {
        "num": "13",
        "title": "Magazine Ball Sensors & HuskyLens Vision",
        "subtitle": "3x Left-Shroud Queue Sensors  |  38-Deg Pitched HuskyLens on Right Shear Plate",
        "parts": [
            ("1", "REV Color Sensor V3 (throatColor, slot 1, REV-31-1557)"),
            ("2", "REV 2m Distance Sensors (ballCount1/2, REV-31-1505)"),
            ("1", "DFRobot HuskyLens (SEN0305) + dfrobot_huskylens_mount_block"),
            ("6", "M3x8 SHCS (left shroud sensors into printed bosses)"),
            ("2", "M3x10 SHCS (HuskyLens ears into L-bracket inserts)"),
            ("2", "M3x20 SHCS + 4x M3 Washers + 2x M3 Nylock (to acrylic)"),
        ],
        "warning": ("WARN", "HUSKYLENS CABLE: Re-pin the 100 cm REV JST-PH cable to Gravity 4-pin order (+, -, SDA/T, SCL/R) BEFORE plugging into Control Hub I2C Bus 2!"),
        "steps": [
            "Mount throatColor (upper slot 1), ballCount1 (mid slot 2), and ballCount2 (lower slot 3) behind the left violet shroud windows using 2x M3x8 each.",
            "Verify every sensor lens sits cleanly centered in its window with unobstructed sightlines across the 102 mm ball corridor.",
            "Bolt HuskyLens onto dfrobot_huskylens_mount_block (2x M3x10 into inserts, pitched 38 deg nose-up toward overhead CELL AprilTags).",
            "Bolt the L-bracket to the outboard face of the right acrylic double-shear plate with 2x M3x20 + M3 washers + M3 nylocks (snug only on acrylic!).",
        ],
        "images": [
            ("step_13a_left_sensors.png", "Detail (Left Shroud, outer frame hidden) — lipColor, ballCount2, ballCount1 & throatColor"),
            ("step_13b_huskylens.png", "Detail (Right Shear Plate) — HuskyLens pitched 38 deg nose-up on L-bracket"),
        ],
    },
    {
        "num": "14",
        "title": "Main Power Switch, G409 Shed Shields & Wiring",
        "subtitle": "Guarded R603 Switch  |  40-Deg Ball-Shedding Deck Roofs  |  Full Cable Routing",
        "parts": [
            ("1", "REV Main Power Switch (REV-31-1387)"),
            ("1+1", "rev_main_power_switch_housing + impact_guard_cage"),
            ("2", "g409_sloped_deck_shed_shield_left/right.3mf"),
            ("15", "M3x12 SHCS + M3 Washers (under acrylic deck -> inserts)"),
            ("3", "M3x8 SHCS (switch faceplate into housing inserts)"),
            ("—", "XT30, RS485, motor, encoder, servo & I2C cable harnesses"),
        ],
        "warning": ("WARN", "ROUTING: Clip all harnesses every ~80 mm, stay out of all belt lanes & 102 mm ball corridor, keep drive leads >=15 mm off floor, and label both ends!"),
        "steps": [
            "Bolt rev_main_power_switch_housing, main_power_switch_impact_guard_cage, and both G409 sloped shed shields onto the acrylic deck (M3x12 + M3 washers from underneath).",
            "Mount the REV-31-1387 main switch into its housing (3x M3x8) so it is guarded against accidental hits (R603.B) and clearly accessible to referees.",
            "Route 12V XT30 daisy chain (Battery -> Switch -> Exp Hub -> Ctrl Hub -> 3125 Injector), RS485 link, all 8 motor harnesses (encoders on M5/M6/M7/M8), 3 servo harnesses, and all 6 I2C sensors per the Reference Wiring Map on the final page.",
        ],
        "images": [("step_14_switch_sheds.png", "Step 14 — Guarded main power switch & G409 40-deg sloped deck shed shields")],
    },
    {
        "num": "15",
        "title": "Alliance 149 Robot Signs & Completed Robot!",
        "subtitle": "Slide-In Red & Blue R401-R403 Signs  |  Left Spacer Tubes + 3x Washer Stacks",
        "parts": [
            ("4", "Printed Sign Slide Rails (Left & Right Top/Bottom)"),
            ("4", "sign_rail_bolt_spacer_left_*.3mf (45.5 mm tubes)"),
            ("4", "AMS Multi-Color 149 Plates (2x Red, 2x Blue)"),
            ("4", "M4x16 SHCS + 4x M4 Nylock (right rails to towers)"),
            ("4", "M4x60 SHCS (left rails through spacer tubes)"),
            ("6", "M4 Washers (3 under EACH left-bottom bolt head!)"),
        ],
        "warning": ("WARN", "LEFT BOTTOM SIGN RAIL: Stack 3x M4 washers under each M4x60 bolt head so it seats cleanly into the Step 3 captive M4 square nuts without bottoming out on the Expansion Hub!"),
        "steps": [
            "Bolt the right top and bottom sign slide rails directly onto the right vertical towers (4x M4x16 + M4 nylock).",
            "Mount the left TOP sign rail with 2x M4x60 through the upper 45.5 mm spacer tubes into the Expansion Hub plate's top-tab inserts.",
            "Mount the left BOTTOM sign rail with 2x M4x60 + 3x M4 washers under EACH bolt head through the lower spacer tubes into the Step 3 captive M4 square nuts.",
            "Slide the Red or Blue 149 sign plates into both sides (R401-R403 compliant). Congratulations — HIVE-QUEEN v111426zf is ready for Bench Sign-Off!",
        ],
        "images": [
            ("step_15_signs_final_front_left.png", "Completed HIVE-QUEEN v111426zf — Front-Left Isometric"),
            ("step_15b_final_rear_left.png", "Completed HIVE-QUEEN v111426zf — Rear-Left Isometric"),
        ],
    },
]

total_pages = 1 + len(STEPS) + 1  # Cover + 15 Steps + Wiring/Bench Ref = 17 pages
c = canvas.Canvas(OUT_PDF, pagesize=landscape(letter))
c.setTitle("HIVE-QUEEN (FTC 149) — LEGO-Style Assembly Manual (v111426zf)")
c.setAuthor("FTC Team 149 / Hermes Agent")

draw_cover(c, total_pages)
for idx, st in enumerate(STEPS, 2):
    draw_step_page(c, st, idx, total_pages)
draw_wiring_bench_page(c, total_pages, total_pages)
c.save()
print(f"PDF BUILT OK: {OUT_PDF} ({os.path.getsize(OUT_PDF):,} bytes, {total_pages} pages)")
