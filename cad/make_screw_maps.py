"""
Generate exact DXF-driven screw-location maps for the cast acrylic turret deck and
shooter side/shear plates, plus a visual reference of the 49-piece printed hardware kit.

Outputs:
  docs/assembly_images/screw_map_turret_deck.png
  docs/assembly_images/screw_map_shooter_plates.png
  docs/assembly_images/printed_hardware_plate_preview.png
"""
import os, math
import ezdxf
from ezdxf import path as ezdxf_path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle

ROOT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ"
PKG = os.path.join(ROOT, "cad", "LASER", "package")
OUT = os.path.join(ROOT, "docs", "assembly_images")


def draw_dxf_outline(ax, dxf_file):
    doc = ezdxf.readfile(os.path.join(PKG, dxf_file))
    msp = doc.modelspace()
    circles = []
    for e in msp:
        t = e.dxftype()
        if t == "LWPOLYLINE":
            pts = [(v.x, v.y) for v in ezdxf_path.make_path(e).flattening(0.05)]
            if e.closed and pts and pts[0] != pts[-1]:
                pts.append(pts[0])
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color="#0F172A", lw=1.8, zorder=2)
            ax.fill([p[0] for p in pts], [p[1] for p in pts], color="#E0F2FE", alpha=0.45, zorder=1)
        elif t == "CIRCLE":
            circles.append((e.dxf.center.x, e.dxf.center.y, e.dxf.radius * 2.0))
    return circles


# =========================================================================
# 1. TURRET DECK EXACT 32-HOLE SCREW MAP
# =========================================================================
def classify_deck_hole(x, y, d):
    # Note: DXF coords match robot (X, Y) directly!
    if abs(d - 3.3) < 0.15:
        # 9 tapped M4x0.7 holes
        if (-30 <= x <= 10) and (78 <= y <= 118):
            return ("M4x14 + Washer -> 3125 Injector (UNDER deck)", "#DC2626", "INJ")
        if (x > 0 and y > 100):
            return ("M4x8 UP from tower/channel into TAPPED deck", "#7C3AED", "TWR")
        if (x < -120 and y < -60):
            return ("M4x14 + Washer -> M6 Saddle (TAPPED deck)", "#EA580C", "M6-T")
        return ("M4x14 + Washer (TAPPED deck)", "#EA580C", "TAP")
    if abs(d - 4.5) < 0.15:
        # 7 open M4 clearance holes
        if x < -140 and y > -20:
            return ("M4x16 + Washers + Nylock -> Chassis Tower/Crossbar", "#1D4ED8", "TWR")
        if y < -100:
            return ("M4x25 + Washers + Nylock -> M6 Saddle", "#0891B2", "M6")
        return ("M4x25 + Washers + Nylock -> M5 Saddle", "#0284C7", "M5")
    if abs(d - 3.4) < 0.15:
        # 16 M3 clearance holes
        if (-80 <= x <= -40) and (abs(y) > 70 and abs(y) < 80):
            return ("M3x20 + M3 Washer -> Side-Plate Foot & Shroud", "#16A34A", "FOOT")
        if (-120 <= x <= -85) and (110 <= y <= 145):
            return ("M3x12 + M3 Washer -> Main Power Switch & Cage", "#D97706", "SW")
        return ("M3x12 + M3 Washer -> G409 Sloped Shed Shield", "#9333EA", "G409")
    return ("Other", "#64748B", "?")


fig, ax = plt.subplots(figsize=(14, 8.2), dpi=150)
fig.patch.set_facecolor("#F8FAFC")
circles = draw_dxf_outline(ax, "149_turret_deck_QTY1.dxf")

legend_map = {}
for (cx, cy, d) in circles:
    lbl, col, tag = classify_deck_hole(cx, cy, d)
    legend_map[lbl] = col
    ax.add_patch(Circle((cx, cy), d / 2.0 + 1.8, facecolor=col, edgecolor="#0F172A", lw=0.9, alpha=0.88, zorder=4))
    ax.text(cx, cy, tag, fontsize=5.8, color="white", fontweight="bold", ha="center", va="center", zorder=5)

ax.set_aspect("equal")
ax.set_xlim(-182, 42)
ax.set_ylim(-196, 196)
ax.set_xlabel("Robot X (mm)   [Rear -X   <--->   Front +X]", fontsize=10, fontweight="bold")
ax.set_ylabel("Robot Y (mm)   [Right -Y   <--->   Left +Y]", fontsize=10, fontweight="bold")
ax.set_title("Cast Acrylic Turret Deck (149_turret_deck_QTY1.dxf) — Exact 32-Hole Screw Map\n"
             "Hand-tap the 9x 3.3 mm holes M4x0.7 with SOAPY WATER ONLY  |  Printed 1 mm M4 washer under EVERY screw & nut on acrylic  |  ZERO Loctite!",
             fontsize=11.5, fontweight="bold", color="#0F172A", pad=10)
ax.grid(True, ls=":", alpha=0.35)

