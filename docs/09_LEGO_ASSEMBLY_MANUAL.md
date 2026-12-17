# HIVE-QUEEN (FTC 149) — Studio LEGO-Style Visual Substep Manual (`v111426zf`)

**61 Dedicated Atomic Substep Cards · Real 3D Exploded Screws, Hex Nylocks, Brass Inserts, Washers & Printed Sleeves Rendered Directly in Fusion 360!**

> **Printable Studio-Grade LEGO Booklet:** Open **`docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf`** (65 landscape pages: Cover, Page 2 1:1 True-Scale Screw Length Ruler, Page 3 Filament Tiers & Sleeves Guide, **61 dedicated substep pages**, and Final Pit Sign-Off!).

![HIVE-QUEEN v111426zf Completed Robot](assembly_images/step_00_hero_front_right.png)

## Step 0 — Bench Prep, Filament Tiers & Acrylic Law

1. **Ruthex Heat-Set Inserts (Printed Parts ONLY — NEVER in acrylic!):** M4x8.1 into `5.6 mm` holes (`33x` total); M3x5.7 into `4.0 mm` holes (`45x` total). Iron `250-260 C` PETG-CF / `205 C` PLA+.
2. **Cast Acrylic Law:** Hand-tap the `9x 3.3 mm` deck holes **M4 x 0.7** with **soapy water ONLY** — NEVER petroleum oil, solvent, or Loctite! Always use **PRINTED 1 mm M4 washers** on acrylic.
3. **Filament Tiers (1-Spool PETG-CF Budget):** **MUST BE PETG-CF/PETG (`5` parts):** M5/M6/M7/M8 motor clamps + `htd5m_16t_9mm_rex8.3mf`. **PREFER PETG-CF/PETG/PLA+ (`5` parts):** exit hood + S1/Switch cages + funnel wings. **PLA/PLA+ OK:** all 5 J-Chute pieces, shrouds, hub plates, mounts, sheds, signs & 49-pc printed hardware kit. *(5x intake wheels stay TPU 95A; 0 odometry cradles needed!)*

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
*Press 4x 1611 bearings into arms -> load 5x TPU compliant wheels + 20T pulley (Y=+92) onto front REX shaft*

![Step 11.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_11_1.png)

| Qty | Part |
|---:|---|
| **2x** | floating_intake_swing_arm_left/right.3mf |
| **5x** | Spoked TPU 95A Compliant Wheels (floating_spoked_compliant_wheel_1 x5) |
| **1+4x** | 1x 20T HTD-5M Pulley (Y=+92) + 4x 1611 Bearings + Front REX Shaft |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | **2x** | 1.5 mm | Front roller 20T pulley at Y=+92.0 mm | Tighten onto REX flats |

---

### Step 11.2 — Hang Floating Intake on Pivot Stubs & Loop BOTH HTD-5M Belts
*Feed left pivot stub through 2x 20T pulleys + 215 mm belt (Y=+61.6) & 260 mm belt (Y=+92.0) -> lock collars & set screws!*

![Step 11.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_11_2.png)

| Qty | Part |
|---:|---|
| **2x** | 20T HTD-5M Pulleys on Left Pivot Stub |
| **1+1x** | 215 mm Belt (3412-0009-0215) & 260 mm Belt (260-5M-9) |
| **2+4x** | Left/Right Pivot REX Stubs + 4x 2910 Shaft Collars |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | **4x** | 1.5 mm | 2 per left pivot 20T pulley (align coplanar!) | Into captive M3 hex nuts |
| **`2910 Collars`** | **4x** | 2.5 mm | Retain pivot stubs & front roller axle axially | BLUE LOCTITE 242 |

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

### Step 12.3 — Install G407 Front Lip Blocker Gate & S1 4001 Coupler (Leave Loose!)
*Seat blocker bearings at (156,168), slide REX stubs through G407 gate, & fit S1 4001 coupler (lock in Step 25!)*

> **WARNING:** LEAVE S1 4001 COUPLER LOOSE: You will command LIP_GATE_OPEN in Step 25 before locking the clamp with Blue Loctite!

![Step 12.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_12_3.png)

