"""
Build BOTH the 30-step granular LEGO-style Markdown manual AND the 34-page landscape
printable PDF booklet from the single authoritative cad/lego_manual_data.py module:

  - docs/09_LEGO_ASSEMBLY_MANUAL.md
  - docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf

Run:
  uv run -q --with reportlab --with pillow python cad/build_lego_manual.py
"""
import os
import sys
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from lego_manual_data import BUY_LIST, STEPS

IMG_DIR = os.path.join(ROOT, "docs", "assembly_images")
OUT_MD = os.path.join(ROOT, "docs", "09_LEGO_ASSEMBLY_MANUAL.md")
OUT_PDF = os.path.join(ROOT, "docs", "HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf")


# =========================================================================
# 1. GENERATE MARKDOWN MANUAL (docs/09_LEGO_ASSEMBLY_MANUAL.md)
# =========================================================================
def build_markdown():
    L = []
    A = L.append
    A("# HIVE-QUEEN (FTC Team 149) — 30-Step LEGO-Style Assembly Manual")
    A("")
    A("**CAD Master:** `HIVE QUEEN v111426zf` · **Mass:** `12.44 kg (27.4 lb)` · **Stowed (R102):** `444.0 × 447.6 × 441.6 mm` (`< 457.2 mm`)  ")
    A("**Coordinate Frame:** `+X` = Front (Intake) · `+Y` = Left (Expansion Hub) · `+Z` = Up (Turret)  ")
    A("**Printable Booklet:** `docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf` (34-page landscape LEGO-Technic PDF)")
    A("")
    A("![HIVE QUEEN v111426zf Completed Robot](./assembly_images/step_00_hero_front_right.png)")
    A("")
    A("---")
    A("")
    A("## Everything You Still Need to Buy (Delta vs. Your Inventory Sheet)")
    A("")
    A("Print the 49-piece **`cad/3MF/v12/printed_hardware/ALL_PRINTED_HARDWARE_KIT_PLATE.3mf`** (`~16 g` PETG-CF or PLA+, 100% infill, ~25 min) to replace all goBILDA standoffs/spacers & acrylic washers (`-$28.67` saved!). Then you only need:")
    A("")
    A("| Vendor | SKU / Item | Qty | Est. Cost | Where It Goes |")
    A("|---|---|---:|---:|---|")
    for vend, sku, qty, cost, note in BUY_LIST:
        A(f"| **{vend}** | `{sku}` | {qty} | {cost} | {note} |")
    A("")
    A("![Printed Hardware Kit](./assembly_images/printed_hardware_plate_preview.png)")
    A("")
    A("![How Printed Sleeves Over Steel Screws & Washers Work](./assembly_images/printed_sleeves_and_washers_explainer.png)")
    A("")
    A("---")
    A("")
    A("## Step 0 — Bench Prep & Screw / Hex-Key Rules (Do Before Step 1)")
    A("")
    A("1. **Heat-Set Inserts (Printed Parts ONLY — NEVER Acrylic):** Press Ruthex `M4 × 8.1` into every `5.6 mm` hole (`39` total) and `M3 × 5.7` into every `4.0 mm` hole (`45` total). Iron temp: `250–260 °C` (PETG/PETG-CF) or `200–210 °C` (PLA+).")
    A("2. **Cast Acrylic Deck Tapping:** Hand-tap the 9 × `3.3 mm` holes in `149_turret_deck_QTY1` to `M4 × 0.7` using **soapy water ONLY** (NEVER oil, solvent, CA glue, or Loctite near cast acrylic!).")
    A("3. **Printed HTD Pulleys:** Drop **2 × M3 standard hex nuts** (from `B0FGV5FCBN`) into each pulley's slots and start **2 × `M3 × 6` set screws** (`B09NM4FPPT`).")
    A("4. **Filament Choice (PETG-CF vs. PLA / PLA+ — 1-Spool Budget Option):**")
    A("   * **MUST BE PETG-CF (or PETG) — DO NOT USE PLA (5 parts, ~450 g total):** `turret_flywheel_motor_saddle_left_m5`, `_right_m6`, `m7_intake_motor_clamp_saddle_left`, `magazine_outboard_double_shear_plate_right`, and `htd5m_16t_9mm_rex8.3mf` (hot 5203 motor cans & high-RPM set-screw preload make PLA creep/loosen!).")
    A("   * **STRONGLY PREFER PETG-CF (1 part) / PETG or PLA+ (4 exterior impact parts):** `variable_pitch_exit_hood_full` (PETG-CF best; fallback PLA+ 5 walls/50% + spare) · `s1_servo_guard_cage`, `main_power_switch_impact_guard_cage`, `asymmetrical_funnel_wing_left_long/_right_short` (avoid plain brittle PLA on collisions).")
    A("   * **PLA / PLA+ IS 100% FINE (all remaining parts!):** All 5 J-Chute pieces (actually lower friction in PLA!), both magazine shrouds, both REV hub plates, both G409 shed shields, foot brackets, S3/S6 servo mounts, odom cradles, switch housing, standoff tubes, HuskyLens block, signs, and all 49 pcs in `ALL_PRINTED_HARDWARE_KIT_PLATE.3mf` (5× intake compliant wheels remain TPU 95A).")
    A("5. **Hex-Key & Fastener Color Code:**")
    A("   * **`M4 SHCS` (`3 mm` hex key):** Standard structural bolts (`2800-0004-*`).")
    A("   * **`M4 BH` (`2.5 mm` hex key):** Low-profile button heads (`2802-0004-*`) where head height clears drive motors or 92 mm NECTAR balls.")
    A("   * **`M3 SHCS` (`2.5 mm` hex key):** Sensors, servos, acrylic feet, J-chute seams, deck guards, REV hubs (`B0FGV5FCBN`).")
    A("   * **`M3 Set Screw` (`1.5 mm` hex key):** All printed HTD pulley grub screws (`B09NM4FPPT`).")
    A("   * **Blue Loctite 242:** Metal-to-metal ONLY (`5203` faceplates, `2315` miters, `1310/1313` hubs, `4001` servo couplers). **NEVER on acrylic or plastic!**")
    A("")
    A("---")
    A("")

    cur_stage = None
    for st in STEPS:
        if st["stage"] != cur_stage:
            cur_stage = st["stage"]
            A(f"## {cur_stage}")
            A("")
        A(f"### Step {st['num']} — {st['title']}")
        A(f"*{st['subtitle']}*")
        A("")
        if st.get("warning"):
            wk, wt = st["warning"]
            tag = "RED ORDER TRAP" if wk == "TRAP" else "CRITICAL NOTE"
            A(f"> **{tag}:** {wt}")
            A("")
        for img_fn, cap in st["images"]:
            A(f"![{cap}](./assembly_images/{img_fn})")
            A(f"*{cap}*")
            A("")
        A("#### Parts Needed")
        A("| Qty | Part |")
        A("|---:|---|")
        for q, d in st["parts"]:
            A(f"| {q} | {d} |")
        A("")
        A("#### Exact Screw & Fastener Map (Where Every Screw Goes)")
        A("| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |")
        A("|---|---:|---|---|---|")
        for sc, q, drv, wh, fin in st["screws"]:
            A(f"| **`{sc}`** | {q} | {drv} | {wh} | {fin} |")
        A("")
        A("#### Step-by-Step Instructions")
        for i, line in enumerate(st["steps"], 1):
            A(f"- [ ] **{st['num']}.{i}** {line}")
        A("")
        A("---")
        A("")

    A("## Reference — Complete Wiring Map & Pre-Match Bench Sign-Off")
    A("")
    A("| Subsystem | Device / Config Name | Hub & Port | Cable & Critical Notes |")
    A("|---|---|---|---|")
    A("| **Power (12V)** | Battery → Switch → Exp → Ctrl → 3125 | XT30 chain + RS485 Exp↔Ctrl | 3× 50 cm XT30 (`REV-31-1394-PK2`), 50 cm RS485 |")
    A("| **Motors (Left)** | `fl` (M1), `bl` (M2), `shooterFront` (M5), `intake` (M7) | **Expansion Hub** Motors `0, 1, 2, 3` | Encoders REQUIRED on M5 & M7 (300 mm) |")
    A("| **Motors (Right)** | `fr` (M3), `br` (M4), `shooterRear` (M6), `magazine` (M8) | **Control Hub** Motors `0, 1, 2, 3` | Encoders REQUIRED on M6 (600 mm) & M8 (300 mm) |")
    A("| **Servos (6V)** | `lipGate` (S1), `indexerGate` (S3), `hoodPitch` (S6) | **Exp Hub** `0,1,2` → **3125** Out `1,2,3` | 600 / 300 / 900 mm ext + 3× 300 mm input leads |")
    A("| **I2C (Ctrl Hub)** | `pinpoint` (`0x31`) · `huskylens` (`0x32`) | **Ctrl Hub** I2C `1` · I2C `2` *(Bus 0=IMU)* | 300 mm JST-PH · **100 cm RE-PINNED JST-PH!** |")
    A("| **I2C (Exp Hub)** | `lipColor`, `throatColor` (`0x52`), `ballCount1/2` (`0x29`) | **Exp Hub** I2C `0, 1, 2, 3` *(4 buses!)* | 50 / 30 / 30 / 50 cm JST-PH |")
    A("| **Odometry** | Left X-Pod · Rear Y-Pod | **Pinpoint v2** X & Y ports | 2× 600 mm JST-PH to XH (`3801-0709-0600`) |")
    A("")
    A("### Final Pre-Match Bench Checklist")
    A("- [ ] **R605 Isolation:** Multimeter reads open circuit (`OL`) between battery GND and aluminum chassis.")
    A("- [ ] **R102 Starting Cube:** With S6 hood stowed at **`24°`**, robot drops cleanly inside the **18 in (457.2 mm)** sizing box (`444.0 × 447.6 × 441.6 mm`).")
    A("- [ ] **R203 Power-Off Removal:** With power OFF, every ball can be pulled out by hand without tools.")
    A("- [ ] **`HiveQueenHardwareTest`:** All 8 motor directions verified; M5/M6/M7/M8 encoders read RPM; Pinpoint X/Y counts match push; S1/S3/S6 sweep within limits; all 4 ball sensors & HuskyLens report cleanly.")
    A("- [ ] **Shooter Calibration:** Tune `POLLEN` (`78.0°`) & `NECTAR` (`80.0°`) across `0.75 / 1.00 / 1.25 / 1.50 m` on a real HIVE CELL.")
    A("- [ ] **Driver Station:** Select **`HIVE-QUEEN TeleOp`** / **`HIVE-QUEEN Auto Red/Blue`** *(NOT legacy `Into The Deep 24-25`)*. ")
    A("")

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print(f"MARKDOWN BUILT OK: {OUT_MD} ({len(L)} lines, {len(STEPS)} steps)")


