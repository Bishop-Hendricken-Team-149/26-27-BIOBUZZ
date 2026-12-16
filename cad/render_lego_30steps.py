"""
Render 30 DEDICATED, GRANULAR LEGO-style step images directly from live Fusion 360
(HIVE QUEEN v111426zf v7) into docs/assembly_images/lego_steps/raw_step_01..30.png,
AND project EVERY step's exact 3D fastener/insert/nylock/sleeve coordinates via
vp.modelToViewSpace() into step_coords.json with 0.0-pixel accuracy!

Run via:
  python cad/fusion_cli.py run-file cad/render_lego_30steps.py --timeout 300

Does NOT modify geometry or save the document; restores 100% of original visibility & camera.
"""
import json
import math
import os
import adsk.core as core
import adsk.fusion as fusion

OUT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/docs/assembly_images/lego_steps"
os.makedirs(OUT, exist_ok=True)
vp = app.activeViewport
design = fusion.Design.cast(app.activeProduct)
root = design.rootComponent

W, H = vp.width, vp.height


def P(x, y, z):
    return core.Point3D.create(x / 10.0, y / 10.0, z / 10.0)


# ---------------------------------------------------------------------------
# 1. Exact granular 30-step mapping for ALL 250 visible CAD items
# ---------------------------------------------------------------------------
def step_for_remediation_body(n: str) -> int:
    if n.startswith("staged_"):
        return 99
    # Step 3: ORDER TRAP #1 — J-Chute front hangers (part4)
    if n in ("j_chute_part4_front_hanger_left", "j_chute_part4_front_hanger_right"):
        return 3
    # Step 4: Drive motor quad blocks (with M1-M4)
    if n.startswith("drive_motor_quad_block_"):
        return 4
    # Step 5: Drive REX axles + axle bearings (with mecanum wheels)
    if n.startswith(("drivetrain_rex_wheel_axle_", "drivetrain_axle_bearing_")):
        return 5
    # Step 6: ORDER TRAP #2 — REV Hub plates
    if n in ("rev_control_hub_mount_plate_right", "rev_expansion_hub_mount_plate_left"):
        return 6
    # Step 7: Pinpoint plate (with Pinpoint, 4-Bar Pods & Battery)
    if n == "pinpoint_v2_mount_plate":
        return 7
    # Step 8: Intake bearing/stop plates & pivot bearings
    if n.startswith(("intake_upright_bearing_and_stop_plate_", "intake_upright_pivot_bearing_")):
        return 8
    # Step 9: 4x Intake hard-stop pins/sleeves
    if n.startswith(("intake_upper_hard_stop_pin_", "intake_lower_hard_stop_pin_")):
        return 9
    # Step 10: M7 clamp saddle + upper pivot stub shafts + stage-1 20T pulleys & belt
    if n in ("m7_intake_motor_clamp_saddle_left", "intake_stage1_m7_pulley_20t",
             "intake_stage1_pivot_pulley_20t", "intake_stage1_htd5m_215mm_belt") or n.startswith("intake_upper_pivot_stub_shaft_"):
        return 10
    # Step 11: Floating swing arms, 5x TPU wheels, floating shaft, stage-2 pulleys & belt
    if n.startswith(("floating_intake_swing_arm_", "floating_spoked_compliant_wheel_",
                     "intake_arm_", "intake_stage2_")) or n == "intake_floating_front_rex_shaft":
        return 11
    # Step 12: Funnel wings, S1 guard cage, G407 front blocker gate
    if n.startswith(("asymmetrical_funnel_wing_", "g407_")) or n == "s1_servo_guard_cage":
        return 12
    # Step 13: S3 indexer servo bracket
    if n == "s3_indexer_servo_bracket":
        return 13
    # Step 14: J-chute parts 1/2/3 + 3-prong indexer gate & shaft
    if n.startswith(("j_chute_part1", "j_chute_part2", "j_chute_part3", "indexer_")):
        return 14
    # Step 15: Translucent magazine shrouds + gecko1 fixed spring pin sleeve
    if n.startswith("sprung_magazine_shroud_") or n == "gecko1_spring_fixed_pin":
        return 15
    # Step 16: M8 clamp saddle + outboard double-shear plate
    if n in ("m8_magazine_motor_clamp_saddle_right", "magazine_outboard_double_shear_plate_right"):
        return 16
    # Step 17: Gecko-1/2 swing arms, shafts, bearings, pulleys, belts & springs
    if n.startswith(("gecko1_", "gecko2_", "magazine_")):
        return 17
    # Step 18: Laser-cut cast acrylic turret deck
    if n == "cnc_turret_mounting_deck_plate_clean":
        return 18
    # Step 19: Foot brackets, acrylic shooter side plates, M5/M6 saddles
    if n.startswith(("turret_side_plate_foot_bracket_", "turret_side_plate_left_clean",
                     "turret_side_plate_right_clean", "turret_flywheel_motor_saddle_")):
        return 19
    # Step 20: Main flywheel shaft, inner/outer spacers, bearings, M5 20T pulleys & 260mm belt
    if n in (
        "shooter_main_rex_shaft", "shooter_main_shaft_inner_spacer_left", "shooter_main_shaft_inner_spacer_right",
        "shooter_main_shaft_outer_spacer_left_a", "shooter_main_shaft_outer_spacer_right",
        "shooter_side_plate_bearing_main_left", "shooter_side_plate_bearing_main_right",
        "shooter_left_m5_pulley_20t", "shooter_left_front_wheel_pulley_20t", "shooter_left_htd5m_260mm_belt",
    ):
        return 20
    # Step 21: Counter-wheel swing arms, counter shaft, 32T/16T overdrive belt, return springs & 12mm pins
    if n in (
        "shooter_counter_rex_shaft", "shooter_counter_shaft_inner_spacer_left", "shooter_counter_shaft_inner_spacer_right",
        "shooter_counter_shaft_outer_spacer_right", "shooter_m6_stub_shaft_coupler",
        "shooter_right_m6_pulley_32t", "shooter_right_counter_pulley_16t", "shooter_right_htd5m_245mm_belt",
    ) or n.startswith((
        "shooter_coaxial_pivot_stub_", "shooter_side_plate_bearing_pivot_",
        "shooter_swing_arm_", "shooter_coaxial_swing_arm_",
        "shooter_spring_", "shooter_return_extension_spring_",
    )):
        return 21
    # Step 22: Outer acrylic double-shear plates, standoff tubes & DS bearings
    if n.startswith(("turret_outboard_double_shear_plate_", "turret_ds_standoff_tube_", "shooter_ds_")):
        return 22
    # Step 23: S6 servo cradle, hood hinge stubs/bearings & PETG-CF ribbed hood
    if n in ("turret_servo_cradle_s6_hood", "variable_pitch_exit_hood_full") or n.startswith((
        "hood_hinge_stub_shaft_", "shooter_side_plate_bearing_hood_hinge_"
    )):
        return 23
    # Step 25: HuskyLens mount block
    if n == "dfrobot_huskylens_mount_block":
        return 25
    # Step 26: Main power switch housing & R603.B guard cage
    if n in ("rev_main_power_switch_housing", "main_power_switch_impact_guard_cage"):
        return 26
    # Step 27: G409 sloped deck shed shields
    if n.startswith("g409_sloped_deck_shed_shield_"):
        return 27
    # Step 30: Alliance 149 sign slide rails, bolt spacers & Red 149 plates
    if n.startswith(("robot_sign_", "sign_rail_bolt_spacer_")):
        return 30
    return -1