| Qty | Part |
|---:|---|
| **1x** | g407_front_lip_blocker_gate.3mf |
| **2+1x** | 2x 1611 Bearings + REX Stubs + S1 4001 Coupler |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`4001 Clamp`** | **1x** | 2.5 mm | S1 servo-to-REX coupler — LEAVE LOOSE until Step 25 zeroing! | Lock w/ Loctite in Step 25 |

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

### Step 14.3 — Install 3-Prong Indexer Gate on REX Shaft Under Bend
*Center the 3 fingers inside part2's floor slits, slide REX shaft into S3's 4001 coupler (leave loose for Step 25!)*

![Step 14.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_14_3.png)

| Qty | Part |
|---:|---|
| **1x** | indexer_stopper_gate_3prong_fingers.3mf |
| **1x** | indexer_gate_rex_shaft (8 mm REX) |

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

### Step 15.2 — Seat J2 Bearings & Bolt Both Violet Magazine Shrouds to J-Chute
*Press 2x 1611 bearings into J2 bores (32.2, 158.4) & bolt both shrouds cleanly onto J-Chute sides (6x M3x12)*

![Step 15.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_15_2.png)

| Qty | Part |
|---:|---|
| **2x** | sprung_magazine_shroud_left/right.3mf |
| **2x** | 1611-0514-4008 Flanged Bearings (J2 bores) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x12 SHCS`** | **6x** | 2.5 mm | 3 per side through shroud flanges into J-chute M3 inserts | Into Ruthex M3 inserts |

---

### Step 16.1 — Bolt M8 Rail Saddle & Clamp M8 (1150 RPM) with Outboard Double-Shear Plate
*4x M4 inserts in M8 saddle bottom -> 4x M4x10 BH UP from rail | Clamp M8 in BOTH rail saddle & shear plate (4x M4x30)!*

> **WARNING:** METAL WASHERS ONLY: Use STEEL M4 washers on both sides of ALL 4 M8 split-clamp pinch bolts (2 on full-height rail saddle + 2 on outboard double-shear plate)!

![Step 16.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_16_1.png)

| Qty | Part |
|---:|---|
| **1x** | 5203 1150 RPM Motor M8 (5203-2402-0005) |
| **2x** | m8_magazine_motor_clamp_saddle_right (Ø37.8mm clamp!) & magazine_outboard_double_shear_plate_right (PETG-CF!) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x10 BH`** | **4x** | 2.5 mm | Driven UPWARD from inside right 17-hole rail into bottom M4 inserts! | Into 4x Ruthex M4 inserts · 0 nylocks |
| **`M4x30 SHCS`** | **4x** | 3 mm | 2 on rail saddle top ears (Ø37.8) + 2 on double-shear collar (Ø36.4) | 8x METAL M4 washers + 4x M4 Nylock |

---

### Step 16.2 — Install Gecko 1 & Gecko 2 72 mm Feeder Wheels on Coaxial Swing Arms
*Assemble Gecko 1 cantilever shaft + Gecko 2 dual swing arms + J2 jackshaft with 1611 bearings & collars*

![Step 16.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_16_2.png)

| Qty | Part |
|---:|---|
| **2x** | 72 mm Gecko Wheels (3612-4008-0072) |
| **3x** | gecko1_coaxial_swing_arm_on_m8 & gecko2_coaxial_swing_arm_left/right.3mf |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`6x14 Dowel`** | **1x** | press | Press trimmed 6x14 mm steel dowel into Gecko 1 arm 6.1 mm bore | Spring anchor pin |

---

### Step 16.3 — Loop All 3 HTD-3M Magazine Belts & Hook Both Gecko Return Springs
*Inboard lane (Y=-59.8): 2x 213-3M-06 (B1+B3) | Outboard lane (Y=-75.2): 258-3M-06 (B2) | Lock 12x M3x6 + hook springs!*

> **WARNING:** 3-BELT LANE ORDER: Inboard (Y=-59.8) holds B1 (M8 33T -> G1 33T) & B3 (J2 33T -> G2 33T). Outboard (Y=-75.2) holds B2 (M8 32T -> J2 32T)!

