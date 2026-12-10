# HIVE-QUEEN (FTC 149) — Print, Reprint & Recut Checklist (`v111426zf` vs. `v111426n`)

**Baseline:** Already-printed `v111426n` (`git 6e47eb2`) + previous laser cut (`v111426zc` zip)  
**Target:** Final signed-off **`HIVE QUEEN v111426zf`** (all 61 `.3mf` files pass `print_audit.py` on a 256 × 256 mm Bambu plate)

---

## Visual Catalog (All 35 Diffed Robot Parts)

![HIVE QUEEN v111426zf Reprint Sheet](./_REPRINT_SHEET.png)

> **Important material note on the image above:** `variable_pitch_exit_hood_full` is rendered cyan in the catalog from an earlier label, but **`v111426ze/zf` requires printing the hood in PETG-CF** (4.7× stiffer with twin rear ribs + slip-fit REX bore).

---

## Quick Summary

| Group | Count | Action | Solid CAD Volume |
|---|---:|---|---:|
| **MUST PRINT — Robot Parts** | **25** *(20 changed + 5 new J-chute)* | **Print fresh** from `cad/3MF/v12/` | `1,254.1 cm³` PETG-CF + `548.8 cm³` PETG |
| **MUST PRINT — Backup 16T Pulley** | **1** *(+1 spare rec.)* | **Print in PETG-CF** from `cad/3MF/v12/pulleys/` (`3417-4008-0016` is OOS) | `4.0 cm³` each (`8.0 cm³` for 2) |
| **REWORK OK (Optional Reprint)** | **8** | **Bench-rework** your `v111426n` parts OR print fresh | `141.1 cm³` PETG-CF |
| **NO REPRINT — Shooter Swing Arms** | **2** | **Skip** — identical geometry to `6e47eb2` (only rotated `3.85°` in CAD pose) | `0 cm³` |
| **UNCHANGED — Robot Parts** | **21** | **Keep** from `v111426n` (incl. 5× TPU wheels, intake arms, gecko arms, signs) | `0 cm³` |
| **UNCHANGED — Original Pulleys** | **13** *(4 types)* | **Keep** from `v111426n` (verified 100% mesh-identical) | `0 cm³` |
| **Laser-Cut Acrylic Recut** | **3 files (6 plates)** | **Recut only** `cad/LASER/FTC149_laser_cut_acrylic_plates_RECUT_ONLY.zip` *(reuse deck + left shear plate!)* | 1/4 in (6.35 mm) cast acrylic |

---

## Recommended Bambu Print Settings & Material Guide (PETG-CF vs. PLA / PLA+)

> **Do you need PETG/PETG-CF for everything?** **No.** Standard PLA (`~3.5 GPa`) is actually stiffer than plain PETG (`~2.1 GPa`) and prints cleaner with lower friction. PLA only fails here in two places: **motor heat + bolt-preload creep** (brushed 5203 cans hit 55–70 °C) and **brittle shattering** on direct collisions or 9 m/s ball hits. If you normally print in PLA/PLA+, **1 spool of PETG-CF** covers all the genuinely critical parts below (~485 cm³ solid).

| Tier | Parts | Recommended Material | Why |
|---|---|---|---|
| **Tier 1 — Do NOT use PLA** *(5 parts)* | `turret_flywheel_motor_saddle_left_m5`, `_right_m6`, `m7_intake_motor_clamp_saddle_left`, `magazine_outboard_double_shear_plate_right`, `htd5m_16t_9mm_rex8.3mf` | **PETG-CF** *(or PETG minimum)* | Clamps directly onto hot 5203 motor cans (`55–70 °C`) or spins at `2300–2900 RPM` on motor-warmed shafts; PLA creeps and loses clamp/set-screw preload mid-match. |
| **Tier 2 — Strongly prefer PETG-CF / PETG** *(5 parts)* | `variable_pitch_exit_hood_full` (**PETG-CF**); exterior impact parts `s1_servo_guard_cage`, `main_power_switch_impact_guard_cage`, `asymmetrical_funnel_wing_left_long` / `_right_short` (**PETG or PLA+**) | **PETG-CF** (hood) · **PETG / PLA+** (guards & funnels) | Hood takes repeated 9 m/s hits from 41 g NECTAR balls on a thin REX boss (if no PETG-CF, use **PLA+** at 5 walls / 50% gyroid + print a spare). Plain brittle PLA snaps on robot-to-robot hits. |
| **Tier 3 — PLA / PLA+ is 100% fine** *(all other parts)* | All 5 J-Chute pieces (`j_chute_part1..4`), both magazine shrouds, both REV hub plates, both G409 shed shields, foot brackets, S3/S6 servo mounts, odometry cradles, switch housing, standoff tubes, HuskyLens block | **PLA / PLA+** *(or PETG if on hand)* | Zero motor heat or ramming loads. J-Chute actually slides **better** (lower friction) in PLA/PLA+ and saves ~480 cm³ of PETG-CF. Use ~200–210 °C iron temp for Ruthex inserts in PLA and keep the robot out of hot cars. |

