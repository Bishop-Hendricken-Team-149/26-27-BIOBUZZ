"""
Render deterministic, progressive LEGO-style assembly step images directly from the live
Fusion 360 model (HIVE QUEEN v111426zf) into docs/assembly_images/.

Run via:
  python cad/fusion_cli.py run-file cad/render_lego_manual.py --timeout 240

Does NOT modify geometry or save the document; restores 100% of original visibility & camera
in a finally block.
"""
import os
import adsk.core as core

OUT = "C:/Users/danu0/Downloads/26-27-BIOBUZZ/docs/assembly_images"
os.makedirs(OUT, exist_ok=True)
vp = app.activeViewport


def P(x, y, z):
    return core.Point3D.create(x / 10.0, y / 10.0, z / 10.0)


# ---------------------------------------------------------------------------
# 1. Exact deterministic mapping of every visible top/sub occurrence & body
#    to LEGO Build Steps 1..15 (Step 99 = staged demo balls, hidden during build)
# ---------------------------------------------------------------------------
def step_for_remediation_body(name: str) -> int:
    n = name
    # Demo balls (hidden during assembly, shown only if explicitly wanted)
    if n.startswith("staged_"):
        return 99

    # Step 1: Chassis frame + front chute hangers (ORDER TRAP #1)
    if n in ("j_chute_part4_front_hanger_left", "j_chute_part4_front_hanger_right"):
        return 1

    # Step 2: 4-wheel mecanum drivetrain
    if n.startswith(("drive_motor_quad_block_", "drivetrain_axle_bearing_", "drivetrain_rex_wheel_axle_")):
        return 2

    # Step 3: Lower electronics, odometry cradles & battery mount
    if n in (
        "rev_control_hub_mount_plate_right",
        "rev_expansion_hub_mount_plate_left",
        "pinpoint_v2_mount_plate",
        "odom_pod_left_x_rail_cradle",
        "odom_pod_center_y_strafe_rear_cradle",
    ):
        return 3

    # Step 4: Intake uprights, bearing/stop plates & hard stops
    if n in (
        "intake_upright_bearing_and_stop_plate_left",
        "intake_upright_bearing_and_stop_plate_right",
        "intake_upright_pivot_bearing_left",
        "intake_upright_pivot_bearing_right",
        "intake_upper_hard_stop_pin_left",
        "intake_upper_hard_stop_pin_right",
        "intake_lower_hard_stop_pin_left",
        "intake_lower_hard_stop_pin_right",
    ):
        return 4

    # Step 5: Floating compliant intake, M7 motor & HTD-5M belts
    if n.startswith((
        "floating_intake_swing_arm_",
        "floating_spoked_compliant_wheel_",
        "intake_arm_",
        "intake_floating_front_rex_shaft",
        "intake_upper_pivot_stub_shaft_",
        "intake_stage1_",
        "intake_stage2_",
        "m7_intake_motor_clamp_saddle_",
    )):
        return 5

    # Step 6: Asymmetrical funnel wings, S1 servo guard & G407 lip blocker
    if n.startswith(("asymmetrical_funnel_wing_", "s1_servo_guard_cage", "g407_")):
        return 6

    # Step 7: S3 indexer servo & 5-piece bolted J-chute + 3-prong gate (ORDER TRAP #3)
    if n in (
        "s3_indexer_servo_bracket",
        "j_chute_part1_upper_wall",
        "j_chute_part2_bend_lower_ramp",
        "j_chute_part3_front_ramp",
        "indexer_gate_rex_shaft",
        "indexer_stopper_gate_3prong_fingers",
    ):
        return 7

    # Step 8: Magazine shrouds, gecko 1 & 2 arms/springs, M8 split-clamp & HTD-3M belts
    if n.startswith((
        "sprung_magazine_shroud_",
        "gecko1_",
        "gecko2_",
        "m8_magazine_motor_clamp_saddle_",
        "magazine_",
    )):
        return 8

    # Step 9: Cast acrylic turret deck & under-deck 3125 Servo Power Injector (ORDER TRAP #4)
    if n == "cnc_turret_mounting_deck_plate_clean":
        return 9

    # Step 10: Acrylic shooter side plates, printed feet, anchored spring pins & M5/M6 motors
    if n in (
        "turret_side_plate_foot_bracket_left",
        "turret_side_plate_foot_bracket_right",
        "turret_side_plate_left_clean",
        "turret_side_plate_right_clean",
        "turret_flywheel_motor_saddle_left_m5",
        "turret_flywheel_motor_saddle_right_m6",
        "shooter_side_plate_bearing_main_left",
        "shooter_side_plate_bearing_main_right",
        "shooter_side_plate_bearing_pivot_left",
        "shooter_side_plate_bearing_pivot_right",
        "shooter_side_plate_bearing_hood_hinge_left",
        "shooter_side_plate_bearing_hood_hinge_right",
        "shooter_spring_fixed_pin_left",
        "shooter_spring_fixed_pin_right",
    ):
        return 10

    # Step 11: Dual-steel flywheel shaft, counter-wheel arms, return springs & shooter belts
    if n.startswith((
        "shooter_main_",
        "shooter_counter_",
        "shooter_coaxial_",
        "shooter_swing_arm_",
        "shooter_spring_arm_pin_",
        "shooter_return_extension_spring_",
        "shooter_left_",
        "shooter_right_",
        "shooter_m6_stub_shaft_coupler",
    )):
        return 11

    # Step 12: Acrylic double-shear plates, standoff tubes, PETG-CF hood & S6 servo
    if n in (
        "turret_ds_standoff_tube_left_-46",
        "turret_ds_standoff_tube_left_48",
        "turret_ds_standoff_tube_right_-60",
        "turret_ds_standoff_tube_right_48",
        "turret_outboard_double_shear_plate_left",
        "turret_outboard_double_shear_plate_right",
        "shooter_ds_left_main_bearing",
        "shooter_ds_right_main_bearing",
        "hood_hinge_stub_shaft_left",
        "hood_hinge_stub_shaft_right",
        "variable_pitch_exit_hood_full",
        "turret_servo_cradle_s6_hood",
    ):
        return 12

    # Step 13: Sensors & HuskyLens vision
    if n == "dfrobot_huskylens_mount_block":
        return 13

    # Step 14: Main power switch housing/guard & G409 deck shed shields
    if n in (
        "rev_main_power_switch_housing",
        "main_power_switch_impact_guard_cage",
        "g409_sloped_deck_shed_shield_left",
        "g409_sloped_deck_shed_shield_right",
    ):
        return 14

    # Step 15: Alliance 149 robot signs, rails & spacers
    if n.startswith(("robot_sign_", "sign_rail_bolt_spacer_")):
        return 15

    return -1