def step_for_cots_occ(n: str) -> int:
    # Step 1: Left & right 17-hole rails + rear (:1) & mid (:3) 10-hole crossbars
    if n.startswith("gobilda_1120_17hole_") or n in ("gobilda_1120_10hole_rear:1", "gobilda_1120_10hole_rear:3"):
        return 1
    # Step 2: 4x vertical 5-hole towers + 4x 1202 quad blocks
    if n.startswith(("gobilda_1120_5hole_tower_", "tower_base_mount_")):
        return 2
    # Step 4: 4x 312 RPM drive motors + 4x motor-side miters (:2,:4,:6,:8) + 4x 1613 thrust bearings
    if n.startswith(("gobilda_5203_motor_m1_", "gobilda_5203_motor_m2_", "gobilda_5203_motor_m3_",
                     "gobilda_5203_motor_m4_", "gobilda_1613_thrust_bearing_")) or n in (
        "gobilda_2315_miter_gear_30t:2", "gobilda_2315_miter_gear_30t:4",
        "gobilda_2315_miter_gear_30t:6", "gobilda_2315_miter_gear_30t:8",
    ):
        return 4
    # Step 5: 4x wheel-side miters (:1,:3,:5,:7) + 4x 96 mm mecanum wheels
    if n.startswith("gobilda_mecanum_96mm_") or n in (
        "gobilda_2315_miter_gear_30t:1", "gobilda_2315_miter_gear_30t:3",
        "gobilda_2315_miter_gear_30t:5", "gobilda_2315_miter_gear_30t:7",
    ):
        return 5
    # Step 6: REV Control Hub + Expansion Hub
    if n.startswith(("official_rev_control_hub_", "official_rev_expansion_hub_")):
        return 6
    # Step 7: Pinpoint v2 + BOTH real 3110-0001-0002 4-Bar Odometry Pods + 1209 battery mount + 12V battery
    if n.startswith(("official_gobilda_pinpoint_", "gobilda_4bar_odometry_pod_",
                     "gobilda_nested_battery_mount_", "gobilda_12v_nimh_nested_battery_")):
        return 7
    # Step 8: 2x intake uprights
    if n.startswith("gobilda_1120_4hole_intake_upright_"):
        return 8
    # Step 10: M7 intake motor
    if n.startswith("gobilda_5203_motor_m7_"):
        return 10
    # Step 12: S1 servo + coupler
    if n.startswith(("servo_s1_", "gobilda_servo_rex_coupler_s1")):
        return 12
    # Step 13: S3 servo + coupler + upper rear crossbar (:2 at Z=192)
    if n.startswith(("servo_s3_", "gobilda_servo_rex_coupler_s3")) or n == "gobilda_1120_10hole_rear:2":
        return 13
    # Step 14: lipColor V3 sensor (bolted onto J-chute part3)
    if n.startswith("rev_color_sensor_v3_lip"):
        return 14
    # Step 16: M8 magazine motor
    if n.startswith("gobilda_5203_motor_m8_"):
        return 16
    # Step 17: Gecko wheels 1 & 2
    if n.startswith("gobilda_gecko_wheel_"):
        return 17
    # Step 18: Under-deck 3125 servo power injector
    if n.startswith("gobilda_servo_power_injector_"):
        return 18
    # Step 19: M5 & M6 shooter motors
    if n.startswith(("gobilda_5203_motor_m5_", "gobilda_5203_motor_m6_")):
        return 19
    # Step 20: Main flywheel 96 mm Rhino wheel + 2x 1313 hubs + 4x steel flywheel plates
    if n.startswith(("gobilda_rhino_wheel_", "gobilda_1313_flywheel_hub_", "gobilda_flywheel_plate_")):
        return 20
    # Step 21: 72 mm counter wheel
    if n.startswith("gobilda_counter_wheel_"):
        return 21
    # Step 23: S6 hood servo + coupler
    if n.startswith(("servo_s6_", "gobilda_servo_rex_coupler_s6")):
        return 23
    # Step 24: throatColor V3 + ballCount1/2 distance sensors
    if n.startswith(("rev_color_sensor_v3_throat", "rev_2m_distance_sensor_")):
        return 24
    # Step 25: DFRobot HuskyLens
    if n.startswith("dfrobot_huskylens_"):
        return 25
    # Step 26: REV main power switch
    if n.startswith("rev_main_power_switch_"):
        return 26
    return -1


