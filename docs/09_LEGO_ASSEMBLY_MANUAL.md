# HIVE-QUEEN (FTC 149) — Studio LEGO-Style Visual Substep Manual (`v111426zf`)

**64 Dedicated Atomic Substep Cards · Real 3D Exploded Screws, Hex Nylocks, Brass Inserts, Washers & Printed Sleeves Rendered Directly in Fusion 360!**

> **Printable Studio-Grade LEGO Booklet:** Open **`docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf`** (68 landscape pages: Cover, Page 2 1:1 True-Scale Screw Length Ruler, Page 3 Filament Tiers & Sleeves Guide, **64 dedicated substep pages**, and Final Pit Sign-Off!).

![HIVE-QUEEN v111426zf Completed Robot](assembly_images/step_00_hero_front_right.png)

## Step 0 — Bench Prep, Filament Tiers & Acrylic Law

1. **Ruthex Heat-Set Inserts (Printed Parts ONLY — NEVER in acrylic!):** M4x8.1 into `5.6 mm` holes (`33x` total); M3x5.7 into `4.0 mm` holes (`45x` total). Iron `250-260 C` PETG-CF / `205 C` PLA+.
2. **Cast Acrylic Law:** Hand-tap the `9x 3.3 mm` deck holes **M4 x 0.7** with **soapy water ONLY** — NEVER petroleum oil, solvent, or Loctite! Always use **PRINTED 1 mm M4 washers** on acrylic.
3. **Filament Tiers (1-Spool PETG-CF Budget):** **MUST BE PETG-CF/PETG (`5` parts):** M5/M6/M7/M8 motor clamps + `htd5m_16t_9mm_rex8.3mf`. **PREFER PETG-CF/PETG/PLA+ (`5` parts):** exit hood + S1/Switch cages + funnel wings. **PLA/PLA+ OK:** all 5 J-Chute pieces, shrouds, hub plates, mounts, sheds, signs & 49-pc printed hardware kit. *(5x intake wheels stay TPU 95A; 0 odometry cradles needed!)*
4. **Axial Retention Kit (independent review):** print `cad/3MF/v12/rex_retention_collars_10x.3mf` (9x 8 mm + 1x 5 mm REX collars, captive M3 nut + `M3x6` set screw). They go on the intake front roller + both intake stubs (11.2), the G407 right stub (12.3), the J2 left pin (16.2), the left counter-arm stub (20.2) and the left hood stub (24.1) — none of those shafts has any other axial stop in the CAD. Re-check `docs/HIVE_QUEEN_149_REX_SHAFT_CUT_SHEET.pdf` (hood-left 21 mm, counter-left 22 mm, new J2-left pin 20 mm).
5. **Sensor mounts are fixed in place:** `cad/3MF/v12/sprung_magazine_shroud_left.3mf` + `lip_color_sensor_flipped_adapter.3mf` (Dec 18 fix) (towers no longer touch the REV case noses; adapter corner no longer sits inside intake wheel 5).
6. **Stage 5 re-sequenced (live-CAD assembly-path check, Dec 30):** the shrouds are never set into the robot loose. Order is now 14.3 indexer -> 15.1–16.2 **bench cage** (deck + 3125 + foot brackets + both shrouds + Gecko 2; the 142 mm Gecko 2 shaft cannot be fed in on the robot) -> 17.1 pull M7's 20T, slide M7 out, drop the cage -> 17.2 re-seat M7 -> **then Step 11.2** -> 18.1 M8 saddle + DS plate -> 18.2 Gecko 1 + pulleys + J2 shaft -> 18.3 **M8 motor last**. Old 16.1/16.2/16.3/17.1/18.1 content lives in 15.3–18.3; 19.2 is now side plates -> feet only.
7. **Other order traps found by the same check:** the 3 left-shroud sensors go on at the bench in 16.1 and the lip sensor + adapter in 17.2 (26.1 is now a reference/wiring page); the RIGHT DS-plate tube at (-60,240) goes through the foot-bracket bore BEFORE the right DS plate, and the 2 LEFT tubes go in after the left 20Ts hang (21.2/22.1); the S6 4001 coupler goes onto the right hood stub BEFORE the S6 cradle (24.1/24.2).

![Pinpoint V2 VHB + Zip-Tie Direct U-Channel Mount](assembly_images/pinpoint_vhb_ziptie_mount.png)

---

## STAGE 1 — BASE CHASSIS FRAME

### Step 1.1 — Join 17-Hole Side Rails with Rear & Mid 10-Hole Crossbars
*Fasten all 4 rail-to-crossbar joints (4x M4x12 SHCS + M4 Nylocks per corner — check diagonals square!)*

> **WARNING:** SQUARE CHECK: Leave screws snug until both frame diagonals match within 1 mm, then tighten fully.

![Step 1.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_1_1.png)

| Qty | Part |
|---:|---|
| **2x** | 17-Hole Rails, 432 mm (1120-0017-0432) |
| **2x** | 10-Hole Crossbars, 264 mm (1120-0010-0264) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | **16x** | 3 mm | 4 per rail-to-crossbar joint at X=-192 & X=-24 | 16x M4 Nylock inside rail |

---

### Step 2.1 — Bolt All 4 Tower Base Quad Blocks onto the 17-Hole Rails
*Mount 1201-0043-0002 Quad Blocks at X=-144 mm (Rear) & X=-12 mm (Mid) with 4x M4x12 UP from under rail*

![Step 2.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_2_1.png)

| Qty | Part |
|---:|---|
| **4x** | Quad Block Pattern Mounts (1201-0043-0002) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | **16x** | 3 mm | 4 per Quad Block UP through 17-hole rail top web | Threads into 1201 Quad Block |

---

### Step 2.2 — Stand All 4 Vertical 5-Hole Towers on the Quad Blocks
*Slide each 5-Hole Tower over its Quad Block (open channel facing INWARD) & drive 4x M4x12 into sides*

![Step 2.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_2_2.png)

| Qty | Part |
|---:|---|
| **4x** | 5-Hole U-Channel Towers, 144 mm (1120-0005-0144) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | **16x** | 3 mm | 4 per tower horizontally into 1201 Quad Block sides | Threads into 1201 Quad Block |

---

### Step 2.3 — Bolt Upper Rear 10-Hole Crossbar Across Rear Tower Tops
*Tie the 3rd 10-Hole Crossbar across the rear towers at Z=192 mm (4x M4x12 SHCS + M4 Nylocks per side)*

![Step 2.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_2_3.png)

| Qty | Part |
|---:|---|
| **1x** | 10-Hole Upper Rear Crossbar, 264 mm (1120-0010-0264) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | **8x** | 3 mm | 4 per rear tower side at Z=192 mm | 8x M4 Nylock inside |

---

### Step 3.1 — ORDER TRAP #1: Pre-Install Front J-Chute Hangers Inside Front Rails
*Bolt j_chute_part4_left/right NOW before Step 5 drive axles block all 8 holes — ZERO heat-set inserts in part4!*

> **STOP — ORDER TRAP:** ORDER TRAP #1: Bolt BOTH part4 hangers BEFORE installing front drive axles in Step 5! part4 takes ZERO heat-set inserts — the 3 horizontal holes stay OPEN for Step 14's M3x12 bolts into part3!

![Step 3.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_3_1.png)

| Qty | Part |
|---:|---|
| **2x** | j_chute_part4_front_hanger_left/right.3mf (PLA+ / PETG-CF) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | **8x** | 3 mm | 4/side at (152,32), (160,40), (160,56), (168,32) | 8x M4 Nylock inside rail · 0 inserts! |

---

## STAGE 2 — MECANUM DRIVETRAIN

### Step 4.1 — Bench-Bolt Each 312 RPM Drive Motor onto a 1201 Quad Block
*Fasten M1-M4 gearbox faceplates to 1201 Quad Blocks with 4x M4x8 SHCS + Blue Loctite (wires pointing DOWN!)*

> **WARNING:** WIRE EXIT ORIENTATION: Clock every motor so its rear power & encoder cables exit STRAIGHT DOWN out the open bottom of the 17-hole rail!

![Step 4.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_4_1.png)

| Qty | Part |
|---:|---|
| **4x** | 5203 Yellow Jacket 312 RPM Motors (5203-2402-0019) |
| **4x** | Quad Block Pattern Mounts (1201-0043-0002) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x8 SHCS`** | **16x** | 3 mm | 4 per motor face into 1201 Quad Block | BLUE LOCTITE 242 (metal-to-metal) |

---

### Step 4.2 — Mount All 4 Drive Motors Inside Left & Right 17-Hole Rails
*Bolt each Quad Block inside the rail (4x M4x8 SHCS) & slide 2315 Miter Pinion loosely onto each motor shaft*

> **STOP — ORDER TRAP:** ORDER TRAP — M7 & M8 SADDLES FIRST! Before bolting M1 (front-left) and M3 (front-right) inside the rails, press 4x M4 inserts into M7 & M8 saddle bottoms and bolt BOTH saddles UPWARD through the rail webs w/ 4x M4x10 BH! (If already installed, just drop M1/M3's 4 Quad Block screws for 60 sec.)

![Step 4.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_4_2.png)

| Qty | Part |
|---:|---|
| **4x** | Pre-assembled M1-M4 Motor + Quad Block units |
| **4x** | 30T Steel Miter Pinions (2315-4008-0030) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x8 SHCS`** | **16x** | 3 mm | 4 per Quad Block through rail walls | Threads into 1201 Quad Block |
| **`2315 Clamp`** | **4x** | 2.5 mm | Leave pinion clamp slightly loose for Step 5.2 meshing! | Tighten w/ Loctite in Step 5.2 |