### Slicer Settings
* **PETG-CF parts** *(Tier 1 motor clamps + hood)*: **Hardened 0.4 mm nozzle**, 0.20 mm layer height, **5 walls**, **45–50% gyroid infill** (iron temp ~250–260 °C for Ruthex inserts).
* **PLA+ / PETG structural parts** *(J-chute, foot brackets, cradles, servo mounts, guards)*: 0.4 mm nozzle, 0.20 mm layer height, **4–5 walls**, **35–45% gyroid infill**.
* **Non-structural PETG / PLA parts** *(shrouds, REV hub mount plates, G409 shed shields)*: 0.4 mm nozzle, 0.20 mm layer height, 3–4 walls, 25–30% gyroid infill (translucent/violet for shrouds so jams are visible).
* **HTD-5M 16T backup pulley** (`htd5m_16t_9mm_rex8.3mf`): **PETG-CF (or PETG), hardened 0.4 mm nozzle, 0.12–0.16 mm layer height, 100% infill, Arachne walls, NO supports**, flange down (nut slots open upward), elephant-foot compensation `0.10–0.15 mm`.

---

## 1. MUST PRINT — Core Robot Parts (25 Parts)

### A. New 5-Piece J-Chute (`PETG-CF` — replaces old 1-piece `unified_continuous_j_chute`)

- [ ] `cad/3MF/v12/j_chute_part1_upper_wall.3mf` — **PETG-CF** · `23.9 × 119.8 × 132.0 mm` · `104.7 cm³`  
  *New bolted upper chute wall piece with splice tabs.*
- [ ] `cad/3MF/v12/j_chute_part2_bend_lower_ramp.3mf` — **PETG-CF** · `130.7 × 132.0 × 170.7 mm` · `233.6 cm³`  
  *New bolted bend + lower ramp piece with S3 indexer gate-shaft groove.*
- [ ] `cad/3MF/v12/j_chute_part3_front_ramp.3mf` — **PETG-CF** · `74.2 × 150.5 × 200.0 mm` · `117.4 cm³`  
  *New bolted front ramp piece.*
- [ ] `cad/3MF/v12/j_chute_part4_front_hanger_left.3mf` — **PETG-CF** · `24.0 × 46.9 × 51.1 mm` · `12.1 cm³`  
  *New widened hanger (`X = 148..172`), 4 miter-clear rail holes, `1.5 mm` axle recess.*
- [ ] `cad/3MF/v12/j_chute_part4_front_hanger_right.3mf` — **PETG-CF** · `24.0 × 46.9 × 51.1 mm` · `12.1 cm³`  
  *New widened hanger (`X = 148..172`), 4 miter-clear rail holes, `1.5 mm` axle recess.*

### B. Shooter Hood, Motor Split-Clamps & Turret Hardware (`PETG-CF`)

- [ ] `cad/3MF/v12/variable_pitch_exit_hood_full.3mf` — **PETG-CF** *(upgraded from PETG!)* · `72.3 × 108.8 × 150.0 mm` · `101.7 cm³`  
  *Stowable 159 mm flat hood (`dn=+4`, `s=-14..+145`), twin rear stiffening ribs, widened `+0.16 mm` slip-fit REX bore (`7.174 × 8.160 mm`).*
- [ ] `cad/3MF/v12/turret_flywheel_motor_saddle_left_m5.3mf` — **PETG-CF** · `72.0 × 77.1 × 84.0 mm` · `140.7 cm³`  
  *True Ø36.4 mm cylindrical split-clamp collar (`M4×30` pinch bolts + washers + nylocks) + through-deck `M4×25`.*
- [ ] `cad/3MF/v12/turret_flywheel_motor_saddle_right_m6.3mf` — **PETG-CF** · `72.0 × 75.5 × 84.0 mm` · `134.3 cm³`  
  *True Ø36.4 mm cylindrical split-clamp collar (`M4×30` pinch bolts + washers + nylocks) + through-deck `M4×25`.*