# ---------------------------------------------------------------------------
# 2. Collect all 250 visible items & verify 0 unassigned
# ---------------------------------------------------------------------------
rem_occ = root.occurrences.itemByName("HIVE_QUEEN_v12_Remediation:1")
items = []
orig_state = []
unassigned = []

for i in range(rem_occ.bRepBodies.count):
    b = rem_occ.bRepBodies.item(i)
    if not b.isLightBulbOn:
        continue
    orig_state.append((b, True))
    st = step_for_remediation_body(b.name)
    if st < 0:
        unassigned.append(f"BODY:{b.name}")
    else:
        items.append((st, "body", b, b.name))

CONTAINERS = {
    "robot_base_core:1",
    "strafer_chassis_stage:1",
    "gatekeeper_intake_stage:1",
    "sprung_magazine_stage:1",
    "turret_launcher_assembly:1",
}

def collect_cots(occ):
    if not occ.isLightBulbOn or occ.name == "HIVE_QUEEN_v12_Remediation:1":
        return
    if occ.name in CONTAINERS:
        for i in range(occ.childOccurrences.count):
            collect_cots(occ.childOccurrences.item(i))
        return
    orig_state.append((occ, True))
    st = step_for_cots_occ(occ.name)
    if st < 0:
        unassigned.append(f"OCC:{occ.name}")
    else:
        items.append((st, "occ", occ, occ.name))

