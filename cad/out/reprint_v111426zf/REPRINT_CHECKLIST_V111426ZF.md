# HIVE-QUEEN (FTC 149) — Complete 3D-Print, Reprint & Recut Master Checklist (`v111426zf`)

**Interactive Print Tracker (Team-Synced on GitHub!):** Open **`PRINT_TRACKER_V111426ZF.html`** locally OR via GitHub Pages (`https://bishop-hendricken-team-149.github.io/26-27-BIOBUZZ/cad/out/reprint_v111426zf/PRINT_TRACKER_V111426ZF.html` after enabling *Settings → Pages → Branch: `master` / root*). Progress auto-loads from **`print_progress.json`**; click **`🔑 GitHub Token`** once (fine-grained token scoped *only* to `Contents: Read & Write` on `26-27-BIOBUZZ`, saved locally in your browser) to use 1-click **`☁ Sync to GitHub`**, or use **Export JSON** + GitHub Desktop!  
**Complete Catalog:** Every single 3D-printed part on **`HIVE QUEEN v111426zf`** — **all 61** robot & pulley `.3mf` files (`77` physical pieces incl. multi-qty wheels/pulleys/signs) + **49-piece** printed hardware kit (`ALL_PRINTED_HARDWARE_KIT_PLATE.3mf`), all verified watertight (`print_audit.py`: `61/61` OK on a 256 × 256 mm Bambu plate).  
**Diff Baseline:** Already-printed `v111426n` (`git 6e47eb2`) — every row explicitly shows whether it is **`MUST PRINT (NEW / CHANGED)`**, **`REWORK OK (from v111426n)`**, or **`UNCHANGED (KEEP from v111426n)`**, plus its exact **Required / Recommended Material**.

---

## Visual Catalogs (Complete 61/61 Robot Parts + 49-Piece Printed Hardware Plate)

### Sheet 1 of 2 — All 35 Changed / New Parts vs. `v111426n` (Color-Coded by Filament Tier)
![HIVE QUEEN v111426zf Sheet 1 — Changed and New Parts](./_REPRINT_SHEET.png)

### Sheet 2 of 2 — All 21 Unchanged Parts + All 5 Printed HTD Pulleys (Full 61/61 Coverage!)
![HIVE QUEEN v111426zf Sheet 2 — Unchanged Parts and Pulleys](./_UNCHANGED_AND_PULLEYS_SHEET.png)

### Bonus Plate — Optional 49-Piece Printed Hardware Kit (`ALL_PRINTED_HARDWARE_KIT_PLATE.3mf`)
![HIVE QUEEN v111426zf Printed Hardware Kit Plate](../../../docs/assembly_images/printed_hardware_plate_preview.png)

> **Color Key across both sheets:** **Dark Charcoal** = `PETG-CF (REQUIRED — NO PLA)` · **Steel Slate** = `PETG-CF (REC)` (exit hood) · **Sky Blue** = `PETG / PLA+` (exterior impact & swing arms) · **Green / Amber / Violet / Light Blue** = `PLA+ / PLA OK` (Tier 3!) · **Red / Blue Signs** = `PLA (AMS Multi-Color)` · **Crimson Wheels** = `TPU 95A (REQUIRED)`.

---

## Quick Summary (Full Robot vs. Reprint-Only Delta)

| Category | `.3mf` Files | Physical Pieces | Status vs. `v111426n` | Material Rule |
|---|---:|---:|---|---|
| **Tier 1 — Motor Clamps & Pulleys (MUST BE PETG-CF / PETG)** | **10** *(5 must-print + 5 unchanged)* | **20** *(6 must-print + 14 unchanged)* | `5 MUST PRINT` · `5 UNCHANGED` | **PETG-CF required** *(or PETG min — DO NOT use PLA!)* |
| **Tier 2 — Hood, Exterior Guards & High-Load Swing Arms** | **10** *(3 must-print + 2 rework + 5 unchanged)* | **10** | `3 MUST PRINT` · `2 REWORK OK` · `5 UNCHANGED` | **PETG-CF** (hood) · **PETG or PLA+** (guards/arms) |
| **Tier 3 — Everything Else (PLA / PLA+ IS 100% FINE!)** | **40** *(18 must-print + 6 rework + 16 unchanged)* | **42** *(incl. 2× red + 2× blue signs)* | `18 MUST PRINT` · `6 REWORK OK` · `16 UNCHANGED` | **PLA+ / PLA OK** *(AMS PLA for `149` signs)* |
| **Tier 4 — Compliant Intake Wheels** | **1** | **5** | `1 UNCHANGED` | **TPU 95A required** *(external spool, NOT AMS)* |
| **Printed Hardware Kit (Replaces `$28.67` goBILDA Standoffs/Washers)** | **1 plate** *(7 types)* | **49** | `NEW (OPTIONAL)` | **PLA+ or PETG-CF** *(100% infill)* |
| **TOTAL 3D-PRINTED PARTS ON ROBOT** | **61** *(+ 1 hardware plate)* | **77** *(+ 49 hardware pcs)* | **26 MUST PRINT · 8 REWORK OK · 27 UNCHANGED** | **1 spool PETG-CF** covers all Tier 1 + Hood! |

