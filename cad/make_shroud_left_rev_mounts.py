"""
Redesign sprung_magazine_shroud_left.3mf with TRUE lens-inward, zero-blocking REV sensor mounts
(plus 4x tiny clamp tabs + bolt-on flipped adapter for j_chute_part3's already-mounted lipColor!).

Exact REV Color Sensor V3 (REV-31-1557) & REV 2m Distance Sensor (REV-31-1505) geometry (from official STEP):
  - Back flat ear flange: 41.5 x 15.0 x 3.0 mm, M3 mounting ears at +-16.0 mm (32.0 mm spacing)
  - Protruding optical nose: 21.4 x 12.6 x 13.8 mm past the 3.0 mm ear flange (16.8 mm total depth!)
  - Sideways 4-pin JST-PH I2C socket (S4B-PH-K-S): 9.9 mm wide, exits under ONE ear at 3.6..11.8 mm from back face!

New mount per sensor on sprung_magazine_shroud_left (prints FLAT on Y=51 inner face, ZERO overhangs, ZERO supports!):
  1. Shave off ONLY old Y=55..61 backwards bosses (leaving Y=51..55 4.0 mm wall & 12x12 mm windows untouched!).
  2. Optical nose rests flush at Y=55.0 mm (4.0 mm safely behind Y=51.0 ball corridor), guided by two low
     centering rails (Y=55..61, 13.4 mm inside gap, 2.6 mm thick, 21.6 mm long).
  3. Non-port ear (-16 mm): solid Ø11.0 mm standoff tower (Y=55.0..68.8) with Ø4.00 x 6.5 mm Ruthex M3 insert bore
     -> bolts straight through non-port ear with 1x M3x8 SHCS!
  4. Port-side ear (+16 mm): 100% OPEN JST-PH cable exit chute pointing toward Expansion Hub (ZERO blocking screw!).
  5. Side-offset M3 clamp boss (offset +11.0 mm beside port-side ear, inner edge at +7.8 mm = +0.3 mm slip clearance
     past the 15.0 mm wide ear; top at Y=71.8 mm flush with back of sensor ear; Ø4.00 x 6.5 mm Ruthex M3 insert)
     -> 1x M3x8 SHCS + printed clamp tab (or M4 flat washer) clamps port-side ear dead-flat with ZERO cable interference!

Outputs:
  - cad/3MF/v12/sprung_magazine_shroud_left.3mf          (pre-oriented FLAT on Z=0, Y=51 face down!)
  - cad/tmp/sprung_magazine_shroud_left_robot.stl        (world robot coords for live Fusion 360 swap!)
  - cad/3MF/v12/rev_sensor_clamp_tabs_4x.3mf             (4x 13x8x2.5 mm M3 clamp tabs, 2-min print!)
  - cad/3MF/v12/lip_color_sensor_flipped_adapter.3mf     (tiny bolt-on flipped mount for j_chute_part3 lipColor!)
"""
import os
import numpy as np
import trimesh
import manifold3d as m3d

REPO = "C:/Users/danu0/Downloads/26-27-BIOBUZZ"
SHROUD_3MF = f"{REPO}/cad/3MF/v12/sprung_magazine_shroud_left.3mf"
SHROUD_BACKUP = f"{REPO}/cad/tmp/sprung_magazine_shroud_left_orig.3mf"
OUT_ROBOT_STL = f"{REPO}/cad/tmp/sprung_magazine_shroud_left_robot.stl"
OUT_TABS_3MF = f"{REPO}/cad/3MF/v12/rev_sensor_clamp_tabs_4x.3mf"
OUT_LIP_ADAPTER_3MF = f"{REPO}/cad/3MF/v12/lip_color_sensor_flipped_adapter.3mf"

def to_m3d(tm: trimesh.Trimesh) -> m3d.Manifold:
    return m3d.Manifold(m3d.Mesh(
        vert_properties=np.asarray(tm.vertices, dtype=np.float32),
        tri_verts=np.asarray(tm.faces, dtype=np.uint32),
    ))

def to_tm(man: m3d.Manifold) -> trimesh.Trimesh:
    mm = man.to_mesh()
    tm = trimesh.Trimesh(vertices=np.asarray(mm.vert_properties, dtype=np.float64),
                         faces=np.asarray(mm.tri_verts, dtype=np.int64), process=False)
    tm.fix_normals()
    return tm