---

### Step 5.1 — Press 8x 1611 Flanged Bearings Into All 4 Rail Wheel Axle Bores
*Seat 2x 1611 bearings per wheel corner (inner + outer walls at X=+168 Front & X=-144 Rear, flanges OUTWARD)*

![Step 5.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_5_1.png)

| Qty | Part |
|---:|---|
| **8x** | 8 mm REX Flanged Ball Bearings (1611-0514-4008) |

---

### Step 5.2 — Install 2315 Axle Miter Gear, 1613 Thrust Bearing & REX Wheel Axle
*Nest 1613 thrust bearing (washer-cage-washer) behind axle miter gear, slide axle through, phase & Loctite clamps!*

![Step 5.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_5_2.png)

| Qty | Part |
|---:|---|
| **4x** | 30T Steel Axle Miter Gears (2315-4008-0030) |
| **4x** | 8 mm Thrust Bearings — 2 washers + ball cage (1613-0516-0008) |
| **4x** | Cut 8 mm REX Wheel Axles |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`2315 Clamp`** | **8x** | 2.5 mm | Pinion + axle miter clamps after zero-bind phasing | BLUE LOCTITE 242 · torque tight |

---

### Step 5.3 — Mount All 4x 96 mm Mecanum Wheels & Verify Top-Down 'X' Pattern
*Bolt each wheel to its 1310 Hyper Hub (4x M4x12 + Blue Loctite) — rollers MUST form an 'X' viewed from TOP!*

> **WARNING:** TOP-DOWN X-PATTERN CHECK: Looking straight down from ABOVE the robot, the top rollers on all 4 wheels MUST point inward like an 'X' — otherwise strafing will spin instead of strafe!

![Step 5.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_5_3.png)

| Qty | Part |
|---:|---|
| **4x** | 96 mm Mecanum Wheels — 2 LH + 2 RH (3213-3606-0002) |
| **4x** | 1310-0016-4008 Hyper Hubs |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | **16x** | 3 mm | 4 per mecanum wheel into 1310 Hyper Hub | BLUE LOCTITE 242 |
| **`1310 Clamp`** | **4x** | 3 mm | Hyper Hub pinch clamp onto REX axle | BLUE LOCTITE 242 |

---

## STAGE 3 — LOWER ELECTRONICS & BATTERY

### Step 6.1 — ORDER TRAP #2: Drop & Tape 2x Captive M4 Square Nuts in Left Hub Plate
*Sand 0.2 mm off 2x M4 square nuts (to 2.8 mm) -> drop into (-28,112) & (4,112) pockets & tape on back — DO NOT heat-set!*

> **STOP — ORDER TRAP:** ORDER TRAP #2 (NO HEAT-SETTING!): Sand 0.2 mm off 2x M4 square nuts so they sit flush in the 2.8 mm pockets, drop them in & cover the Hub side with tape BEFORE bolting on the Expansion Hub!

![Step 6.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_6_1.png)

| Qty | Part |
|---:|---|
| **1x** | rev_expansion_hub_mount_plate_left.3mf |
| **2x** | Metal M4 Square Nuts (2803-0007-0007, sanded to 2.8 mm — NO heat-setting!) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4 Sq Nut`** | **2x** | drop-in | Lower pockets (-28,112) & (4,112) on left hub plate | Tape over Hub side — traps for Step 30! |

---

### Step 6.2 — Bench-Bolt REV Control Hub & Expansion Hub onto Printed Plates
*Fasten BOTH REV Hubs onto their insulating plates using 4x M3x20 SHCS + M3 Nylocks behind each plate (R605 insulation)*

![Step 6.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_6_2.png)

| Qty | Part |
|---:|---|
| **1x** | REV Control Hub (Right) + rev_control_hub_mount_plate_right.3mf |
| **1x** | REV Expansion Hub (Left) + rev_expansion_hub_mount_plate_left.3mf |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x20 SHCS`** | **8x** | 2.5 mm | 4 corners per REV Hub through printed insulating plate | 8x M3 Nylock behind plate |

---

### Step 6.3 — Mount Both Pre-Assembled REV Hub Plates onto the Vertical Towers
*Drive 4x low-profile M4x10 Button-Head screws per side from INSIDE the vertical towers into plate M4 inserts*

![Step 6.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_6_3.png)

| Qty | Part |
|---:|---|
| **2x** | Pre-assembled REV Control Hub (Right) & Expansion Hub (Left) Plates |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x10 BH`** | **8x** | 2.5 mm | 4 per side from inside mid/rear vertical towers into M4 inserts | Threads into Ruthex M4 inserts |

---

### Step 7.1 — Mount Pinpoint V2 on Mid 1120 U-Channel (Zero Overhang Option!)
*BEST: Stick squarely on mid U-channel (X=-44..-4) w/ 2x strips 3M VHB + 1 zip-tie — OR bolt printed plate*

> **PRO TIP:** ZERO OVERHANG SHORTCUT: Mounting Pinpoint V2 squarely atop the mid 1120 channel (X=-44..-4) with 2 strips of 3M VHB + 1 safety zip-tie clears both Control Hub & J-chute with zero overhang! (Printed plate bolts also work if preferred.)

![Step 7.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_7_1.png)

| Qty | Part |
|---:|---|
| **1x** | goBILDA Pinpoint V2 (3110-0002-0002) |
| **2+1x** | 2x Strips 3M VHB / Dual-Lock + 1x Safety Zip-Tie (or printed plate) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`VHB + Zip-Tie`** | **1x** | hand | Flush on mid 1120 channel (X=-44..-4, Y=-98..-55.5) -> ZERO overhang! | Keep square to rail for 0 deg IMU! |

---

### Step 7.2 — Bolt 4-Bar Odometry Pod X (Forward) to Rear Crossbar Front Wall
*Hold 3110-0001-0002 Pod X flush at (X=-168, Y=+84) & drive 4x included M4x6 SHCS from inside crossbar!*

![Step 7.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_7_2.png)

| Qty | Part |
|---:|---|
| **1x** | goBILDA 4-Bar Odometry Pod X (3110-0001-0002 — wheel rolls X) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x6 SHCS`** | **4x** | 3 mm | From INSIDE rear 1120 crossbar front wall into Pod X back face | Included in goBILDA box! |

---

### Step 7.3 — Drop 4-Bar Odometry Pod Y (Strafe) INSIDE Open-Bottom Rear Crossbar
*Nest 3110-0001-0002 Pod Y INSIDE rear crossbar at Y=-12 (wheel rolls Y) & drive 4x included M4x6 SHCS!*

![Step 7.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_7_3.png)