### Bambu Slicer Settings
* **Tier 1 PETG-CF Motor Clamps & Tier 2A Exit Hood:** **Hardened 0.4 mm nozzle**, `0.20 mm` layers, **5 walls**, **45–50% gyroid** *(Ruthex iron `250–260 °C`)*.
* **Tier 1 Printed HTD Pulleys (all 5 types):** **PETG-CF (or PETG), hardened 0.4 mm nozzle, `0.12–0.16 mm` layers, 100% infill, Arachne walls, NO supports**, flange down (nut slots upward), elephant-foot comp `0.10–0.15 mm`.
* **Tier 2B & Tier 3 Structural Parts (PLA+ / PETG):** `0.4 mm` nozzle, `0.20 mm` layers, **4–5 walls**, **35–45% gyroid** *(Ruthex iron `200–210 °C` in PLA+)*.
* **Tier 3 Shrouds, Hub Mounts & G409 Shed Shields (PLA / PETG):** `0.4 mm` nozzle, `0.20 mm` layers, 3–4 walls, 25–30% gyroid *(translucent/violet optional for shrouds)*.
* **Tier 4 TPU 95A Intake Wheels:** **External spool (NOT AMS)**, `0.20 mm` layers, slow outer walls, 3 walls, 20–30% gyroid.
* **Printed Hardware Kit (`ALL_PRINTED_HARDWARE_KIT_PLATE.3mf`):** **100% infill**, PLA+ or PETG-CF, `0.20 mm` layers, elephant-foot comp `0.10 mm`.

---

## 1. TIER 1 — **MUST BE PETG-CF (or PETG minimum) — DO NOT USE PLA**
*Why:* Clamps directly onto hot brushed 5203 motor cans (`55–70 °C`) or spins at `1150–2900 RPM` under M3 set-screw preload. PLA softens/creeps at ~55 °C and loosens mid-match.

### 1A. MUST PRINT NOW (5 files — `~387 cm³` solid = `< 450 g`, easily under 1 spool!)
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/turret_flywheel_motor_saddle_left_m5.3mf` (QTY **1**) — **PETG-CF (REQUIRED — NO PLA)** · `72.0 × 77.1 × 84.0 mm` · `140.7 cm³`  
  *Ø36.4 mm split-clamp on hot M5 1620 RPM motor (`M4×30/35` pinch + **metal** M4 washers + nylocks).*
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/turret_flywheel_motor_saddle_right_m6.3mf` (QTY **1**) — **PETG-CF (REQUIRED — NO PLA)** · `72.0 × 75.5 × 84.0 mm` · `134.3 cm³`  
  *Ø36.4 mm split-clamp on hot M6 1620 RPM motor (`M4×30/35` pinch + **metal** M4 washers + nylocks).*
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/m7_intake_motor_clamp_saddle_left.3mf` (QTY **1**) — **PETG-CF (REQUIRED — NO PLA)** · `46.0 × 81.7 × 88.0 mm` · `75.9 cm³`  
  *Ø36.4 mm split-clamp on hot M7 1150 RPM motor (pinch bolt heads on `-X` rear side).*
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/magazine_outboard_double_shear_plate_right.3mf` (QTY **1**) — **PETG-CF (REQUIRED — NO PLA)** · `25.0 × 83.7 × 107.8 mm` · `28.5 cm³`  
  *Ø36.4 mm split-clamp on hot M8 1150 RPM motor.*