for i in range(root.occurrences.count):
    collect_cots(root.occurrences.item(i))

if unassigned:
    raise RuntimeError(f"Unassigned visible CAD items ({len(unassigned)}): {unassigned}")
print(f"Mapped {len(items)} visible CAD items across 30 granular steps (0 unassigned).")


def set_step(step_num: int):
    for st, kind, obj, label in items:
        want = (st <= step_num)
        if obj.isLightBulbOn != want:
            obj.isLightBulbOn = want
    adsk.doEvents()


# ---------------------------------------------------------------------------
# 3. Exact camera + 3D fastener/insert/nylock callout specs for ALL 30 STEPS!
# Each callout: (kind, label, (x,y,z)_mm, (dx,dy,dz)_approach_mm)
#   kind in: "m4_shcs" (blue), "m4_bh" (purple), "m3_shcs" (green),
#            "insert" (gold/red brass Ruthex), "sleeve" (amber printed sleeve/spacer),
#            "nut" (red captive sq nut / nylock), "belt" (orange belt loop), "warn" (red)
# ---------------------------------------------------------------------------
STEP_SPECS = {
    1: ((0.95, -0.82, 0.65), (-20, 0, 48), 540, [
        ("m4_shcs", "4x M4x16 + Nylock", (-192, 132, 48), (0, 38, 0)),
        ("m4_shcs", "4x M4x16 + Nylock", (-192, -132, 48), (0, -38, 0)),
        ("m4_shcs", "4x M4x16 + Nylock", (-24, 132, 48), (0, 38, 0)),
        ("m4_shcs", "4x M4x16 + Nylock", (-24, -132, 48), (0, -38, 0)),
    ]),
    2: ((0.95, -0.82, 0.56), (-60, 0, 120), 540, [
        ("m4_shcs", "4x M4x16 (1202 Quad Block)", (-12, -156, 72), (0, -35, 30)),
        ("m4_shcs", "4x M4x12 (Tower Walls)", (-12, -156, 98), (35, -35, 0)),
        ("m4_shcs", "Rear Towers (Same 1202 Mount)", (-144, -156, 86), (-35, -35, 18)),
        ("m4_shcs", "Left Front & Rear Towers", (-12, 156, 110), (0, 40, 22)),
    ]),
    3: ((0.72, -0.78, 0.55), (145, 0, 48), 350, [
        ("m4_shcs", "4x M4x16 + Nylock to Rail", (160, -132, 44), (0, 38, 12)),
        ("m4_shcs", "4x M4x16 + Nylock to Rail", (160, 132, 44), (0, -38, 12)),
        ("warn", "ZERO Inserts in part4! (3x 3.4mm clear)", (160, -93, 22), (25, 25, 36)),
    ]),
    4: ((0.88, -0.82, 0.58), (0, 0, 52), 540, [
        ("m4_bh", "4x M4x10 BH (M3 Face)", (142, -156, 48), (0, -38, 22)),
        ("m4_bh", "4x M4x10 BH (M4 Face)", (-118, -156, 48), (0, -38, 22)),
        ("sleeve", "1613 Thrust Bearing + Inner Miter", (154, -156, 48), (28, -32, 30)),
        ("m4_bh", "Left M1/M2 Motors + Miters", (142, 156, 48), (0, 38, 22)),
    ]),
    5: ((0.96, -0.84, 0.54), (10, 0, 52), 560, [
        ("sleeve", "REX Axle + 2x Bearings + Outer Miter", (168, -180, 48), (0, -45, 20)),
        ("m4_shcs", "4x M4x14 Hub -> Mecanum Wheel", (168, -205, 48), (30, -35, 16)),
        ("warn", "X-Pattern Rollers from TOP!", (-144, -205, 48), (-28, -35, 24)),
    ]),
    6: ((-0.88, -0.82, 0.55), (-55, 0, 135), 480, [
        ("m3_shcs", "4x M3x20 + M3 Nylock (Ctrl Hub)", (-48, -115, 130), (0, 42, 24)),
        ("m4_bh", "4x M4x10 BH from Inside Towers", (-40, -156, 140), (0, -38, 12)),
        ("nut", "2x Captive 2.8mm M4 Sq Nuts!", (-12, 130, 112), (24, -40, -18)),
        ("insert", "2x Top-Tab M4 Inserts (Z=208)", (-12, 130, 208), (24, -36, 20)),
    ]),
    7: ((0.52, 0.36, -0.82), (-150, 20, 40), 340, [
        ("m4_shcs", "Pod X: 4x M4x6 (Rear Crossbar Front)", (-162, 84, 48), (40, 16, -24)),
        ("m4_shcs", "Pod Y: 4x M4x6 INSIDE Open Crossbar!", (-192, -12, 48), (-26, -34, -26)),
        ("m4_shcs", "Pinpoint: 3x M4x12 + 2x M4x20 + 2x BH", (-10, -76, 75), (35, -30, -28)),
        ("m4_shcs", "1209 Battery Mount: 4x M4x12", (-192, 12, 75), (-32, 34, 24)),
    ]),
    8: ((0.95, -0.78, 0.50), (145, 0, 125), 410, [
        ("m4_shcs", "4x M4x16 into 1202 Upright Block", (156, -156, 78), (28, -32, -14)),
        ("sleeve", "Printed 10mm Head Spacer + M4x75!", (172, -184, 136), (18, -42, 18)),
        ("m4_shcs", "Left Stop Plate: 2x M4x16 + Nylock", (156, 156, 136), (18, 42, 18)),
    ]),
    9: ((0.95, -0.76, 0.45), (145, 0, 118), 380, [
        ("sleeve", "R-Upper 24mm Sleeve + 90mm M4 Rod!", (140, -110, 136), (-18, -38, 28)),
        ("sleeve", "R-Lower 75mm Sleeve + 90mm M4 Rod!", (164, -140, 104), (32, -38, -14)),
        ("sleeve", "L-Upper 24mm + L-Lower 32mm (M4x40)", (152, 110, 120), (20, 42, 22)),
    ]),
    10: ((0.86, 0.84, 0.50), (105, 110, 115), 340, [
        ("m4_shcs", "2x M4x30 + METAL Washers + Nylock (-X Heads!)", (82, 135, 115), (-38, 28, 20)),
        ("m4_bh", "4x M4x10 BH (M7 Face) + 20T Pulleys", (112, 148, 128), (28, 36, 22)),
        ("belt", "Stage-1 Belt: 270-5M-09 (20T -> 20T)", (130, 100, 126), (25, -35, 28)),
    ]),
    11: ((0.96, 0.72, 0.48), (195, 0, 95), 420, [
        ("sleeve", "5x TPU 95A Spoked Compliant Wheels", (220, 0, 95), (35, 0, 32)),
        ("belt", "Stage-2 Belt: 258-3M-06 (32T -> 32T)", (190, 92, 110), (15, 42, 24)),
        ("m3_shcs", "2x M3x6 Set Screws per Pulley", (156, 92, 136), (-18, 38, 30)),
    ]),
    12: ((0.96, 0.74, 0.48), (175, 0, 130), 430, [
        ("m4_shcs", "4x M4x16 + Nylock (Left Funnel Wing)", (185, 130, 105), (32, 36, -10)),
        ("m4_shcs", "4x M4x14 (S1 Guard Cage) + 4x M3x12 (S1)", (156, 178, 165), (14, 42, 26)),
        ("m4_shcs", "4x M4x16 + Nylock (Right Funnel Wing)", (185, -130, 105), (32, -36, -10)),
        ("sleeve", "G407 Front Blocker Gate + 4001 Coupler", (180, 0, 145), (36, 0, 32)),
    ]),
    13: ((-0.88, 0.78, 0.56), (-95, 20, 135), 460, [
        ("m4_shcs", "8x M4x16 (Upper Rear Crossbar Z=192)", (-144, 132, 192), (-25, 38, 22)),
        ("m4_shcs", "4x M4x16 + Nylock (S3 Bracket)", (-78, 72, 92), (32, 38, 16)),
        ("m3_shcs", "4x M3x12 (S3 Servo + 4001 Coupler)", (-80, 50, 92), (30, -34, 26)),
    ]),
    14: ((0.90, 0.78, 0.62), (35, 0, 105), 480, [
        ("m3_shcs", "6x M3x12 TOP-DOWN -> part3 6x M3 Inserts!", (160, 93, 25), (26, 38, 36)),
        ("m3_shcs", "8x M3x12 (Seam A & Seam B Splices)", (35, 58, 72), (16, 40, 30)),
        ("m4_bh", "2x M4x10 BH (part1 Rear Collar -> Crossbar)", (-118, 0, 192), (-28, 25, 28)),
        ("m3_shcs", "2x M3x8 (lipColor V3 on part3 Pad)", (165, 68, 44), (30, -28, 32)),
    ]),
    15: ((0.88, -0.82, 0.50), (0, 0, 145), 460, [
        ("m3_shcs", "4x M3x12 into Shroud Foot M3 Inserts", (10, -72, 72), (24, -40, -18)),
        ("sleeve", "M3x25 + M3 Washer + 18mm Sleeve!", (145, -75, 82), (30, -36, 18)),
        ("insert", "8.0 mm Blind M3 Insert in Right Shroud", (145, -61, 82), (34, -22, 42)),
    ]),
    16: ((0.85, -0.86, 0.45), (90, -110, 115), 340, [
        ("m4_shcs", "2x M4x30 + METAL Washers + Nylock (M8 Clamp)", (104, -145, 92), (24, -38, -22)),
        ("m4_bh", "4x M4x10 BH (M8 Face -> Double-Shear Plate)", (104, -115, 115), (28, -36, 26)),
        ("m4_shcs", "4x M4x16 + Nylock (Double-Shear Plate)", (84, -132, 80), (-30, -36, -16)),
    ]),
    17: ((0.86, -0.84, 0.46), (10, -65, 140), 340, [
        ("belt", "Belt 1: 290-5M-09 (M8 -> Gecko-1)", (75, -80, 118), (34, -30, -14)),
        ("belt", "Belt 2 & 3: 288-3M & 294-3M (J2 -> Gecko-2)", (5, -80, 152), (-24, -38, 22)),
        ("sleeve", "Ext. Spring (Gecko-1) + Torsion Spring (Gecko-2)", (35, -72, 168), (22, -34, 34)),
    ]),
    18: ((0.90, -0.80, 0.65), (-45, 0, 215), 480, [
        ("m4_shcs", "4x M4x10 -> 4x TAPPED Deck Holes (3125 Inj.)", (-10, 98, 205), (26, 36, -24)),
        ("m4_shcs", "8x M4x16 + Printed Washers + Nylocks (4 Towers)", (-12, -156, 222), (30, -36, 24)),
        ("warn", "NO Loctite/Oil on Cast Acrylic! Soapy water tap ONLY!", (-80, 0, 222), (-28, -34, 34)),
    ]),
    19: ((0.90, -0.82, 0.52), (-25, 0, 290), 420, [
        ("m4_shcs", "4x M4x30 + METAL Washers + Nylocks (M5/M6 Clamps)", (-50, -125, 275), (-26, -38, 20)),
        ("m4_shcs", "5x M4x25 + Printed Washers (Saddles -> Deck)", (-50, -110, 222), (18, -38, -26)),
        ("m3_shcs", "6x M3x12 + Washers (Foot Brackets -> Side Plates)", (0, -78, 232), (36, -34, -14)),
    ]),
    20: ((0.90, 0.80, 0.46), (0, 20, 325), 350, [
        ("belt", "M5 Flywheel Belt: 260-5M-09 (20T -> 20T)", (-15, 86, 305), (-22, 42, 16)),
        ("sleeve", "2x 1313 Hubs + 4x Steel Plates + 96mm Rhino Wheel", (32, 0, 324), (36, 12, 34)),
        ("m3_shcs", "2x M3x6 Set Screws per 20T Pulley", (32, 86, 324), (28, 38, 24)),
    ]),
    21: ((0.88, -0.84, 0.46), (-20, -40, 325), 340, [
        ("belt", "2.0x Overdrive Belt: 245-5M-09 (32T -> 16T PETG-CF)", (-35, -86, 305), (-26, -40, 14)),
        ("sleeve", "2x M4x25 + Washers + 12mm Printed Sleeve + Nylock!", (-76, -74, 300), (-36, -30, 30)),
        ("sleeve", "72mm Counter Wheel + Return Extension Springs", (-25, -45, 360), (26, -34, 34)),
    ]),
    22: ((0.88, -0.84, 0.44), (-15, -60, 315), 350, [
        ("m4_bh", "2x M4x50 BH Right (Heads INBOARD!) + Tubes + Nylock", (48, -88, 315), (34, -34, 24)),
        ("m4_bh", "2x M4x45 BH Left (Heads INBOARD!) + Tubes + Nylock", (48, 86, 315), (32, 36, 24)),
        ("warn", "Printed M4 Washers on ALL Acrylic Faces — Snug Only!", (-60, -90, 315), (-32, -38, -20)),
    ]),
    23: ((-0.82, -0.84, 0.46), (-95, -20, 370), 340, [
        ("m3_shcs", "4x M3x12 + Washers (S6 Cradle -> Right Side Plate)", (-115, -80, 375), (-28, -38, -16)),
        ("m3_shcs", "4x M3x12 (S6 Servo + 4001 Coupler)", (-115, -72, 382), (-24, -40, 26)),
        ("sleeve", "PETG-CF Ribbed Hood (Slip-Fit on REX Stub!)", (-85, 0, 410), (34, -24, 28)),
    ]),
    24: ((0.86, 0.86, 0.42), (65, 65, 100), 310, [
        ("m3_shcs", "2x M3x12 (throatColor V3 — High)", (-10, 72, 127), (-28, 38, 22)),
        ("m3_shcs", "2x M3x12 (ballCount1 2m Dist — Mid)", (56, 72, 100), (18, 40, 26)),
        ("m3_shcs", "2x M3x12 (ballCount2 2m Dist — Low)", (122, 72, 72), (32, 38, -14)),
    ]),
    25: ((0.92, -0.78, 0.44), (60, -85, 340), 280, [
        ("m3_shcs", "2x M3x12 (Mount Block -> Right Side Plate)", (58, -74, 340), (-26, -34, 28)),
        ("m3_shcs", "2x M3x12 (DFRobot HuskyLens -> Mount Block)", (68, -88, 344), (34, -34, 16)),
    ]),
    26: ((-0.88, 0.82, 0.56), (-115, 138, 244), 270, [
        ("m3_shcs", "3x M3x12 (Switch Housing -> Acrylic Deck)", (-114, 138, 222), (-24, 36, -24)),
        ("m3_shcs", "2x M3x12 (REV Switch Plate -> Housing Inserts)", (-114, 146, 250), (-18, 38, 26)),
        ("m4_shcs", "4x M4x14 + Printed Washers (R603.B Guard Cage)", (-114, 120, 228), (34, -30, 24)),
    ]),
    27: ((-0.90, -0.78, 0.60), (-75, 0, 248), 440, [
        ("m3_shcs", "3x M3x12 + Washers UP Through Deck (Right Shield)", (-90, -135, 224), (-16, -40, 30)),
        ("m3_shcs", "3x M3x12 + Washers UP Through Deck (Left Shield)", (-90, 135, 224), (-16, 40, 30)),
    ]),
    28: ((0.96, -0.84, 0.56), (0, 0, 200), 660, [
        ("warn", "CH I2C: Bus1=Pinpoint, Bus2=Husky, Bus3=throatColor", (-48, -115, 130), (-36, -40, -18)),
        ("warn", "EH I2C: Bus0=lipColor, Bus1=Dist1, Bus2=Dist2 (0 Clashes!)", (-48, 115, 130), (-36, 40, 18)),
        ("sleeve", "3125 Injector Powers S1, S3 & S6 at 6V!", (-10, 98, 205), (36, 36, 30)),
    ]),
    29: ((0.96, -0.84, 0.50), (0, 0, 220), 660, [
        ("warn", "S6 Hood Stow = 24 deg (R102 < 457 mm!)", (-85, 0, 415), (-32, -32, 24)),
        ("warn", "S1 Blocker Gate: Zero BEFORE Tightening 4001!", (170, 175, 168), (36, 36, 22)),
        ("warn", "S3 Indexer Gate: Center 3 Prongs in Chute Slits!", (-80, 50, 92), (-36, 36, -24)),
    ]),
    30: ((0.94, 0.84, 0.50), (-15, 140, 165), 450, [
        ("m4_shcs", "2x M4x60 -> 45.5mm Spacers -> Top-Tab M4 Inserts", (-12, 184, 208), (22, 42, 22)),
        ("sleeve", "2x M4x60 + 3x PRINTED WASHERS -> Step 6 Sq Nuts!", (-12, 184, 112), (24, 44, -22)),
        ("m4_shcs", "Right Rails: 4x M4x16 + Nylock; Slide Red/Blue 149!", (-12, -180, 160), (-32, -40, 24)),
    ]),
}


