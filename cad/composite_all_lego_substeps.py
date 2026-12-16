"""
Composite ALL 48 transparent Fusion 360 substep renders (raw_X_Y.png) onto bright studio LEGO cards
(studio_X_Y.png) with:
  - Crisp LEGO top header bar (bold step badge, title, light-blue action subtitle)
  - Optional LEGO repeat/trap badge ("2x", "4x", "ORDER TRAP", etc.)
  - Smart NON-OVERLAPPING margin pill layout + thick white leader-line halos!

Run:
  uv run -q --with pillow python cad/composite_all_lego_substeps.py
"""
import json
import os
import sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lego_substeps_catalog import SUBSTEPS

OUT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/docs/assembly_images/lego_substeps"
META = json.load(open(os.path.join(OUT, "substeps_meta.json"), encoding="utf-8"))

try:
    F_BIG = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 34)
    F_HDR = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 21)
    F_SUB = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 15)
    F_LBL = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 16)
    F_BDG = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
except Exception:
    F_BIG = F_HDR = F_SUB = F_LBL = F_BDG = ImageFont.load_default()

PAL = {
    "blue":   ((239, 246, 255), (30, 64, 175),  (37, 99, 235)),
    "purple": ((245, 243, 255), (91, 33, 182),  (124, 58, 237)),
    "green":  ((240, 253, 244), (22, 101, 52),  (22, 163, 74)),
    "cyan":   ((236, 254, 255), (14, 116, 144), (14, 165, 233)),
    "amber":  ((254, 243, 199), (146, 64, 14),  (217, 119, 6)),
    "red":    ((254, 226, 226), (153, 27, 27),  (220, 38, 38)),
    "dark":   ((248, 250, 252), (15, 23, 42),   (51, 65, 85)),
}


def place_pills_smart(labels, W, H, bar_h, has_badge):
    """Route every label into the LEFT or RIGHT open column with guaranteed ZERO vertical overlap!"""
    left_grp, right_grp = [], []
    for idx, item in enumerate(labels):
        tx, ty = item["xy"][0], item["xy"][1] + bar_h
        tx = max(35.0, min(W - 35.0, tx))
        ty = max(bar_h + 25.0, min(H + bar_h - 25.0, ty))
        rec = dict(idx=idx, tx=tx, ty=ty, text=item["text"], color=item["color"])
        if tx < W * 0.50:
            left_grp.append(rec)
        else:
            right_grp.append(rec)

    # Balance if all labels fell on one side and there are >= 3
    if len(left_grp) >= 3 and len(right_grp) == 0:
        left_grp.sort(key=lambda r: r["tx"])
        right_grp.append(left_grp.pop())
    elif len(right_grp) >= 3 and len(left_grp) == 0:
        right_grp.sort(key=lambda r: r["tx"])
        left_grp.append(right_grp.pop(0))

    placed = []
    min_gap = 64.0
    for side, grp in (("L", left_grp), ("R", right_grp)):
        if not grp:
            continue
        grp.sort(key=lambda r: r["ty"])
        y_top = bar_h + (108.0 if (side == "L" and has_badge) else 46.0)
        y_bot = H + bar_h - 42.0
        # Spread cleanly around natural target Y while enforcing min_gap!
        ys = [max(y_top, min(y_bot, r["ty"])) for r in grp]
        for i in range(1, len(ys)):
            if ys[i] - ys[i - 1] < min_gap:
                ys[i] = ys[i - 1] + min_gap
        if ys[-1] > y_bot:
            shift = ys[-1] - y_bot
            ys = [y - shift for y in ys]
            for i in range(len(ys) - 2, -1, -1):
                if ys[i + 1] - ys[i] < min_gap:
                    ys[i] = ys[i + 1] - min_gap
            if ys[0] < y_top:
                step = (y_bot - y_top) / max(1, len(ys) - 1) if len(ys) > 1 else 0
                ys = [y_top + i * step for i in range(len(ys))]

        for r, by in zip(grp, ys):
            bx = 215.0 if side == "L" else (W - 215.0)
            placed.append((r["tx"], r["ty"], bx, by, r["text"], r["color"]))
    return placed