- [ ] **`MUST PRINT (NEW BACKUP)`** · `cad/3MF/v12/pulleys/htd5m_16t_9mm_rex8.3mf` (QTY **2**: 1 active + 1 spare) — **PETG-CF (REQUIRED — NO PLA), 100% infill, 0.12–0.16 mm** · `12.0 × 28.7 × 28.7 mm` · `4.0 cm³` ea  
  *Backup for OOS goBILDA `3417-4008-0016`. Uses 2× M3 hex nuts + 2× `M3×6` set screws (`B09NM4FPPT`); confirm tips sit recessed below groove root before fitting belt!*

### 1B. UNCHANGED FROM `v111426n` — Keep Existing (or Print in PETG-CF if Starting Fresh) (5 files / 14 pcs)
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/m8_magazine_motor_clamp_saddle_right.3mf` (QTY **1**) — **PETG-CF (REQUIRED — NO PLA)** · `22.5 × 40.0 × 45.5 mm` · `40.3 cm³`  
  *Inboard clamp saddle for hot M8 1150 RPM magazine motor.*
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/pulleys/htd3m_32t_6mm_rex8.3mf` (QTY **2**) — **PETG-CF / PETG (REQUIRED — NO PLA), 100% infill** · `8.5 × 32.8 × 32.8 mm` · `5.0 cm³` ea  
  *Stage-2 intake floating arm belt pulleys (`Gates 258-3M-06`).*
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/pulleys/htd3m_33t_6mm_rex8.3mf` (QTY **4**) — **PETG-CF / PETG (REQUIRED — NO PLA), 100% infill** · `8.5 × 33.8 × 33.8 mm` · `5.3 cm³` ea  
  *Magazine gecko-1 & gecko-2 belt pulleys (`Gates 288-3M-06` & `294-3M-06`).*
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/pulleys/htd5m_20t_9mm_rex8.3mf` (QTY **6**) — **PETG-CF / PETG (REQUIRED — NO PLA), 100% infill** · `12.0 × 35.1 × 35.1 mm` · `7.1 cm³` ea  
  *Primary M5/M6 flywheel drive, M7 intake stage-1, and M8 magazine stage-1 pulleys (`260/270/290-5M-09`).*
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/pulleys/htd5m_32t_9mm_rex8.3mf` (QTY **1**) — **PETG-CF / PETG (REQUIRED — NO PLA), 100% infill** · `12.0 × 54.2 × 54.2 mm` · `20.9 cm³`  
  *Counter-wheel drive pulley paired with 16T pulley (`245-5M-09`, 2.0× overdrive).*

---

## 2. TIER 2 — **STRONGLY PREFER PETG-CF (Hood) / PETG or PLA+ (Exterior Impact & Swing Arms)**
*Why:* Takes repeated `9 m/s` ball hits, exterior robot-to-robot bumper impacts, or spring-loaded swing loads — avoid plain brittle PLA.

### 2A. MUST PRINT NOW (3 files)
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/variable_pitch_exit_hood_full.3mf` (QTY **1**) — **PETG-CF (STRONGLY RECOMMENDED; fallback PLA+ 5w/50% + print 1 spare)** · `72.3 × 108.8 × 150.0 mm` · `101.7 cm³`  
  *Stowable 159 mm flat hood with twin rear stiffening ribs & `+0.16 mm` slip-fit REX bore (`7.174 × 8.160 mm`).*
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/s1_servo_guard_cage.3mf` (QTY **1**) — **PETG or PLA+** *(front bumper hit zone)* · `60.4 × 63.1 × 93.0 mm` · `43.0 cm³`  
  *Fixes `1.27 mm` ear error from `6e47eb2` + adds 4 explicit upright holes.*
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/main_power_switch_impact_guard_cage.3mf` (QTY **1**) — **PETG or PLA+** *(R603.B switch guard)* · `41.7 × 54.0 × 64.0 mm` · `48.2 cm³`  
  *0.35 mm base adjustment + relocated mounting holes.*