def step_for_cots_occ(occ_name: str) -> int:
    n = occ_name
    # Step 1: Chassis rails, crossbars, towers & quad-block tower mounts
    if n.startswith((
        "gobilda_1120_17hole_",
        "gobilda_1120_10hole_rear",
        "gobilda_1120_5hole_tower_",
        "tower_base_mount_",
    )):
        return 1
    # Step 2: Drive motors, mecanum wheels, miter gears, thrust bearings
    if n.startswith((
        "gobilda_5203_motor_m1_",
        "gobilda_5203_motor_m2_",
        "gobilda_5203_motor_m3_",
        "gobilda_5203_motor_m4_",
        "gobilda_mecanum_96mm_",
        "gobilda_2315_miter_gear_",
        "gobilda_1613_thrust_bearing_",
    )):
        return 2
    # Step 3: REV hubs, Pinpoint, both 4-bar odom pods (3110-0001-0002), battery mount & 12V battery
    if n.startswith((
        "official_rev_control_hub_",
        "official_rev_expansion_hub_",
        "official_gobilda_pinpoint_",
        "official_gobilda_4bar_odometry_pod",
        "gobilda_4bar_odometry_pod_",
        "gobilda_nested_battery_mount_",
        "gobilda_12v_nimh_nested_battery_",
    )):
        return 3
    # Step 4: Intake uprights
    if n.startswith("gobilda_1120_4hole_intake_upright_"):
        return 4
    # Step 5: M7 intake motor
    if n.startswith("gobilda_5203_motor_m7_"):
        return 5
    # Step 6: S1 servo + coupler
    if n.startswith(("servo_s1_", "gobilda_servo_rex_coupler_s1")):
        return 6
    # Step 7: S3 servo + coupler + lip color sensor (mounted on J-chute part 3!)
    if n.startswith(("servo_s3_", "gobilda_servo_rex_coupler_s3", "rev_color_sensor_v3_lip")):
        return 7
    # Step 8: M8 motor + gecko wheels 1 & 2
    if n.startswith(("gobilda_5203_motor_m8_", "gobilda_gecko_wheel_")):
        return 8
    # Step 9: Under-deck 3125 servo power injector
    if n.startswith("gobilda_servo_power_injector_"):
        return 9
    # Step 10: M5 & M6 shooter motors
    if n.startswith(("gobilda_5203_motor_m5_", "gobilda_5203_motor_m6_")):
        return 10
    # Step 11: Rhino 96 mm wheel, 72 mm counter-wheel, 1313 hubs, 4x steel flywheel plates
    if n.startswith((
        "gobilda_rhino_wheel_",
        "gobilda_counter_wheel_",
        "gobilda_1313_flywheel_hub_",
        "gobilda_flywheel_plate_",
    )):
        return 11
    # Step 12: S6 servo + coupler
    if n.startswith(("servo_s6_", "gobilda_servo_rex_coupler_s6")):
        return 12
    # Step 13: Throat Color V3, ballCount1/2 Distance sensors, HuskyLens
    if n.startswith((
        "rev_color_sensor_v3_throat",
        "rev_2m_distance_sensor_",
        "dfrobot_huskylens_",
    )):
        return 13
    # Step 14: REV main power switch
    if n.startswith("rev_main_power_switch_"):
        return 14
    return -1