def box_xz_y(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def cyl_y(cx, cz, y0, y1, r, segs=48):
    # Manifold cylinder is along +Z -> rotate -90° around X so local +Z maps to +Y!
    c = m3d.Manifold.cylinder(y1 - y0, r, r, segs)
    c = c.rotate([-90.0, 0.0, 0.0]).translate([cx, y0, cz])
    return c

def build_sensor_cradle(cx, cz, orientation, y_wall=55.0):
    """
    Build additive cradle solids + subtractive Ruthex M3 insert holes for one flipped REV sensor.
    orientation:
      'vert_port_mZ' -> ears along Z (+16 top non-port, -16 bottom port), offset clamp boss in +X (+11.0 mm)
      'horiz_port_mX' -> ears along X (+16 front non-port, -16 rear port), offset clamp boss in +Z (+11.0 mm)
    """
    # Exact REV geometry heights from y_wall (optical lens face):
    y_guide_top = y_wall + 6.0    # 61.0 mm (guides protruding nose without touching sideways JST-PH plug)
    y_ear_bot   = y_wall + 13.8   # 68.8 mm (underside of 3.0 mm sensor mounting ear)
    y_ear_top   = y_wall + 16.8   # 71.8 mm (flush with BACK of sensor ear for zero-tilt clamp washer!)
    ins_r       = 2.00            # Ø4.00 mm Ruthex M3x5.7 heat-set insert bore
    ins_depth   = 6.5             # 6.5 mm deep blind bore

    adds = []
    subs = []

    if orientation == "vert_port_mZ":
        # Centering guide rails flanking optical case (real case X width 15.0 -> 15.6 gap -> rails at +-7.8..+-10.4, length 20.0)
        adds.append(box_xz_y(cx - 10.4, cx - 7.8, y_wall - 1.0, y_guide_top, cz - 10.0, cz + 10.0))
        adds.append(box_xz_y(cx + 7.8, cx + 10.4, y_wall - 1.0, y_guide_top, cz - 10.0, cz + 10.0))
        # Non-port ear standoff tower at TOP (cz + 16.0)
        ex, ez = cx, cz + 16.0
        adds.append(cyl_y(ex, ez, y_wall - 1.0, y_ear_bot, 5.4))
        subs.append(cyl_y(ex, ez, y_ear_bot - ins_depth, y_ear_bot + 1.0, ins_r))
        # Side-offset clamp boss beside BOTTOM port ear (cz - 16.0, offset +11.0 in +X -> inner wall at +7.8)
        bx, bz = cx + 11.0, cz - 16.0
        adds.append(box_xz_y(cx + 7.8, cx + 15.2, y_wall - 1.0, y_ear_top, bz - 4.8, bz + 4.8))
        subs.append(cyl_y(bx, bz, y_ear_top - ins_depth, y_ear_top + 1.0, ins_r))
    elif orientation == "horiz_port_mX":
        # Centering guide rails flanking optical case (real case Z width 15.0 -> 15.6 gap -> rails at +-7.8..+-10.4, length 20.0)
        adds.append(box_xz_y(cx - 10.0, cx + 10.0, y_wall - 1.0, y_guide_top, cz - 10.4, cz - 7.8))
        adds.append(box_xz_y(cx - 10.0, cx + 10.0, y_wall - 1.0, y_guide_top, cz + 7.8, cz + 10.4))
        # Non-port ear standoff tower at FRONT (cx + 16.0)
        ex, ez = cx + 16.0, cz
        adds.append(cyl_y(ex, ez, y_wall - 1.0, y_ear_bot, 5.4))
        subs.append(cyl_y(ex, ez, y_ear_bot - ins_depth, y_ear_bot + 1.0, ins_r))
        # Side-offset clamp boss beside REAR port ear (cx - 16.0, offset +11.0 in +Z -> inner wall at +7.8)
        bx, bz = cx - 16.0, cz + 11.0
        adds.append(box_xz_y(bx - 4.8, bx + 4.8, y_wall - 1.0, y_ear_top, cz + 7.8, cz + 15.2))
        subs.append(cyl_y(bx, bz, y_ear_top - ins_depth, y_ear_top + 1.0, ins_r))
    else:
        raise ValueError(orientation)

    return adds, subs

# ---------------------------------------------------------------------------
# 1. REDESIGN sprung_magazine_shroud_left.3mf (preserve original backup once!)
# ---------------------------------------------------------------------------
if not os.path.exists(SHROUD_BACKUP):
    import shutil
    shutil.copy2(SHROUD_3MF, SHROUD_BACKUP)

orig = trimesh.load(SHROUD_BACKUP, force="mesh")
shroud = to_m3d(orig)

# Shave off ONLY the 3 old Y=55..61 backwards sensor boss blocks (exact measured bounds + 0.5 mm safety)
old_bosses = [
    box_xz_y(-21.0,   1.5, 55.0, 62.0, 103.0, 152.5),  # throatColor old boss
    box_xz_y( 31.8,  81.0, 55.0, 62.0,  88.8, 111.0),  # ballCount1 old boss
    box_xz_y( 97.8, 147.0, 55.0, 62.0,  60.8,  83.0),  # ballCount2 old boss
]
for ob in old_bosses:
    shroud = shroud - ob

# Add the 3 new TRUE lens-inward zero-blocking REV sensor cradles!
sensors = [
    ("throatColor", -9.6, 127.1, "vert_port_mZ"),
    ("ballCount1",  55.8,  99.8, "horiz_port_mX"),
    ("ballCount2", 121.8,  71.8, "horiz_port_mX"),
]
for nm, cx, cz, ori in sensors:
    adds, subs = build_sensor_cradle(cx, cz, ori, y_wall=55.0)
    for a in adds:
        shroud = shroud + a
    for s in subs:
        shroud = shroud - s

# Independent review fix: D-flat each non-port standoff tower so no tower material is closer than 11.9 mm
# to its sensor centre along the ear axis (live B-Rep: towers grazed the REV case nose ends by 0.40-0.44 mm).
NOSE_CLR = 11.9
for nm, cx, cz, ori in sensors:
    if ori.startswith("vert"):   # non-port tower at cz + 16
        shroud = shroud - m3d.Manifold.cube([14.0, 15.5, NOSE_CLR - 4.0]).translate([cx - 7.0, 54.0, cz + 4.0])
    else:                        # non-port tower at cx + 16
        shroud = shroud - m3d.Manifold.cube([NOSE_CLR - 4.0, 15.5, 14.0]).translate([cx + 4.0, 54.0, cz - 7.0])

# Clean check in robot coords (for Fusion 360 live swap!)
tm_robot = to_tm(shroud)
assert tm_robot.is_watertight, "Shroud NOT watertight!"
assert len(tm_robot.split(only_watertight=False)) == 1, f"Shroud has {len(tm_robot.split(only_watertight=False))} lumps!"
tm_robot.export(OUT_ROBOT_STL)

# Pre-orient FLAT ON Z=0 (Y=51.0 inner wall flat on build plate -> +Y features grow straight UP in +Z -> ZERO SUPPORTS!)
# Rotation: +90° around X maps (x, y, z) -> (x, -z, y), so Y=51 becomes Z_min=51 -> translate Z by -51 -> Z=0 flat!
tm_print = tm_robot.copy()
R_flat = trimesh.transformations.rotation_matrix(np.radians(90.0), [1, 0, 0])
tm_print.apply_transform(R_flat)
# Wait: verify R_flat(+90° around X) on [0, 1, 0] -> [0, 0, +1]!
tm_print.apply_translation([-tm_print.bounds[0][0], -tm_print.bounds[0][1], -tm_print.bounds[0][2]])
assert tm_print.is_watertight
tm_print.export(SHROUD_3MF)
print(f"1) sprung_magazine_shroud_left.3mf: extents={tm_print.extents.round(2).tolist()} mm, "
      f"vol={tm_print.volume/1000:.2f} cm3 (~{tm_print.volume/1000*0.95:.0f}g PLA/PETG), watertight={tm_print.is_watertight}, lumps=1")

# ---------------------------------------------------------------------------
# 2. TINY 4x M3 CLAMP TABS (14 x 8 x 2.5 mm, Ø3.4 mm hole at 4.0 mm from one end -> 4.5 mm solid overlap onto sensor ear!)
# ---------------------------------------------------------------------------
tabs = []
for i in range(4):
    x0 = i * 18.0
    t = m3d.Manifold.cube([14.0, 8.0, 2.5]).translate([x0, 0.0, 0.0])
    h = m3d.Manifold.cylinder(4.0, 1.7, 1.7, 32).translate([x0 + 4.0, 4.0, -0.5])
    tabs.append(t - h)
tabs_man = tabs[0]
for t in tabs[1:]:
    tabs_man = tabs_man + t
tm_tabs = to_tm(tabs_man)
assert tm_tabs.is_watertight
tm_tabs.export(OUT_TABS_3MF)
print(f"2) rev_sensor_clamp_tabs_4x.3mf: extents={tm_tabs.extents.round(2).tolist()} mm, "
      f"vol={tm_tabs.volume/1000:.2f} cm3 (~{tm_tabs.volume/1000*1.1:.1f}g), watertight={tm_tabs.is_watertight}")

# ---------------------------------------------------------------------------
# 3. TINY BOLT-ON FLIPPED ADAPTER FOR j_chute_part3's ALREADY-MOUNTED lipColor SENSOR!
#    Bolts straight onto j_chute_part3's existing 2x M3 inserts (32.0 mm apart) using 2x counterbored M3x8 SHCS,
#    so you NEVER have to unbolt or reprint j_chute_part3!
#    Local coords (flat on Z=0): base plate 44 x 28 x 4.0 mm (Z=0..4), central 12x12 mm window,
#    2x counterbored M3 mounting holes at X=+-16, Y=0 (for j_chute_part3's inserts; wait: shift non-port tower
#    on TOP of X=+16? NO! Use 1x M3x20 straight through sensor non-port ear + adapter + j_chute insert at X=+16,
#    1x counterbored M3x8 through adapter into j_chute insert at X=-16 (flush under the open JST-PH cable chute!),
#    and our side-offset M3 clamp boss at (X=-16, Y=+11.0) with Ø4.00 Ruthex M3 insert!)
# ---------------------------------------------------------------------------
# Base plate: X=[-22, +22], Y=[-11, +16], Z=[0, 4.0]
ad = m3d.Manifold.cube([44.0, 27.0, 4.0]).translate([-22.0, -11.0, 0.0])
# 12x12 mm optical peephole straight through center (X=[-6,6], Y=[-6,6])
ad = ad - m3d.Manifold.cube([12.0, 12.0, 6.0]).translate([-6.0, -6.0, -1.0])
# Centering guide rails for 15.0 mm optical case (Z=4..10, Y=[-10.4..-7.8] & [+7.8..+10.4], X=[-10.0..+10.0])
ad = ad + m3d.Manifold.cube([20.0, 2.6, 6.0]).translate([-10.0, -10.4, 4.0])
ad = ad + m3d.Manifold.cube([20.0, 2.6, 6.0]).translate([-10.0,   7.8, 4.0])
# Non-port standoff tower at X=+16, Y=0 (Z=4.0..17.8 = 13.8 mm tall): 1x M3x22/25 goes straight through sensor ear -> tower -> j_chute insert!
ad = ad + m3d.Manifold.cylinder(13.8, 5.2, 5.2, 48).translate([16.0, 0.0, 4.0])
ad = ad - m3d.Manifold.cylinder(20.0, 1.7, 1.7, 32).translate([16.0, 0.0, -1.0])  # Ø3.4 thru-hole
# Port-side mounting hole at X=-16, Y=0 (flush counterbore in the 4 mm base plate for 1x M3x6/8 BH into j_chute insert, ZERO obstruction to JST-PH!)
ad = ad - m3d.Manifold.cylinder(6.0, 1.7, 1.7, 32).translate([-16.0, 0.0, -1.0])
ad = ad - m3d.Manifold.cylinder(3.0, 3.3, 3.3, 32).translate([-16.0, 0.0, 1.8])   # Ø6.6 counterbore so M3 BH head sits flush!
# Side-offset M3 clamp boss at (X=-16, Y=+11.0, Z=4.0..20.8 = 16.8 mm tall, inner edge Y=+7.8) with Ø4.00 Ruthex M3 insert!
ad = ad + m3d.Manifold.cube([9.6, 7.6, 16.8]).translate([-20.8, 7.8, 4.0])
ad = ad - m3d.Manifold.cylinder(7.5, 2.0, 2.0, 32).translate([-16.0, 11.0, 14.3])

# Independent review fixes: (a) 11.9 mm D-flat on the non-port tower (0.23 mm REV-nose graze);
# (b) R26 clearance arc about the intake front-roller axis at rest (robot X 198.94, Z 76.5 -> local X 32.64, Y 33.0):
#     the square top-front corner sat 3.5 mm inside TPU wheel 5 (36.6 mm3 live B-Rep overlap).
ad = ad - m3d.Manifold.cube([11.9 - 4.0, 14.0, 15.0]).translate([4.0, -7.0, 4.0])
ad = ad - m3d.Manifold.cylinder(30.0, 26.0, 26.0, 160).translate([198.94 - 166.3, 76.5 - 43.5, -2.0])

tm_ad = to_tm(ad)
assert tm_ad.is_watertight and len(tm_ad.split(only_watertight=False)) == 1
tm_ad.export(OUT_LIP_ADAPTER_3MF)
print(f"3) lip_color_sensor_flipped_adapter.3mf: extents={tm_ad.extents.round(2).tolist()} mm, "
      f"vol={tm_ad.volume/1000:.2f} cm3 (~{tm_ad.volume/1000*1.1:.1f}g), watertight={tm_ad.is_watertight}, lumps=1")