![Step 16.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_16_3.png)

| Qty | Part |
|---:|---|
| **4+2x** | Printed HTD-3M Pulleys: 4x 33T + 2x 32T |
| **2+1x** | 2x Gates 213-3M-06 (B1 & B3) + 1x Gates 258-3M-06 (B2) |
| **1+1x** | Gecko 1 Extension Spring + Gecko 2 Torsion Spring (on J2 stub) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | **12x** | 1.5 mm | 2 per each of the 6 HTD-3M pulleys on REX flats | Into captive M3 hex nuts |

---

## STAGE 6 — ACRYLIC TURRET & SHOOTER

### Step 17.1 — ORDER TRAP #4: Tap Acrylic Deck (Soapy Water!) & Pre-Mount 3125 Injector
*Hand-tap 9x 3.3 mm holes M4x0.7 w/ SOAPY WATER ONLY -> bolt 3125 Injector UNDER deck (4x M4x14 + PRINTED Washers!)*

> **STOP — ORDER TRAP:** ACRYLIC LAW: Hand-tap with SOAPY WATER ONLY (never petroleum oil/solvent!). NEVER use Loctite near acrylic. Tighten finger-tight + 1/4 turn ONLY!

![Step 17.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_17_1.png)

| Qty | Part |
|---:|---|
| **1x** | 149_turret_deck_QTY1 (6.35 mm Cast Acrylic) |
| **1+4x** | goBILDA 3125 Servo Power Injector + 4x PRINTED 1 mm M4 Washers |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x14 SHCS`** | **4x** | 3 mm | 3125 Injector UNDER deck at (6/-26, 82.2/114.2) | 4x PRINTED M4 Washers · DRY & SNUG · NO Loctite! |

---

### Step 18.1 — Mount Cast Acrylic Turret Deck onto All 4 Vertical Towers
*Fasten 2 open holes (M4x16 + PRINTED washers BOTH sides + Nylock) + drive 2x M4x8 UPWARD into tapped deck holes!*

![Step 18.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_18_1.png)

| Qty | Part |
|---:|---|
| **1x** | Pre-assembled Turret Deck + 3125 Injector |
| **4x** | PRINTED 1 mm M4 Acrylic Washers |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | **2x** | 3 mm | Open holes (-144,-0.7) & (-152,124) | PRINTED M4 washers BOTH sides + M4 Nylock |
| **`M4x8 SHCS`** | **2x** | 3 mm | Driven UPWARD from inside left tower into (8.9,168) & (8.9,104) | DRY & SNUG ONLY · ZERO Loctite! |

---

### Step 19.1 — Hand Slip-Fit 6x 1611 Flanged Bearings Into Recut Acrylic Side Plates
*Slide 3x 1611 bearings by HAND into each acrylic side plate (flanges OUTBOARD) — NEVER hammer acrylic!*

> **WARNING:** NEVER HAMMER BEARINGS INTO ACRYLIC: All 6 bearings must slip in by hand! Wrap 1 layer of Kapton tape if loose — NEVER CA glue!

![Step 19.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_19_1.png)

| Qty | Part |
|---:|---|
| **2x** | 149_shooter_side_plate_LEFT/RIGHT (RECUT v111426zf!) |
| **6x** | 1611-0514-4008 Flanged Bearings |

---

### Step 19.2 — Bolt Acrylic Side Plates to Foot Brackets & Down Through Deck
*3x M3x12 + M3 washers/side FROM INSIDE into foot inserts -> 2x M3x20 + M3 washers/side down through foot + deck!*

![Step 19.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_19_2.png)

| Qty | Part |
|---:|---|
| **2x** | turret_side_plate_foot_bracket_left/right.3mf |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x12 SHCS`** | **6x** | 2.5 mm | 3/side FROM INSIDE shooter box -> acrylic -> foot inserts | 6x M3 flat washers · snug only |
| **`M3x20 SHCS`** | **4x** | 2.5 mm | 2/side down through foot + deck -> shroud top inserts | 4x M3 flat washers · snug only |

---