### 2B. REWORK OK FROM `v111426n` OR Print Fresh (2 files)
- [ ] **`REWORK OK`** · `cad/3MF/v12/asymmetrical_funnel_wing_left_long.3mf` (QTY **1**) — **PETG or PLA+** *(front impact zone)* · `44.0 × 70.0 × 125.4 mm` · `63.0 cm³`  
  *Rework:* reuse `6e47eb2` 5.6 mm through-holes with `M4` + washer + nylock.
- [ ] **`REWORK OK`** · `cad/3MF/v12/asymmetrical_funnel_wing_right_short.3mf` (QTY **1**) — **PETG or PLA+** *(front impact zone)* · `38.0 × 70.0 × 125.3 mm` · `47.3 cm³`  
  *Rework:* reuse `6e47eb2` 5.6 mm through-holes with `M4` + washer + nylock.

### 2C. UNCHANGED / NO REPRINT — Keep From `v111426n` (or PETG / PLA+ if Starting Fresh) (5 files)
- [x] **`NO REPRINT (POSE ONLY)`** · `cad/3MF/v12/shooter_coaxial_swing_arm_left.3mf` (QTY **1**) — **PETG-CF / PETG / PLA+** · `6.0 × 34.8 × 83.0 mm` · `7.2 cm³`  
  *Identical geometry to `6e47eb2` (only rotated `3.85°` in CAD rest pose — keep existing!).*
