"""
Regenerate docs/HIVE_QUEEN_149_REX_SHAFT_CUT_SHEET.pdf (8 mm REX cutting plan, same look as the Dec-18 sheet).

Independent physical-build review changes (verified against live Fusion v111426zf B-Rep):
  * Hood hinge LEFT stub     16.5 -> 21 mm  (room for an 8 mm REX collar outboard of the left side-plate bearing;
                                             CAD stub has only 4.4 mm engagement in the blind hood bore and nothing
                                             outboard stops it walking out)
  * Counter-arm pivot LEFT   13.5 -> 22 mm  (room for a collar outboard of the left swing-arm bearing; free outboard)
  * NEW: J2 left pivot pin   20 mm          (magazine_j2_pivot_pin_left [Y 51..71] exists in CAD but was missing
                                             from the plan; cut from spare 82 mm #2)

Run:  uv run -q --with reportlab python cad/build_rex_cut_sheet.py
"""
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

OUT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/docs/HIVE_QUEEN_149_REX_SHAFT_CUT_SHEET.pdf"

NAVY = HexColor("#0F172A"); SUB = HexColor("#93C5FD")
BLUE = HexColor("#1D4ED8"); ALT = HexColor("#F5F7FA")
GRID = HexColor("#CBD5E1"); INK = HexColor("#111827")
DESC = HexColor("#374151"); MUTE = HexColor("#6B7280")
BOX = HexColor("#4B5563"); RED = HexColor("#DC2626")

# (stock, [(length, description, changed_note)])
DATA = [
    ("312 mm #1", [("217 mm", "Intake floating front roller", ""), ("86 mm", "Wheel axle #1", "")]),
    ("312 mm #2", [("194 mm", "Shooter main flywheel shaft", ""), ("92 mm", "Intake left driven pivot", "")]),
    ("312 mm #3 (E-clip bar)", [("164.5 mm", "Shooter counter-wheel shaft", ""), ("90.3 mm", "S3 indexer gate shaft", "")]),
    ("287 mm", [("86 mm", "Wheel axle #2", ""), ("86 mm", "Wheel axle #3", ""), ("86 mm", "Wheel axle #4", "")]),
    ("265 mm", [("142 mm", "Magazine Gecko 2 shaft", ""), ("48 mm", "Intake right idler pivot", ""), ("40 mm", "J2 jackshaft", "")]),
    ("145 mm", [("102 mm", "Magazine Gecko 1 shaft", ""), ("24 mm", "G407 blocker right stub", "")]),
    ("105 mm", [("64 mm", "G407 blocker left servo stub", ""), ("19.5 mm", "Hood hinge right stub", "")]),
    ("82 mm #1", [("21 mm", "Hood hinge left stub  (+ collar outboard)", "WAS 16.5"),
                  ("16.5 mm", "Counter-arm pivot right stub", ""),
                  ("22 mm", "Counter-arm pivot left stub  (+ collar outboard)", "WAS 13.5")]),
    ("82 mm #2", [("20 mm", "J2 left pivot pin  (+ collar between bearings)", "NEW")]),
]
N = sum(len(c) for _, c in DATA)

W, H = letter
M = 36
c = canvas.Canvas(OUT, pagesize=letter)
c.setTitle("HIVE-QUEEN (FTC 149) — 8 mm REX Shaft Cutting Plan")

HB = 76
c.setFillColor(NAVY); c.rect(0, H - HB, W, HB, stroke=0, fill=1)
c.setFillColor(white); c.setFont("Helvetica-Bold", 19)
c.drawString(M, H - 37, "HIVE-QUEEN (FTC 149)  \u2014  8 mm REX Shaft Cutting Plan")
c.setFillColor(SUB); c.setFont("Helvetica", 9.5)
c.drawString(M, H - 56, f"{N} Cut Pieces  \u00b7  Cut longest piece first, chamfer ends ~0.5 mm & slip-test a 1611 bearing on every cut")