# ---------------------------------------------------------------------------
# 2. Collect every initially visible item & save original visibility
# ---------------------------------------------------------------------------
rem_occ = root.occurrences.itemByName("HIVE_QUEEN_v12_Remediation:1")
items = []       # list of (step, kind, obj, label)
orig_state = []  # list of (obj, orig_lightbulb)
unassigned = []

# Remediation bodies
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

# COTS occurrences (walk into container stages: robot_base_core, strafer_chassis_stage,
# gatekeeper_intake_stage, sprung_magazine_stage, turret_launcher_assembly)
CONTAINERS = {
    "robot_base_core:1",
    "strafer_chassis_stage:1",
    "gatekeeper_intake_stage:1",
    "sprung_magazine_stage:1",
    "turret_launcher_assembly:1",
}


def collect_cots(occ):
    if not occ.isLightBulbOn:
        return
    if occ.name == "HIVE_QUEEN_v12_Remediation:1":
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
    raise RuntimeError(f"Unassigned visible CAD items ({len(unassigned)}): {unassigned[:20]}")

print(f"Mapped {len(items)} visible CAD items across Steps 1..15 (0 unassigned).")


def set_step(max_step: int, hide_names=None):
    hide_names = hide_names or ()
    for st, kind, obj, label in items:
        vis = (st <= max_step)
        if vis and hide_names:
            for pat in hide_names:
                if pat in label:
                    vis = False
                    break
        obj.isLightBulbOn = vis


def shot_fit(filename, dir_vec, w=1440, h=900, pad=1.14, up=(0, 0, 1)):
    """Orthographic isometric view auto-fitted cleanly to all visible geometry with margin."""
    import math
    path = f"{OUT}/{filename}"
    dx, dy, dz = dir_vec
    L = math.sqrt(dx * dx + dy * dy + dz * dz)
    ux, uy, uz = dx / L, dy / L, dz / L

    cam = vp.camera
    cam.isSmoothTransition = False
    cam.cameraType = core.CameraTypes.OrthographicCameraType
    cam.target = P(0, 0, 160)
    cam.eye = P(1500 * ux, 1500 * uy, 160 + 1500 * uz)
    cam.upVector = core.Vector3D.create(*up)
    cam.isFitView = True
    vp.camera = cam
    vp.refresh()
    adsk.doEvents()

    cam2 = vp.camera
    cam2.isSmoothTransition = False
    cam2.isFitView = False
    cam2.viewExtents = cam2.viewExtents * pad
    vp.camera = cam2
    vp.refresh()
    adsk.doEvents()
    vp.saveAsImageFile(path, w, h)
    adsk.doEvents()
    ok = vp.saveAsImageFile(path, w, h)
    print(f"  [FIT]   {filename:40s} ext={cam2.viewExtents*10:.0f}mm ok={ok}")
    return ok


def shot_detail(filename, dir_vec, target, extent_mm, w=1440, h=900, up=(0, 0, 1)):
    """Orthographic close-up with camera placed 1500 mm away (never clips near plane)."""
    import math
    path = f"{OUT}/{filename}"
    dx, dy, dz = dir_vec
    L = math.sqrt(dx * dx + dy * dy + dz * dz)
    ux, uy, uz = dx / L, dy / L, dz / L
    tx, ty, tz = target

    cam = vp.camera
    cam.isSmoothTransition = False
    cam.cameraType = core.CameraTypes.OrthographicCameraType
    cam.target = P(tx, ty, tz)
    cam.eye = P(tx + 1500 * ux, ty + 1500 * uy, tz + 1500 * uz)
    cam.upVector = core.Vector3D.create(*up)
    cam.isFitView = False
    cam.viewExtents = extent_mm / 10.0
    vp.camera = cam
    vp.refresh()
    adsk.doEvents()
    vp.saveAsImageFile(path, w, h)
    adsk.doEvents()
    ok = vp.saveAsImageFile(path, w, h)
    print(f"  [CLOSE] {filename:40s} ext={extent_mm:.0f}mm ok={ok}")
    return ok


orig_cam = vp.camera
rendered = []