| Qty | Part |
|---:|---|
| **1x** | goBILDA 4-Bar Odometry Pod Y (3110-0001-0002 — wheel rolls Y) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x6 SHCS`** | **4x** | 3 mm | 2 through front wall + 2 through rear wall of rear crossbar | Included in goBILDA box! |

---

### Step 7.4 — Bolt 3D-Printed Velcro Battery Cradle on Rear Crossbar & Strap 12V Battery
*Bolt battery_velcro_cradle_12v.3mf at Y=±44/±76 (clears Pod Y!) w/ 4-8x M4x12 + Nylocks & cinch 2x 1-in Velcro straps*

> **PRO TIP:** R501 SAFE: All 8 M4 counterbores recess bolt heads below the battery floor so they can't puncture the pack wrap. Route 2x 1-in Velcro straps through the underside tunnels before bolting down!

![Step 7.4 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_7_4.png)

| Qty | Part |
|---:|---|
| **1x** | battery_velcro_cradle_12v.3mf (PLA+ / PETG, 0 supports — or 1209 mount) |
| **1+2x** | 12V NiMH Battery (3100-0012-0020 or REV) + 2x 1-in Velcro Straps |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | **4-8x** | 3 mm | Recessed counterbored holes at Y=±44 & ±76 (100% clear of Pod Y!) | 4-8x M4 Nylock inside crossbar |

---

## STAGE 4 — FLOATING COMPLIANT INTAKE

### Step 8.1 — Bolt Both 4-Hole Intake Uprights Vertically Onto Front Rails (X=+156)
*Mount 1201 Quad Block inside bottom of EACH upright: 4x M4x12 UP from rail + 4x M4x10 BH into Quad Block sides*

> **WARNING:** SYMMETRIC ORIENTATION: Mount BOTH Left & Right 4-hole uprights with their solid aluminum web facing INBOARD (Y=±132 mm) and open mouth facing OUTBOARD (Y=±180 mm) — eliminates all long bolts & 90 mm rods!

![Step 8.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_8_1.png)

| Qty | Part |
|---:|---|
| **2x** | 4-Hole Uprights, 120 mm (1120-0004-0120) |
| **2x** | 1201-0043-0002 Quad Blocks (inside upright bottoms!) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | **8x** | 3 mm | 4 per side UP from under 17-hole rail into 1201 Quad Block | Threads into 1201 Quad Block |
| **`M4x10 BH`** | **8x** | 2.5 mm | 4 per side horizontally through upright lower walls into Quad Block | Threads into 1201 Quad Block |

---

### Step 8.2 — Bench Sub-Assembly: Press 1611 Flanged Bearings Into BOTH Stop Plates
*Press squarely into exact 14 mm bores at (156, 144) — BLUE FLANGE faces INBOARD on BOTH Left & Right plates!*

![Step 8.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_8_2.png)

| Qty | Part |
|---:|---|
| **2x** | intake_upright_bearing_and_stop_plate_left & _right_mirrored.3mf (both flat!) |
| **2x** | 1611-0514-4008 Flanged Bearings |

---

### Step 8.3 — Mount LEFT Stop Plate — FRONT Hole (172, 136) ONLY (Leave Rear Open!)
*Pass 1x M4x16 SHCS from outside (+Y) through upright web + plate -> M4 Nylock inboard | Rear hole stays OPEN!*

![Step 8.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_8_3.png)

| Qty | Part |
|---:|---|
| **1x** | LEFT Bearing/Stop Plate + 1611 Bearing |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | **1x** | 3 mm | LEFT plate FRONT hole (172, 136) ONLY | 1x M4 Nylock inboard |

---

### Step 8.4 — Mount RIGHT Mirrored Stop Plate — FRONT Hole (172, 136) ONLY (Symmetric!)
*Exact mirror of Step 8.3! Pass 1x M4x16 SHCS from outside (-Y) through flipped upright web + plate -> M4 Nylock inboard!*

> **PRO TIP:** SYMMETRIC UPRIGHT WIN: Because you flipped the right 4-hole upright 180 deg (web INBOARD at Y=-132), the right side uses the exact same flat mirrored plate + 1x M4x16 + Nylock as the left side!

![Step 8.4 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_8_4.png)

| Qty | Part |
|---:|---|
| **1x** | intake_upright_bearing_and_stop_plate_right_mirrored.3mf + 1611 Bearing |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | **1x** | 3 mm | RIGHT FRONT hole (172, 136) ONLY (ZERO M4x75 or 10mm spacer!) | 1x M4 Nylock inboard |

---

### Step 9.1 — Install LEFT Upper (24 mm) & Lower (32 mm) Printed-Sleeve Hard Stops
*Drive 1x M4x40 (or spare M4x45 BH + 4 printed washers) through EACH sleeve -> lock flush with M4 Nylocks at Y=+95!*

> **WARNING:** LEFT BELT CLEARANCE: Seat both bolt tips FLUSH inside the nylocks at Y=+95 mm so the stage-2 intake belt (Y=+92 mm) has 3 mm clean clearance! (Spare M4x45 BH + 4 printed washers works with zero extra order!)

![Step 9.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_9_1.png)

| Qty | Part |
|---:|---|
| **1x** | intake_upper_stop_sleeve_24mm.3mf (4.3x8x24 mm) |
| **1x** | intake_lower_stop_sleeve_left_32mm.3mf (4.3x10x32 mm) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x40 SHCS`** | **1x** | 3 mm | LEFT UPPER (140,136) -> plate -> 24 mm sleeve (or M4x45 BH + 4 washers) | M4 Nylock flush at Y=+95 |
| **`M4x40 SHCS`** | **1x** | 3 mm | LEFT LOWER (164,104) -> web -> 32 mm sleeve (or M4x45 BH + 4 washers) | M4 Nylock flush at Y=+95 |

---

### Step 9.2 — Install RIGHT Symmetric Upper (24 mm) & Lower (32 mm) Hard Stops!
*Exact mirror of Step 9.1 — ZERO 90 mm rods! Drive 2x M4x40 (or spare M4x45 BH + 4 washers) -> 24 & 32 mm sleeves -> Nylocks!*

> **PRO TIP:** ZERO 90 mm RODS NEEDED: With the right upright flipped 180 deg (web INBOARD at Y=-132), both right hard stops are 100% identical mirrors of Step 9.1 using 24 mm + 32 mm sleeves & M4x40 (or spare M4x45 BH + 4 printed washers)!

![Step 9.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_9_2.png)

| Qty | Part |
|---:|---|
| **1x** | intake_upper_stop_sleeve_24mm.3mf (4.3x8x24 mm) |
| **1x** | intake_lower_stop_sleeve_left_32mm.3mf (print 2nd copy — NO 75 mm sleeve!) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x40 SHCS`** | **1x** | 3 mm | RIGHT UPPER (140,136) -> plate -> 24 mm sleeve (or M4x45 BH + 4 washers) | M4 Nylock inboard at Y=-95 |
| **`M4x40 SHCS`** | **1x** | 3 mm | RIGHT LOWER (164,104) -> web -> 32 mm sleeve (or M4x45 BH + 4 washers) | M4 Nylock inboard at Y=-95 |

---

### Step 10.1 — Press 4x M4 Inserts Into M7 Saddle Bottom & Bolt UP From Inside Rail
*Heat-set 4x Ruthex M4 inserts into bottom 5.6 mm holes -> drive 4x M4x10 BH UPWARD from inside rail (clears M1!)*

> **PRO TIP:** ACCESS TIP: Bolt M7 saddle UP from inside the rail BEFORE tightening M1 drive motor (or drop M1's Quad Block slightly for easy 2.5 mm hex access). The 2.2 mm button head clears M1 cleanly!

![Step 10.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_10_1.png)

| Qty | Part |
|---:|---|
| **1x** | m7_intake_motor_clamp_saddle_left.3mf (MUST BE PETG-CF/PETG!) |
| **4x** | Ruthex M4x8.1 Brass Heat-Set Inserts (bottom face!) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x10 BH`** | **4x** | 2.5 mm | Driven UPWARD from inside left 17-hole rail into bottom M4 inserts | Threads into 4x M4 inserts · 0 nylocks! |

---

### Step 10.2 — Clamp M7 (1150 RPM) in Cylindrical Collar & Mount 20T Pulley
*Pinch collar with 2x M4x30 SHCS (heads on -X REAR!) + 4x METAL M4 washers + Nylocks; lock 20T pulley at Y=+61.6*

> **WARNING:** METAL WASHERS ONLY: Use STEEL M4 washers (2801-0004-0008) on both sides of the M7 pinch bolts — never plastic washers on hot motor clamps!

![Step 10.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_10_2.png)

| Qty | Part |
|---:|---|
| **1x** | 5203 1150 RPM Motor M7 (5203-2402-0005) |
| **1x** | htd5m_20t_9mm_rex8.3mf (2x M3 nuts + M3x6 set screws) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x30 SHCS`** | **2x** | 3 mm | Split-clamp ears — HEADS ON -X (REAR) side! | 4x METAL M4 washers + 2x M4 Nylock |
| **`M3x6 Set Screw`** | **2x** | 1.5 mm | 20T pulley centered at Y=+61.6 mm on REX flats | Into captive M3 hex nuts |

---

### Step 11.1 — Bench-Assemble Floating 5-Wheel TPU Roller Between Both Swing Arms
*4x 1611 into arms -> 5 TPU wheels at Y -72/-38/0/+38/+72 + 20T (Y=+92) on 217 mm shaft -> twist-test*

> **WARNING:** TPU WHEEL GRIP CHECK: each TPU wheel has a 7.95 mm ROUND bore that only grips the 8 mm REX corners (0.05 mm interference) and there are NO spacers between wheels. Press each wheel to its Y position, then twist-test it by hand: if one slips, run a thin bead of CA between wheel hub and shaft (no acrylic anywhere near the intake).

![Step 11.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_11_1.png)

| Qty | Part |
|---:|---|
| **2x** | floating_intake_swing_arm_left/right.3mf |
| **5x** | Spoked TPU 95A Compliant Wheels (floating_spoked_compliant_wheel_1 x5) |
| **1+4x** | 1x 20T HTD-5M Pulley (Y=+92) + 4x 1611 Bearings + 217 mm Front REX Shaft |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | **2x** | 1.5 mm | Front roller 20T pulley at Y=+92.0 mm (captive M3 nuts, tips on REX flats) | Tighten onto REX flats |

---

### Step 11.2 — AFTER 17.2: Hang Intake on Pivot Stubs, Both HTD-5M Belts, 4 Collars
*Left stub through 2x 20T (215 belt Y+61.6, 260 belt Y+92) -> 4x 8 mm REX collars at the Y spots shown*

> **STOP — ORDER TRAP:** DO THIS STEP AFTER STEP 17.2, NOT NOW (live-CAD sequence check): the left stage-1 20T blocks the deck/magazine cage drop, and the left stub must be pushed in from INBOARD (the S1 cage blocks the outboard path) before Gecko 1 fills that space in 18.2. Step 11.1 (bench roller) can be done any time. 4 COLLARS OR THE INTAKE WALKS SIDEWAYS: (1) front roller — just INBOARD of the right arm bearing, Y -99.6..-91.6; (2) left stub — inside the left upright cavity against the web, Y +134.6..142.6; (3) left stub — just OUTBOARD of the left arm bearing, Y +108.4..116.4; (4) right stub — between the stop-plate bearing and the right arm bearing, Y -123.6..-115.6.

![Step 11.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_11_2.png)

| Qty | Part |
|---:|---|
| **2x** | 20T HTD-5M Pulleys on Left Pivot Stub |
| **1+1x** | 215 mm Belt (3412-0009-0215) & 260 mm Belt (260-5M-9) |
| **2+4x** | 92 mm Left + 48 mm Right Pivot Stubs + 4x 8 mm REX Collars (printed rex_retention_collars_10x — BOM bought only 1x 2910!) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | **4x** | 1.5 mm | 2 per left pivot 20T pulley (align coplanar!) | Into captive M3 hex nuts |
| **`M3x6 Set Screw`** | **4x** | 1.5 mm | 1 per printed REX collar, tip on a shaft FLAT | Captive M3 nut · NO Loctite on printed parts |

---

### Step 12.1 — Mount Left & Right Asymmetrical Funnel Wings to Front of Rails
*Bolt asymmetrical_funnel_wing_left_long & _right_short onto front ends of 17-hole rails (4x M4x16 + Nylocks)*

![Step 12.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_12_1.png)

| Qty | Part |
|---:|---|
| **2x** | asymmetrical_funnel_wing_left_long.3mf & _right_short.3mf |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | **4x** | 3 mm | 2 per wing onto front faces of 17-hole rails | 4x M4 Nylock inside rails |

---

### Step 12.2 — Mount S1 Lip-Gate Servo Inside Impact Guard Cage on Left Upright
*Fasten S1 inside cage (4x M3x8 into inserts) & bolt cage onto front of left intake upright (4x M4x12 + Nylocks)*

![Step 12.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_12_2.png)

| Qty | Part |
|---:|---|
| **1x** | s1_servo_guard_cage.3mf |
| **1x** | S1 Dual Mode Servo (2000-0025-0002) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x8 SHCS`** | **4x** | 2.5 mm | S1 servo ears into cage M3 inserts | Into 4x Ruthex M3 inserts |
| **`M4x12 SHCS`** | **4x** | 3 mm | Guard cage onto front face of left intake upright | 4x M4 Nylock inside upright |