def project_pt(pt_mm):
    p2 = vp.modelToViewSpace(P(*pt_mm))
    return [round(float(p2.x), 1), round(float(p2.y), 1)]


orig_cam = vp.camera
coords_out = {"width": W, "height": H, "steps": {}}

try:
    for step_num in range(1, 31):
        set_step(step_num)
        dir_vec, target, ext_mm, callouts = STEP_SPECS[step_num]
        dx, dy, dz = dir_vec
        L = math.sqrt(dx * dx + dy * dy + dz * dz)
        ux, uy, uz = dx / L, dy / L, dz / L
        tx, ty, tz = target

        cam = vp.camera
        cam.isSmoothTransition = False
        cam.cameraType = core.CameraTypes.OrthographicCameraType
        cam.target = P(tx, ty, tz)
        cam.eye = P(tx + 1500.0 * ux, ty + 1500.0 * uy, tz + 1500.0 * uz)
        cam.upVector = core.Vector3D.create(0, 0, 1)
        cam.isFitView = False
        cam.viewExtents = ext_mm / 10.0
        vp.camera = cam
        vp.refresh()
        adsk.doEvents()

        # Save at exact vp.width x vp.height so vp.modelToViewSpace matches pixel-for-pixel!
        out_png = f"{OUT}/raw_step_{step_num:02d}.png"
        vp.saveAsImageFile(out_png, W, H)
        adsk.doEvents()
        ok = vp.saveAsImageFile(out_png, W, H)

        proj_list = []
        for kind, lbl, pt3, dvec in callouts:
            p_tip = project_pt(pt3)
            p_tail = project_pt((pt3[0] + dvec[0], pt3[1] + dvec[1], pt3[2] + dvec[2]))
            proj_list.append({
                "kind": kind,
                "label": lbl,
                "tip": p_tip,
                "tail": p_tail,
            })
        coords_out["steps"][str(step_num)] = proj_list
        print(f"  STEP {step_num:02d}: ok={ok} ext={ext_mm}mm callouts={len(proj_list)}")

    with open(f"{OUT}/step_coords.json", "w", encoding="utf-8") as f:
        json.dump(coords_out, f, indent=2)
    print(f"ALL 30 GRANULAR STEP RENDERS + EXACT 3D->2D COORDS SAVED ({W}x{H})!")
finally:
    for obj, was_on in orig_state:
        try:
            obj.isLightBulbOn = was_on
        except Exception:
            pass
    try:
        vp.camera = orig_cam
        vp.refresh()
        adsk.doEvents()
    except Exception:
        pass