- [ ] `cad/3MF/v12/m7_intake_motor_clamp_saddle_left.3mf` — **PETG-CF** · `46.0 × 81.7 × 88.0 mm` · `75.9 cm³`  
  *True Ø36.4 mm cylindrical split-clamp collar (`M4×30` pinch bolts; put bolt heads on `-X` rear side).*
- [ ] `cad/3MF/v12/magazine_outboard_double_shear_plate_right.3mf` — **PETG-CF** · `25.0 × 83.7 × 107.8 mm` · `28.5 cm³`  
  *True Ø36.4 mm cylindrical split-clamp collar for M8 (`M4×30` pinch bolts).*
- [ ] `cad/3MF/v12/turret_side_plate_foot_bracket_left.3mf` — **PETG-CF** · `18.6 × 29.7 × 120.0 mm` · `40.9 cm³`  
  *8 mm base out to `|Y|=80`, 3× M3 inserts for acrylic side plate, 2× deck screw holes.*
- [ ] `cad/3MF/v12/turret_side_plate_foot_bracket_right.3mf` — **PETG-CF** · `18.6 × 29.7 × 120.0 mm` · `39.7 cm³`  
  *8 mm base out to `|Y|=80`, 3× M3 inserts for acrylic side plate, 2× deck screw holes.*
- [ ] `cad/3MF/v12/turret_servo_cradle_s6_hood.3mf` — **PETG-CF** · `52.2 × 56.9 × 66.0 mm` · `53.8 cm³`  
  *Adjusted for 6.35 mm acrylic side plate + widened ear posts (`≥ 1.25 mm` insert wall).*

### C. Servo Mounts, Odometry Cradles & Main Power Switch (`PETG-CF`)

- [ ] `cad/3MF/v12/s1_servo_guard_cage.3mf` — **PETG-CF** · `60.4 × 63.1 × 93.0 mm` · `43.0 cm³`  
  *Fixes `1.27 mm` ear error from `6e47eb2` + adds 4 explicit upright holes.*
- [ ] `cad/3MF/v12/s3_indexer_servo_bracket.3mf` — **PETG-CF** · `33.0 × 35.0 × 70.0 mm` · `11.4 cm³`  
  *Fixes 3/4 bad channel holes from `6e47eb2` + widened flange (`X=-26`) & thicker ears.*
- [ ] `cad/3MF/v12/odom_pod_left_x_rail_cradle.3mf` — **PETG-CF** · `24.0 × 47.5 × 61.0 mm` · `12.0 cm³`  
  *9.5 mm tab above arm + 3× M4 inserts on channel holes + pod swing clearance.*
- [ ] `cad/3MF/v12/odom_pod_center_y_strafe_rear_cradle.3mf` — **PETG-CF** · `32.0 × 47.5 × 59.0 mm` · `15.7 cm³`  
  *9.5 mm tab above arm + 3× M4 inserts on channel holes + pod swing clearance.*
- [ ] `cad/3MF/v12/rev_main_power_switch_housing.3mf` — **PETG-CF** · `27.1 × 33.0 × 47.5 mm` · `28.4 cm³`  
  *0.35 mm acrylic deck offset + `+1.5 mm` `+X` wall; bottom M3 inserts clear cavity.*
- [ ] `cad/3MF/v12/main_power_switch_impact_guard_cage.3mf` — **PETG-CF** · `41.7 × 54.0 × 64.0 mm` · `48.2 cm³`  
  *0.35 mm base adjustment + relocated mounting holes.*

### D. Magazine Shrouds, REV Hub Mounts & G409 Shed Shields (`PETG`)

- [ ] `cad/3MF/v12/sprung_magazine_shroud_left.3mf` — **PETG (violet / translucent)** · `29.0 × 186.5 × 248.0 mm` · `143.8 cm³`  
  *Flange out to `|Y|=80` + 2× M3 foot-screw inserts + bridge closing gecko-2 slot top.*
- [ ] `cad/3MF/v12/sprung_magazine_shroud_right.3mf` — **PETG (violet / translucent)** · `29.0 × 186.5 × 248.0 mm` · `130.9 cm³`  
  *Same flange/bridge updates + **deepened 8.0 mm blind M3 insert boss** for `gecko1_spring_fixed_pin` (`1502-0006-0180` + `M3×25` + washer).*
- [ ] `cad/3MF/v12/rev_control_hub_mount_plate_right.3mf` — **PETG** · `35.9 × 99.3 × 143.9 mm` · `75.9 cm³`  
  *Tower flanges raised `Z ≥ 112` (above quad blocks & hub nylocks) + M4 inserts.*