try:
    set_step(15)
    shot_fit("step_00_hero_front_right.png", (1.0, -0.88, 0.58), pad=1.12)
    rendered.append("step_00_hero_front_right.png")

    set_step(1)
    shot_fit("step_01_chassis_hangers.png", (1.0, -0.82, 0.62), pad=1.14)
    rendered.append("step_01_chassis_hangers.png")

    set_step(2)
    shot_fit("step_02_drivetrain.png", (1.0, -0.82, 0.56), pad=1.14)
    shot_detail("step_02b_miter_closeup.png", (0.55, 0.60, -0.85), (145, 145, 48), extent_mm=220.0)
    rendered += ["step_02_drivetrain.png", "step_02b_miter_closeup.png"]

    set_step(3)
    shot_fit("step_03_electronics_battery.png", (-0.95, -0.82, 0.66), pad=1.14)
    shot_detail("step_03b_odom_underside.png", (0.52, 0.36, -0.82), (-165, 40, 32), extent_mm=290.0)
    rendered += ["step_03_electronics_battery.png", "step_03b_odom_underside.png"]

    set_step(4)
    shot_fit("step_04_intake_uprights_stops.png", (1.0, -0.85, 0.58), pad=1.14)
    rendered.append("step_04_intake_uprights_stops.png")

    set_step(5)
    shot_fit("step_05_intake_roller_m7.png", (1.0, 0.85, 0.56), pad=1.14)
    rendered.append("step_05_intake_roller_m7.png")

    set_step(6)
    shot_fit("step_06_funnel_s1_blocker.png", (1.0, 0.82, 0.55), pad=1.14)
    rendered.append("step_06_funnel_s1_blocker.png")

    set_step(7)
    shot_fit("step_07_s3_jchute.png", (0.95, 0.85, 0.65), pad=1.14)
    rendered.append("step_07_s3_jchute.png")

    set_step(8)
    shot_fit("step_08_magazine_geckos_m8.png", (0.95, -0.85, 0.60), pad=1.14)
    set_step(8, hide_names=("gobilda_mecanum_96mm_front_right:1", "gobilda_mecanum_96mm_front_left:2", "official_rev_control_hub_", "rev_control_hub_mount_plate_"))
    shot_detail("step_08b_magazine_belts_closeup.png", (0.28, -1.0, 0.30), (80, -70, 138), extent_mm=260.0)
    rendered += ["step_08_magazine_geckos_m8.png", "step_08b_magazine_belts_closeup.png"]

    set_step(9)
    shot_fit("step_09_deck_injector.png", (0.90, 0.88, 0.72), pad=1.14)
    rendered.append("step_09_deck_injector.png")

    set_step(10)
    shot_fit("step_10_turret_walls_m5m6.png", (0.95, -0.85, 0.62), pad=1.14)
    rendered.append("step_10_turret_walls_m5m6.png")

    set_step(11)
    shot_fit("step_11_flywheels_counter_belts.png", (0.95, 0.85, 0.60), pad=1.14)
    shot_detail("step_11b_shooter_right_closeup.png", (0.25, -1.0, 0.25), (-55, -75, 310), extent_mm=270.0)
    rendered += ["step_11_flywheels_counter_belts.png", "step_11b_shooter_right_closeup.png"]

    set_step(12)
    shot_fit("step_12_shear_hood_s6.png", (-0.92, -0.86, 0.62), pad=1.14)
    rendered.append("step_12_shear_hood_s6.png")

    set_step(13, hide_names=("official_rev_expansion_hub_", "rev_expansion_hub_mount_plate_", "gobilda_mecanum_96mm_", "gobilda_5203_motor_m7_", "m7_intake_motor_clamp_", "gobilda_1120_17hole_left:1", "gobilda_1120_5hole_tower_rear_left:1", "gobilda_1120_5hole_tower_rear_left:3", "s1_servo_guard_cage", "servo_s1_"))
    shot_detail("step_13a_left_sensors.png", (0.30, 1.0, 0.25), (75, 65, 95), extent_mm=260.0)
    set_step(13)
    shot_detail("step_13b_huskylens.png", (0.68, -0.82, 0.35), (30, -82, 330), extent_mm=240.0)
    rendered += ["step_13a_left_sensors.png", "step_13b_huskylens.png"]

    set_step(14)
    shot_fit("step_14_switch_sheds.png", (-0.95, 0.85, 0.64), pad=1.14)
    rendered.append("step_14_switch_sheds.png")

    set_step(15)
    shot_fit("step_15_signs_final_front_left.png", (1.0, 0.88, 0.58), pad=1.12)
    shot_fit("step_15b_final_rear_left.png", (-1.0, 0.88, 0.58), pad=1.12)
    rendered += ["step_15_signs_final_front_left.png", "step_15b_final_rear_left.png"]

finally:
    # Always restore 100% of original visibility and camera!
    for obj, was_on in orig_state:
        obj.isLightBulbOn = was_on
    vp.camera = orig_cam
    vp.refresh()
    adsk.doEvents()

result = {"rendered_count": len(rendered), "files": rendered, "out_dir": OUT}