# =========================================================================
# 2. GENERATE 34-PAGE LANDSCAPE LEGO-STYLE PDF BOOKLET
# =========================================================================
PAGE_W, PAGE_H = landscape(letter)  # 792 x 612 pt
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


def screw_pill_color(sc: str):
    s = sc.upper()
    if "BH" in s:
        return colors.HexColor("#059669")  # Green = Button Head
    if "M3" in s:
        return colors.HexColor("#EA580C")  # Orange = M3
    if "M4" in s:
        return colors.HexColor("#1D4ED8")  # Blue = M4 SHCS
    return colors.HexColor("#7C3AED")      # Purple = Clamp / Dowel / Other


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


def draw_header(c, badge_top, badge_big, stage, title, subtitle, page_no, total_pages):
    c.setFillColor(NAVY)
    c.rect(0, PAGE_H - 54, PAGE_W, 54, fill=1, stroke=0)
    c.setFillColor(BLUE)
    c.roundRect(20, PAGE_H - 46, 64, 38, 6, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(52, PAGE_H - 20, badge_top)
    c.setFont("Helvetica-Bold", 17)
    c.drawCentredString(52, PAGE_H - 40, str(badge_big))
    c.setFillColor(colors.HexColor("#F59E0B"))
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(96, PAGE_H - 16, stage)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(96, PAGE_H - 31, title)
    c.setFillColor(colors.HexColor("#93C5FD"))
    c.setFont("Helvetica", 8.8)
    c.drawString(96, PAGE_H - 45, subtitle)

    # Color key pills in top-right of header
    pills = [("M4 SHCS (3mm)", "#1D4ED8"), ("M4 BH (2.5mm)", "#059669"), ("M3 (2.5mm)", "#EA580C")]
    px = PAGE_W - 20
    for lbl, col in reversed(pills):
        pw = c.stringWidth(lbl, "Helvetica-Bold", 7.0) + 10
        px -= pw + 4
        c.setFillColor(colors.HexColor(col))
        c.roundRect(px, PAGE_H - 22, pw, 13, 3, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 7.0)
        c.drawCentredString(px + pw / 2, PAGE_H - 18, lbl)

    c.setFillColor(MUTED)
    c.setFont("Helvetica", 7.8)
    c.drawString(20, 11, "FTC Team 149 (Bishop Hendricken)  |  HIVE-QUEEN v111426zf  |  30-Step Screw-by-Screw LEGO Assembly Manual")
    c.drawRightString(PAGE_W - 20, 11, f"Page {page_no} / {total_pages}")


def draw_cover(c, total_pages):
    c.setFillColor(NAVY)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#F59E0B"))
    c.rect(0, PAGE_H - 12, PAGE_W, 12, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(34, PAGE_H - 60, "FTC TEAM 149  |  2026-2027 BIOBUZZ")
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 36)
    c.drawString(34, PAGE_H - 104, "HIVE-QUEEN")
    c.setFont("Helvetica-Bold", 17)
    c.setFillColor(colors.HexColor("#93C5FD"))
    c.drawString(34, PAGE_H - 130, "30-Step Screw-by-Screw LEGO Assembly Manual")
    c.setFont("Helvetica", 10.5)
    c.setFillColor(colors.HexColor("#CBD5E1"))
    c.drawString(34, PAGE_H - 152, "CAD Master: HIVE QUEEN v111426zf  |  With Printed Hardware Kit")

    c.setFillColor(colors.HexColor("#1E293B"))
    c.setStrokeColor(colors.HexColor("#334155"))
    c.roundRect(34, 62, 300, 355, 8, fill=1, stroke=1)
    specs = [
        ("ROBOT SPECS", None),
        ("Mass / CG:", "12.44 kg (27.4 lb) | 42.7% / 57.3% F/R"),
        ("Stowed (R102):", "444.0 x 447.6 x 441.6 mm (< 457.2 mm)"),
        ("Expanded (R105):", "470.6 x 447.6 x 530.9 mm"),
        ("Drivetrain:", "4x 312 RPM 5203 -> 1:1 miters -> 96 mm"),
        ("Shooter:", "2x 1620 RPM 5203 | 67.5 mm nip | PETG-CF hood"),
        ("Intake / Mag:", "2x 1150 RPM 5203 | 5x TPU + 2x 72 mm Gecko"),
        ("Servos (6V):", "3x goBILDA Dual Mode on 3125 Injector"),
        ("", None),
        ("MANUAL STRUCTURE (34 PAGES)", None),
        ("Page 2:", "Everything to Buy + Printed Hardware Kit (.3mf)"),
        ("Page 3:", "Step 0 Prep + How Printed Sleeves Work Diagram"),
        ("Pages 4-33:", "30 Granular Steps — Exact Screw Map on EVERY Page"),
        ("Page 34:", "Full 6-Bus I2C Wiring Map + Bench Sign-Off"),
        ("", None),
        ("CRITICAL RULES", None),
        ("Acrylic:", "Tap w/ SOAPY WATER ONLY. ZERO Loctite/oil!"),
        ("Order Traps:", "Watch all 4 RED ORDER TRAP boxes inside!"),
    ]
    yy = 398
    for k, v in specs:
        if v is None:
            if k:
                c.setFillColor(colors.HexColor("#F59E0B"))
                c.setFont("Helvetica-Bold", 9.5)
                c.drawString(48, yy, k)
            yy -= 16
        else:
            c.setFillColor(colors.HexColor("#93C5FD"))
            c.setFont("Helvetica-Bold", 8.2)
            c.drawString(48, yy, k)
            c.setFillColor(colors.white)
            c.setFont("Helvetica", 8.2)
            c.drawString(128, yy, v)
            yy -= 16

    draw_image_fit(c, os.path.join(IMG_DIR, "step_00_hero_front_right.png"), 350, 62, 412, 480, border=True)
    c.setFillColor(colors.HexColor("#94A3B8"))
    c.setFont("Helvetica", 8)
    c.drawString(34, 24, "30 Atomic Build Steps  |  25 Deterministic CAD & Screw-Map Visuals  |  Printed Hardware Kit Included")
    c.drawRightString(PAGE_W - 34, 24, f"Page 1 / {total_pages}")
    c.showPage()


def draw_buy_and_kit_page(c, total_pages):
    draw_header(c, "BUY", "KIT", "PRE-BUILD — SHOPPING & PRINTED HARDWARE",
                "Everything You Still Need to Buy + 49-Piece Printed Hardware Plate",
                "Print ALL_PRINTED_HARDWARE_KIT_PLATE.3mf (~16 g, 25 min) to skip $28.67 in goBILDA standoffs/spacers!", 2, total_pages)

    # Top table: Buy list
    y = PAGE_H - 72
    cols = [(20, 92, "Vendor"), (114, 130, "SKU / Item"), (246, 86, "Qty"), (334, 58, "Est. $"), (394, 378, "Where It Goes")]
    c.setFillColor(NAVY)
    c.rect(20, y - 4, 752, 15, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 7.8)
    for cx, _, lbl in cols:
        c.drawString(cx + 3, y, lbl)
    y -= 15
    for i, row in enumerate(BUY_LIST):
        c.setFillColor(BG_LIGHT if i % 2 == 0 else colors.white)
        c.rect(20, y - 4, 752, 15, fill=1, stroke=0)
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 7.5)
        for (cx, cw, _), val in zip(cols, row):
            txt = val
            while c.stringWidth(txt, "Helvetica", 7.5) > cw - 5 and len(txt) > 8:
                txt = txt[:-4] + "..."
            c.drawString(cx + 3, y, txt)
        y -= 15

    # Bottom visual: Printed hardware plate preview
    draw_image_fit(c, os.path.join(IMG_DIR, "printed_hardware_plate_preview.png"), 20, 26, 752, y - 34, border=True)
    c.showPage()