# Clean legend on right side
handles = [plt.Line2D([0], [0], marker="o", color="w", label=k, markerfacecolor=v, markeredgecolor="#0F172A", markersize=10)
           for k, v in legend_map.items()]
ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=8.8, frameon=True,
          facecolor="white", edgecolor="#CBD5E1", title="Hole & Screw Key (32 Holes)", title_fontsize=9.5)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "screw_map_turret_deck.png"), dpi=150)
plt.close(fig)
print("OK screw_map_turret_deck.png")


# =========================================================================
# 2. SHOOTER SIDE PLATES & DOUBLE-SHEAR PLATES EXACT SCREW MAP
# =========================================================================
fig, axes = plt.subplots(2, 2, figsize=(15, 9.5), dpi=150)
fig.patch.set_facecolor("#F8FAFC")
fig.suptitle("Cast Acrylic Shooter Side Plates & Double-Shear Plates — Exact Screw & Bearing Map\n"
             "Hand slip-fit all 14.1 mm bearings (NEVER hammer!)  |  M4x45/50 BH FLIPPED INBOARD  |  Printed 12 mm Sleeve + M4x25 at (-76,300)",
             fontsize=12.5, fontweight="bold", color="#0F172A", y=0.98)

PLATE_SPECS = [
    ("149_shooter_side_plate_LEFT_QTY2.dxf", "Shooter Side Plate LEFT (RECUT v111426zf)", "side_L"),
    ("149_shooter_side_plate_RIGHT_QTY2.dxf", "Shooter Side Plate RIGHT (RECUT v111426zf)", "side_R"),
    ("149_shear_plate_LEFT_QTY2.dxf", "Outer Double-Shear Plate LEFT (REUSE)", "shear_L"),
    ("149_shear_plate_RIGHT_QTY2.dxf", "Outer Double-Shear Plate RIGHT (RECUT v111426zf)", "shear_R"),
]


def classify_shooter_hole(cx, cy, d, kind):
    if abs(d - 14.1) < 0.2:
        return ("1611 Bearing (14.1 mm slip-fit)", "#2563EB", "BRG")
    if abs(d - 23.6) < 0.3:
        return ("Motor Shaft / Boss Clearance (23.6 mm)", "#64748B", "CLR")
    if abs(d - 4.5) < 0.2:
        # In side plates, DXF X = Z (222..391), DXF Y = X (-168..72)
        if kind.startswith("side") and abs(cx - 300.0) < 3.0 and abs(cy - (-76.0)) < 3.0:
            return ("Spring Pin: M4x25 BH + 12mm Sleeve + Nylock", "#DC2626", "SPR")
        if kind.endswith("_L"):
            return ("Standoff Tube: M4x45 BH FLIPPED INBOARD + Nylock", "#16A34A", "BH45")
        return ("Standoff Tube: M4x50 BH FLIPPED INBOARD + Nylock", "#059669", "BH50")
    if abs(d - 3.4) < 0.2:
        if kind == "shear_R":
            return ("HuskyLens Bracket: M3x20 + Washers + Nylock", "#9333EA", "HL")
        if kind == "side_R" and cx > 330:
            return ("S6 Hood Cradle: M3x12 + M3 Washer -> Inserts", "#D97706", "S6")
        return ("Side-Plate Foot: M3x12 + M3 Washer (from inside)", "#EA580C", "FOOT")
    return ("Other", "#475569", "?")


all_leg = {}
for ax, (fn, title, kind) in zip(axes.flat, PLATE_SPECS):
    circles = draw_dxf_outline(ax, fn)
    for cx, cy, d in circles:
        lbl, col, tag = classify_shooter_hole(cx, cy, d, kind)
        all_leg[lbl] = col
        r_vis = max(d / 2.0, 4.2)
        ax.add_patch(Circle((cx, cy), r_vis, facecolor=col, edgecolor="#0F172A", lw=0.9, alpha=0.85, zorder=4))
        ax.text(cx, cy, tag, fontsize=6.2, color="white", fontweight="bold", ha="center", va="center", zorder=5)
    ax.set_aspect("equal")
    ax.set_title(title, fontsize=10, fontweight="bold", color="#0F172A")
    ax.grid(True, ls=":", alpha=0.35)
    ax.tick_params(labelsize=7.5)

handles = [plt.Line2D([0], [0], marker="o", color="w", label=k, markerfacecolor=v, markeredgecolor="#0F172A", markersize=9)
           for k, v in all_leg.items()]
fig.legend(handles=handles, loc="lower center", ncol=3, fontsize=8.5, frameon=True,
           facecolor="white", edgecolor="#CBD5E1", bbox_to_anchor=(0.5, 0.01))
fig.tight_layout(rect=[0, 0.09, 1, 0.93])
fig.savefig(os.path.join(OUT, "screw_map_shooter_plates.png"), dpi=150)
plt.close(fig)
print("OK screw_map_shooter_plates.png")


# =========================================================================
# 3. PRINTED HARDWARE KIT VISUAL CHART (ALL 49 PIECES ON 1 BAMBU PLATE)
# =========================================================================
fig, ax = plt.subplots(figsize=(14, 6.2), dpi=150)
fig.patch.set_facecolor("#F8FAFC")
ax.set_xlim(0, 100)
ax.set_ylim(0, 50)
ax.axis("off")