- [ ] `cad/3MF/v12/rev_expansion_hub_mount_plate_left.3mf` — **PETG** · `9.0 × 133.0 × 184.0 mm` · `70.7 cm³`  
  *Rear tab `Z ≥ 110` + 2× M4 top-tab inserts + 2× captive square-nut pockets for left sign rail.*
- [ ] `cad/3MF/v12/g409_sloped_deck_shed_shield_left.3mf` — **PETG (clear blue / any)** · `20.0 × 44.1 × 52.6 mm` · `14.4 cm³`  
  *Adjusted for 6.35 mm acrylic deck + solid 8.65 mm base for M3 inserts + rear strip removed.*
- [ ] `cad/3MF/v12/g409_sloped_deck_shed_shield_right.3mf` — **PETG (clear blue / any)** · `44.1 × 52.6 × 70.0 mm` · `113.1 cm³` *(note: contains 2 bodies in one `.3mf`)*  
  *Adjusted for 6.35 mm acrylic deck + solid 8.65 mm base for M3 inserts.*

---

## 2. MUST PRINT — Backup HTD-5M 16T Pulley (`PETG-CF`)

*(Needed because COTS goBILDA `3417-4008-0016` is currently **SOLD OUT**. Print 1 + 1 spare; swap to metal COTS if it restocks before competition.)*

- [ ] `cad/3MF/v12/pulleys/htd5m_16t_9mm_rex8.3mf` (QTY 2: 1 active + 1 spare) — **PETG-CF, 100% infill, 0.12–0.16 mm, NO supports** · `12.0 × 28.7 × 28.7 mm` · `4.0 cm³` each  
  *Uses 2× M3 standard hex nuts + 2× `M3×6` set screws (`AMZ-B09NM4FPPT`). Before wrapping the 245 mm belt, visually confirm the `M3×6` screw tip sits recessed below the tooth groove root (`0.19 mm` nominal margin).*

---

## 3. REWORK OK — Reuse `v111426n` With Bench Rework, OR Print Fresh (8 Parts)

- [ ] `cad/3MF/v12/turret_ds_standoff_tube_left_-46.3mf` — **PETG-CF** · `11.0 × 11.0 × 22.3 mm` · `1.8 cm³`  
  *Rework option:* sand/cut your `v111426n` tube `1.7 mm` shorter (`24.0 → 22.3 mm`).
- [ ] `cad/3MF/v12/turret_ds_standoff_tube_left_48.3mf` — **PETG-CF** · `11.0 × 11.0 × 22.3 mm` · `1.8 cm³`  
  *Rework option:* sand/cut your old `_left_50` tube `1.7 mm` shorter (`24.0 → 22.3 mm`).
- [ ] `cad/3MF/v12/turret_ds_standoff_tube_right_-60.3mf` — **PETG-CF** · `11.0 × 11.0 × 27.3 mm` · `2.2 cm³`  
  *Rework option:* sand/cut your `v111426n` tube `1.7 mm` shorter (`29.0 → 27.3 mm`).
- [ ] `cad/3MF/v12/turret_ds_standoff_tube_right_48.3mf` — **PETG-CF** · `11.0 × 11.0 × 27.3 mm` · `2.2 cm³`  
  *Rework option:* sand/cut your old `_right_50` tube `1.7 mm` shorter (`29.0 → 27.3 mm`).
- [ ] `cad/3MF/v12/dfrobot_huskylens_mount_block.3mf` — **PETG-CF** · `18.6 × 27.9 × 41.0 mm` · `9.6 cm³`  
  *Rework option:* elongate top flange hole `1 mm` (or use `M3×20` + washer).
- [ ] `cad/3MF/v12/asymmetrical_funnel_wing_left_long.3mf` — **PETG-CF** · `44.0 × 70.0 × 125.4 mm` · `63.0 cm³`  
  *Rework option:* reuse `6e47eb2`'s 5.6 mm through-holes with `M4` + washer + nylock.
- [ ] `cad/3MF/v12/asymmetrical_funnel_wing_right_short.3mf` — **PETG-CF** · `38.0 × 70.0 × 125.3 mm` · `47.3 cm³`  
  *Rework option:* reuse `6e47eb2`'s 5.6 mm through-holes with `M4` + washer + nylock.
- [ ] `cad/3MF/v12/intake_upright_bearing_and_stop_plate_left.3mf` — **PETG-CF** · `7.9 × 49.6 × 50.0 mm` · `13.2 cm³`  
  *Rework option:* reuse `6e47eb2`'s 5.6 mm through-holes with `M4` + washer + nylock.

---