def draw_prep_and_explainer_page(c, total_pages):
    draw_header(c, "PREP", "0", "STEP 0 — BENCH PREP, FILAMENT TIERS & PRINTED SLEEVES",
                "Material Rules (PETG-CF vs. PLA+) & How Printed Sleeves Over Steel Screws Work",
                "Only 5 parts MUST be PETG-CF/PETG (4 motor clamps + 16T pulley); PLA/PLA+ is 100% fine for J-chute, shrouds, mounts & sleeves!", 3, total_pages)
    # Compact 3-tier filament strip across the top
    y_bar = PAGE_H - 118
    tiers = [
        (20, 244, RED_BG, RED_BD, "#991B1B", "MUST BE PETG-CF / PETG (NO PLA — 5 parts)",
         "M5/M6/M7/M8 motor split-clamps + 16T backup pulley (hot motor cans creep PLA!)"),
        (272, 244, AMBER_BG, AMBER_BD, "#92400E", "PREFER PETG-CF / PETG / PLA+ (5 parts)",
         "Exit hood (PETG-CF best; PLA+ 5w/50% fallback) + S1/Switch cages + Funnel wings"),
        (524, 248, GREEN_BG, GREEN_BD, "#166534", "PLA / PLA+ IS 100% FINE (Everything Else!)",
         "5x J-Chute (slides better!), shrouds, hub plates, cradles, mounts, sheds & 49-pc kit"),
    ]
    for tx, tw, bg, bd, fg, hdr, body in tiers:
        c.setFillColor(bg)
        c.setStrokeColor(bd)
        c.setLineWidth(1.0)
        c.roundRect(tx, y_bar, tw, 52, 5, fill=1, stroke=1)
        c.setFillColor(colors.HexColor(fg))
        c.setFont("Helvetica-Bold", 7.6)
        c.drawString(tx + 7, y_bar + 39, hdr)
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 7.2)
        for li, ln in enumerate(wrap_text(c, body, "Helvetica", 7.2, tw - 14)):
            c.drawString(tx + 7, y_bar + 27 - li * 9.5, ln)
    draw_image_fit(c, os.path.join(IMG_DIR, "printed_sleeves_and_washers_explainer.png"), 20, 24, 752, y_bar - 32, border=True)
    c.showPage()