ax.add_patch(FancyBboxPatch((1, 1), 98, 48, boxstyle="round,pad=0.3,rounding_size=1.8",
                            facecolor="white", edgecolor="#CBD5E1", lw=1.5))
ax.add_patch(FancyBboxPatch((1, 41.5), 98, 7.5, boxstyle="round,pad=0.3,rounding_size=1.8",
                            facecolor="#0F172A", edgecolor="#0F172A"))
ax.add_patch(Rectangle((1, 41.5), 98, 2.5, facecolor="#0F172A", edgecolor="none"))
ax.text(3, 46.2, "Printed Hardware Kit — cad/3MF/v12/printed_hardware/ALL_PRINTED_HARDWARE_KIT_PLATE.3mf",
        fontsize=12, fontweight="bold", color="white", va="center")
ax.text(3, 43.2, "49 pieces on ONE 139 x 62 mm Bambu plate (~16 g total, ~25 min print)  |  100% infill, PETG-CF or PLA+  |  Saves $28.67 in goBILDA standoffs!",
        fontsize=9, color="#93C5FD", va="center")

ITEMS = [
    ("2x", "Shooter Spring Pin\nSleeves (12 mm)", "4.3 ID x 6.5 OD x 12", "Replaces 1501-0120\nUse w/ M4x25 + Nylock", "#DC2626", 12, 6.5),
    ("1x", "Gecko 1 Fixed Pin\nSleeve (18 mm)", "3.3 ID x 6.0 OD x 18", "Replaces 1502-0180\nUse w/ M3x25 + Washer", "#EA580C", 18, 6.0),
    ("2x", "Right Stop Head\nSpacers (10 mm)", "4.3 ID x 8.0 OD x 10", "Replaces 1502-0100\nFront M4x75 external", "#D97706", 10, 8.0),
    ("2x", "Intake Upper Stop\nSleeves (24 mm)", "4.3 ID x 8.0 OD x 24", "Replaces 1516-0240\nM4x40 L | M4x90 R", "#2563EB", 24, 8.0),
    ("1x", "Intake Lower Stop\nLEFT (32 mm)", "4.3 ID x 10.0 OD x 32", "Replaces 1516-0320\nUse w/ M4x40 + Nylock", "#059669", 32, 10.0),
    ("1x", "Intake Lower Stop\nRIGHT (75 mm)", "4.3 ID x 10.0 OD x 75", "Replaces 43+32+stud\nM4 rod + 2x Nylocks", "#7C3AED", 75, 10.0),
    ("40x", "Cast-Acrylic M4\nWashers (1 mm)", "4.3 ID x 9.0 OD x 1.0", "27 acrylic + 6 sign\n+ 7 spares (NOT pinch!)", "#0891B2", 2.5, 9.0),
]

for idx, (qty, name, dims, use, col, L_mm, od_mm) in enumerate(ITEMS):
    x0 = 2.6 + idx * 13.7
    ax.add_patch(FancyBboxPatch((x0, 3.2), 12.6, 36.2, boxstyle="round,pad=0.2,rounding_size=1.2",
                                facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=1.0))
    # Qty badge
    ax.add_patch(FancyBboxPatch((x0 + 0.8, 34.5), 4.2, 3.8, boxstyle="round,pad=0.1,rounding_size=0.8",
                                facecolor=col, edgecolor="none"))
    ax.text(x0 + 2.9, 36.4, qty, fontsize=9, fontweight="bold", color="white", ha="center", va="center")
    # Scaled visual tube drawing
    cx = x0 + 6.3
    scale_h = min(13.5, max(2.0, L_mm * 0.175))
    scale_w = od_mm * 0.55
    if L_mm <= 3.0:
        # top-down washer ring
        ax.add_patch(Circle((cx, 25.5), 3.6, facecolor=col, edgecolor="#0F172A", lw=1.1, alpha=0.85))
        ax.add_patch(Circle((cx, 25.5), 1.6, facecolor="#F8FAFC", edgecolor="#0F172A", lw=1.0))
    else:
        ax.add_patch(Rectangle((cx - scale_w / 2, 25.5 - scale_h / 2), scale_w, scale_h,
                               facecolor=col, edgecolor="#0F172A", lw=1.1, alpha=0.85))
        ax.add_patch(Rectangle((cx - scale_w * 0.22, 25.5 - scale_h / 2), scale_w * 0.44, scale_h,
                               facecolor="white", edgecolor="#0F172A", lw=0.6, alpha=0.55, ls="--"))
    ax.text(cx, 15.8, name, fontsize=7.8, fontweight="bold", color="#0F172A", ha="center", va="center")
    ax.text(cx, 10.6, dims, fontsize=6.9, color="#334155", ha="center", va="center", family="monospace")
    ax.text(cx, 6.2, use, fontsize=6.8, color="#475569", ha="center", va="center")

fig.tight_layout()
fig.savefig(os.path.join(OUT, "printed_hardware_plate_preview.png"), dpi=150)
plt.close(fig)
print("OK printed_hardware_plate_preview.png")