---

### Step 12.3 — Install G407 Lip Blocker Gate & S1 4001 Coupler (Leave Loose!)
*LEFT: web 1611 + 64 mm stub into S1 4001 | RIGHT: 24 mm stub in stop-plate U-notch + 5 mm collar*

> **STOP — ORDER TRAP:** G407 RIGHT STUB HAS NO OTHER AXIAL STOP: the right web hole is a bare 14 mm hole (no bearing) — the stub sits in the right stop plate's U-notch. Slide the 5 mm collar onto the 24 mm stub so it fills the 5.5 mm gap between the stop plate (Y -124) and the gate's right bearing (Y -118). Leave the S1 4001 coupler loose until Step 25.1.

![Step 12.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_12_3.png)

| Qty | Part |
|---:|---|
| **1x** | g407_front_lip_blocker_gate.3mf (its RIGHT arm carries its own 1611) |
| **1+2+1x** | LEFT web 1611 + 64 mm & 24 mm REX stubs + S1 4001 Coupler |
| **1x** | 5 mm nutless printed REX collar (rex_retention_collars_10x) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`4001 Clamp`** | **1x** | 2.5 mm | S1 servo-to-REX coupler — LEAVE LOOSE until Step 25 zeroing! | Lock w/ Loctite in Step 25 |
| **`M3x6 Set Screw`** | **1x** | 1.5 mm | Self-tap into the 5 mm collar's 2.5 mm pilot onto a right-stub flat | Right stub axial lock |

---

## STAGE 5 — J-CHUTE & SPRUNG MAGAZINE

### Step 13.1 — ORDER TRAP #3: Pre-Mount S3 Indexer Servo Bracket on Mid Crossbar
*Mount S3 in bracket (4x M3x10) & bolt bracket to mid 10-hole crossbar NOW (4x M4x16 + Nylocks) before J-Chute drops in!*

> **STOP — ORDER TRAP:** ORDER TRAP #3: Once J-Chute part 2 drops in (Step 14.2), these 4 crossbar bolts are completely covered!

![Step 13.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_13_1.png)

| Qty | Part |
|---:|---|
| **1x** | s3_indexer_servo_bracket.3mf |
| **1+1x** | S3 Servo (2000-0025-0002) + 4001 Coupler |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x10 SHCS`** | **4x** | 2.5 mm | S3 servo ears into bracket M3 inserts | Into 4x Ruthex M3 inserts |
| **`M4x16 SHCS`** | **4x** | 3 mm | Bracket flange onto mid 10-hole crossbar (X=-24) | 4x M4 Nylock inside crossbar |

---

### Step 14.1 — Bench-Assemble J-Chute Parts 1+2+3, Press 6x M3 Inserts & Bolt lipColor
*Bolt Seam A & Seam B (8x M3x12), press 6x Ruthex M3 inserts into part3 side arms, & bolt lipColor V3 (2x M3x8)*

![Step 14.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_14_1.png)

| Qty | Part |
|---:|---|
| **3x** | j_chute_part1, part2 & part3.3mf (PLA+ / PETG-CF) |
| **1+6x** | REV Color Sensor V3 (lipColor) + 6x Ruthex M3 Inserts in part3 arms! |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x12 SHCS`** | **8x** | 2.5 mm | 4 at Seam A (part1<->part2) + 4 at Seam B (part2<->part3) | Into 8x Ruthex M3 inserts |
| **`M3x8 SHCS`** | **2x** | 2.5 mm | lipColor V3 onto part3 front-left pad | Into 2x Ruthex M3 inserts |

---

### Step 14.2 — Drop Assembled J-Chute onto Step 3 Hangers & Bolt All 3 Anchor Points
*Drive 6x M3x12 TOP-DOWN through Step 3 part4 hangers into part3 arms + 2x M4x10 BH rear + 2x M4x16 mid saddle*

![Step 14.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_14_2.png)

| Qty | Part |
|---:|---|
| **1x** | Bench-assembled 3-piece J-Chute (from Step 14.1) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x12 SHCS`** | **6x** | 2.5 mm | TOP-DOWN through Step 3 part4 hangers (3/side) into part3 inserts! | Into Step 14.1 part3 M3 inserts |
| **`M4x10 BH`** | **2x** | 2.5 mm | part1 rear collar to upper rear crossbar (Z=192) | Into part1 M4 inserts |
| **`M4x16 SHCS`** | **2x** | 3 mm | part2 mid saddle onto mid cross-channel | 2x M4 Nylock inside channel |

---

### Step 14.3 — ORDER TRAP: Indexer Gate In First, 90.3 mm Shaft Slides In Last
*Shaft in gate (flush) -> gate up into slits OPEN -> rotate CLOSED -> slide shaft +Y 23 mm into S3 4001*

> **STOP — ORDER TRAP:** DO NOT feed the 90.3 mm shaft in from the right side: the Control Hub leaves only 59.5 mm of the 108 mm needed. Pre-load the shaft into the gate with its +Y end flush to the gate hub, swing the fingers 60-90 deg OPEN, bring the gate up into part2's floor slits (live-CAD clear), rotate to CLOSED, then push the shaft +Y ~23 mm into the S3 4001 coupler. The 4001 clamp is the ONLY axial stop (shaft is cantilevered from S3).

![Step 14.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_14_3.png)

| Qty | Part |
|---:|---|
| **1x** | indexer_stopper_gate_3prong_fingers.3mf |
| **1x** | indexer_gate_rex_shaft (90.3 mm 8 mm REX) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`4001 Clamp`** | **1x** | 2.5 mm | S3 4001 coupler onto indexer shaft (lock in Step 25!) | Lock w/ Loctite in Step 25 |

---

### Step 15.1 — Install Gecko 1 Printed 18 mm Spring Pin on Right Magazine Shroud
*Slide 1x M3 flat washer + 18 mm printed sleeve onto 1x M3x25 SHCS -> thread into 8.0 mm blind M3 insert at (145.4,-61,81.6)!*

> **WARNING:** M3 FLAT WASHER REQUIRED: The 7 mm OD M3 washer under the M3x25 head retains the 6 mm OD printed sleeve AND keeps the Gecko 1 extension spring hook from slipping off!

![Step 15.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_15_1.png)

| Qty | Part |
|---:|---|
| **1x** | sprung_magazine_shroud_right.3mf |
| **1x** | gecko1_spring_pin_sleeve_18mm.3mf (3.3x6x18 mm) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x25 SHCS`** | **1x** | 2.5 mm | At (145.4, -61, 81.6) + 7 mm OD M3 flat washer + 18 mm sleeve | Into 8.0 mm blind Ruthex M3 insert |

---

### Step 15.2 — Prep Both Violet Magazine Shrouds (J2 Bearings + 4x Top M3 Inserts!)
*BENCH ONLY: J2 1611 + 2x M3 inserts in each shroud TOP face (Z=216) — do NOT set the shrouds into the robot loose*

> **STOP — ORDER TRAP:** DO NOT PUT THE SHROUDS IN THE ROBOT YET: nothing on the J-chute holds them (they only hang from the deck), so set loose they just float. They get bolted under the acrylic deck on the bench (15.3 + 16.1), Gecko 2 is threaded into that cage on the bench (16.2), and the whole cage drops onto the towers in one piece (17.1).

![Step 15.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_15_2.png)