def draw_step_page(c, step, page_no, total_pages):
    draw_header(c, "STEP", step["num"], step["stage"], step["title"], step["subtitle"], page_no, total_pages)

    left_x = 20
    left_w = 344
    right_x = 376
    right_w = PAGE_W - right_x - 20
    top_y = PAGE_H - 64
    bot_y = 24

    # 1. Compact Parts Box
    parts = step["parts"]
    parts_h = 18 + len(parts) * 11.5 + 5
    parts_y = top_y - parts_h
    c.setFillColor(LIGHT_BLUE)
    c.setStrokeColor(BORDER_BLUE)
    c.setLineWidth(0.9)
    c.roundRect(left_x, parts_y, left_w, parts_h, 5, fill=1, stroke=1)
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 8.2)
    c.drawString(left_x + 8, top_y - 13, "PARTS FOR THIS STEP")
    py = top_y - 25
    for qty, desc in parts:
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 7.6)
        c.drawString(left_x + 8, py, f"{qty}x")
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 7.5)
        txt = desc
        while c.stringWidth(txt, "Helvetica", 7.5) > left_w - 38 and len(txt) > 10:
            txt = txt[:-4] + "..."
        c.drawString(left_x + 32, py, txt)
        py -= 11.5

    cur_y = parts_y - 7

    # 2. EXACT SCREW & FASTENER MAP BOX (The Star of the Show!)
    screws = step["screws"]
    # Pre-wrap every screw row so we know exact box height
    wrapped_rows = []
    for sc, qty, drv, where, fin in screws:
        desc_str = f"{where}  [{fin}]"
        wlines = wrap_text(c, desc_str, "Helvetica", 7.2, left_w - 110)
        wrapped_rows.append((sc, qty, drv, wlines))
    screw_h = 18 + sum(max(2, len(wl)) * 9.3 + 4 for _, _, _, wl in wrapped_rows) + 4
    screw_y = cur_y - screw_h
    c.setFillColor(colors.HexColor("#F8FAFC"))
    c.setStrokeColor(colors.HexColor("#94A3B8"))
    c.setLineWidth(0.9)
    c.roundRect(left_x, screw_y, left_w, screw_h, 5, fill=1, stroke=1)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 8.2)
    c.drawString(left_x + 8, cur_y - 13, "EXACT SCREW & FASTENER MAP (WHERE EVERY SCREW GOES)")

    sy = cur_y - 25
    for sc, qty, drv, wlines in wrapped_rows:
        # Color-coded pill for screw type
        pcol = screw_pill_color(sc)
        c.setFillColor(pcol)
        c.roundRect(left_x + 6, sy - 5, 86, 13, 3, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 7.0)
        c.drawCentredString(left_x + 49, sy - 1.5, f"{qty}x {sc}")
        c.setFillColor(MUTED)
        c.setFont("Helvetica-Bold", 6.6)
        c.drawCentredString(left_x + 49, sy - 12.5, f"Key: {drv}")
        # Wrapped location & finish lines
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 7.2)
        for li, ln in enumerate(wlines):
            c.drawString(left_x + 98, sy - li * 9.3, ln)
        sy -= max(2, len(wlines)) * 9.3 + 4

    cur_y = screw_y - 7

    # 3. Optional RED Order Trap / AMBER Warning Box
    if step.get("warning"):
        w_kind, w_text = step["warning"]
        bg, bd, fg = (RED_BG, RED_BD, colors.HexColor("#991B1B")) if w_kind == "TRAP" else (AMBER_BG, AMBER_BD, colors.HexColor("#92400E"))
        wlines = wrap_text(c, w_text, "Helvetica-Bold", 7.3, left_w - 16)
        wh = 10 + len(wlines) * 9.3
        wy = cur_y - wh
        c.setFillColor(bg)
        c.setStrokeColor(bd)
        c.setLineWidth(1.1)
        c.roundRect(left_x, wy, left_w, wh, 5, fill=1, stroke=1)
        c.setFillColor(fg)
        c.setFont("Helvetica-Bold", 7.3)
        ty = cur_y - 10.5
        for wl in wlines:
            c.drawString(left_x + 8, ty, wl)
            ty -= 9.3
        cur_y = wy - 7

    # 4. Numbered Micro-Steps
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 8.2)
    c.drawString(left_x + 2, cur_y - 2, "INSTRUCTIONS")
    cur_y -= 13.5
    # Dynamically scale font slightly if step has many lines so 100% fits cleanly!
    fsize = 7.6
    lstep = 9.5
    total_needed = sum(len(wrap_text(c, s, "Helvetica", fsize, left_w - 20)) * lstep + 4 for s in step["steps"])
    if cur_y - total_needed < bot_y:
        fsize = 6.9
        lstep = 8.4

    for idx, instr in enumerate(step["steps"], 1):
        lines = wrap_text(c, instr, "Helvetica", fsize, left_w - 20)
        c.setFillColor(BLUE)
        c.circle(left_x + 7, cur_y + 2.2, 5.2, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 6.8)
        c.drawCentredString(left_x + 7, cur_y - 0.1, str(idx))
        c.setFillColor(SLATE)
        c.setFont("Helvetica", fsize)
        for li, ln in enumerate(lines):
            c.drawString(left_x + 17, cur_y - li * lstep, ln)
        cur_y -= len(lines) * lstep + 4.0

    # 5. Right side CAD Image(s)
    imgs = step["images"]
    avail_h = top_y - bot_y
    if len(imgs) == 1:
        draw_image_fit(c, os.path.join(IMG_DIR, imgs[0][0]), right_x, bot_y + 13, right_w, avail_h - 13)
        c.setFillColor(MUTED)
        c.setFont("Helvetica-Oblique", 7.8)
        c.drawCentredString(right_x + right_w / 2.0, bot_y + 2, imgs[0][1])
    else:
        gap = 20
        h1 = (avail_h - gap - 13) * 0.50
        h2 = (avail_h - gap - 13) * 0.50
        draw_image_fit(c, os.path.join(IMG_DIR, imgs[0][0]), right_x, top_y - h1, right_w, h1)
        c.setFillColor(MUTED)
        c.setFont("Helvetica-Oblique", 7.6)
        c.drawCentredString(right_x + right_w / 2.0, top_y - h1 - 10, imgs[0][1])
        draw_image_fit(c, os.path.join(IMG_DIR, imgs[1][0]), right_x, bot_y + 12, right_w, h2)
        c.drawCentredString(right_x + right_w / 2.0, bot_y + 1, imgs[1][1])

    c.showPage()


