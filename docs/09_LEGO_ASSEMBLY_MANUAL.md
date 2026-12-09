# HIVE-QUEEN (FTC Team 149) — Step-by-Step LEGO-Style Assembly Manual

**CAD Master:** `HIVE QUEEN v111426zf` · **Mass:** `12.44 kg (27.4 lb)` · **Stowed (R102):** `444.0 × 447.6 × 441.6 mm` (`< 457.2 mm`)  
**Coordinate Frame:** `+X` = Front (Intake) · `+Y` = Left (Expansion Hub) · `+Z` = Up (Turret)

![HIVE QUEEN v111426zf Completed Robot](./assembly_images/step_00_hero_front_right.png)

---

## Step 0 — Pre-Assembly Bench Prep (Do Before Step 1)

Complete these four bench tasks before opening the chassis hardware bags:

1. **Press all Ruthex heat-set inserts into 3D-printed parts ONLY** *(never in cast acrylic!)*:
   * `M4 × 8.1` (`RX-M4x8.1`) into every `5.6 mm` boss hole (`39` total)
   * `M3 × 5.7` (`RX-M3x5.7`) into every `4.0 mm` boss hole (`45` total)
   * Soldering iron: **`250–260 °C`** for PETG / PETG-CF, **`200–210 °C`** if printed in PLA+. Press square and let cool under a flat metal surface.
2. **Hand-tap the 9 × `3.3 mm` holes in the cast acrylic turret deck (`149_turret_deck_QTY1`) to `M4 × 0.7`:**
   * **ACRYLIC RULE (CRITICAL):** Use **soapy water ONLY** as cutting lube — **NEVER petroleum oil, solvent, CA glue, or threadlocker (Loctite) near cast acrylic**, or it will craze and crack. Back the tap out every half-turn; leave protective paper on until assembly.
   * Always put a **flat washer under every screw head and nylock nut** touching acrylic, snug only (finger-tight + 1/4 turn).
3. **Prepare REX shafts & printed HTD pulleys:**
   * Cut 8 mm REX steel shafts to BOM lengths and deburr ends so `1611` bearings slide on freely by hand.
   * Drop **2 × M3 standard hex nuts** into every printed HTD pulley's captive slots and start **2 × `M3 × 6` set screws** (`AMZ-B09NM4FPPT`).
4. **Fastener & Loctite rules:**
   * **Blue Loctite 242:** Metal-to-metal ONLY (5203 motor mount screws, `2315` miter/hub clamps, `4001` servo couplers, `2808` threaded coupler stud). **NEVER on acrylic or plastic.**
   * **Nylock nuts** on every open through-bolt.

---

## Step 1 — Base Chassis Frame & Front Chute Hangers

> **ORDER TRAP #1 (CRITICAL):** Bolt **`j_chute_part4_front_hanger_left`** and **`_right`** to the inside walls of the front rails **NOW** — BEFORE installing the front drive axles and front `2315` miter gears! Once the front axles are installed, those rail holes are blocked.