| Qty | Part |
|---:|---|
| **2x** | sprung_magazine_shroud_left/right.3mf |
| **2+4x** | 2x 1611 Flanged Bearings (J2) + 4x Ruthex M3 Inserts (TOP face!) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3 Inserts`** | **4x** | iron | 2 per shroud in TOP horizontal flange at (-47, +-75.2) & (-75, +-75.2) | Bolted up under the deck in Step 16.1 |

---

### Step 15.3 — BENCH Cage 1/3: Tap Acrylic Deck & Hang 3125 Injector UNDER It
*Tap 9x 3.3 mm M4 (soapy water) -> 4x M4x20 from the 3125 box UP through the module, NO washer*

> **STOP — ORDER TRAP:** SCREW LENGTH: the module is ~15.5 mm tall from its screw-head recess to the deck. M4x14 bottoms out with <=2 mm (or zero) thread in the acrylic. Use the 4x M4x20 SHCS that ship with the 3125: tip ends ~1.9 mm BELOW the deck top, so the M5 saddle and left DS plate still sit flat. Tap with SOAPY WATER only; finger-tight + 1/4 turn.

![Step 15.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_15_3.png)

| Qty | Part |
|---:|---|
| **1x** | 149_turret_deck_QTY1 (6.35 mm Cast Acrylic) |
| **1x** | goBILDA 3125 Servo Power Injector (+ its 4x M4x20 SHCS) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x20 SHCS`** | **4x** | 3 mm | UP from the 3125 case underside through the module into deck holes (6/-26, 82.2/114.2) | No washer · no nut · DRY & SNUG · NO Loctite |

---

### Step 16.1 — BENCH Cage 2/3: Bolt Both Shrouds UNDER the Deck (Foot Brackets)
*Deck on 2 blocks >=200 mm -> shrouds up under it -> foot bracket on top -> 2x M3x20 + washer per side DOWN into the shroud inserts -> fit the 3 shroud sensors NOW*

> **STOP — ORDER TRAP:** WHY A BENCH CAGE (live-CAD sequence check): set into the robot loose, the shrouds float (no J-chute bolts) — and the 142 mm Gecko 2 shaft CANNOT be fed in on the robot at all: the right-mid tower leaves 108 mm and the Expansion Hub plate 54 mm of the 141 mm straight run it needs. So deck + both shrouds + Gecko 2 are built as ONE rigid cage on the bench and dropped in together (17.1). The shrouds hang 182 mm below the deck, so rest the deck on two blocks/boxes >=200 mm tall. Foot brackets go on NOW; the acrylic side plates bolt to them later (19.2, M3x12 only). SENSORS NOW TOO: once the cage is on the robot, ballCount2 can't get past the M7 saddle and throatColor has ~2 mm past the Expansion Hub — mount all 3 left-shroud sensors (lens inward, current Dec 18 shroud) before the drop; the cage drops with them fitted (0 hits).

![Step 16.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_16_1.png)

| Qty | Part |
|---:|---|
| **2x** | turret_side_plate_foot_bracket_left/right.3mf |
| **2x** | Both shrouds from 15.1/15.2 + deck/3125 from 15.3 |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x20 SHCS`** | **4x** | 2.5 mm | 2/side: foot bracket -> deck -> shroud TOP insert at (-75, +-75.2) & (-47, +-75.2) | 4x M3 flat washers · snug only · NO Loctite (acrylic!) |
| **`M3x8 SHCS`** | **6x** | 2.5 mm | throatColor, ballCount1, ballCount2 into the LEFT shroud: non-port ear into tower insert + clamp tab over the port ear (see 26.1) | Into Ruthex M3 inserts · lens INWARD |

---

### Step 16.2 — BENCH Cage 3/3: Gecko 2 Into the Cage, 142 mm Shaft From the RIGHT
*Wheel + 2 spacers between shrouds, arms outboard, B3 33T + 213 belt on the right -> 142 mm shaft from the RIGHT -> 20 mm J2 LEFT pin + collar*

> **STOP — ORDER TRAP:** BENCH ONLY — impossible on the robot (towers / hub plate leave 108 / 54 mm of the 141 mm run; the 3125 blocks the left side at 9 mm). Feed the shaft in from the RIGHT: right-arm shaft 1611 -> B3 Gecko 2 33T (213 belt looped on) -> right shroud arc slot -> spacer -> wheel -> spacer -> left slot -> left-arm 1611. Then the 20 mm J2 LEFT pin in from the left: left-arm pivot 1611 -> REX collar -> left-shroud bearing. Let the B3 J2 33T hang in the belt loop between the right-shroud J2 bearing and the right-arm pivot — the J2 jackshaft threads it in 18.2. Zip-tie the right arm to the shroud so it can't swing during the drop.

![Step 16.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_16_2.png)

| Qty | Part |
|---:|---|
| **1+2x** | 72 mm Gecko Wheel (3612-4008-0072) + gecko2_shaft_spacer_left/right |
| **2+4x** | gecko2_coaxial_swing_arm_left/right.3mf + 4x 1611 Flanged Bearings |
| **1+1x** | 142 mm Gecko 2 REX shaft + 20 mm J2 LEFT pin (new cut, 82 mm #2) + 1 printed REX collar |
| **2+1x** | B3: 2x printed HTD-3M 33T (Gecko 2 + J2) + Gates 213-3M-06 belt |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | **2x** | 1.5 mm | B3 Gecko 2 33T on the 142 mm shaft flats (inboard lane, Y -64..-56) | Captive M3 nuts · snug now, lock in 18.3 |
| **`M3x6 Set Screw`** | **1x** | 1.5 mm | Printed REX collar on the J2 LEFT pin, in the 9.6 mm gap shroud bearing <-> Gecko 2 left arm bearing | Stops the pin sliding into the ball lane |

---

### Step 17.1 — ORDER TRAP: M7 20T Off & M7 Out -> Drop the Cage onto the Towers
*20T + 215 belt off, loosen 2 M7 pinch bolts, slide M7 ~30 mm OUTBOARD -> lower cage straight down -> 2x M4x16 down + 2x M4x8 UP*

> **STOP — ORDER TRAP:** LEFT SHROUD vs M7 (live CAD): M7's output shaft and 20T sit inside the left shroud's pocket — the cage hits the 20T after 18 mm of drop and the bare shaft after 30 mm. Slide the 20T off (2 set screws, keep the 215 belt with it), loosen M7's 2 M4x30 pinch bolts and slide M7 >=25 mm OUTBOARD (+Y; 30 mm to be safe) — the saddle stays bolted. If Step 11.2 was already done, slide the left stage-1 20T off its stub too (it hits at 60 mm). Then lower the cage straight down: deck, shrouds, feet and Gecko 2 clear everything else (0 hits; the J-chute rises through the deck cutout). Crossbar screws: (8.9,104)/(8.9,168) are M5-saddle holes, NOT deck-mount holes; one printed washer on the M4x16s only.

![Step 17.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_17_1.png)

| Qty | Part |
|---:|---|
| **1x** | Bench cage (deck + 3125 + feet + both shrouds + Gecko 2) from 16.2 |
| **2x** | PRINTED 1 mm M4 Acrylic Washers |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | **2x** | 3 mm | Open 4.5 mm holes (-144,-0.7) & (-152,124) -> upper rear crossbar top web | PRINTED washer under head ONLY + M4 Nylock inside channel |
| **`M4x8 SHCS`** | **2x** | 3 mm | UP from inside the upper rear crossbar into tapped (-160,-68) & (-128,-124) | No washer · tip ends 0.85 mm below deck top · DRY & SNUG |

---

### Step 17.2 — Re-Seat M7, Fit the Lip Sensor + Adapter -> THEN Do Step 11.2
*20T (215 belt looped on) into the left shroud pocket -> M7 back in (-Y) through it -> 20T at Y=+61.6 -> 2x M4x30 + STEEL washers*

> **STOP — ORDER TRAP:** LIP SENSOR FIRST: bolt lip_color_sensor_flipped_adapter + lipColor (lens inward) to j_chute_part3 now (M3x25 + M3x6 + clamp tab, see 26.1) — once the intake hangs, wheel 5 sits 3 mm above it and the funnel wing blocks the side. THEN DO STEP 11.2 (intake on its pivot stubs) — this is its correct slot: it must come AFTER the cage drop (its left stage-1 20T blocks the drop) and BEFORE Step 18.2 (the left stub is pushed in from INBOARD, and the Gecko 1 wheel blocks that path once fitted; from outboard the S1 cage blocks it at 33 mm). Live CAD: the 20T drops into the pocket from above and M7 slides back in with 0 hits.

![Step 17.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_17_2.png)

| Qty | Part |
|---:|---|
| **1+1x** | M7 20T HTD-5M pulley + 215-5M stage-1 belt (removed in 17.1) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x30 SHCS`** | **2x** | 3 mm | Re-tighten M7 split-clamp ears — heads on -X (REAR) | 4x METAL M4 washers + 2x M4 Nylock |
| **`M3x6 Set Screw`** | **2x** | 1.5 mm | 20T pulley centered at Y=+61.6 mm on REX flats | Into captive M3 hex nuts |
| **`M3x25 + M3x6 + M3x8`** | **1+1+1x** | 2.5 mm | Lip adapter + lipColor onto j_chute_part3 inserts + clamp tab (as drawn in 26.1) | Into existing part3 / adapter inserts |

---

### Step 18.1 — Bolt M8 Saddle & Drop In the Outboard DS Plate (M8 Stays OUT)
*4x M4 inserts in M8 saddle bottom -> 4x M4x10 BH UP from rail | DS plate + J2 1611 lowered in from above, loose*

> **STOP — ORDER TRAP:** ORDER: the DS plate drops in from above only while the J2 jackshaft and the M8 motor are both OUT (live CAD), so it goes in now and rides loose until M8 slides through its Ø36.4 collar in 18.3. Leave both M4x30 pinch bolts out for now.

![Step 18.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_18_1.png)

