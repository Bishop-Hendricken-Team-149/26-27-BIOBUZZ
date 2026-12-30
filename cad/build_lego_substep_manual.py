"""
Build the COMPLETE 64-SUBSTEP STUDIO LEGO ASSEMBLY MANUAL for HIVE-QUEEN (FTC 149, v111426zf):
  1. docs/09_LEGO_ASSEMBLY_MANUAL.md             (all 64 dedicated studio_X_Y.png substep cards!)
  2. docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf (65-page studio-grade LEGO booklet!)

Layout per substep page (64 pages):
  - Soft LEGO sky-blue canvas (#EBF4FF)
  - Bold LEGO substep header bar ("8.4", stage pill, title, subtitle, page counter)
  - Authentic white rounded top-left LEGO PARTS & FASTENERS BOX with:
      * Real 3D custom-part thumbnails pulled from cad/out/reprint_v111426zf/*.png
      * Drawn proportional vector silhouettes of every screw, nylock, insert, washer & sleeve!
  - HUGE crisp 3D-exploded Fusion studio substep card (studio_X_Y.png) filling ~72% of the page!
  - High-visibility ORDER TRAP / WARNING banner at bottom when applicable!

Run:
  uv run -q --with reportlab --with pillow python cad/build_lego_substep_manual.py
"""
import os
import sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lego_substeps_catalog import SUBSTEPS
import build_lego_manual_v2 as v2

ROOT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ"
SUB_DIR = os.path.join(ROOT, "docs", "assembly_images", "lego_substeps")
MD_OUT = os.path.join(ROOT, "docs", "09_LEGO_ASSEMBLY_MANUAL.md")
PDF_OUT = os.path.join(ROOT, "docs", "HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf")

PAGE_W, PAGE_H = landscape(letter)