- [x] **`NO REPRINT (POSE ONLY)`** · `cad/3MF/v12/shooter_coaxial_swing_arm_right.3mf` (QTY **1**) — **PETG-CF / PETG / PLA+** · `6.0 × 34.8 × 83.0 mm` · `7.2 cm³`  
  *Identical geometry to `6e47eb2` (only rotated `3.85°` in CAD rest pose — keep existing!).*
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/floating_intake_swing_arm_left.3mf` (QTY **1**) — **PETG-CF / PETG / PLA+** · `8.0 × 73.1 × 103.2 mm` · `14.9 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/floating_intake_swing_arm_right.3mf` (QTY **1**) — **PETG-CF / PETG / PLA+** · `8.0 × 73.1 × 103.2 mm` · `14.9 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/g407_front_lip_blocker_gate.3mf` (QTY **1**) — **PETG or PLA+** *(front ball/bumper impact)* · `79.3 × 126.8 × 236.0 mm` · `28.0 cm³`

---

## 3. TIER 3 — **PLA / PLA+ IS 100% FINE** *(or PETG if already loaded)*
*Why:* Zero motor heat and zero direct ramming loads. Standard PLA / PLA+ is stiffer and smoother (lower ball sliding friction in the J-Chute!) than plain PETG. Use `200–210 °C` iron temp for Ruthex inserts in PLA+ and keep the robot out of hot cars.

### 3A. MUST PRINT NOW (18 files)
**New 5-Piece Bolted J-Chute** *(replaces old 1-piece `unified_continuous_j_chute` — PLA/PLA+ slides smoother!)*
- [ ] **`MUST PRINT (NEW)`** · `cad/3MF/v12/j_chute_part1_upper_wall.3mf` (QTY **1**) — **PLA+ / PLA OK** · `23.9 × 119.8 × 132.0 mm` · `104.7 cm³`
- [ ] **`MUST PRINT (NEW)`** · `cad/3MF/v12/j_chute_part2_bend_lower_ramp.3mf` (QTY **1**) — **PLA+ / PLA OK** · `130.7 × 132.0 × 170.7 mm` · `233.6 cm³`
- [ ] **`MUST PRINT (NEW)`** · `cad/3MF/v12/j_chute_part3_front_ramp.3mf` (QTY **1**) — **PLA+ / PLA OK** · `74.2 × 150.5 × 200.0 mm` · `117.4 cm³` *(takes 6× Ruthex M3 inserts on side arms for `part4`!)*
- [ ] **`MUST PRINT (NEW)`** · `cad/3MF/v12/j_chute_part4_front_hanger_left.3mf` (QTY **1**) — **PLA+ / PLA OK** · `24.0 × 46.9 × 51.1 mm` · `12.1 cm³` *(ZERO inserts!)*
- [ ] **`MUST PRINT (NEW)`** · `cad/3MF/v12/j_chute_part4_front_hanger_right.3mf` (QTY **1**) — **PLA+ / PLA OK** · `24.0 × 46.9 × 51.1 mm` · `12.1 cm³` *(ZERO inserts!)*

**Shrouds, REV Hub Plates, Cradles, Foot Brackets, Servo Mounts & Shed Shields (13 files)**
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/sprung_magazine_shroud_left.3mf` (QTY **1**) — **PLA / PLA+ / PETG OK** *(translucent/violet optional)* · `29.0 × 186.5 × 248.0 mm` · `143.8 cm³`
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/sprung_magazine_shroud_right.3mf` (QTY **1**) — **PLA / PLA+ / PETG OK** *(translucent/violet optional)* · `29.0 × 186.5 × 248.0 mm` · `130.9 cm³` *(8.0 mm blind M3 insert boss for `gecko1` pin)*
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/rev_control_hub_mount_plate_right.3mf` (QTY **1**) — **PLA / PLA+ OK** · `35.9 × 99.3 × 143.9 mm` · `75.9 cm³`
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/rev_expansion_hub_mount_plate_left.3mf` (QTY **1**) — **PLA / PLA+ OK** · `9.0 × 133.0 × 184.0 mm` · `70.7 cm³` *(2× captive 2.8 mm M4 nut pockets)*
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/g409_sloped_deck_shed_shield_left.3mf` (QTY **1**) — **PLA / PLA+ OK** · `20.0 × 44.1 × 52.6 mm` · `14.4 cm³`
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/g409_sloped_deck_shed_shield_right.3mf` (QTY **1**) — **PLA / PLA+ OK** · `44.1 × 52.6 × 70.0 mm` · `113.1 cm³` *(2 bodies in one `.3mf`)*
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/turret_side_plate_foot_bracket_left.3mf` (QTY **1**) — **PLA+ / PLA OK** · `18.6 × 29.7 × 120.0 mm` · `40.9 cm³`
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/turret_side_plate_foot_bracket_right.3mf` (QTY **1**) — **PLA+ / PLA OK** · `18.6 × 29.7 × 120.0 mm` · `39.7 cm³`
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/turret_servo_cradle_s6_hood.3mf` (QTY **1**) — **PLA+ / PLA OK** · `52.2 × 56.9 × 66.0 mm` · `53.8 cm³`
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/s3_indexer_servo_bracket.3mf` (QTY **1**) — **PLA+ / PLA OK** · `33.0 × 35.0 × 70.0 mm` · `11.4 cm³`
- [x] ~~**`SKIP — NOT NEEDED`** · `cad/3MF/v12/odom_pod_left_x_rail_cradle.3mf`~~ — **DO NOT PRINT!** Replaced by direct-mount goBILDA 4-Bar Odometry Pod (`3110-0001-0002`) bolted straight to rear `1120` crossbar front wall!
- [x] ~~**`SKIP — NOT NEEDED`** · `cad/3MF/v12/odom_pod_center_y_strafe_rear_cradle.3mf`~~ — **DO NOT PRINT!** Replaced by direct-mount goBILDA 4-Bar Odometry Pod (`3110-0001-0002`) dropped straight INSIDE open-bottom rear `1120` crossbar!
- [ ] **`MUST PRINT (CHANGED)`** · `cad/3MF/v12/rev_main_power_switch_housing.3mf` (QTY **1**) — **PLA+ / PLA OK** · `27.1 × 33.0 × 47.5 mm` · `28.4 cm³`

### 3B. REWORK OK FROM `v111426n` OR Print Fresh (6 files)
- [ ] **`REWORK OK`** · `cad/3MF/v12/turret_ds_standoff_tube_left_-46.3mf` (QTY **1**) — **PLA+ / PLA OK** · `11.0 × 11.0 × 22.3 mm` · `1.8 cm³` — *Rework: trim old `24.0 mm` tube to `22.3 mm`.*
- [ ] **`REWORK OK`** · `cad/3MF/v12/turret_ds_standoff_tube_left_48.3mf` (QTY **1**) — **PLA+ / PLA OK** · `11.0 × 11.0 × 22.3 mm` · `1.8 cm³` — *Rework: trim old `_left_50` tube to `22.3 mm`.*
- [ ] **`REWORK OK`** · `cad/3MF/v12/turret_ds_standoff_tube_right_-60.3mf` (QTY **1**) — **PLA+ / PLA OK** · `11.0 × 11.0 × 27.3 mm` · `2.2 cm³` — *Rework: trim old `29.0 mm` tube to `27.3 mm`.*
- [ ] **`REWORK OK`** · `cad/3MF/v12/turret_ds_standoff_tube_right_48.3mf` (QTY **1**) — **PLA+ / PLA OK** · `11.0 × 11.0 × 27.3 mm` · `2.2 cm³` — *Rework: trim old `_right_50` tube to `27.3 mm`.*
- [ ] **`REWORK OK`** · `cad/3MF/v12/dfrobot_huskylens_mount_block.3mf` (QTY **1**) — **PLA+ / PLA OK** · `18.6 × 27.9 × 41.0 mm` · `9.6 cm³` — *Rework: elongate top hole `1 mm` (or `M3×20` + washer).*
- [ ] **`REWORK OK`** · `cad/3MF/v12/intake_upright_bearing_and_stop_plate_left.3mf` (QTY **1**) — **PLA+ / PLA OK** · `7.9 × 49.6 × 50.0 mm` · `13.2 cm³` — *Rework: reuse `6e47eb2` 5.6 mm holes w/ M4 + washer + nylock.*

### 3C. UNCHANGED FROM `v111426n` — Keep Existing (or Print in PLA / PLA+ if Starting Fresh) (16 files / 18 pcs)
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/gecko1_coaxial_swing_arm_on_m8.3mf` (QTY **1**) — **PLA+ / PLA OK** · `13.9 × 32.2 × 79.3 mm` · `8.9 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/gecko2_coaxial_swing_arm_left.3mf` (QTY **1**) — **PLA+ / PLA OK** · `6.0 × 61.7 × 64.8 mm` · `6.6 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/gecko2_coaxial_swing_arm_right.3mf` (QTY **1**) — **PLA+ / PLA OK** · `6.0 × 61.7 × 64.8 mm` · `6.6 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/indexer_stopper_gate_3prong_fingers.3mf` (QTY **1**) — **PLA+ / PLA OK** · `41.6 × 54.0 × 58.1 mm` · `7.3 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/intake_upright_bearing_and_stop_plate_right.3mf` (QTY **1**) — **PLA+ / PLA OK** · `49.6 × 50.0 × 53.4 mm` · `19.3 cm³` *(reused with external 10 mm head spacers!)*
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/pinpoint_v2_mount_plate.3mf` (QTY **1**) — **PLA+ / PLA OK** · `3.1 × 37.5 × 77.0 mm` · `8.7 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/robot_sign_left_slide_rail_bottom.3mf` (QTY **1**) — **PLA / PLA+ OK** · `6.0 × 24.0 × 177.0 mm` · `10.4 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/robot_sign_left_slide_rail_top.3mf` (QTY **1**) — **PLA / PLA+ OK** · `6.0 × 11.0 × 177.0 mm` · `6.7 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/robot_sign_right_slide_rail_bottom.3mf` (QTY **1**) — **PLA / PLA+ OK** · `6.0 × 24.0 × 177.0 mm` · `10.4 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/robot_sign_right_slide_rail_top.3mf` (QTY **1**) — **PLA / PLA+ OK** · `6.0 × 11.0 × 177.0 mm` · `6.7 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/sign_rail_bolt_spacer_left_-28_112.3mf` (QTY **1**) — **PLA / PLA+ OK** · `8.0 × 8.0 × 45.5 mm` · `1.6 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/sign_rail_bolt_spacer_left_-28_208.3mf` (QTY **1**) — **PLA / PLA+ OK** · `8.0 × 8.0 × 45.5 mm` · `1.6 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/sign_rail_bolt_spacer_left_4_112.3mf` (QTY **1**) — **PLA / PLA+ OK** · `8.0 × 8.0 × 45.5 mm` · `1.6 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/sign_rail_bolt_spacer_left_4_208.3mf` (QTY **1**) — **PLA / PLA+ OK** · `8.0 × 8.0 × 45.5 mm` · `1.6 cm³`
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/robot_sign_plate_149_red.3mf` (QTY **2**: left + right) — **PLA (AMS Multi-Color: Red + White)** · `4.0 × 78.0 × 174.0 mm` · `43.7 cm³` ea
- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/robot_sign_plate_149_blue.3mf` (QTY **2**: left + right) — **PLA (AMS Multi-Color: Blue + White)** · `4.0 × 78.0 × 174.0 mm` · `43.7 cm³` ea *(R401 requires both Red & Blue sets!)*

### 3D. NEW 49-Piece Printed Hardware Kit *(Saves `$28.67` in goBILDA Standoffs, Spacers & Acrylic Washers!)*
Drop ONE file into Bambu Studio (`~16 g`, `139 × 62 mm`, ~25 min, **100% infill**):
- [ ] **`NEW (OPTIONAL COST-SAVER)`** · `cad/3MF/v12/printed_hardware/ALL_PRINTED_HARDWARE_KIT_PLATE.3mf` — **PLA+ or PETG-CF, 100% infill** · `12.0 cm³` total
  * `2× shooter_spring_pin_sleeve_12mm.3mf` (`4.3 ID × 6.5 OD × 12 mm` — use w/ `M4×25` + nylock)
  * `1× gecko1_spring_pin_sleeve_18mm.3mf` (`3.3 ID × 6.0 OD × 18 mm` — use w/ `M3×25` + M3 washer)
  * `2× right_stop_plate_head_spacer_10mm.3mf` (`4.3 ID × 8.0 OD × 10 mm` — front `M4×75` external head spacer)
  * `2× intake_upper_stop_sleeve_24mm.3mf` (`4.3 ID × 8.0 OD × 24 mm` — use w/ `M4×40` L / `M4×90` rod R + nylocks)
  * `1× intake_lower_stop_sleeve_left_32mm.3mf` (`4.3 ID × 10.0 OD × 32 mm` — use w/ `M4×40` + nylock flush at `Y=95`)
  * `1× intake_lower_stop_sleeve_right_75mm.3mf` (`4.3 ID × 10.0 OD × 75 mm` — use w/ `M4` threaded rod + 2 nylocks)
  * `40× acrylic_m4_washer_1mm.3mf` (`4.3 ID × 9.0 OD × 1.0 mm` — acrylic & left sign shims ONLY; keep **metal** M4 washers on the 8× M5–M8 pinch bolts!)

---

## 4. TIER 4 — **TPU 95A REQUIRED (External Spool, NOT AMS)** (1 file / 5 pcs)

- [x] **`UNCHANGED (KEEP)`** · `cad/3MF/v12/floating_spoked_compliant_wheel_1.3mf` (QTY **5**) — **TPU 95A (REQUIRED — external spool)** · `20.0 × 47.0 × 47.0 mm` · `28.0 cm³` ea  
  *5 compliant spoked wheels on the floating intake stage-2 roller shaft.*

---

## 5. Laser-Cut Acrylic Recut Checklist (`1/4 in / 6.35 mm Cast Acrylic`)

Hand **`cad/LASER/FTC149_laser_cut_acrylic_plates_RECUT_ONLY.zip`** to the laser shop *(reuse your existing turret deck & left outer shear plate; zero tapping needed on recut plates!)*:
- [ ] **`MUST RECUT`** · `149_shooter_side_plate_LEFT_QTY2.dxf` (`240.0 × 171.7 mm`, QTY **2**) — extended counter-wheel arc slot (`+3.7 mm`) + new `4.5 mm` spring-pin hole at `(-76, 300)`
- [ ] **`MUST RECUT`** · `149_shooter_side_plate_RIGHT_QTY2.dxf` (`240.0 × 171.7 mm`, QTY **2**) — extended counter-wheel arc slot (`+3.7 mm`) + new `4.5 mm` spring-pin hole at `(-76, 300)`
- [ ] **`MUST RECUT`** · `149_shear_plate_RIGHT_QTY2.dxf` (`224.0 × 115.7 mm`, QTY **2**) — extended counter-wheel arc slot (`+3.7 mm`)
- [x] **`UNCHANGED (KEEP)`** · `149_turret_deck_QTY1.dxf` (QTY **1**) & `149_shear_plate_LEFT_QTY2.dxf` (QTY **2**) — keep existing plates from previous cut!

See **`docs/09_LEGO_ASSEMBLY_MANUAL.md`** / **`docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf`** for the full 30-step screw-by-screw guide and delta buy list.