| Qty | Part |
|---:|---|
| **1x** | m8_magazine_motor_clamp_saddle_right (Ø37.8 mm clamp, PETG-CF) + 4x Ruthex M4 inserts |
| **1+1x** | magazine_outboard_double_shear_plate_right (PETG-CF) + 1x 1611 (J2 outer bearing) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x10 BH`** | **4x** | 2.5 mm | Driven UPWARD from inside right 17-hole rail into bottom M4 inserts! | Into 4x Ruthex M4 inserts · 0 nylocks |

---

### Step 18.2 — Lower Gecko 1 In, Hang Pulleys, J2 Shaft In From OUTBOARD
*Bench G1 arm+102 shaft+wheel -> lower in | M8 axis: B2 32T, G1 pivot, B1 33T (belts on) | J2: spring + B2 32T -> 40 mm shaft from outboard*

> **STOP — ORDER TRAP:** BENCH-BUILD GECKO 1 FIRST: outer 1611 -> arm -> inner 1611 on the 102 mm shaft, B1 33T just inboard of the arm, 34 mm spacer, wheel, collar at Y 16..22. Lower it in from above (live CAD: 0 hits) with its pivot 1611 on the M8 axis and the 213 belt (B1) looped over the hanging B1 M8 33T; hang B2 M8 32T (258 belt, outboard lane) beside it. M8 shaft order outboard->in: B2 32T -> Gecko 1 pivot -> B1 33T. At J2 (between the DS plate and the Gecko 2 right arm): torsion spring + B2 J2 32T; B3 J2 33T already hangs in its belt from 16.2. Push the 40 mm J2 shaft in from OUTBOARD: DS 1611 -> spring -> B2 -> Gecko 2 right-arm pivot -> B3 -> right-shroud 1611 (0 hits). Cut the 16.2 zip tie.

![Step 18.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_18_2.png)

| Qty | Part |
|---:|---|
| **1+3x** | gecko1_coaxial_swing_arm_on_m8.3mf + 3x 1611 (pivot + 2 shaft) + 6x14 steel dowel |
| **1+1+1x** | 102 mm Gecko 1 shaft + 72 mm Gecko wheel + gecko1 spacer/retaining collar |
| **3+2x** | Printed HTD-3M: B1 M8 33T, B1 Gecko 1 33T, B2 M8 32T, B2 J2 32T + 213-3M (B1) & 258-3M (B2) belts |
| **1+1x** | 40 mm J2 jackshaft + Gecko 2 torsion spring |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`6x14 Dowel`** | **1x** | press | Press trimmed 6x14 mm steel dowel into Gecko 1 arm 6.1 mm bore | Spring anchor pin |

---

### Step 18.3 — Slide M8 In LAST, Clamp, Lock 12 Set Screws & Hook Springs
*M8 through saddle collar -> DS collar -> B2 32T -> G1 pivot -> B1 33T | 4x M4x30 + STEEL washers + nylocks | 12x M3x6 | springs*

> **WARNING:** M8 GOES IN LAST (live CAD: slides in from outboard with every other magazine part fitted, 0 hits). Belt lanes: inboard (Y=-59.8) = B1 (M8 33T -> G1 33T) & B3 (J2 33T -> G2 33T); outboard (Y=-75.2) = B2 (M8 32T -> J2 32T). STEEL washers on both sides of all 4 pinch bolts. Hook the Gecko 1 extension spring onto the 15.1 pin.

![Step 18.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_18_3.png)

| Qty | Part |
|---:|---|
| **1x** | 5203 1150 RPM Motor M8 (5203-2402-0005) |
| **1+1x** | Gecko 1 extension spring + (Gecko 2 torsion spring already on J2) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x30 SHCS`** | **4x** | 3 mm | 2 on rail saddle top ears (Ø37.8) + 2 on double-shear collar (Ø36.4) | 8x METAL M4 washers + 4x M4 Nylock |
| **`M3x6 Set Screw`** | **12x** | 1.5 mm | 2 per each of the 6 HTD-3M pulleys on REX flats | Into captive M3 hex nuts |

---

## STAGE 6 — ACRYLIC TURRET & SHOOTER

### Step 19.1 — Hand Slip-Fit 6x 1611 Flanged Bearings Into Recut Acrylic Side Plates
*Slide 3x 1611 bearings by HAND into each acrylic side plate (flanges OUTBOARD) — NEVER hammer acrylic!*

> **WARNING:** NEVER HAMMER BEARINGS INTO ACRYLIC: All 6 bearings must slip in by hand! Wrap 1 layer of Kapton tape if loose — NEVER CA glue!

![Step 19.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_19_1.png)

| Qty | Part |
|---:|---|
| **2x** | 149_shooter_side_plate_LEFT/RIGHT (RECUT v111426zf!) |
| **6x** | 1611-0514-4008 Flanged Bearings |

---

### Step 19.2 — Bolt Acrylic Side Plates to the Pre-Installed Foot Brackets
*3x M3x12 + M3 washers/side FROM INSIDE the shooter box into the foot-bracket inserts (feet + 4x M3x20 already in since 16.1)*

> **PRO TIP:** The 4x M3x20 (foot -> deck -> shroud) went in on the bench at Step 16.1 — do not remove them. Lower each side plate straight down outboard-face against its foot bracket (live CAD: clear), then drive the 3 M3x12s from inside.

![Step 19.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_19_2.png)

| Qty | Part |
|---:|---|
| **2x** | Acrylic side plates from 19.1 (foot brackets already bolted on in 16.1) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x12 SHCS`** | **6x** | 2.5 mm | 3/side FROM INSIDE shooter box -> acrylic -> foot inserts | 6x M3 flat washers · snug only |

---

### Step 19.3 — Install Both Shooter Spring Pins at (-76, 300) on the Side Plates
*1501 6x12 standoff: M4x12 BH in + M4x6 BH out (printed washers) | sleeve fallback = M4x30*

> **WARNING:** M4x25 IS TOO SHORT for the printed-sleeve stack (25.35 mm before the nylock even starts its nylon). Use the BOM standoff kit (M4x12 BH in / M4x6 BH out) or an M4x30 from the clamp-bolt spares.

![Step 19.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_19_3.png)

| Qty | Part |
|---:|---|
| **2x** | 1501-0006-0120 6 mm OD x 12 mm M4 standoffs (or printed shooter_spring_pin_sleeve_12mm) |
| **4x** | PRINTED 1 mm M4 Washers |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 BH`** | **2x** | 2.5 mm | INBOARD head -> printed washer -> acrylic (-76,300) -> into standoff | Standoff version (BOM) |
| **`M4x6 BH`** | **2x** | 2.5 mm | OUTBOARD keeper + printed washer into standoff end (traps spring hook) | Fit AFTER hooking springs (Step 22.2) |
| **`M4x30 SHCS`** | **2x** | 3 mm | FALLBACK printed-sleeve stack: washer + 6.35 acrylic + 12 sleeve + washer + nylock = 25.35 mm | M4x25 leaves the nylon UNENGAGED — use M4x30 (3 spares in BOM) |

---

### Step 20.1 — Bolt EMPTY M5 & M6 PETG-CF Saddles onto the Acrylic Deck
*5 open holes: M4x25 + washers + nylocks | 3 tapped: M4x14 + 1 washer | motors stay OUT*

> **WARNING:** 5 + 3 IS CORRECT (cut DXF + live B-Rep): the deck has 7x 4.5 mm and 9x 3.3 mm holes. Do NOT use M4x16 in (8.9,104) — it would hit the 3125 injector 0.1 mm under the deck. Leave both split clamps OPEN and the motors OUT until Step 23.1 — the acrylic double-shear plates must go on first (Step 21.2 ORDER TRAP).

![Step 20.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_20_1.png)

