"""
Overlay authentic LEGO-style visual fastener icons (drawn SHCS/BH screws, hex nylock nuts,
knurled brass Ruthex heat-set inserts, square captive nuts, printed sleeves, washers, and belts)
plus dashed exploded insertion arrows & non-overlapping callout pills directly onto the 30
dedicated Fusion 360 renders using exact vp.modelToViewSpace() coordinates from step_coords.json.

Output: docs/assembly_images/lego_steps/annotated_step_01..30.png
"""
import json
import math
import os
from PIL import Image, ImageDraw, ImageFont

DIR = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/docs/assembly_images/lego_steps"
META = json.load(open(os.path.join(DIR, "step_coords.json"), encoding="utf-8"))

STYLES = {
    "m4_shcs": {"bg": (239, 246, 255), "bd": (37, 99, 235),  "fg": (30, 58, 138),  "accent": (37, 99, 235)},
    "m4_bh":   {"bg": (245, 243, 255), "bd": (124, 58, 237), "fg": (76, 29, 149),  "accent": (124, 58, 237)},
    "m3_shcs": {"bg": (240, 253, 244), "bd": (22, 163, 74),  "fg": (20, 83, 45),   "accent": (22, 163, 74)},
    "insert":  {"bg": (254, 252, 232), "bd": (202, 138, 4),  "fg": (133, 77, 14),  "accent": (217, 119, 6)},
    "sleeve":  {"bg": (255, 247, 237), "bd": (234, 88, 12),  "fg": (124, 45, 18),  "accent": (234, 88, 12)},
    "nut":     {"bg": (254, 242, 242), "bd": (220, 38, 38),  "fg": (153, 27, 27),  "accent": (220, 38, 38)},
    "belt":    {"bg": (255, 251, 235), "bd": (180, 83, 9),   "fg": (120, 53, 15),  "accent": (217, 119, 6)},
    "warn":    {"bg": (254, 226, 226), "bd": (185, 28, 28),  "fg": (127, 29, 29),  "accent": (220, 38, 38)},
}


def load_font(size, bold=True):
    paths = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


FONT_PILL = load_font(22, bold=True)
FONT_BADGE = load_font(16, bold=True)


def draw_dashed_arrow(dr, p0, p1, color, width=5):
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    if dist < 4:
        return
    ux, uy = dx / dist, dy / dist
    # White halo underneath for crisp visibility on dark metals & black wheels
    dr.line([p0, p1], fill=(255, 255, 255), width=width + 4)
    # Dashed segments stopping 14 px before tip
    dash, gap = 14, 8
    d = 0.0
    end = max(0.0, dist - 16.0)
    while d < end:
        d2 = min(d + dash, end)
        dr.line([(x0 + ux * d, y0 + uy * d), (x0 + ux * d2, y0 + uy * d2)], fill=color, width=width)
        d += dash + gap
    # Crisp arrowhead at tip
    ah = 18.0
    aw = 10.0
    px, py = -uy, ux
    tri = [
        (x1, y1),
        (x1 - ux * ah + px * aw, y1 - uy * ah + py * aw),
        (x1 - ux * ah - px * aw, y1 - uy * ah - py * aw),
    ]
    dr.polygon(tri, fill=color, outline=(255, 255, 255))
    # Target ring around exact 3D hole
    r = 11
    dr.ellipse([x1 - r - 2, y1 - r - 2, x1 + r + 2, y1 + r + 2], outline=(255, 255, 255), width=4)
    dr.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], outline=color, width=3)