def draw_pill(d, tx, ty, bx, by, text, color_key, W):
    bg, fg, bd = PAL.get(color_key, PAL["dark"])
    bbox = d.textbbox((0, 0), text, font=F_LBL)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    px, py = 12, 7
    half_w = tw / 2.0 + px
    bx = max(half_w + 14, min(W - half_w - 14, bx))
    # Attach leader line to edge of pill closest to target
    ex = bx + half_w if tx > bx + half_w else (bx - half_w if tx < bx - half_w else bx)
    # Crisp white halo behind leader line & anchor dot!
    d.line([(ex, by), (tx, ty)], fill=(255, 255, 255), width=7)
    d.line([(ex, by), (tx, ty)], fill=bd, width=3)
    d.ellipse([tx - 7, ty - 7, tx + 7, ty + 7], fill=bd, outline=(255, 255, 255), width=2)
    d.rounded_rectangle([bx - half_w, by - th / 2 - py, bx + half_w, by + th / 2 + py],
                        radius=8, fill=bg, outline=bd, width=2)
    d.text((bx, by), text, fill=fg, font=F_LBL, anchor="mm")


def main():
    count = 0
    for sub in SUBSTEPS:
        sid = sub["id"]
        slug = sid.replace(".", "_")
        m = META[sid]
        raw_p = os.path.join(OUT, m["raw"])
        fg = Image.open(raw_p).convert("RGBA")
        W, H = fg.size
        bar_h = 84
        canvas = Image.new("RGBA", (W, H + bar_h), (242, 247, 255, 255))
        canvas.alpha_composite(fg, (0, bar_h))
        im = canvas.convert("RGB")
        d = ImageDraw.Draw(im)

        # Header bar
        d.rectangle([0, 0, W, bar_h], fill=(15, 23, 42))
        d.rounded_rectangle([14, 12, 102, bar_h - 12], radius=10, fill=(255, 255, 255))
        d.text((58, bar_h // 2), sid, fill=(15, 23, 42), font=F_BIG, anchor="mm")
        d.text((118, 16), sub["title"][:76], fill=(255, 255, 255), font=F_HDR)
        d.text((118, 50), sub["subtitle"][:118], fill=(147, 197, 253), font=F_SUB)

        badge = sub.get("badge")
        if badge:
            is_trap = ("TRAP" in badge or "FLIP" in badge or "1620" in badge or "NO LOCTITE" in badge)
            b_bg = (254, 226, 226) if is_trap else (255, 255, 255)
            b_bd = (220, 38, 38) if is_trap else (29, 78, 216)
            b_fg = (153, 27, 27) if is_trap else (29, 78, 216)
            bb = d.textbbox((0, 0), badge, font=F_BDG)
            bw = max(92, (bb[2] - bb[0]) + 28)
            d.rounded_rectangle([20, bar_h + 16, 20 + bw, bar_h + 68], radius=10, fill=b_bg, outline=b_bd, width=3)
            d.text((20 + bw / 2, bar_h + 42), badge, fill=b_fg, font=F_BDG, anchor="mm")

        for tx, ty, bx, by, ltxt, lcol in place_pills_smart(m["labels"], W, H, bar_h, bool(badge)):
            draw_pill(d, tx, ty, bx, by, ltxt, lcol, W)

        out_p = os.path.join(OUT, f"studio_{slug}.png")
        im.save(out_p)
        # Also save a headerless version (pdf_X_Y.png) for the PDF booklet so there is ZERO duplicate header bar!
        pdf_p = os.path.join(OUT, f"pdf_{slug}.png")
        im.crop((0, bar_h, W, H + bar_h)).save(pdf_p)
        count += 1
    print(f"COMPOSITED ALL {count} STUDIO SUBSTEP CARDS OK!")


if __name__ == "__main__":
    main()