| Qty | Part |
|---:|---|
| **2x** | turret_flywheel_motor_saddle_left_m5 & _right_m6 (MUST BE PETG-CF!) |
| **13x** | PRINTED 1 mm M4 Washers |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x25 SHCS`** | **5x** | 3 mm | OPEN 4.5 mm: M5 rear (-56.1,104),(-56.1,168) + M6 (-75.2,-109),(-75.2,-173),(-140.2,-173) | PRINTED washer BOTH sides + M4 Nylock under deck |
| **`M4x14 SHCS`** | **3x** | 3 mm | TAPPED 3.3 mm: M5 front (8.9,104),(8.9,168) + M6 rear-inboard (-140.2,-109) | 1 PRINTED washer · tip stays inside the acrylic (clears the 3125 below) |

---

### Step 20.2 — Hang Both Counter-Wheel Swing Arms on Pivot Stubs (Motors OUT)
*4x 1611 + 2x 6x14 dowels -> LEFT 22 mm stub + collar | RIGHT stub + M6 coupler | no counter shaft yet*

> **STOP — ORDER TRAP:** LEFT PIVOT STUB WALKS OUT: in the live CAD nothing outboard stops it (the left DS plate does not cover X -108). Cut it 22 mm (cut sheet updated) and lock a REX collar against the left arm. Do NOT insert the counter-wheel shaft yet — it must slide in AFTER the right DS plate (Step 22.2).

![Step 20.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_20_2.png)

| Qty | Part |
|---:|---|
| **2x** | shooter_coaxial_swing_arm_left/right.3mf |
| **4+2x** | 4x 1611 Bearings + 2x Trimmed 6x14 Steel Dowels |
| **2+1+1x** | 22 mm LEFT & 16.5 mm RIGHT pivot stubs + shooter_m6_stub_shaft_coupler + 1 printed REX collar |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`6x14 Dowel`** | **2x** | press | Press/epoxy into left & right swing arm 6.1 mm spring holes | Return spring anchor pins |
| **`M3x6 Set Screw`** | **1x** | 1.5 mm | REX collar on the LEFT stub, just outboard of the left arm (Y 68.4..76.4) | Left stub is otherwise free to walk out |

---

### Step 21.1 — Bench-Build Dual-Steel Flywheel Inertia Stacks (Drill 1313 Hubs!)
*Drill 4 holes in each 1313 hub to 4.2 mm -> stack 2x 3628 steel plates (counterbores OUTWARD, 45 deg clocked) -> 4x M4x16+Nylock!*

> **WARNING:** FLUSH COUNTERBORES: Both 3628 steel plates MUST have counterbores facing OUTWARD (clocked 45 deg) so M4 heads & nylocks sit flush and clear the acrylic walls!

![Step 21.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_21_1.png)

| Qty | Part |
|---:|---|
| **2x** | 1313-1632-4008 Hyper Hubs (drill 4 holes -> 4.2 mm) |
| **4x** | 3628-0032-0082 Steel Plates (2 per side) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | **8x** | 3 mm | 4 per stack through drilled 1313 hub + 2x steel plates | 8x M4 Nylock flush in counterbores! |

---

### Step 21.2 — ORDER TRAP: Mount BOTH Acrylic Double-Shear Plates NOW
*RIGHT: -60 tube through the foot-bracket bore FIRST, then drop plate + 48 tube + 2x M4x50 | LEFT: drop plate, tubes wait for 22.1*

> **STOP — ORDER TRAP:** IMPOSSIBLE IF LEFT FOR LATER: each DS plate's closed 23.6 mm hole surrounds the M5/M6 shaft (motor outboard, pulley inboard); the left plate must slide 13 mm onto the main shaft but the M5 saddle blocks it at <6 mm; the right plate's arc slot traps the counter shaft. So: plates FIRST (motors OUT, no main/counter shaft). TUBE TRAPS (live-CAD sequence check, Dec 30): the RIGHT 27.3 mm tube at (-60,240) runs through a bore in the right foot bracket and is boxed in once the plate is down — slide it in from OUTBOARD until it touches the side plate, THEN drop the right plate (0 hits), add the (48,262) tube and the 2 M4x50s. LEFT plate: drop it in (0 hits) and hang it on its 2 M4x45s with NO tubes — the -46 tube sits over the M5 20T and the 48 tube in front of the main 20T, so both go in after the left 20Ts + 260 belt are hung in 22.1.

![Step 21.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_21_2.png)

| Qty | Part |
|---:|---|
| **2+4x** | 149_shear_plate_LEFT/RIGHT + 4x Standoff Tubes (22.3L / 27.3R) |
| **2+8x** | 2x 1611 Bearings (hand slip-fit!) + 8x PRINTED 1 mm M4 Washers |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x45 BH`** | **2x** | 2.5 mm | LEFT standoffs (-46,330) & (48,262), heads INBOARD | Printed washers + Nylock OUT |
| **`M4x50 BH`** | **2x** | 2.5 mm | RIGHT standoffs (-60,240) & (48,262), heads INBOARD | Printed washers + Nylock OUT |

---

### Step 22.1 — Main Flywheel Shaft Goes In LAST Through Both DS Bearings
*Hang left 20Ts + 260 belt -> fit the 2 LEFT tubes + M4x45s -> hold stacks + 96 mm Gecko in box -> push 194 mm shaft in from the RIGHT*

> **PRO TIP:** Both shaft corridors are live-CAD clear with every motor/saddle installed, so the 194 mm shaft can be pushed in from the right through: DS-R bearing -> 27 mm outer spacer -> side-plate bearing -> stack -> 96 mm Gecko -> stack -> side-plate bearing -> outer spacer -> left 20T -> DS-L bearing. Hub clamps hold it axially. LEFT TUBES NOW: with both left 20Ts + 260 belt hanging, drop the (-46,330) 22.3 mm tube in from ABOVE and slide the (48,262) tube in from the FRONT (both 0 hits), then the 2 M4x45s + printed washers + nylocks. GECKO: tread centered at Y=0 puts the 1310 hub (Ø24 x 22) inside the inner plate's center hole, ~1 mm short of the 1313 hub nose — clamp the 1310 there.

![Step 22.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_22_1.png)

| Qty | Part |
|---:|---|
| **1+1x** | 96 mm GripForce Gecko Wheel (14 mm bore, 24 mm wide) + 1310 Hyper Hub |
| **1+2x** | 194 mm Main REX Shaft + Spacers + Step 21.1 Stacks |
| **1+1x** | Left 20T HTD-5M (main) + 260-5M-9 belt (looped on, M5 pulley hanging) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | **4x** | 3 mm | Gecko 4 mm core web -> 1310 Hyper Hub (16 mm pattern); hub on the 12 mm-deep pocket side | Blue 242 in hub threads only (8 mm engagement, no bottoming) |
| **`Hub Clamps`** | **3x** | 3 mm | 1x 1310 + 2x 1313 clamping screws onto main shaft | BLUE LOCTITE 242 (apply sparingly, wipe) |
| **`M3x6 Set Screw`** | **2x** | 1.5 mm | Left main 20T pulley (Y 71.2..83.2) | Into captive M3 nuts |

---

### Step 22.2 — Counter-Wheel Shaft In From the Right + 245 mm Belt + Springs
*Wheel between arms, 16T + 245 belt in right gap -> 164.5 mm shaft from RIGHT -> hook springs*

> **WARNING:** SHAFT ORDER (from -Y): DS-R arc slot -> 16T (Y -87..-75) -> outer spacer -> right arm bearing -> inner spacer -> counter wheel -> inner spacer -> left arm bearing. The 16T is only 1.5 mm from the acrylic DS plate: keep both set screws tight or it rubs the plate. 16T set-screw tips must sit below the groove root (file 0.5 mm if proud).

![Step 22.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_22_2.png)

| Qty | Part |
|---:|---|
| **1x** | 72 mm Counter-Wheel (3612-4008-0072) + inner/outer spacers |
| **1+1x** | 16T HTD-5M PETG-CF pulley + 245 mm 5M belt (looped on, M6 32T hanging) |
| **1+2x** | 164.5 mm Counter REX Shaft + 2x 30-32 mm Return Springs |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | **2x** | 1.5 mm | 16T counter pulley — CHECK both tips sit BELOW the tooth root | Into captive M3 nuts |
| **`M4x6 BH / Nylock`** | **2x** | 2.5 mm | Close Step 19.3 spring pins AFTER hooking the springs | Traps spring hooks |

---

### Step 23.1 — Slide M5 & M6 1620 RPM Motors In From Outboard & Clamp
*Through saddle collar + DS 23.6 mm hole into hanging pulleys -> 4x M4x30 + STEEL washers + nylocks*

> **WARNING:** VERIFY 1620 RPM (3.7:1, 5203-2402-0003) — not 1150/312! The motors go in LAST because each output shaft passes through a closed 23.6 mm hole in its acrylic DS plate. Push the motor face snug to the saddle stop, check both belts run true, THEN clamp. Steel washers only.

![Step 23.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_23_1.png)

| Qty | Part |
|---:|---|
| **2x** | 5203 Yellow Jacket 1620 RPM Motors (5203-2402-0003, M5 & M6) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x30 SHCS`** | **4x** | 3 mm | 2 per saddle across 20 mm split-clamp ears | 8x METAL M4 washers + 4x M4 Nylock |
| **`M3x6 Set Screw`** | **4x** | 1.5 mm | M5 20T + M6 32T pulleys onto motor-shaft flats | Into captive M3 nuts |

---

### Step 24.1 — Slip-Fit Exit Hood onto REX Hinge Stubs (+ Left Collar)
*Drop hood in -> 19.5 mm RIGHT (to S6) & 21 mm LEFT stubs through (-116,382) bearings -> left collar*

> **STOP — ORDER TRAP:** LEFT HINGE STUB HAS ONLY 4.4 mm IN THE HOOD'S BLIND BORE and nothing outboard stops it: cut it 21 mm (cut sheet updated) and lock a REX collar against the left bearing (Y ~62..70, live-CAD clear). The right stub is held by the S6 4001 coupler: SLIDE THE 4001 COUPLER ONTO THE RIGHT STUB'S OUTBOARD END NOW (loose) — once the S6 cradle is in (24.2) the coupler has no way on (live CAD).

![Step 24.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_24_1.png)

| Qty | Part |
|---:|---|
| **1x** | variable_pitch_exit_hood_full.3mf (PETG-CF / PLA+ 5w) |
| **2+1x** | 19.5 mm RIGHT + 21 mm LEFT REX stubs + 1 printed REX collar |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | **1x** | 1.5 mm | REX collar on the LEFT stub, tight against the left side-plate bearing | Otherwise the stub walks out |

---

### Step 24.2 — Mount S6 Hood Pitch Servo Cradle on Right Acrylic Side Plate
*Fasten S6 in cradle (4x M3x10) -> slide cradle in so the S6 spline enters the 4001 already on the stub -> 3x M3x12 + M3 washers (coupler loose!)*

> **STOP — ORDER TRAP:** COUPLER FIRST (live-CAD sequence check): the 4001 coupler must already be on the right hood stub (Step 24.1). With the S6 + cradle in place the coupler is boxed in by the servo, the stub and the side-plate bearing. Slide the cradle straight in from outboard so the spline enters the coupler (0 hits), bolt the cradle, leave the coupler loose until 25.1.

![Step 24.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_24_2.png)

| Qty | Part |
|---:|---|
| **1x** | turret_servo_cradle_s6_hood.3mf |
| **1+1x** | S6 Servo (2000-0025-0002) + 4001 Coupler |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x10 SHCS`** | **4x** | 2.5 mm | S6 servo ears into cradle M3 inserts | Into 4x Ruthex M3 inserts |
| **`M3x12 SHCS`** | **3x** | 2.5 mm | Cradle onto right side plate (-127,358), (-139,366), (-139,344) | 3x M3 flat washers · snug only! |