### Step 19.3 — Install Both Shooter Spring Pins at (-76, 300) With 12 mm Printed Sleeves
*Stack: M4x25 INBOARD -> PRINTED washer -> acrylic -> 12 mm sleeve -> PRINTED washer + Nylock OUTBOARD (finger-tight!)*

![Step 19.3 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_19_3.png)

| Qty | Part |
|---:|---|
| **2x** | shooter_spring_pin_sleeve_12mm.3mf |
| **4x** | PRINTED 1 mm M4 Washers |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x25 SHCS`** | **2x** | 3 mm | INBOARD -> acrylic (-76,300) -> 12 mm sleeve -> OUTBOARD | 2x PRINTED washers + M4 Nylock (loose till 22.2!) |

---

### Step 20.1 — Bolt M5 & M6 PETG-CF Motor Saddles onto the Cast Acrylic Deck
*5x M4x25 + PRINTED washers BOTH sides + Nylocks (open holes) + 3x M4x14 + PRINTED washers (tapped holes — DRY & SNUG!)*

![Step 20.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_20_1.png)

| Qty | Part |
|---:|---|
| **2x** | turret_flywheel_motor_saddle_left_m5 & _right_m6 (MUST BE PETG-CF!) |
| **10x** | PRINTED 1 mm M4 Washers |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x25 SHCS`** | **5x** | 3 mm | Open deck through-holes under M5 & M6 saddles | PRINTED washers BOTH sides + M4 Nylock |
| **`M4x14 SHCS`** | **3x** | 3 mm | Tapped deck holes under M6 saddle | 3x PRINTED washers · DRY & SNUG! |

---

### Step 20.2 — Clamp M5 & M6 1620 RPM Flywheel Motors in Split-Clamp Collars
*CONFIRM 1620 RPM (5203-2402-0003)! Torque 4x M4x30 SHCS + 8x METAL M4 washers + 4x Nylocks across collar ears*

> **WARNING:** VERIFY MOTOR RPM: Both M5 & M6 MUST be 1620 RPM (3.7:1, 5203-2402-0003) — NOT 1150 RPM or 312 RPM! Use STEEL washers ONLY!

![Step 20.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_20_2.png)