def draw_wiring_bench_page(c, page_no, total_pages):
    draw_header(c, "REF", "34", "FINAL REFERENCE — WIRING & PRE-MATCH CHECKS",
                "Complete 6-Bus I2C Wiring Map & Final Bench Sign-Off",
                "Zero I2C address conflicts  |  3 Servos on 6V 3125 Injector  |  R102 / R203 / R605 Verification", page_no, total_pages)

    y = PAGE_H - 72
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(20, y, "1. VERIFIED HUB PORT & I2C BUS MAP (ZERO ADDRESS CONFLICTS)")
    y -= 15

    cols = [(20, 88, "Subsystem"), (110, 178, "Device / Config Name"), (290, 210, "Hub & Port"), (502, 270, "Cable & Critical Notes")]
    c.setFillColor(NAVY)
    c.rect(20, y - 4, 752, 16, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.0)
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
        c.rect(20, y - 4, 752, 16, fill=1, stroke=0)
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 7.8)
        for (cx, _, _), val in zip(cols, r):
            c.drawString(cx + 4, y + 1, val)
        y -= 16

    y -= 16
    c.setFillColor(GREEN_BG)
    c.setStrokeColor(GREEN_BD)
    c.setLineWidth(1.0)
    c.roundRect(20, 30, 752, y - 30, 8, fill=1, stroke=1)
    c.setFillColor(colors.HexColor("#166534"))
    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(34, y - 20, "2. FINAL PRE-MATCH BENCH SIGN-OFF CHECKLIST")

    checks = [
        "[  ] R605 Electrical Isolation: Multimeter confirms open circuit (OL) between battery GND and aluminum chassis.",
        "[  ] R102 Starting Cube: With S6 hood stowed at 24 deg, robot drops cleanly inside 18 in (457.2 mm) sizing box.",
        "[  ] R203 Power-Off Removal: With power OFF, confirm every ball can be pulled out by hand without tools.",
        "[  ] HiveQueenHardwareTest: All 8 motor directions verified; M5/M6/M7/M8 encoders report RPM; Pinpoint X/Y counts match push.",
        "[  ] Servo Limits: S1 (lipGate), S3 (indexerGate), S6 (hoodPitch 24-80 deg) move smoothly without hitting hard stops.",
        "[  ] Ball Sensors & HuskyLens: 1-4 POLLEN count exact; NECTAR classified; HuskyLens sees overhead tags at 0.75-1.25 m.",
        "[  ] Shooter Calibration: Verify POLLEN (78.0 deg) & NECTAR (80.0 deg) across 0.75 / 1.00 / 1.25 / 1.50 m on a real HIVE CELL.",
        "[  ] Driver Station OpMode: Select 'HIVE-QUEEN TeleOp' / 'HIVE-QUEEN Auto Red/Blue' (NOT legacy 'Into The Deep 24-25').",
    ]
    cy = y - 40
    c.setFillColor(NAVY)
    c.setFont("Helvetica", 8.6)
    for chk in checks:
        c.drawString(38, cy, chk)
        cy -= 19.5

    c.showPage()


def build_pdf():
    total_pages = 3 + len(STEPS) + 1  # Cover + Buy/Kit + Prep/Explainer + 30 Steps + Wiring/Bench = 34 pages
    c = canvas.Canvas(OUT_PDF, pagesize=landscape(letter))
    c.setTitle("HIVE-QUEEN (FTC 149) — 30-Step Screw-by-Screw LEGO Assembly Manual (v111426zf)")
    c.setAuthor("FTC Team 149 / Hermes Agent")

    draw_cover(c, total_pages)
    draw_buy_and_kit_page(c, total_pages)
    draw_prep_and_explainer_page(c, total_pages)
    for idx, st in enumerate(STEPS, 4):
        draw_step_page(c, st, idx, total_pages)
    draw_wiring_bench_page(c, total_pages, total_pages)
    c.save()
    print(f"PDF BUILT OK: {OUT_PDF} ({os.path.getsize(OUT_PDF):,} bytes, {total_pages} pages)")


if __name__ == "__main__":
    import build_lego_manual_v2 as _v2
    _v2.build_markdown()
    _v2.build_pdf()