x0, x1, x2 = M, M + 157, W - M
top, hh = H - 104, 29
c.setFillColor(BLUE); c.rect(x0, top - hh, x2 - x0, hh, stroke=0, fill=1)
c.setFillColor(white); c.setFont("Helvetica-Bold", 10.5)
c.drawString(x0 + 12, top - hh / 2 - 3.6, "Stock Bar You Have")
c.drawString(x1 + 14, top - hh / 2 - 3.6, "Cut Into (Exact Lengths)")

y = top - hh
lines = [y]
for i, (stock, cuts) in enumerate(DATA):
    rh = 14 + 17 * len(cuts)
    c.setFillColor(ALT if i % 2 else white); c.rect(x0, y - rh, x2 - x0, rh, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 10.5)
    c.drawString(x0 + 12, y - rh / 2 - 3.6, stock)
    for j, (length, desc, note) in enumerate(cuts):
        cy = y - 15.5 - 17 * j
        c.setStrokeColor(BOX); c.setLineWidth(0.9); c.rect(x1 + 14.5, cy - 5.5, 11, 11, stroke=1, fill=0)
        c.setFillColor(RED if note else BLUE); c.setFont("Helvetica-Bold", 10); c.drawString(x1 + 33, cy - 3.5, length)
        c.setFillColor(MUTE); c.setFont("Helvetica", 10); c.drawString(x1 + 99, cy - 3.5, "\u2014")
        c.setFillColor(DESC); c.setFont("Helvetica", 9.5); c.drawString(x1 + 115, cy - 3.3, desc)
        if note:
            c.setFillColor(RED); c.setFont("Helvetica-Bold", 7.5); c.drawRightString(x2 - 8, cy - 3, note)
    y -= rh
    lines.append(y)

c.setStrokeColor(GRID); c.setLineWidth(0.75)
for ly in lines:
    c.line(x0, ly, x2, ly)
c.line(x0, top - hh, x0, lines[-1]); c.line(x2, top - hh, x2, lines[-1]); c.line(x1, top - hh, x1, lines[-1])

# retention box
by = lines[-1] - 18
notes = [
    "AXIAL RETENTION (independent review, live Fusion B-Rep): every shaft below needs the listed stop or it can walk out.",
    "Printed 8 mm REX collars = cad/3MF/v12/rex_retention_collars_10x.3mf (captive M3 nut + M3x6 set screw on the flat).",
    "Intake front roller: collar just INBOARD of the right arm bearing (robot Y -99.6..-91.6).",
    "Intake left driven pivot: collar inside the left upright cavity on the web (Y +134.6..142.6) AND collar outboard of the left arm (Y +108.4..116.4).",
    "Intake right idler pivot: collar between the stop-plate bearing and the right arm bearing (Y -123.6..-115.6).",
    "Hood left stub: collar outboard of the left side-plate bearing.  Counter-arm left stub: collar outboard of the left swing arm.",
    "J2 left pin: collar in the 9.6 mm gap between the left-shroud bearing and the Gecko-2 left arm bearing.",
    "G407 right stub: 5 mm nutless collar in the 5.5 mm gap between the right stop plate and the gate's right bearing.",
    "If a stub was already cut at the OLD length, recut it from spare 82 mm #2 / #3 (zero purchase).",
]
c.setFillColor(HexColor("#FEF2F2")); c.setStrokeColor(RED); c.setLineWidth(1)
bh = 14 + 11.5 * len(notes)
c.roundRect(x0, by - bh, x2 - x0, bh, 6, stroke=1, fill=1)
ty = by - 13
for k, t in enumerate(notes):
    c.setFillColor(RED if k == 0 else DESC); c.setFont("Helvetica-Bold" if k == 0 else "Helvetica", 7.6 if k else 7.9)
    c.drawString(x0 + 9, ty, t); ty -= 11.5

c.setFillColor(MUTE); c.setFont("Helvetica", 7.5)
c.drawString(M, 33, "Dremel EZ456 / 426 reinforced fiberglass cutoff wheel \u00b7 Safety glasses ON \u00b7 Snip ~6 mm E-clip tip off 312 mm #3 first")
c.showPage(); c.save()
print("wrote", OUT, N, "cuts")