| Qty | Part |
|---:|---|
| **2x** | 5203 Yellow Jacket 1620 RPM Motors (5203-2402-0003, M5 & M6) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x30 SHCS`** | **4x** | 3 mm | 2 per saddle across 20 mm split-clamp ears | 8x METAL M4 washers + 4x M4 Nylock |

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

### Step 21.2 — Load 96 mm Rhino Wheel & Both Steel Inertia Stacks onto Main Shaft
*Bolt Rhino wheel to 1310 hub (4x M4x12 + Loctite), slide main REX shaft through (32,324) bearings & lock all 3 hub clamps!*

![Step 21.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_21_2.png)

| Qty | Part |
|---:|---|
| **1+1x** | 96 mm Rhino Wheel + 1310 Hyper Hub |
| **1+2x** | Main 8 mm REX Shaft + Inner Spacers + Step 21.1 Stacks |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | **4x** | 3 mm | 96 mm Rhino wheel to 1310 Hyper Hub | BLUE LOCTITE 242 |
| **`Hub Clamps`** | **3x** | 3 mm | 1x 1310 + 2x 1313 clamping screws onto main shaft | BLUE LOCTITE 242 |

---

### Step 22.1 — Assemble 72 mm Coaxial Counter-Wheel & Pivot Arms on M6 Axis
*Seat 4x 1611 bearings + press 2x 6x14 spring dowels -> pivot coaxial arms at (-107.7, 264.9) w/ 67.5 mm rest nip!*

![Step 22.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_22_1.png)

| Qty | Part |
|---:|---|
| **1+2x** | 72 mm Counter-Wheel (3612-4008-0072) + shooter_coaxial_swing_arm_left/right |
| **4+2x** | 4x 1611 Bearings + 2x Trimmed 6x14 Steel Dowels + Counter REX Shaft |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`6x14 Dowel`** | **2x** | press | Press/epoxy into left & right swing arm 6.1 mm spring holes | Return spring anchor pins |

---

### Step 22.2 — Loop Left (1:1) & Right (2:1 Overdrive) Shooter Belts + Hook Return Springs
*Left: 20T->260mm->20T | Right: 32T->245mm->16T PETG-CF (check set screws recessed!) | Hook springs & lock Step 19.3 nylocks!*

> **WARNING:** 16T BACKUP PULLEY CHECK: Confirm both M3x6 set screws sit BELOW the tooth groove bottom before wrapping the 245 mm belt (file 0.5 mm off tip if proud)!

![Step 22.2 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_22_2.png)

| Qty | Part |
|---:|---|
| **4x** | Pulleys: 2x 20T (L), 1x 32T (M6), 1x 16T (PETG-CF backup) |
| **2+2x** | 260-5M-9 (L) + 245 mm (R) Belts + 2x 30-32 mm Return Springs |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | **8x** | 1.5 mm | 2 per pulley — on 16T CHECK tips sit BELOW groove root! | Into captive M3 nuts |
| **`M4 Nylock`** | **2x** | 7 mm | Re-tighten Step 19.3 outboard nylocks AFTER hooking springs! | Traps spring hooks cleanly |

---

### Step 23.1 — ORDER TRAP — FLIPPED BOLTS! Mount Acrylic Double-Shear Plates
*Drive 2x M4x45 BH (Left) & 2x M4x50 BH (Right) FROM INSIDE SHOOTER BOX OUTWARD -> PRINTED washers + Nylocks outboard!*

> **STOP — ORDER TRAP:** FLIPPED BUTTON-HEAD DIRECTION: Drive ALL 4x M4x45/50 BH screws FROM INSIDE THE SHOOTER BOX OUTWARD so low-profile button heads clear 92 mm NECTAR balls and tall nylocks sit safely outside!

![Step 23.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_23_1.png)

| Qty | Part |
|---:|---|
| **2+4x** | 149_shear_plate_LEFT/RIGHT + 4x Standoff Tubes (22.3L / 27.3R) |
| **2+8x** | 2x 1611 Bearings (hand slip-fit!) + 8x PRINTED 1 mm M4 Washers |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M4x45 BH`** | **2x** | 2.5 mm | LEFT standoffs (-46,330) & (48,262) — HEADS INBOARD! | PRINTED washers BOTH sides + Nylock OUT |
| **`M4x50 BH`** | **2x** | 2.5 mm | RIGHT standoffs (-60,240) & (48,262) — HEADS INBOARD! | PRINTED washers BOTH sides + Nylock OUT |

---

### Step 24.1 — Slip-Fit PETG-CF Twin-Ribbed Exit Hood onto REX Hinge Stubs
*Slide left & right 8 mm REX hinge stubs through (-116, 382) side-plate bearings into hood's +0.16 mm slip-fit REX bores*

![Step 24.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_24_1.png)

| Qty | Part |
|---:|---|
| **1x** | variable_pitch_exit_hood_full.3mf (PETG-CF / PLA+ 5w) |
| **2x** | 8 mm REX Hood Hinge Stub Shafts |

---

### Step 24.2 — Mount S6 Hood Pitch Servo Cradle on Right Acrylic Side Plate
*Fasten S6 in cradle (4x M3x10) -> bolt cradle to right side plate (3x M3x12 + M3 washers) -> fit 4001 coupler (loose!)*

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

### Step 26.1 — Mount All 3 Left-Shroud Ball Sensors (Slots 1, 2 & 3)
*Bolt throatColor V3 (upper), ballCount1 (mid) & ballCount2 (lower) behind left shroud windows (6x M3x8 SHCS)*

![Step 26.1 Studio 3D Exploded Render](assembly_images/lego_substeps/studio_26_1.png)

| Qty | Part |
|---:|---|
| **1x** | REV Color Sensor V3 (throatColor) |
| **2x** | REV 2m Distance Sensors (ballCount1 & ballCount2) |

| Fastener | Qty | Tool | Where It Goes | Nut / Insert |
|---|---:|---|---|---|
| **`M3x8 SHCS`** | **6x** | 2.5 mm | 2 per sensor into left violet shroud M3 inserts | Into 6x Ruthex M3 inserts |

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