def build_markdown():
    L = []
    A = L.append
    A("# HIVE-QUEEN (FTC 149) — Studio LEGO-Style Visual Substep Manual (`v111426zf`)")
    A("")
    A(f"**{len(SUBSTEPS)} Dedicated Atomic Substep Cards · Real 3D Exploded Screws, Hex Nylocks, Brass Inserts, Washers & Printed Sleeves Rendered Directly in Fusion 360!**")
    A("")
    A(f"> **Printable Studio-Grade LEGO Booklet:** Open **`docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf`** ({len(SUBSTEPS) + 4} landscape pages: Cover, Page 2 1:1 True-Scale Screw Length Ruler, Page 3 Filament Tiers & Sleeves Guide, **{len(SUBSTEPS)} dedicated substep pages**, and Final Pit Sign-Off!).")
    A("")
    A("![HIVE-QUEEN v111426zf Completed Robot](assembly_images/step_00_hero_front_right.png)")
    A("")
    A("## Step 0 — Bench Prep, Filament Tiers & Acrylic Law")
    A("")
    A("1. **Ruthex Heat-Set Inserts (Printed Parts ONLY — NEVER in acrylic!):** M4x8.1 into `5.6 mm` holes (`33x` total); M3x5.7 into `4.0 mm` holes (`45x` total). Iron `250-260 C` PETG-CF / `205 C` PLA+.")
    A("2. **Cast Acrylic Law:** Hand-tap the `9x 3.3 mm` deck holes **M4 x 0.7** with **soapy water ONLY** — NEVER petroleum oil, solvent, or Loctite! Always use **PRINTED 1 mm M4 washers** on acrylic.")
    A("3. **Filament Tiers (1-Spool PETG-CF Budget):** **MUST BE PETG-CF/PETG (`5` parts):** M5/M6/M7/M8 motor clamps + `htd5m_16t_9mm_rex8.3mf`. **PREFER PETG-CF/PETG/PLA+ (`5` parts):** exit hood + S1/Switch cages + funnel wings. **PLA/PLA+ OK:** all 5 J-Chute pieces, shrouds, hub plates, mounts, sheds, signs & 49-pc printed hardware kit. *(5x intake wheels stay TPU 95A; 0 odometry cradles needed!)*")
    A("4. **Axial Retention Kit (independent review):** print `cad/3MF/v12/rex_retention_collars_10x.3mf` (9x 8 mm + 1x 5 mm REX collars, captive M3 nut + `M3x6` set screw). They go on the intake front roller + both intake stubs (11.2), the G407 right stub (12.3), the J2 left pin (16.2), the left counter-arm stub (20.2) and the left hood stub (24.1) — none of those shafts has any other axial stop in the CAD. Re-check `docs/HIVE_QUEEN_149_REX_SHAFT_CUT_SHEET.pdf` (hood-left 21 mm, counter-left 22 mm, new J2-left pin 20 mm).")
    A("5. **Sensor mounts are fixed in place:** `cad/3MF/v12/sprung_magazine_shroud_left.3mf` + `lip_color_sensor_flipped_adapter.3mf` (Dec 18 fix) (towers no longer touch the REV case noses; adapter corner no longer sits inside intake wheel 5).")
    A("6. **Stage 5 re-sequenced (live-CAD assembly-path check, Dec 30):** the shrouds are never set into the robot loose. Order is now 14.3 indexer -> 15.1–16.2 **bench cage** (deck + 3125 + foot brackets + both shrouds + Gecko 2; the 142 mm Gecko 2 shaft cannot be fed in on the robot) -> 17.1 pull M7's 20T, slide M7 out, drop the cage -> 17.2 re-seat M7 -> **then Step 11.2** -> 18.1 M8 saddle + DS plate -> 18.2 Gecko 1 + pulleys + J2 shaft -> 18.3 **M8 motor last**. Old 16.1/16.2/16.3/17.1/18.1 content lives in 15.3–18.3; 19.2 is now side plates -> feet only.")
    A("7. **Other order traps found by the same check:** the 3 left-shroud sensors go on at the bench in 16.1 and the lip sensor + adapter in 17.2 (26.1 is now a reference/wiring page); the RIGHT DS-plate tube at (-60,240) goes through the foot-bracket bore BEFORE the right DS plate, and the 2 LEFT tubes go in after the left 20Ts hang (21.2/22.1); the S6 4001 coupler goes onto the right hood stub BEFORE the S6 cradle (24.1/24.2).")
    A("")
    A("![Pinpoint V2 VHB + Zip-Tie Direct U-Channel Mount](assembly_images/pinpoint_vhb_ziptie_mount.png)")
    A("")
    A("---")
    A("")

    cur_stage = None
    for sub in SUBSTEPS:
        if sub["stage"] != cur_stage:
            cur_stage = sub["stage"]
            A(f"## {cur_stage}")
            A("")
        sid = sub["id"]
        slug = sid.replace(".", "_")
        A(f"### Step {sid} — {sub['title']}")
        A(f"*{sub['subtitle']}*")
        A("")
        if sub.get("warning"):
            kind, msg = sub["warning"]
            tag = "STOP — ORDER TRAP" if kind == "TRAP" else ("WARNING" if kind == "WARN" else "PRO TIP")
            A(f"> **{tag}:** {msg}")
            A("")
        A(f"![Step {sid} Studio 3D Exploded Render](assembly_images/lego_substeps/studio_{slug}.png)")
        A("")
        if sub["parts"]:
            A("| Qty | Part |")
            A("|---:|---|")
            for q, p in sub["parts"]:
                A(f"| **{q}x** | {p} |")
            A("")
        if sub["screws"]:
            A("| Fastener | Qty | Tool | Where It Goes | Nut / Insert |")
            A("|---|---:|---|---|---|")
            for typ, q, tool, where, nut in sub["screws"]:
                A(f"| **`{typ}`** | **{q}x** | {tool} | {where} | {nut} |")
            A("")
        A("---")
        A("")

    with open(MD_OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print(f"MARKDOWN BUILT OK: {MD_OUT} ({len(L)} lines, {len(SUBSTEPS)} substeps)")


def draw_substep_page(c, sub, page_num, total_pages):
    sid = sub["id"]
    slug = sid.replace(".", "_")
    scol = v2.stage_color(sub["stage"])

    # Soft LEGO sky-blue page background
    c.setFillColor(v2.LEGO_SKY)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

    # Top header bar
    top_h = 46
    c.setFillColor(v2.LEGO_NAVY)
    c.rect(0, PAGE_H - top_h, PAGE_W, top_h, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.roundRect(14, PAGE_H - 40, 56, 34, 6, fill=1, stroke=0)
    c.setFillColor(v2.LEGO_NAVY)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(42, PAGE_H - 30, sid)

    st_short = sub["stage"].split("—")[0].strip()
    c.setFillColor(scol)
    c.roundRect(78, PAGE_H - 34, 56, 18, 4, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.2)
    c.drawCentredString(106, PAGE_H - 28, st_short)

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 12.6)
    c.drawString(142, PAGE_H - 22, sub["title"])
    sub_txt = sub["subtitle"]
    sub_fs = 8.2
    while sub_fs > 6.4 and c.stringWidth(sub_txt, "Helvetica", sub_fs) > (PAGE_W - 230):
        sub_fs -= 0.3
    c.setFillColor(colors.HexColor("#93C5FD"))
    c.setFont("Helvetica", sub_fs)
    c.drawString(142, PAGE_H - 37, sub_txt)

    c.setFillColor(colors.HexColor("#CBD5E1"))
    c.setFont("Helvetica-Bold", 8.6)
    c.drawRightString(PAGE_W - 14, PAGE_H - 26, f"Page {page_num} / {total_pages}")

    warn = sub.get("warning")
    warn_lines = []
    if warn:
        _k, _m = warn
        _pre = (("STOP · " if _m.upper().startswith("ORDER TRAP") else "STOP · ORDER TRAP: ") if _k == "TRAP"
                else ("WARNING: " if _k == "WARN" else "PRO TIP: "))
        warn_lines = v2.wrap_text(c, _pre + _m, "Helvetica-Bold", 7.8, PAGE_W - 44)[:4]
    warn_h = (9 + 10.5 * len(warn_lines)) if warn else 0
    main_y0 = 14 + (warn_h + 8 if warn else 0)
    main_h = PAGE_H - top_h - main_y0 - 10

    # LEFT LEGO PARTS & FASTENERS BOX
    box_x, box_w = 14, 212
    c.setFillColor(v2.LEGO_CARD)
    c.setStrokeColor(v2.LEGO_BD)
    c.setLineWidth(1.6)
    c.roundRect(box_x, main_y0, box_w, main_h, 8, fill=1, stroke=1)

    c.setFillColor(scol)
    c.roundRect(box_x, main_y0 + main_h - 22, box_w, 22, 6, fill=1, stroke=0)
    c.rect(box_x, main_y0 + main_h - 22, box_w, 8, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.8)
    c.drawString(box_x + 10, main_y0 + main_h - 15, f"STEP {sid} PARTS & HARDWARE")

    cur_y = main_y0 + main_h - 30
    for q, pname in sub["parts"]:
        if cur_y < main_y0 + 130:
            break
        thumb = v2.find_part_thumb(pname)
        lines = v2.wrap_text(c, pname, "Helvetica", 7.4, box_w - (68 if thumb else 34))
        row_h = max(28 if thumb else 16, len(lines[:3]) * 9.2 + 6)
        c.setFillColor(v2.LEGO_NAVY)
        c.setFont("Helvetica-Bold", 9.6)
        c.drawString(box_x + 8, cur_y - 11, f"{q}x")
        tx = box_x + 30
        if thumb:
            v2.draw_image_fit(c, thumb, tx, cur_y - row_h + 2, 34, row_h - 2, border=True, radius=3)
            tx += 38
        c.setFillColor(v2.SLATE)
        c.setFont("Helvetica", 7.4)
        for li, ln in enumerate(lines[:3]):
            c.drawString(tx, cur_y - 8 - li * 9.0, ln)
        cur_y -= (row_h + 5)

    if sub["screws"]:
        c.setStrokeColor(v2.BORDER)
        c.setLineWidth(0.9)
        c.line(box_x + 8, cur_y + 2, box_x + box_w - 8, cur_y + 2)
        cur_y -= 10
        c.setFillColor(v2.LEGO_BLUE)
        c.setFont("Helvetica-Bold", 7.8)
        c.drawString(box_x + 10, cur_y, "FASTENERS (DRAWN SILHOUETTES):")
        cur_y -= 16

        for typ, q, tool, where, nut in sub["screws"]:
            card_h = 40.0
            if cur_y - card_h + 10 < main_y0 + 6:
                break
            c.setFillColor(colors.HexColor("#F8FAFC"))
            c.setStrokeColor(v2.BORDER)
            c.setLineWidth(0.7)
            c.roundRect(box_x + 6, cur_y - card_h + 12, box_w - 12, card_h, 5, fill=1, stroke=1)
            c.setFillColor(v2.LEGO_NAVY)
            c.setFont("Helvetica-Bold", 10.0)
            c.drawString(box_x + 10, cur_y - 2, f"{q}x")
            v2.draw_screw_silhouette(c, box_x + 30, cur_y - 6, typ, nut)
            c.setFillColor(v2.LEGO_NAVY)
            c.setFont("Helvetica-Bold", 7.8)
            tool_lbl = f"{tool} hex" if tool.endswith("mm") and "hex" not in tool else tool
            c.drawString(box_x + 74, cur_y + 2, f"{typ} ({tool_lbl})")
            c.setFillColor(v2.SLATE)
            c.setFont("Helvetica", 6.7)
            w_lines = v2.wrap_text(c, f"{nut} · {where}", "Helvetica", 6.7, box_w - 84)
            for li, ln in enumerate(w_lines[:2]):
                c.drawString(box_x + 74, cur_y - 8.5 - li * 8.2, ln)
            cur_y -= (card_h + 5)

    # Color key footer inside Parts Box
    c.setFillColor(colors.HexColor("#F1F5F9"))
    c.roundRect(box_x + 6, main_y0 + 6, box_w - 12, 34, 5, fill=1, stroke=0)
    c.setFillColor(v2.MUTED)
    c.setFont("Helvetica-Bold", 6.6)
    c.drawString(box_x + 11, main_y0 + 28, "3D FASTENER COLOR KEY:")
    c.setFont("Helvetica", 6.3)
    c.drawString(box_x + 11, main_y0 + 18, "Blue=M4 SHCS  Purple=M4 BH  Green=M3")
    c.drawString(box_x + 11, main_y0 + 9,  "Cyan=Nylock/Washer  Orange=Sleeve  Gold=Insert")

    # RIGHT HUGE STUDIO 3D EXPLODED RENDER (auto-crop 84px standalone header bar -> zero duplicate headers!)
    vis_x = box_x + box_w + 10
    vis_w = PAGE_W - vis_x - 14
    img_p = os.path.join(SUB_DIR, f"studio_{slug}.png")
    crop_p = os.path.join(SUB_DIR, f"_tmp_pdf_{slug}.png")
    if os.path.exists(img_p):
        from PIL import Image as _PIL
        with _PIL.open(img_p) as _im:
            _w, _h = _im.size
            _im.crop((0, 84, _w, _h)).save(crop_p)
        v2.draw_image_fit(c, crop_p, vis_x, main_y0, vis_w, main_h, border=True, radius=8)
        try:
            os.remove(crop_p)
        except OSError:
            pass
    else:
        v2.draw_image_fit(c, img_p, vis_x, main_y0, vis_w, main_h, border=True, radius=8)

    # Optional bottom ORDER TRAP / WARNING / TIP banner
    if warn:
        kind, msg = warn
        bg, bd, fg = ((v2.RED_BG, v2.RED_BD, v2.RED_FG) if kind == "TRAP"
                      else ((v2.AMBER_BG, v2.AMBER_BD, v2.AMBER_FG) if kind == "WARN"
                            else (v2.GREEN_BG, v2.GREEN_BD, v2.GREEN_FG)))
        c.setFillColor(bg)
        c.setStrokeColor(bd)
        c.setLineWidth(1.4)
        c.roundRect(14, 12, PAGE_W - 28, warn_h, 6, fill=1, stroke=1)
        c.setFillColor(fg)
        c.setFont("Helvetica-Bold", 7.8)
        for li, ln in enumerate(warn_lines):
            c.drawString(22, 12 + warn_h - 11 - li * 10.5, ln)

    c.showPage()


def build_pdf():
    total_pages = 3 + len(SUBSTEPS) + 1
    c = canvas.Canvas(PDF_OUT, pagesize=landscape(letter))
    c.setTitle(f"HIVE-QUEEN (FTC 149) — Studio {len(SUBSTEPS)}-Substep LEGO Assembly Manual (v111426zf)")
    c.setAuthor("FTC Team 149 — Bishop Hendricken")

    v2.draw_cover_page(c, total_pages)
    v2.draw_hardware_ruler_page(c, total_pages)
    v2.draw_prep_page(c, total_pages)
    for idx, sub in enumerate(SUBSTEPS, 4):
        draw_substep_page(c, sub, idx, total_pages)
    v2.draw_signoff_page(c, total_pages)

    c.save()
    print(f"STUDIO LEGO PDF BUILT OK: {PDF_OUT} ({os.path.getsize(PDF_OUT):,} bytes, {total_pages} pages)")


if __name__ == "__main__":
    build_markdown()
    build_pdf()