![Step 1 — Base Chassis Frame & Front Chute Hangers](./assembly_images/step_01_chassis_hangers.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 2 | 17-Hole U-Channel (432 mm left & right rails) | `1120-0017-0432` |
| 3 | 10-Hole U-Channel (264 mm rear, mid, upper-rear crossbars) | `1120-0010-0264` |
| 4 | 5-Hole U-Channel (144 mm vertical towers, 2 rear + 2 mid) | `1120-0005-0144` |
| 4 | Quad Block Pattern Mount (43-2) | `1201-0043-0002` |
| 2 | Printed J-Chute Front Hangers (Left & Right) | `j_chute_part4_front_hanger_left/right.3mf` |
| 24+ | `M4 × 12` SHCS + M4 Nylock (channel joints & quad blocks) | `2800-0004-0012` + `2812-0004-0007` |
| 8 | `M4 × 16` SHCS + M4 Nylock (front chute hangers) | `2800-0004-0016` + `2812-0004-0007` |

### Instructions
- [ ] **1.1** Join the two 17-hole rails (`Y = ±156 mm`) with the **rear crossbar** (`X = -192 mm, Z = 48 mm`) and **mid crossbar** (`X = -24 mm, Z = 48 mm`) using `M4 × 12 + M4 nylock` at every corner. Check diagonals for squareness!
- [ ] **1.2** Bolt the **4 × Quad Block Pattern Mounts** (`1201-0043-0002`) onto the top of the rails at `X = -144 mm` (rear pair) and `X = -12 mm` (mid pair), then stand the **4 × 5-hole vertical towers** on them (`M4 × 12` into quad block threads).
- [ ] **1.3** Tie the two rear towers together across the top (`Z = 192 mm`) with the third **10-hole crossbar**.
- [ ] **1.4 (ORDER TRAP!)** Bolt `j_chute_part4_front_hanger_left` and `_right` to the **inner walls** of the left/right 17-hole rails at `(152, 32)`, `(160, 40)`, `(160, 56)`, `(168, 32)` using **`4 × M4 × 16 + M4 nylock`** per side. Make sure the `1.5 mm` recessed axle clearance notch faces the front axle bore at `(168, 48)`.

---

## Step 2 — 4-Wheel Miter-Gear Mecanum Drivetrain

![Step 2 — 4-Wheel Mecanum Drivetrain](./assembly_images/step_02_drivetrain.png)

![Step 2 Detail — Underside Miter Gear & Thrust Bearing Stack](./assembly_images/step_02b_miter_closeup.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 4 | 5203 Yellow Jacket 312 RPM Motors (M1–M4) | `5203-2402-0019` |
| 4 | Quad Block Pattern Mounts (motor mounts inside rails) | `1201-0043-0002` |
| 8 | 30T Steel Miter Gears (`2315`, 8 mm REX bore) | `2315-4008-0030` |
| 4 | 8 mm Thrust Bearings (`1613`, steel washers + ball cage) | `1613-0516-0008` |
| 8 | 8 mm REX Flanged Ball Bearings (`1611`) | `1611-0514-4008` |
| 4 | 96 mm Mecanum Wheels (2× Left, 2× Right — **X-pattern from above!**) | `3606-0014-0096` |
| 4 | Cut 8 mm REX Wheel Axles + `2910` collars / hubs | `2106-4008-*` |
| 32 | `M4 × 8` SHCS (blue Loctite on motor faces!) | `2800-0004-0008` |

### Instructions
- [ ] **2.1** Orient each 5203 drive motor so its **rear power/encoder cable exit faces DOWN** out of the rail's open bottom! (Front and rear motor caps share a `19.2 mm` gap at `X = 2.4..21.6 mm` — keep cables clean with no connectors inside the rail.)
- [ ] **2.2** Bolt each motor to its `1201` quad block (`4 × M4 × 8` + blue Loctite) and mount inside the 17-hole rails (`4 × M4 × 8` into quad block).
- [ ] **2.3** Slide a `2315` miter pinion onto each motor's 8 mm REX shaft (leave set-screw clamp slightly loose for phasing).
- [ ] **2.4** Seat **2 × `1611` flanged bearings** per wheel axle into the rail walls at `X = +168 mm` (front) and `X = -144 mm` (rear).
- [ ] **2.5** Slide each REX axle through the bearings, loading the **axle `2315` miter gear** and **`1613` thrust bearing** (sandwiched inside the miter gear's dished rear face against the inner rail bearing!).
- [ ] **2.6** Phase each miter gear pair by hand until it spins smoothly with zero bind, then torque the `2315` pinch clamps with **blue Loctite**.
- [ ] **2.7** Mount the 4 × 96 mm mecanum wheels outboard — **double-check roller orientation forms an `X` when viewed from directly above!**

---

## Step 3 — Lower Electronics, Odometry Pods & Battery Bay

> **ORDER TRAP #2 (CRITICAL):** Pre-assemble **BOTH REV hubs** onto their printed mount plates **BEFORE** bolting the plates to the vertical towers! The `M3` nylock nuts sit behind the plate and cannot be reached once mounted. Also drop and tape the **2 × M4 square nuts** into the left plate's captive pockets now!

![Step 3 — Lower Electronics & Battery Bay](./assembly_images/step_03_electronics_battery.png)

![Step 3 Detail — Underside 2-Pod Odometry Layout](./assembly_images/step_03b_odom_underside.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 1 | REV Control Hub (Right side, `-Y`) + Printed Right Plate | `REV-31-1595` + `rev_control_hub_mount_plate_right.3mf` |
| 1 | REV Expansion Hub (Left side, `+Y`) + Printed Left Plate | `REV-31-1153` + `rev_expansion_hub_mount_plate_left.3mf` |
| 2 | M4 Square Nuts (**sand 0.2 mm to 2.8 mm thick!**) | `2803-0007-0007` |
| 1 | goBILDA Pinpoint v2 + Printed 3.1 mm Mount Plate | `3110-0002-0001` + `pinpoint_v2_mount_plate.3mf` |
| 2 | goBILDA 4-Bar Odometry Pods + Left-X & Rear-Y Printed Cradles | `3110-0001-0001` + `odom_pod_*.3mf` |
| 1 | goBILDA Nested Battery Mount (`1209`) + 12V NiMH Battery | `1209-0016-0001` + `3100-0012-0020` |
| 8 | `M3 × 20` SHCS + M3 Nylock (REV hubs → printed plates) | `AMZ-B0FGV5FCBN` + `AMZ-B0CX16JZ6Z` |
| 14+ | `M4 × 10 BH` (plates → towers & odom cradles), `M4 × 12` / `M4 × 20` | `2802-0004-0010`, `2800-0004-0012/20` |

### Instructions
- [ ] **3.1 (ORDER TRAP!)** Verify M4 inserts are pressed into both hub mount plates (including the 2× M4 inserts at `(-28, 208)` and `(4, 208)` on the left plate's top tab). Sand **2 × `2803-0007-0007` M4 square nuts** `0.2 mm` down to `2.8 mm`, drop them into the left Expansion Hub plate's captive pockets at `(-28, 112)` and `(4, 112)`, and hold them in with a strip of masking tape!
- [ ] **3.2** Bolt the **REV Control Hub** onto `rev_control_hub_mount_plate_right` and the **REV Expansion Hub** onto `rev_expansion_hub_mount_plate_left` using **`4 × M3 × 20 + M3 nylock`** each (printed plates electrically isolate hubs from aluminum per **R605**!).
- [ ] **3.3** Bolt both hub plate assemblies onto the **inner faces** of the mid/rear towers using `M4 × 10 BH` from inside the tower channels (all tower inserts sit at `Z ≥ 110 mm`, cleanly above the quad blocks).
- [ ] **3.4** Mount **Pinpoint v2** on `pinpoint_v2_mount_plate` over the mid cross-channel (`3 × M4 × 12 + nylock` into channel, `2 × M4 × 20 + nylock` at overhang corners, `2 × M4 × 10 BH` thread-formed into PETG pilots).
- [ ] **3.5** Install both **4-bar odometry pods** into `odom_pod_left_x_rail_cradle` (`X = -95, Y = +110`) and `odom_pod_center_y_strafe_rear_cradle` (`X = -146.2, Y = 0`), clamping each pod's 8 mm REX pivot shaft cleanly so the pod body swings freely down onto the tiles (`M4 × 10 BH` into cradle inserts).
- [ ] **3.6** Bolt the **`1209` Nested Battery Mount** onto the rear crossbar (`4 × M4 × 12 + nylock`) and verify the 12V battery slides in cleanly with its XT30 lead exiting toward the rear-left (`+Y`).

---

## Step 4 — Intake Uprights, Bearing/Stop Plates & Hard Stops

> **BLIND-TAP & SPACER CHECK:** goBILDA `1516` 8 mm REX standoffs are **blind-tapped `9.0 mm` per end** (NOT through-tapped!). Follow the exact washer & external spacer stackups below so zero screws bottom out!

![Step 4 — Intake Uprights & Hard Stops](./assembly_images/step_04_intake_uprights_stops.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 2 | 4-Hole U-Channel Intake Uprights (120 mm, Left & Right) | `1120-0004-0120` |
| 2 | Printed Intake Upright Bearing & Stop Plates (Left & Right) | `intake_upright_bearing_and_stop_plate_left/right.3mf` |
| 2 | 8 mm REX Flanged Bearings (`1611`) | `1611-0514-4008` |
| 2 | 24 mm 8 mm REX Standoffs (upper hard stops) | `1516-4008-0240` |
| 2 | 32 mm 8 mm REX Standoffs (1 left + 1 right lower stop) | `1516-4008-0320` |
| 1 | 43 mm 8 mm REX Standoff (right lower stop extension) | `1516-4008-0430` |
| 1 | `M4 × 20` Threaded Rod — **TRIM 4 mm TO 16 mm!** | `2808-0004-0020` |
| 4 | 8 mm ID × 10 mm OD × 12 mm Steel Spacers (2 per lower stop) | `1522-0010-0120` |
| 2 | 4 mm ID × 6 mm OD × 10 mm External Head Spacers (right stop plate) | `1502-0006-0100` |
| — | `2 × M4 × 75`, `1 × M4 × 20`, `1 × M4 × 16`, `2 × M4 × 12`, `7 × M4 washers`, `2 × M4 nylock` | `2800-0004-*`, `2801-0004-0008` |

### Instructions
- [ ] **4.1** Bolt the two **4-hole intake uprights** vertically onto the front of the left and right 17-hole rails at `X = +156 mm` (`4 × M4 × 12 + nylock` per side). Seat one `1611` flanged bearing into each printed bearing/stop plate.
- [ ] **4.2 (Left Bearing & Upper Stop Plate):** Bolt `intake_upright_bearing_and_stop_plate_left` to the left upright:
  * Front hole `(172, 136)`: **`1 × M4 × 16 + M4 nylock`**.
  * Rear hole `(140, 136)`: **`1 × M4 × 20 + 2 × M4 washers`** threading **`8.0 mm`** cleanly into the `9.0 mm` blind-tapped **`1516-4008-0240`** upper stop standoff.
- [ ] **4.3 (Right Bearing & Upper Stop Plate — External Spacers!):** Bolt `intake_upright_bearing_and_stop_plate_right` through its `56 mm` upright+boss stack using **`2 × M4 × 75`** with a **`1502-0006-0100` (10 mm) spacer under BOTH bolt heads** outside the right upright web (`Y = -180..-190`):
  * Front hole `(172, 136)`: protrudes `9.0 mm` inboard into **`M4 nylock`** (`7 mm` clear of the right intake arm).
  * Rear hole `(140, 136)`: add **`1 × M4 washer`** under the head → threads **`8.2 mm`** cleanly into the `9.0 mm` blind-tapped **`1516-4008-0240`** upper stop standoff.
- [ ] **4.4 (Lower Hard Stops at `(164, 104)`):**
  * **Left:** Bolt **`1516-4008-0320`** into the upright M4 hole with **`M4 × 12 + 2 × M4 washers`** (`7.9 mm` engagement) and sleeve with **2 × `1522-0010-0120`** spacers.
  * **Right:** Trim **`2808-0004-0020`** threaded rod `4 mm` down to **`16 mm`**, join **`1516-4008-0430` + `1516-4008-0320`** end-to-end (`8.0 mm/side` + **blue Loctite**), sleeve with **2 × `1522-0010-0120`**, and bolt to the right upright with **`M4 × 12 + 2 × M4 washers`**.

---

## Step 5 — Floating Compliant Intake, M7 Motor & HTD-5M Belts

![Step 5 — Floating Compliant Intake & M7 Split-Clamp Drive](./assembly_images/step_05_intake_roller_m7.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 1 | 5203 Yellow Jacket **1150 RPM** Motor (M7) | `5203-2402-0005` |
| 1 | Printed M7 Cylindrical Split-Clamp Saddle (**PETG-CF!**) | `m7_intake_motor_clamp_saddle_left.3mf` |
| 2 | Printed Floating Intake Swing Arms (Left & Right) | `floating_intake_swing_arm_left/right.3mf` |
| 5 | Printed Spoked TPU 95A Compliant Wheels (47 mm) | `floating_spoked_compliant_wheel_1.3mf` (×5) |
| 4 | Printed HTD-5M 20T Pulleys (8 mm REX, w/ M3 nuts + `M3×6` grubs) | `htd5m_20t_9mm_rex8.3mf` (×4) |
| 1 / 1 | HTD-5M Belts: **215 mm** (stage 1) & **260 mm** (stage 2) | `3412-0009-0215` & `Goodyear 260-5M-9` |
| 4 | 8 mm REX Flanged Bearings (`1611`) + Cut REX Shafts & Collars | `1611-0514-4008`, `2106-4008-*` |
| 4 / 2 | `4 × M4 × 10 BH` (rail bolts) · `2 × M4 × 30 + 4 × M4 washers + 2 × M4 nylock` (pinch bolts) | `2802-0004-0010`, `2800-0004-0030` |

### Instructions
- [ ] **5.1** Bolt `m7_intake_motor_clamp_saddle_left` onto the left 17-hole rail using **`4 × M4 × 10 BH`** low-profile button-head screws (clears the M1 drive motor inside the rail!).
- [ ] **5.2** Slide **M7 (1150 RPM)** into the Ø36.4 mm cylindrical split-clamp collar (`10..31 mm` from motor face) and tighten **`2 × M4 × 30 + 2 × M4 washers + M4 nylock`** pinch bolts across the 20 mm split ears — **place the bolt heads on the `-X` (rear) side** for unobstructed 3 mm hex-key access!
- [ ] **5.3** Assemble the floating front roller: slide the **5 × spoked TPU compliant wheels** + `20T` pulley onto the front 8 mm REX shaft, seat `1611` bearings into both `floating_intake_swing_arm` hubs, and capture the shaft between the two arms.
- [ ] **5.4** Install the left driven pivot stub (`2 × 20T` pulleys at `Y = 61.6` & `Y = 92.0`) and right pivot stub through the Step 4 upright bearings, looping the **`215 mm` stage-1 belt** (`M7 → pivot`) and **`260 mm` stage-2 belt** (`pivot → front roller`) simultaneously!
- [ ] **5.5** Verify the floating intake swings smoothly between the lower hard stops (rest `Z_low`) and upper hard stops (`Z_high = 116.5 mm` for 92 mm NECTAR) with zero belt rub.

---

## Step 6 — Asymmetrical Funnel Wings, S1 Guard & G407 Lip Blocker

![Step 6 — Funnel Wings, S1 Guard Cage & G407 Blocker](./assembly_images/step_06_funnel_s1_blocker.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 2 | Printed Asymmetrical Funnel Wings (Left Long & Right Short) | `asymmetrical_funnel_wing_left_long/right_short.3mf` |
| 1 | Printed S1 Servo Guard Cage | `s1_servo_guard_cage.3mf` |
| 1 | goBILDA Dual-Mode Servo (S1, standard 300° mode) + `4001` Coupler | `2000-0025-0002` + `4001-0025-4008` |
| 1 | Printed G407 Front Lip Blocker Gate + 2 × `1611` Bearings + REX Stubs | `g407_front_lip_blocker_gate.3mf`, `1611-0514-4008` |
| 4 / 4 / 4 | `4 × M3 × 8` (S1 ears), `4 × M4 × 12 + nylock` (S1 cage), `M4 × 16 + nylock` (funnels) | `2800-0003-0008`, `2800-0004-0012/16` |

### Instructions
- [ ] **6.1** Bolt `asymmetrical_funnel_wing_left_long` (`X_max = 228 mm`) and `asymmetrical_funnel_wing_right_short` (`X_max = 222 mm`) to the front rail faces (`M4 × 16 + nylock`).
- [ ] **6.2** Mount **S1 (`lipGate`)** inside `s1_servo_guard_cage` (`4 × M3 × 8` into ear inserts), then bolt the guard cage to the **front wall of the left intake upright** (`4 × M4 × 12 + nylock`).
- [ ] **6.3** Seat the G407 blocker bearings at `(156, 168)`, slip the `g407_front_lip_blocker_gate` onto its REX stubs, and fit the **`4001-0025-4008` REX coupler** onto S1's spline (**leave pinch clamp snug-loose** until servo power-up calibration in Step 12!).

---

## Step 7 — S3 Indexer Servo & 5-Piece Bolted J-Chute

> **ORDER TRAP #3 (CRITICAL):** Mount **`s3_indexer_servo_bracket` + S3 servo** onto the mid cross-channel **BEFORE** dropping J-chute pieces 1–3 into the chassis! Once the J-chute bend is installed, the S3 channel bolts are covered.

![Step 7 — S3 Indexer Servo & 5-Piece J-Chute](./assembly_images/step_07_s3_jchute.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 1 | Printed S3 Indexer Servo Bracket + S3 Servo + `4001` Coupler | `s3_indexer_servo_bracket.3mf`, `2000-0025-0002`, `4001-0025-4008` |
| 3 | Printed J-Chute Pieces 1, 2 & 3 | `j_chute_part1_upper_wall.3mf`, `part2`, `part3` |
| 1 | REV Color Sensor V3 (`lipColor`) | `REV-31-1557` |
| 1 | Printed 3-Prong Indexer Stopper Gate + 8 mm REX Shaft | `indexer_stopper_gate_3prong_fingers.3mf` |
| 14+ | `4 × M3 × 10` (S3), `4 × M4 × 16 + nylock` (S3 bracket & mid saddle), `12 × M3 × 12` (seams & hangers), `2 × M3 × 8` (lip sensor), `M4 × 10 BH` (rear collar) | `2800-0003-*`, `2800-0004-*` |

### Instructions
- [ ] **7.1 (ORDER TRAP!)** Mount **S3 (`indexerGate`)** to `s3_indexer_servo_bracket` (`4 × M3 × 10` into ear inserts) and bolt the bracket onto the **mid cross-channel** (`4 × M4 × 16 + nylock`).
- [ ] **7.2 (Bench Subassembly):** Press 4 × M3 inserts into `part1`'s Seam-A splice plate and 4 × M3 inserts into `part3`'s Seam-B side bosses. Join `part1 + part2 + part3` on the bench using **`4 × M3 × 12`** per seam (`8` screws total).
- [ ] **7.3** Bolt the **Lip Color Sensor V3 (`lipColor`)** onto `j_chute_part3`'s front left pad (`2 × M3 × 8`).
- [ ] **7.4** Drop the assembled J-chute into the chassis: lap `part3`'s front arms onto the Step 1 **`part4` hangers** (`M3 × 12` into inserts), bolt the rear collar to the upper rear crossbar (`M4 × 10 BH` into inserts), and bolt the mid saddle (`M4 × 16 + nylock`).
- [ ] **7.5** Slide the **3-prong indexer gate** onto its REX shaft beneath `part2` so the 3 fingers sweep cleanly through the floor slits, and connect it to S3 with the `4001` coupler (leave clamp loose until Step 12 calibration).

---

## Step 8 — Magazine Shrouds, Gecko 1 & 2 Arms, Springs & M8 Drive

![Step 8 — Magazine Shrouds, Gecko Arms & M8 Drive](./assembly_images/step_08_magazine_geckos_m8.png)

![Step 8 Detail — Right-Side HTD-3M 3-Belt Stack & Gecko 1/2 Springs](./assembly_images/step_08b_magazine_belts_closeup.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 2 | Printed Sprung Magazine Shrouds (Left & Right, Violet/Translucent) | `sprung_magazine_shroud_left/right.3mf` |
| 2 | 72 mm goBILDA Gecko Wheels (Gecko 1 & Gecko 2) + REX Shafts/Spacers | `3612-4008-0072` |
| 3 | Printed Coaxial Swing Arms (1× Gecko 1, 2× Gecko 2) | `gecko1_coaxial_swing_arm_on_m8.3mf`, `gecko2_coaxial_swing_arm_left/right.3mf` |
| 1 / 1 | `1502-0006-0180` (6×18 mm spacer) + `M3 × 25` + **M3 flat washer** (Gecko 1 fixed pin!) | `1502-0006-0180` + `AMZ-B0FGV5FCBN` |
| 1 / 1 | Gecko 1 Extension Spring + Gecko 2 Torsion Return Spring | `AMZ-B0GJZ8Q32D`, `AMZ-B0CR864MWT` |
| 1 | 5203 Yellow Jacket **1150 RPM** Motor (M8) | `5203-2402-0005` |
| 1 / 1 | M8 Rail Saddle + Printed Outboard Double-Shear Split-Clamp (**PETG-CF!**) | `m8_magazine_motor_clamp_saddle_right.3mf`, `magazine_outboard_double_shear_plate_right.3mf` |
| 4 / 2 | Printed HTD-3M Pulleys: **4 × 33T** & **2 × 32T** (6 mm belt, 8 mm REX) | `htd3m_33t_6mm_rex8.3mf`, `htd3m_32t_6mm_rex8.3mf` |
| 2 / 1 | Gates HTD-3M 6 mm Belts: **2 × `213-3M-06`** (B1 & B3) + **1 × `258-3M-06`** (B2) | `MDS 213-3M-06`, `MDS 258-3M-06` |
| 4 / 2 | `4 × M4 × 10 BH` (M8 rail clamp) · `2 × M4 × 30 + 4 × M4 washers + 2 × M4 nylock` (M8 pinch) | `2802-0004-0010`, `2800-0004-0030` |

### Instructions
- [ ] **8.1** Verify the **8.0 mm deep blind M3 insert** is seated flush in `sprung_magazine_shroud_right` at `(145.4, -61, 81.6)` (`2.0 mm` solid wall before the ball corridor). Anchor `gecko1_spring_fixed_pin` with **`M3 × 25` + `7 mm` OD M3 flat washer + `1502-0006-0180` (6 × 18 mm spacer)** (`6.5 mm` thread engagement; washer cleanly retains the spacer and spring hook!).
- [ ] **8.2** Install both magazine shrouds (`Y = ±51 mm` inner ball walls) onto the J-chute flanges, seating the J2 shroud bearings at `(32.2, 158.4)`.
- [ ] **8.3** Install **M8 (1150 RPM)** onto `m8_magazine_motor_clamp_saddle_right` (`4 × M4 × 10 BH` on right rail) and slide `magazine_outboard_double_shear_plate_right`'s Ø36.4 mm split-clamp collar onto M8's gearbox (`6..31 mm` from face); tighten **`2 × M4 × 30 + 2 × M4 washers + M4 nylock`** pinch bolts.
- [ ] **8.4 (3-Belt Right Stack):** Assemble the 3 exact-length HTD-3M belts in order from inboard to outboard:
  * **Lane `Y = -59.8 mm` (B1 & B3):** `33T` on M8 → `213-3M-06` → `33T` on Gecko 1; `33T` on J2 → `213-3M-06` → `33T` on Gecko 2.
  * **Lane `Y = -75.2 mm` (B2):** `32T` on M8 → `258-3M-06` → `32T` on J2 jackshaft.
- [ ] **8.5** Hook the **Gecko 1 extension spring** between `gecko1_spring_arm_pin` and the anchored `1502-0006-0180` pin, and seat the **Gecko 2 torsion spring** on J2's outboard stub (`Y = -82.5 mm`; bend leg to `90°` if using a `180°` stock spring). Test that both gecko wheels lift smoothly for a 92 mm NECTAR and snap back cleanly for 71 mm POLLEN!

---

## Step 9 — Cast Acrylic Turret Deck & Under-Deck 3125 Servo Injector

> **ORDER TRAP #4 (CRITICAL):** Mount the **`3125-0001-0001` Servo Power Injector** to the **UNDERSIDE** of the cast acrylic turret deck **BEFORE** bolting the deck down onto the 4 chassis towers!  
> **ACRYLIC RULE:** Flat washer under EVERY screw head & nylock on acrylic. **ZERO Loctite / solvent near acrylic!**

![Step 9 — Cast Acrylic Turret Deck & Under-Deck 3125 Injector](./assembly_images/step_09_deck_injector.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 1 | Laser-Cut Cast Acrylic Turret Deck (1/4 in / 6.35 mm, 9 holes pre-tapped M4!) | `149_turret_deck_QTY1.dxf` |
| 1 | goBILDA Servo Power Injector (`3125-0001-0001`) | `3125-0001-0001` |
| 4 | `M4 × 14` SHCS + 4 × M4 Washers (3125 injector into tapped deck holes) | `2800-0004-0014` + `2801-0004-0008` |
| 7 / 5 | `M4 × 16 + washers + nylock` (open deck-to-tower holes) · `M4 × 8` (up from inside channels into tapped deck holes) | `2800-0004-0016`, `2800-0004-0008` |

### Instructions
- [ ] **9.1** Peel back protective paper only around the mounting zones (or peel cleanly now if ready). Verify all 9 × `3.3 mm` holes are smoothly tapped `M4 × 0.7` (soapy water cleaned & dried).
- [ ] **9.2 (ORDER TRAP!)** Bolt **`3125-0001-0001` Servo Power Injector** underneath the deck at `(6/-26, 82.2/114.2)` using **`4 × M4 × 14 + 4 × M4 flat washers`** threaded dry & snug into the tapped deck holes.
- [ ] **9.3** Lower the acrylic deck onto the 4 vertical towers (`Z = 216.0..222.35 mm`) and fasten with `M4 × 16 + M4 washers + M4 nylock` at open clearance holes and `M4 × 8` driven upward from inside the tower channels into the tapped deck holes. Snug only (finger-tight + 1/4 turn)!

---

## Step 10 — Acrylic Shooter Side Plates, Feet, Spring Pins & M5/M6 Motors

![Step 10 — Acrylic Shooter Side Plates & M5/M6 1620 RPM Motors](./assembly_images/step_10_turret_walls_m5m6.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 2 | Laser-Cut Cast Acrylic Shooter Side Plates (Left & Right, **RECUT v111426zf!**) | `149_shooter_side_plate_LEFT/RIGHT_QTY2.dxf` |
| 2 | Printed Turret Side Plate Foot Brackets (Left & Right) | `turret_side_plate_foot_bracket_left/right.3mf` |
| 6 | 8 mm REX Flanged Ball Bearings (`1611`, slip fit by hand!) | `1611-0514-4008` |
| 2 | `1501-0006-0120` (6×12 mm M4 Standoffs — anchored spring pins at `(-76, 300)`) | `1501-0006-0120` |
| 2 / 2 | `2 × M4 × 12 BH` (inboard) + **`2 × M4 × 6 BH`** (outboard keeper) + 4 × M4 Washers | `2802-0004-0012`, `2802-0004-0006` |
| 2 | Printed M5 & M6 Cylindrical Split-Clamp Saddles (**PETG-CF!**) | `turret_flywheel_motor_saddle_left_m5/right_m6.3mf` |
| 2 | 5203 Yellow Jacket **1620 RPM** Motors (M5 Front, M6 Counter) | `5203-2402-0003` |
| 6 / 4 | `6 × M3 × 12 + M3 washers` (plates→feet) · `4 × M3 × 20 + M3 washers` (feet→deck→shroud inserts) | `2800-0003-0012`, `AMZ-B0FGV5FCBN` |
| 5 / 3 / 4 | `5 × M4 × 25 + washers + nylock` & `3 × M4 × 14 + washers` (saddles→deck) · `4 × M4 × 30 + 8 × washers + 4 × nylock` (M5/M6 pinch) | `2800-0004-0025/14/30` |

### Instructions
- [ ] **10.1** Slide **3 × `1611` flanged bearings** by hand into each acrylic shooter side plate's `14.1 mm` bores (NEVER press or hammer! If loose, wrap 1 layer of Kapton tape — never CA glue).
- [ ] **10.2** Bolt each acrylic side plate to its printed foot bracket (`3 × M3 × 12 + M3 washers` from inside the shooter box), then bolt each foot through the acrylic deck into the magazine shroud top inserts (`2 × M3 × 20 + M3 washers` per side).
- [ ] **10.3 (Anchored Shooter Spring Fixed Pins at `(-76, 300)`):** Bolt one **`1501-0006-0120`** standoff through the `4.5 mm` hole in each acrylic side plate:
  * **INBOARD** (inside ball corridor): `M4 × 12 BH + M4 washer` (`4.85 mm` into standoff, `6 mm` clear of 92 mm NECTAR).
  * **OUTBOARD** (spring hook keeper): **`M4 × 6 BH + M4 washer`** (`5.20 mm` into standoff → `4.85 + 5.20 = 10.05 < 12.0 mm`, **zero internal collision!**).
- [ ] **10.4** Bolt `turret_flywheel_motor_saddle_left_m5` and `_right_m6` onto the acrylic deck (`5 × M4 × 25 + M4 washers + M4 nylock` at through-holes, `3 × M4 × 14 + M4 washers` into tapped deck holes).
- [ ] **10.5** Slide the two **1620 RPM (`5203-2402-0003`)** motors into their Ø36.4 mm cylindrical split-clamp collars (`10..31 mm` from face) and tighten **`2 × M4 × 30 + 2 × M4 washers + M4 nylock`** pinch bolts per saddle.

---

## Step 11 — Dual-Steel Flywheel Shaft, Counter-Wheel Arms, Springs & Belts

![Step 11 — Flywheel Shaft, Counter-Wheel Arms & Shooter Belts](./assembly_images/step_11_flywheels_counter_belts.png)

![Step 11 Detail — Right-Side M6 32T→16T Belt, Arc Slot & Return Spring](./assembly_images/step_11b_shooter_right_closeup.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 1 / 1 | 96 mm Rhino Wheel (front main) + 72 mm Counter-Wheel (rear topspin) | `3619-0014-0096` + `3612-4008-0072` |
| 2 / 4 | `1313` Flywheel Hubs (**drill 4 tapped M4 holes to `4.2 mm`!**) + 4 × Steel Flywheel Plates (`3628`) | `1313-1632-4008` + `3628-0032-0082` |
| 2 | Printed Shooter Coaxial Swing Arms (Left & Right) + 4 × `1611` Bearings | `shooter_coaxial_swing_arm_left/right.3mf`, `1611-0514-4008` |
| 2 | Shooter Return Extension Springs (`30–32 mm` free length from kit, `~4–8 N/side`) | `AMZ-B0GJZ8Q32D` |
| 2 / 1 / 1 | Pulleys: **2 × 20T** (left 1:1) · **1 × 32T** (M6) · **1 × 16T** (`htd5m_16t_9mm_rex8.3mf` PETG-CF backup while `3417-4008-0016` OOS!) | `htd5m_20t/32t/16t_9mm_rex8.3mf` |
| 1 / 1 | HTD-5M 9 mm Belts: **`260-5M-9`** (left M5→front) & **`3412-0009-0245`** (right M6→counter) | `Goodyear 260-5M-9`, `3412-0009-0245` |
| 8 | `M4 × 16` SHCS + M4 Nylock (flywheel stacks) + Cut REX Shafts & Spacers | `2800-0004-0016` + `2812-0004-0007` |

### Instructions
- [ ] **11.1 (Dual Steel Flywheel Stacks):** Drill the 4 tapped M4 holes in each `1313-1632-4008` hub through to **`4.2 mm`**. Stack 2 × `3628-0032-0082` steel plates per side with **both counterbores facing OUTWARD (clocked 45°)** and clamp flush with **`4 × M4 × 16 + M4 nylock`** per side.
- [ ] **11.2** Load the **main 8 mm REX shaft** at `(32, 324)` with the **96 mm Rhino wheel** centered, flanked by both steel flywheel stacks and inner spacers, passing cleanly through both acrylic side-plate bearings.
- [ ] **11.3** Assemble the **coaxial counter-wheel** on its `shooter_coaxial_swing_arm_left/right` arms (pivoting coaxially around M6's axis at `(-107.7, 264.9)` for **zero belt stretch!**) with the **72 mm counter-wheel** riding through the enlarged `v111426zf` arc slots at `67.5 mm` rest nip.
- [ ] **11.4** Install the **left HTD-5M 1:1 drive** (`20T` on M5 → `260-5M-9` → `20T` on main shaft at `Y = +77.2`) and **right HTD-5M 2:1 overdrive** (`32T` on M6 → `245 mm` belt → `16T` on counter shaft at `Y = -81.2`). *(If using printed `htd5m_16t_9mm_rex8.3mf`, verify `M3 × 6` set-screw tips sit recessed below the tooth groove bottom before wrapping the belt!)*
- [ ] **11.5** Hook the **left & right shooter extension springs** (`30–32 mm` free length) between `shooter_spring_arm_pin` and Step 10's `(-76, 300)` `1501-0006-0120` fixed pins (re-install the outboard `M4 × 6 BH + washer` keeper to trap the hook). Verify 71 mm POLLEN grips firmly and 92 mm NECTAR opens the arm cleanly!

---

## Step 12 — Acrylic Double-Shear Plates, PETG-CF Hood & S6 Servo

> **FLIPPED SCREW DIRECTION (CRITICAL):** All 4 double-shear standoff bolts go **INBOARD → OUTBOARD** with low-profile **button-head screws + M4 washer INSIDE** the shooter box (so they clear 92 mm NECTAR balls) and **M4 washer + M4 nylock OUTSIDE** the shear plates!

![Step 12 — Double-Shear Plates, PETG-CF Hood & S6 Servo](./assembly_images/step_12_shear_hood_s6.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 2 | Laser-Cut Cast Acrylic Double-Shear Plates (Left REUSED, Right **RECUT v111426zf!**) | `149_shear_plate_LEFT/RIGHT_QTY2.dxf` |
| 4 | Printed Double-Shear Standoff Tubes (`22.3 mm` left × 2, `27.3 mm` right × 2) | `turret_ds_standoff_tube_*.3mf` |
| 2 | 8 mm REX Flanged Bearings (`1611`, slip fit in shear plates) | `1611-0514-4008` |
| 2 / 2 | **`2 × M4 × 45 BH`** (left) · **`2 × M4 × 50 BH`** (right) + 8 × M4 Washers + 4 × M4 Nylock | `2802-0004-0045/50`, `2801-0004-0008` |
| 1 | Printed **PETG-CF** Twin-Ribbed Stowable Hood + 2 × REX Stub Shafts | `variable_pitch_exit_hood_full.3mf` |
| 1 | Printed S6 Hood Servo Cradle + S6 Servo + `4001` REX Coupler | `turret_servo_cradle_s6_hood.3mf`, `2000-0025-0002`, `4001-0025-4008` |
| 4 / 3 | `4 × M3 × 10` (S6 ears) · `3 × M3 × 12 + M3 washers` (cradle → right acrylic side plate) | `2800-0003-0010/12` |

### Instructions
- [ ] **12.1** Slide one `1611` flanged bearing by hand into each acrylic double-shear plate's `14.1 mm` bore.
- [ ] **12.2 (FLIPPED BOLTS!)** Place the 4 printed standoff tubes between each side plate and shear plate, slide the shear plates onto the protruding main shaft ends, and drive **`M4 × 45 BH + M4 washer`** (left) and **`M4 × 50 BH + M4 washer`** (right) from **INSIDE the shooter box outward**, securing with **`M4 washer + M4 nylock`** outside the shear plates (snug only!).
- [ ] **12.3** Slide the **PETG-CF `variable_pitch_exit_hood_full`** onto its left & right 8 mm REX hinge stubs at `(-116, 382)` (the widened `+0.16 mm` slip-fit bore slides on smoothly without splitting the boss!).
- [ ] **12.4** Mount **S6 (`hoodPitch`)** into `turret_servo_cradle_s6_hood` (`4 × M3 × 10` into ear inserts) and bolt the cradle to the right acrylic side plate (`3 × M3 × 12 + M3 washers`).
- [ ] **12.5 (Servo Zero & Clamp — S1, S3 & S6):** Power up `HiveQueenHardwareTest`, drive **S1, S3, and S6** to their calibrated rest positions, hold each mechanism at its rest stop (**S1** lip blocker stowed, **S3** gate closed, **S6** hood stowed at **`24°`** inside the 18 in cube), verify unobstructed `24–80°` hood sweep, then tighten all three `4001` coupler clamps with **blue Loctite**!

---

## Step 13 — Magazine Ball Sensors & HuskyLens Vision

![Step 13A — Left Shroud Ball Sensors (Outer Left Frame Hidden for Clarity)](./assembly_images/step_13a_left_sensors.png)

![Step 13B — HuskyLens Vision Mount on Right Acrylic Shear Plate](./assembly_images/step_13b_huskylens.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 1 | REV Color Sensor V3 (`throatColor`, queue slot 1) | `REV-31-1557` |
| 2 | REV 2m Distance Sensors (`ballCount1` slot 2, `ballCount2` slot 3) | `REV-31-1505` |
| 1 | DFRobot HuskyLens (`SEN0305`) + Printed `38°` L-Bracket | `DFRobot SEN0305` + `dfrobot_huskylens_mount_block.3mf` |
| 6 / 2 / 2 | `6 × M3 × 8` (left shroud sensors) · `2 × M3 × 10` (HuskyLens ears) · `2 × M3 × 20 + M3 washers + M3 nylock` (L-bracket → right shear plate) | `2800-0003-0008/10`, `AMZ-B0FGV5FCBN`, `AMZ-B0CX16JZ6Z` |

### Instructions
- [ ] **13.1** Bolt **`throatColor`** (slot 1, upper window), **`ballCount1`** (slot 2, mid window), and **`ballCount2`** (slot 3, lower window) behind the left violet magazine shroud windows using **`2 × M3 × 8`** each (looking cleanly across the 102 mm ball corridor).
- [ ] **13.2** Bolt the **HuskyLens** onto `dfrobot_huskylens_mount_block` (`2 × M3 × 10` into ear inserts, pitched `38°` nose-up toward overhead CELL AprilTags), then bolt the L-bracket onto the outboard face of the right acrylic double-shear plate using **`2 × M3 × 20 + M3 flat washers + M3 nylock`** (snug only!).

---

## Step 14 — Main Power Switch, G409 Deck Shed Shields & Full Wiring

> **WIRING CHECK:** All 6 I2C sensors MUST go to **6 separate I2C buses** (fixed duplicate addresses!). Re-pin the **100 cm REV JST-PH cable** for HuskyLens (Gravity 4-pin order ≠ REV 4-pin order: verify `+5V/3.3V, GND, SDA/T, SCL/R` before powering on!).

![Step 14 — Main Power Switch Guard & G409 Sloped Deck Shed Shields](./assembly_images/step_14_switch_sheds.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 1 | REV Main Power Switch + Printed Switch Housing + Impact Guard Cage | `REV-31-1387`, `rev_main_power_switch_housing.3mf`, `main_power_switch_impact_guard_cage.3mf` |
| 2 | Printed G409 Sloped Deck Shed Shields (Left & Right) | `g409_sloped_deck_shed_shield_left/right.3mf` |
| 15 / 3 | `M3 × 12 + M3 washers` (deck guards & housing through acrylic) · `3 × M3 × 8` (switch faceplate) | `2800-0003-0012/08`, `AMZ-B0FGV5FCBN` |

### Instructions
- [ ] **14.1** Bolt `rev_main_power_switch_housing`, `main_power_switch_impact_guard_cage`, and both `g409_sloped_deck_shed_shield_left/right` (40° ball-shedding roofs per **G409**) onto the acrylic deck (`M3 × 12 + M3 washers` from underneath into printed inserts). Fasten the `REV-31-1387` switch faceplate into the housing with `3 × M3 × 8`.
- [ ] **14.2** Wire power, motors, servos, and all 6 I2C sensors per the verified map below (keep wires clipped every ~80 mm, out of belt planes and the 102 mm ball corridor, and ≥ 15 mm off the tiles):

| Subsystem | Device / Config Name | Hub & Port | Cable |
|---|---|---|---|
| **Power (12V)** | Battery → Switch → Exp Hub → Ctrl Hub → 3125 Injector | XT30 daisy-chain (+ RS485 Exp↔Ctrl) | 3× 50 cm XT30 (`REV-31-1394-PK2`), 50 cm RS485 (`REV-31-1418-PK2`) |
| **Motors (Left)** | `fl` (M1), `bl` (M2), `shooterFront` (M5), `intake` (M7) | **Expansion Hub** Motors `0, 1, 2, 3` | 300 mm bullet ext + JST-VH; **encoders required on M5 & M7** |
| **Motors (Right)** | `fr` (M3), `br` (M4), `shooterRear` (M6), `magazine` (M8) | **Control Hub** Motors `0, 1, 2, 3` | 300 mm bullet ext + JST-VH; **encoders required on M6 & M8** |
| **Servos (6V)** | `lipGate` (S1), `indexerGate` (S3), `hoodPitch` (S6) | **Expansion Hub** Servos `0, 1, 2` → **3125 Injector** Out `1, 2, 3` | 600 / 300 / 900 mm ext + 3× 300 mm input leads |
| **I2C (Ctrl Hub)** | `pinpoint` (`0x31`) · `huskylens` (`0x32`) | **Control Hub I2C 1** · **Control Hub I2C 2** *(Bus 0 = internal IMU)* | 300 mm JST-PH · **100 cm re-pinned JST-PH** |
| **I2C (Exp Hub)** | `lipColor` (`0x52`) · `throatColor` (`0x52`) · `ballCount1` (`0x29`) · `ballCount2` (`0x29`) | **Expansion Hub I2C 0, 1, 2, 3** *(4 distinct buses!)* | 50 cm / 30 cm / 30 cm / 50 cm JST-PH |
| **Odometry** | Left X-Pod → Pinpoint X · Rear Y-Pod → Pinpoint Y | **Pinpoint v2** X & Y ports | 2× 600 mm JST-PH to XH (`3801-0709-0600`) |

---

## Step 15 — Alliance `149` Robot Signs & Final Bench Sign-Off

![Step 15 — Completed HIVE-QUEEN v111426zf (Front-Left)](./assembly_images/step_15_signs_final_front_left.png)

![Step 15 — Completed HIVE-QUEEN v111426zf (Rear-Left)](./assembly_images/step_15b_final_rear_left.png)

### Parts Needed
| Qty | Part | SKU / File |
|---:|---|---|
| 4 | Printed Sign Slide Rails (Left Top/Bottom, Right Top/Bottom) | `robot_sign_*_slide_rail_*.3mf` |
| 4 | Printed Left Sign Rail Spacer Tubes (`45.5 mm`) | `sign_rail_bolt_spacer_left_*.3mf` |
| 4 | Multi-Color AMS `149` Sign Plates (2× Red, 2× Blue — **R401–R403**) | `robot_sign_plate_149_red/blue.3mf` |
| 4 / 4 / 6 | `4 × M4 × 16 + nylock` (right rails) · `4 × M4 × 60` (left rails) · **`6 × M4 washers`** (3 under each left-bottom bolt head!) | `2800-0004-0016/60`, `2801-0004-0008` |

### Instructions
- [ ] **15.1 (Right Sign Rails):** Bolt `robot_sign_right_slide_rail_top` and `_bottom` directly onto the right towers (`4 × M4 × 16 + M4 nylock`).
- [ ] **15.2 (Left Sign Rails — Spacer Tubes + Head Washers!):**
  * Top rail: drive **`2 × M4 × 60`** through the upper spacer tubes into the Expansion Hub plate's top-tab M4 inserts at `(-28, 208)` and `(4, 208)`.
  * Bottom rail: stack **`3 × M4 washers` under each bolt head** and drive **`2 × M4 × 60`** through the lower spacer tubes into the **captive M4 square nuts** installed in Step 3 at `(-28, 112)` and `(4, 112)`!
- [ ] **15.3** Slide either the **Red** or **Blue `149`** plates into both sides (visible `174 × 72 mm` plate, `57.5 mm` white numerals, `7.25 mm` border — 100% **R401–R403** compliant).

---

## Final Pre-Match Bench Sign-Off Checklist

- [ ] **R605 Isolation:** Multimeter confirms open circuit (`OL`) between battery GND and aluminum chassis.
- [ ] **R102 Sizing Box:** With S6 hood stowed at **`24°`**, robot drops cleanly into the **18 in (457.2 mm)** sizing cube (`444.0 × 447.6 × 441.6 mm`).
- [ ] **R203 Unpowered Removal:** Power OFF — confirm every ball in intake/magazine can be removed by hand without tools.
- [ ] **Hardware Test (`HiveQueenHardwareTest`):** Verify all 8 motors spin the right direction, M5/M6/M7/M8 encoders report clean velocity, Pinpoint X/Y raw counts match forward/left push, all 4 ball sensors read accurately, and HuskyLens detects overhead AprilTag clusters at `0.75–1.25 m`.
- [ ] **Ballistics Calibration (`ShotTable.java`):** Test POLLEN (`78.0°` hood) and NECTAR (`80.0°` hood) at `0.75 / 1.00 / 1.25 / 1.50 m` on a real HIVE CELL; tune RPM setpoints if needed.
- [ ] **Driver Station:** Select **`HIVE-QUEEN TeleOp`** / **`HIVE-QUEEN Auto Red`** / **`HIVE-QUEEN Auto Blue`** *(do NOT select legacy `Into The Deep 24-25`)*.