## 4. DO NOT REPRINT — Keep From `v111426n` (`6e47eb2`)

* **2 Shooter Swing Arms (flagged in diff ONLY because assembly rest pose rotated `3.85°`):**
  * `shooter_coaxial_swing_arm_left.3mf`, `shooter_coaxial_swing_arm_right.3mf`
* **21 Unchanged Robot Parts:**
  * `floating_intake_swing_arm_left` / `_right`
  * All 5 TPU `floating_spoked_compliant_wheel_*`
  * `g407_front_lip_blocker_gate`
  * `gecko1_coaxial_swing_arm_on_m8`, `gecko2_coaxial_swing_arm_left` / `_right`
  * `indexer_stopper_gate_3prong_fingers`
  * `intake_upright_bearing_and_stop_plate_right` *(reused via external `1502-0006-0100` spacers!)*
  * `m8_magazine_motor_clamp_saddle_right`
  * `pinpoint_v2_mount_plate`
  * `robot_sign_plate_149_red` / `_blue`, all 4 sign slide rails, all 4 `sign_rail_bolt_spacer_*`
* **13 Original Printed HTD Pulleys (100% mesh-identical to `6e47eb2`):**
  * `2× htd3m_32t_6mm_rex8.3mf`, `4× htd3m_33t_6mm_rex8.3mf`, `6× htd5m_20t_9mm_rex8.3mf`, `1× htd5m_32t_9mm_rex8.3mf`

---

## 5. Laser-Cut Acrylic Recut Checklist (`1/4 in / 6.35 mm Cast Acrylic`)

Bundle ready to hand straight to the laser shop: **`cad/LASER/FTC149_laser_cut_acrylic_plates_RECUT_ONLY.zip`** *(no tapping needed on any recut plate — reuse your existing turret deck & left outer shear plate!)*

- [ ] `149_shooter_side_plate_LEFT_QTY2.dxf` (`240.0 × 171.7 mm`, QTY 2) — extended counter-wheel arc slot (`+3.7 mm`) + new `4.5 mm` spring-pin hole at `(-76, 300)`
- [ ] `149_shooter_side_plate_RIGHT_QTY2.dxf` (`240.0 × 171.7 mm`, QTY 2) — extended counter-wheel arc slot (`+3.7 mm`) + new `4.5 mm` spring-pin hole at `(-76, 300)`
- [ ] `149_shear_plate_RIGHT_QTY2.dxf` (`224.0 × 115.7 mm`, QTY 2) — extended counter-wheel arc slot (`+3.7 mm`)

---

## 6. NEW Printed Hardware Kit (Replaces `$28.67` in goBILDA Standoffs, Spacers & Acrylic Washers!)

Drop ONE file into Bambu Studio and print in **PETG-CF or PLA+ at 100% infill** (`~16 g` total, `139 × 62 mm` footprint, ~25 min):

- [ ] **`cad/3MF/v12/printed_hardware/ALL_PRINTED_HARDWARE_KIT_PLATE.3mf`** *(all 49 pieces pre-arranged on 1 plate!)*
  * `2× shooter_spring_pin_sleeve_12mm.3mf` (`4.3 ID × 6.5 OD × 12 mm` — use w/ `M4×25` + nylock)
  * `1× gecko1_spring_pin_sleeve_18mm.3mf` (`3.3 ID × 6.0 OD × 18 mm` — use w/ `M3×25` + M3 washer)
  * `2× right_stop_plate_head_spacer_10mm.3mf` (`4.3 ID × 8.0 OD × 10 mm` — front `M4×75` external head spacer)
  * `2× intake_upper_stop_sleeve_24mm.3mf` (`4.3 ID × 8.0 OD × 24 mm` — use w/ `M4×40` L / `M4×90` rod R + nylocks)
  * `1× intake_lower_stop_sleeve_left_32mm.3mf` (`4.3 ID × 10.0 OD × 32 mm` — use w/ `M4×40` + nylock flush at `Y=95`)
  * `1× intake_lower_stop_sleeve_right_75mm.3mf` (`4.3 ID × 10.0 OD × 75 mm` — use w/ `M4` threaded rod + 2 nylocks)
  * `40× acrylic_m4_washer_1mm.3mf` (`4.3 ID × 9.0 OD × 1.0 mm` — for cast acrylic & left sign shims ONLY; keep **metal** M4 washers on the 8× M5–M8 motor clamp pinch bolts!)

See **`docs/09_LEGO_ASSEMBLY_MANUAL.md`** / **`docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf`** for the full 30-step screw-by-screw guide and delta buy list.