def draw_hardware_icon(dr, kind, cx, cy, label):
    """Draw a clean, recognizable LEGO-manual vector icon inside a 42x34 box centered at (cx, cy)."""
    has_nylock = "nylock" in label.lower()
    if kind in ("m4_shcs", "m3_shcs"):
        col = (37, 99, 235) if kind == "m4_shcs" else (22, 163, 74)
        # Socket cap head (left) + threaded shank (right)
        dr.rounded_rectangle([cx - 18, cy - 9, cx - 8, cy + 9], radius=2, fill=col, outline=(15, 23, 42), width=2)
        dr.rectangle([cx - 8, cy - 4, cx + 12, cy + 4], fill=(148, 163, 184), outline=(15, 23, 42), width=2)
        for tx in range(cx - 5, cx + 10, 4):
            dr.line([(tx, cy - 4), (tx + 2, cy + 4)], fill=(51, 65, 85), width=1)
        if has_nylock:
            # Hex nylock nut on the right!
            dr.rounded_rectangle([cx + 10, cy - 8, cx + 19, cy + 8], radius=2, fill=(71, 85, 105), outline=(15, 23, 42), width=2)
            dr.rectangle([cx + 16, cy - 6, cx + 19, cy + 6], fill=(56, 189, 248))  # blue nylon ring!
    elif kind == "m4_bh":
        # Low-profile dome button head + shank
        dr.pieslice([cx - 18, cy - 10, cx - 2, cy + 10], 90, 270, fill=(124, 58, 237), outline=(15, 23, 42), width=2)
        dr.rectangle([cx - 10, cy - 4, cx + 15, cy + 4], fill=(167, 139, 250), outline=(15, 23, 42), width=2)
        for tx in range(cx - 7, cx + 13, 4):
            dr.line([(tx, cy - 4), (tx + 2, cy + 4)], fill=(76, 29, 149), width=1)
    elif kind == "insert":
        # Knurled brass gold Ruthex heat-set insert!
        dr.rounded_rectangle([cx - 13, cy - 9, cx + 13, cy + 9], radius=2, fill=(234, 179, 8), outline=(113, 63, 18), width=2)
        for kx in range(cx - 9, cx + 10, 5):
            dr.line([(kx, cy - 8), (kx + 4, cy + 8)], fill=(133, 77, 14), width=2)
            dr.line([(kx + 4, cy - 8), (kx, cy + 8)], fill=(133, 77, 14), width=2)
    elif kind == "nut":
        # Captive square nut with center tapped bore
        dr.rectangle([cx - 11, cy - 11, cx + 11, cy + 11], fill=(220, 38, 38), outline=(15, 23, 42), width=2)
        dr.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 255, 255), outline=(15, 23, 42), width=2)
    elif kind == "sleeve":
        # Amber printed sleeve cylinder + blue washer ring
        dr.rounded_rectangle([cx - 15, cy - 8, cx + 8, cy + 8], radius=3, fill=(245, 158, 11), outline=(124, 45, 18), width=2)
        dr.line([(cx - 15, cy), (cx + 8, cy)], fill=(254, 243, 199), width=3)
        dr.ellipse([cx + 7, cy - 9, cx + 18, cy + 9], fill=(56, 189, 248), outline=(3, 105, 161), width=2)
        dr.ellipse([cx + 10, cy - 4, cx + 15, cy + 4], fill=(255, 255, 255))
    elif kind == "belt":
        # Timing belt loop around 2 pulleys
        dr.rounded_rectangle([cx - 17, cy - 9, cx + 17, cy + 9], radius=9, outline=(30, 41, 59), width=4)
        dr.ellipse([cx - 14, cy - 6, cx - 2, cy + 6], fill=(217, 119, 6), outline=(15, 23, 42), width=2)
        dr.ellipse([cx + 2, cy - 6, cx + 14, cy + 6], fill=(217, 119, 6), outline=(15, 23, 42), width=2)
    else:  # warn
        tri = [(cx, cy - 12), (cx - 13, cy + 11), (cx + 13, cy + 11)]
        dr.polygon(tri, fill=(220, 38, 38), outline=(15, 23, 42))
        dr.text((cx - 4, cy - 7), "!", fill=(255, 255, 255), font=FONT_BADGE)


def rects_overlap(a, b, pad=8):
    return not (a[2] + pad < b[0] or b[2] + pad < a[0] or a[3] + pad < b[1] or b[3] + pad < a[1])


def annotate_step(step_num: int):
    raw_p = os.path.join(DIR, f"raw_step_{step_num:02d}.png")
    out_p = os.path.join(DIR, f"annotated_step_{step_num:02d}.png")
    im = Image.open(raw_p).convert("RGB")
    W, H = im.size
    dr = ImageDraw.Draw(im)

    callouts = META["steps"].get(str(step_num), [])
    placed_boxes = []

    # Pre-compute non-overlapping pill rectangles near each callout tail
    items_to_draw = []
    for c in callouts:
        kind = c["kind"]
        lbl = c["label"]
        tx, ty = c["tip"]
        ox, oy = c["tail"]

        # Push tail slightly further from tip so the pill never sits directly on top of the hole
        dx, dy = ox - tx, oy - ty
        dist = math.hypot(dx, dy)
        if dist < 95:
            scale = 125.0 / max(dist, 1.0)
            ox = tx + dx * scale
            oy = ty + dy * scale

        tb = dr.textbbox((0, 0), lbl, font=FONT_PILL)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        pw = tw + 66  # 48 px icon + padding
        ph = max(th + 20, 44)

        # Anchor box centered around (ox, oy), clamped strictly inside image margins
        margin = 22
        bx0 = max(margin, min(W - margin - pw, ox - pw / 2.0))
        by0 = max(margin, min(H - margin - ph, oy - ph / 2.0))
        box = [bx0, by0, bx0 + pw, by0 + ph]

        # Push vertically/horizontally if colliding with an earlier pill
        for _ in range(25):
            if not any(rects_overlap(box, pb) for pb in placed_boxes):
                break
            shift_y = ph + 12 if (by0 + ph + 12 < H - margin) else -(ph + 12)
            by0 = max(margin, min(H - margin - ph, by0 + shift_y))
            box = [bx0, by0, bx0 + pw, by0 + ph]
        placed_boxes.append(box)
        items_to_draw.append((kind, lbl, (tx, ty), box))

    # Draw arrows FIRST (underneath pills)
    for kind, lbl, tip, box in items_to_draw:
        st = STYLES[kind]
        # Connect closest edge of box to exact 3D tip
        cx = max(box[0], min(box[2], tip[0]))
        cy = max(box[1], min(box[3], tip[1]))
        draw_dashed_arrow(dr, (cx, cy), tip, st["accent"], width=5)

    # Draw LEGO callout pills + vector hardware icons ON TOP
    for kind, lbl, tip, box in items_to_draw:
        st = STYLES[kind]
        x0, y0, x1, y1 = box
        # Subtle drop shadow
        dr.rounded_rectangle([x0 + 3, y0 + 4, x1 + 3, y1 + 4], radius=10, fill=(15, 23, 42))
        dr.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=st["bg"], outline=st["bd"], width=3)
        draw_hardware_icon(dr, kind, int(x0 + 27), int((y0 + y1) / 2), lbl)
        dr.text((x0 + 54, y0 + (y1 - y0 - 24) / 2 - 2), lbl, fill=st["fg"], font=FONT_PILL)

    im.save(out_p)
    return out_p


for s in range(1, 31):
    p = annotate_step(s)
print(f"ANNOTATED ALL 30 LEGO STEP IMAGES -> {DIR}/annotated_step_01..30.png")