---

### Step 25.1 — Power-Up Servo Zero Calibration & Lock All Three 4001 Couplers
*Run HiveQueenHardwareTest -> Zero S1 (OPEN), S3 (CLOSED), S6 (24 deg R102 stow!) -> Lock all 3 clamps w/ Blue Loctite!*

> **WARNING:** 24-DEG R102 STOW CHECK: Verify flat hood face reads 24 deg at HOOD_STOW_POS (height <= 442 mm inside 18-in cube) and sweeps cleanly to 80 deg!

![Step 25.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_25_1.png)

| Qty | Part |
|---:|---|
| **3x** | S1, S3 & S6 4001-0025-4008 Servo-to-REX Couplers |
| **1x** | Digital Protractor (verify 24 deg stow!) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`4001 Clamps`** | **3x** | 2.5 mm | S1 (lipGate), S3 (indexerGate) & S6 (hoodPitch) | BLUE LOCTITE 242 — lock AFTER zeroing! |

---

## STAGE 7 — SENSORS, GUARDS, WIRING & SIGNS

### Step 26.1 — REFERENCE: How the 4 Lens-INWARD REV Sensors Mount (Fitted at 16.1 & 17.2!)
*Non-port ear: M3x8 into tower | port ear: clamp tab + M3x8 | lip: adapter on part3 (M3x25 + M3x6)*

> **STOP — ORDER TRAP:** ALREADY FITTED EARLIER — DO NOT WAIT FOR THIS PAGE (live-CAD sequence check): ballCount2 cannot slide out of / into its shroud pocket past the M7 saddle (18 mm) and throatColor has ~2 mm spare past the Expansion Hub, so all 3 shroud sensors go on at the BENCH in Step 16.1 (the cage drops with them on: 0 hits). The lip sensor + adapter are boxed in by intake wheel 5 (3 mm above) and the left funnel wing, so they go on in Step 17.2 BEFORE Step 11.2. Here: just route and plug the 4 I2C cables. PRINT THE CURRENT cad/3MF/v12 MOUNTS (Dec 18 fix): shroud towers and the lip-adapter tower are D-flatted so they no longer touch the REV case noses, and the adapter corner is trimmed to an R26 arc so intake wheel 5 clears it (0 mm3 in live CAD). Already printed the old ones? File 0.5 mm off each tower and saw the adapter corner to the arc. Remove the old outward-facing lip sensor from part3 first.

![Step 26.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_26_1.png)

| Qty | Part |
|---:|---|
| **1+1x** | REV Color Sensor V3 (throatColor) + REV Color Sensor V3 (lipColor, re-mounted) |
| **2x** | REV 2m Distance Sensors (ballCount1 & ballCount2) |
| **1+4x** | lip_color_sensor_flipped_adapter.3mf + rev_sensor_clamp_tabs_4x.3mf |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x8 SHCS`** | **3x** | 2.5 mm | Shroud sensors: non-port ear straight into the tower M3 insert | Into Ruthex M3 inserts |
| **`M3x8 SHCS`** | **4x** | 2.5 mm | Clamp tab over each port-side ear into the side-offset boss insert | Into Ruthex M3 inserts |
| **`M3x25 SHCS`** | **1x** | 2.5 mm | Lip: ear -> adapter tower -> existing j_chute_part3 insert (150.3/182.3, 43.5) | 4.2 mm thread engagement |
| **`M3x6 SHCS`** | **1x** | 2.5 mm | Lip adapter counterbored hole -> 2nd existing part3 insert | Head sits in the 6.6 mm counterbore |

---

### Step 27.1 — Mount HuskyLens AI Camera on Right Acrylic Double-Shear Plate
*Bolt HuskyLens to 38 deg L-bracket (2x M3x10) -> bolt bracket to right shear plate (2x M3x20 + 4x M3 washers + Nylocks!)*

> **WARNING:** RE-PIN HUSKYLENS CABLE BEFORE POWER-ON! DFRobot Gravity 4-pin order differs from REV JST-PH — match (+, -, SDA/T, SCL/R) pin-for-pin & check with multimeter!

![Step 27.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_27_1.png)

| Qty | Part |
|---:|---|
| **1x** | DFRobot HuskyLens AI Camera (SEN0305) |
| **1x** | dfrobot_huskylens_mount_block.3mf |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x10 SHCS`** | **2x** | 2.5 mm | HuskyLens ears into L-bracket M3 inserts | Into 2x Ruthex M3 inserts |
| **`M3x20 SHCS`** | **2x** | 2.5 mm | Bracket to right shear plate at (50,330.5) & (45,319.5) | 4x M3 washers + 2x M3 Nylock · snug! |

---

### Step 28.1 — Mount Guarded Main Power Switch & G409 Sloped Deck Shed Shields
*Drive 12x M3x12 + 12x M3 flat washers UPWARD from underneath acrylic deck into inserts + 3x M3x8 switch faceplate*

![Step 28.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_28_1.png)

| Qty | Part |
|---:|---|
| **1+2x** | REV Power Switch + Housing + Impact Guard Cage (R603.B) |
| **2x** | g409_sloped_deck_shed_shield_left/right.3mf (40 deg roofs) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x12 SHCS`** | **12x** | 2.5 mm | UPWARD from underneath acrylic deck into housing, cage & shed inserts | 12x M3 washers under acrylic · snug! |
| **`M3x8 SHCS`** | **3x** | 2.5 mm | REV-31-1387 switch faceplate into housing | Into 3x Ruthex M3 inserts |

---

### Step 29.1 — Complete 12V XT30 Power, Motors, Servos & 6 Separate I2C Buses
*Zero shared duplicate I2C addresses! Zip-tie every ~80 mm, keep harnesses clear of 7 belts & 102 mm ball corridor!*

> **STOP — ORDER TRAP:** 6 SEPARATE I2C BUSES: Ctrl Hub: 0=IMU, 1=Pinpoint(0x31), 2=HuskyLens(0x32 re-pinned!). Exp Hub: 0=lipColor(0x52), 1=throatColor(0x52), 2=ballCount1(0x29), 3=ballCount2(0x29)!

![Step 29.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_29_1.png)

| Qty | Part |
|---:|---|
| **3+1x** | 3x 50 cm XT30 Power + 50 cm RS485 between Hubs |
| **8+4x** | 8x Motor Leads + 4x Encoders (M5, M6, M7, M8!) + 3x 3125 Servo Leads |
| **6+2x** | 6x I2C Sensor Cables (1/bus!) + 2x 600 mm Pod Cables to Pinpoint |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`Zip Ties`** | **30+x** | flush cut | Bundle every 80 mm; drive leads >=15 mm above floor | Test frame-to-GND = OL (R605)! |

---

### Step 30.1 — Mount Right Top & Bottom 149 Sign Slide Rails onto Right Towers
*Bolt right top & bottom slide rails directly onto the outer face of the right vertical towers (4x M4x16 + Nylocks)*

![Step 30.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_30_1.png)

| Qty | Part |
|---:|---|
| **2x** | robot_sign_right_slide_rail_top & _bottom.3mf |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | **4x** | 3 mm | 2 per right sign slide rail directly into right towers | 4x M4 Nylock inside towers |

---

### Step 30.2 — Mount Left Sign Rails Through 45.5 mm Spacers (3x Washers on Bottom!)
*Top: 2x M4x60 -> spacers -> top-tab inserts | Bottom: 2x M4x60 + 3x PRINTED washers/head -> spacers -> Step 6.1 square nuts!*

> **WARNING:** 3x PRINTED WASHERS ON LOWER M4x60 HEADS: Keeps both lower M4x60 screw tips seated cleanly inside Step 6.1's captive square nuts without touching the Expansion Hub!

![Step 30.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_30_2.png)

| Qty | Part |
|---:|---|
| **2+4x** | Left Top/Bottom Sign Rails + 4x 45.5 mm Spacer Tubes |
| **6x** | 6x PRINTED 1 mm M4 Washers (3 stacked under EACH lower M4x60 head!) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x60 SHCS`** | **2x** | 3 mm | Left TOP rail -> 45.5 mm spacers -> top-tab M4 inserts | Threads into Ruthex M4 inserts |
| **`M4x60 SHCS`** | **2x** | 3 mm | Left BOTTOM rail -> 45.5 mm spacers -> Step 6.1 square nuts | 3x PRINTED washers under EACH head! |

---

### Step 30.3 — Slide Red or Blue 149 Alliance Signs Into Rails — BUILD COMPLETE!
*Slip AMS multi-color 149 plates cleanly into both left & right rails (57.5 mm numerals — 100% R401-R403 compliant!)*

![Step 30.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_30_3.png)

| Qty | Part |
|---:|---|
| **4x** | AMS Multi-Color 149 Sign Plates (2x Red + 2x Blue — R401-R403) |

---

