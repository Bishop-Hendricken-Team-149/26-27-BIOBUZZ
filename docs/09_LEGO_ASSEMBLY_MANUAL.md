# HIVE-QUEEN (FTC Team 149) — 30-Step LEGO-Style Assembly Manual

**CAD Master:** `HIVE QUEEN v111426zf` · **Mass:** `12.44 kg (27.4 lb)` · **Stowed (R102):** `444.0 × 447.6 × 441.6 mm` (`< 457.2 mm`)  
**Coordinate Frame:** `+X` = Front (Intake) · `+Y` = Left (Expansion Hub) · `+Z` = Up (Turret)  
**Printable Booklet:** `docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf` (34-page landscape LEGO-Technic PDF)

![HIVE QUEEN v111426zf Completed Robot](./assembly_images/step_00_hero_front_right.png)

---

## Everything You Still Need to Buy (Delta vs. Your Inventory Sheet)

Print the 49-piece **`cad/3MF/v12/printed_hardware/ALL_PRINTED_HARDWARE_KIT_PLATE.3mf`** (`~16 g` PETG-CF or PLA+, 100% infill, ~25 min) to replace all goBILDA standoffs/spacers & acrylic washers (`-$28.67` saved!). Then you only need:

| Vendor | SKU / Item | Qty | Est. Cost | Where It Goes |
|---|---|---:|---:|---|
| **goBILDA** | `5203-2402-0003` | 2 | $109.98 | 5203 Yellow Jacket 1620 RPM (M5 & M6 shooter) — $0 net if you exchange 2 unopened 1150 RPM motors! |
| **goBILDA or Ace** | `2802-0004-0010` | 3x25 (need 47) | $10.17 | M4 x 10 mm low-profile button head (clears drive motor cans on M7/M8 + hub plates + odom cradles) |
| **goBILDA or Ace** | `2802-0004-0045` | 1x25 (need 2) | $4.89 | M4 x 45 mm low-profile button head (flipped inboard on left acrylic double-shear standoffs) |
| **goBILDA or Ace** | `2802-0004-0050` | 1x25 (need 2) | $5.19 | M4 x 50 mm low-profile button head (flipped inboard on right acrylic double-shear standoffs) |
| **Ace / Home Depot** | `M4-0.7 Threaded Rod (1 ft)` | 1 rod | ~$3.00 | Cut to 85-90 mm + M4 nylocks on both ends for right intake upper & lower hard-stop through-bolts |
| **Ace / Home Depot** | `Steel M4 Flat Washers` | 20+ pcs (need 16) | ~$2.50 | METAL ONLY for the 8x M4x30/35 motor split-clamp pinch bolts (acrylic washers are printed!) |
| **Ace / Home Depot** | `Plain Steel M4 Hex Nuts` | 2 pcs | ~$0.50 | File down to 2.8 mm thick for the 2 captive pockets in Expansion Hub plate (or buy 2803-0007-0007) |
| **Amazon** | `B0FGV5FCBN` | 1 kit (1120 pcs) | $9.99 | M3x6..30 SHCS + M3 standard hex nuts (for pulleys) + M3 flat washers (for acrylic & gecko1 pin) |
| **Amazon** | `B09NM4FPPT` | 1 pack (100 pcs) | $9.99 | M3 x 6 mm SS set screws for all printed HTD pulleys (replaces short M3x4 screws on old sheet) |
| **MDS of Michigan** | `Gates 258-3M-06` | 1 (+1 spare rec.) | $4.99 | HTD-3M 86T 6 mm belt (M8 -> J2 jackshaft, Belt B2 — left unordered on your sheet!) |
| **goBILDA (check Row 49)** | `2910-0920-4008 / 1522 / 4007` | as needed | check stock | 8 mm REX collars, shaft spacers & coupler (marked SOLD OUT on your sheet — check shop bins first) |

![Printed Hardware Kit](./assembly_images/printed_hardware_plate_preview.png)

![How Printed Sleeves Over Steel Screws & Washers Work](./assembly_images/printed_sleeves_and_washers_explainer.png)

---

## Step 0 — Bench Prep & Screw / Hex-Key Rules (Do Before Step 1)

1. **Heat-Set Inserts (Printed Parts ONLY — NEVER Acrylic):** Press Ruthex `M4 × 8.1` into every `5.6 mm` hole (`39` total) and `M3 × 5.7` into every `4.0 mm` hole (`45` total). Iron temp: `250–260 °C` (PETG/PETG-CF) or `200–210 °C` (PLA+).
2. **Cast Acrylic Deck Tapping:** Hand-tap the 9 × `3.3 mm` holes in `149_turret_deck_QTY1` to `M4 × 0.7` using **soapy water ONLY** (NEVER oil, solvent, CA glue, or Loctite near cast acrylic!).
3. **Printed HTD Pulleys:** Drop **2 × M3 standard hex nuts** (from `B0FGV5FCBN`) into each pulley's slots and start **2 × `M3 × 6` set screws** (`B09NM4FPPT`).
4. **Filament Choice (PETG-CF vs. PLA / PLA+ — 1-Spool Budget Option):**
   * **MUST BE PETG-CF (or PETG) — DO NOT USE PLA (5 parts, ~450 g total):** `turret_flywheel_motor_saddle_left_m5`, `_right_m6`, `m7_intake_motor_clamp_saddle_left`, `magazine_outboard_double_shear_plate_right`, and `htd5m_16t_9mm_rex8.3mf` (hot 5203 motor cans & high-RPM set-screw preload make PLA creep/loosen!).
   * **STRONGLY PREFER PETG-CF (1 part) / PETG or PLA+ (4 exterior impact parts):** `variable_pitch_exit_hood_full` (PETG-CF best; fallback PLA+ 5 walls/50% + spare) · `s1_servo_guard_cage`, `main_power_switch_impact_guard_cage`, `asymmetrical_funnel_wing_left_long/_right_short` (avoid plain brittle PLA on collisions).
   * **PLA / PLA+ IS 100% FINE (all remaining parts!):** All 5 J-Chute pieces (actually lower friction in PLA!), both magazine shrouds, both REV hub plates, both G409 shed shields, foot brackets, S3/S6 servo mounts, odom cradles, switch housing, standoff tubes, HuskyLens block, signs, and all 49 pcs in `ALL_PRINTED_HARDWARE_KIT_PLATE.3mf` (5× intake compliant wheels remain TPU 95A).
5. **Hex-Key & Fastener Color Code:**
   * **`M4 SHCS` (`3 mm` hex key):** Standard structural bolts (`2800-0004-*`).
   * **`M4 BH` (`2.5 mm` hex key):** Low-profile button heads (`2802-0004-*`) where head height clears drive motors or 92 mm NECTAR balls.
   * **`M3 SHCS` (`2.5 mm` hex key):** Sensors, servos, acrylic feet, J-chute seams, deck guards, REV hubs (`B0FGV5FCBN`).
   * **`M3 Set Screw` (`1.5 mm` hex key):** All printed HTD pulley grub screws (`B09NM4FPPT`).
   * **Blue Loctite 242:** Metal-to-metal ONLY (`5203` faceplates, `2315` miters, `1310/1313` hubs, `4001` servo couplers). **NEVER on acrylic or plastic!**

---

## STAGE 1 — BASE CHASSIS FRAME

### Step 1 — Build the Main U-Channel Perimeter
*Join the 2x 17-Hole Side Rails with the Rear & Mid 10-Hole Crossbars*

> **CRITICAL NOTE:** SQUARE CHECK: Before fully tightening, measure both diagonals of the frame — they must match within 1 mm so the mecanum wheels track straight.

![Steps 1-3 Target — Base chassis rails, crossbars, 4 towers, and pre-installed front chute hangers](./assembly_images/step_01_chassis_hangers.png)
*Steps 1-3 Target — Base chassis rails, crossbars, 4 towers, and pre-installed front chute hangers*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | 17-Hole U-Channel Rails, 432 mm (1120-0017-0432) |
| 2 | 10-Hole U-Channel Crossbars, 264 mm (1120-0010-0264) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | 16 | 3 mm | 4 per corner joining rails (Y=+-156) to rear (X=-192) & mid (X=-24) crossbars | M4 nylock inside · NO Loctite |

#### Step-by-Step Instructions
- [ ] **1.1** Lay the left (Y=+156 mm) and right (Y=-156 mm) 17-hole rails parallel with their open U-channels facing DOWN/INWARD per CAD.
- [ ] **1.2** Place the rear 10-hole crossbar at X=-192 mm (flush with rear ends) and the mid 10-hole crossbar at X=-24 mm.
- [ ] **1.3** Fasten all 4 rail-to-crossbar joints using 4x M4x12 SHCS + M4 nylock per corner (16 total), leaving snug until diagonals measure equal, then tighten fully.

---

### Step 2 — Mount the 4 Vertical Towers & Upper Rear Crossbar
*Stand the 4x 5-Hole Towers on Quad Blocks and Tie the Rear Pair Across the Top*

![Step 2 — 4 vertical towers on quad blocks + upper rear 10-hole crossbar](./assembly_images/step_01_chassis_hangers.png)
*Step 2 — 4 vertical towers on quad blocks + upper rear 10-hole crossbar*

#### Parts Needed
| Qty | Part |
|---:|---|
| 4 | Quad Block Pattern Mounts (1201-0043-0002) |
| 4 | 5-Hole U-Channel Towers, 144 mm (1120-0005-0144) |
| 1 | 10-Hole Upper Rear Crossbar, 264 mm (1120-0010-0264) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | 16 | 3 mm | 4 per quad block bolting to top of 17-hole rails at X=-144 (rear) & X=-12 (mid) | Threads into 1201 quad block |
| **`M4x12 SHCS`** | 16 | 3 mm | 4 per tower bolting the 5-hole channels vertically onto the quad blocks | Threads into 1201 quad block |
| **`M4x12 SHCS`** | 8 | 3 mm | 4 per side tying the 3rd 10-hole crossbar across the rear tower tops (Z=192) | M4 nylock inside |

#### Step-by-Step Instructions
- [ ] **2.1** Bolt 2x 1201 quad blocks on top of the rails at X=-144 mm (rear pair) and 2x at X=-12 mm (mid pair) using 4x M4x12 SHCS each.
- [ ] **2.2** Stand all 4x 5-hole vertical towers on the quad blocks (open channels facing inward) and bolt with 4x M4x12 SHCS per tower.
- [ ] **2.3** Bolt the 3rd 10-hole crossbar across the top of the two rear towers at Z=192 mm (4x M4x12 + M4 nylock each side).

---

### Step 3 — Pre-Install Front J-Chute Hangers (ORDER TRAP #1!)
*Bolt Both Front Hangers Inside the Front Rails BEFORE Installing Front Drive Axles*

> **RED ORDER TRAP:** ORDER TRAP #1: You MUST bolt j_chute_part4_front_hanger_left & _right now! Once the front drive axles & miter gears go in (Step 5), these 8 holes are completely blocked. NOTE: part4 takes ZERO heat-set inserts — the 4 vertical holes take M4x16 + nylock to the rail, and the 3 horizontal holes are 3.4 mm clearance holes for Step 14!

![Step 3 Exact Hole Map — part4 takes ZERO inserts (4x M4x16+nylock to rail; 6x M3 inserts go in part3!)](./assembly_images/jchute_hanger_inserts_closeup.png)
*Step 3 Exact Hole Map — part4 takes ZERO inserts (4x M4x16+nylock to rail; 6x M3 inserts go in part3!)*

![Step 3 Clearance Check — Front hanger clearing the Step 5 front axle & miter gear](./assembly_images/step_02b_miter_closeup.png)
*Step 3 Clearance Check — Front hanger clearing the Step 5 front axle & miter gear*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | j_chute_part4_front_hanger_left.3mf (PETG-CF / PLA+) |
| 1 | j_chute_part4_front_hanger_right.3mf (PETG-CF / PLA+) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | 8 | 3 mm | 4 per side through INNER wall of front rails at (152,32), (160,40), (160,56), (168,32) | M4 nylock inside rail · NO Loctite |

#### Step-by-Step Instructions
- [ ] **3.1** Hold j_chute_part4_front_hanger_left against the INNER wall of the left 17-hole rail with its 1.5 mm circular recess centered around the front axle bore at (168, 48).
- [ ] **3.2** Drive 4x M4x16 SHCS per side through the 4 vertical 4.5 mm holes at (152,32), (160,40), (160,56), (168,32) and tighten onto M4 nylocks inside the rail.
- [ ] **3.3** Leave the 3 horizontal 3.4 mm clearance holes on the inward lip open — in Step 14, 3x M3x12 screws per side will drop TOP-DOWN through them into Ruthex M3 inserts pressed into j_chute_part3_front_ramp.

---

## STAGE 2 — MECANUM DRIVETRAIN

### Step 4 — Mount All 4 Drive Motors Inside the Rails
*M1 (FL), M2 (BL), M3 (FR), M4 (BR) — 312 RPM 5203 Motors on Quad Blocks*

> **CRITICAL NOTE:** CABLE EXIT ORIENTATION: Rotate every 5203 motor so its rear power & encoder wires point STRAIGHT DOWN out of the rail's open bottom! Front & rear motor caps share a 19.2 mm gap at X=2.4..21.6 mm.

![Steps 4-5 — All 4 drive motors inside rails + 1:1 miter bevels + 96 mm mecanum wheels](./assembly_images/step_02_drivetrain.png)
*Steps 4-5 — All 4 drive motors inside rails + 1:1 miter bevels + 96 mm mecanum wheels*

#### Parts Needed
| Qty | Part |
|---:|---|
| 4 | 5203 Yellow Jacket 312 RPM Motors (5203-2402-0019) |
| 4 | Quad Block Pattern Mounts (1201-0043-0002) |
| 4 | 30T Steel Miter Pinions, 8 mm REX (2315-4008-0030) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x8 SHCS`** | 16 | 3 mm | 4 per motor bolting 5203 gearbox faceplate to 1201 quad block | BLUE LOCTITE 242 (metal-to-metal!) |
| **`M4x8 SHCS`** | 16 | 3 mm | 4 per quad block bolting motor assembly inside left/right 17-hole rails | Threads into 1201 quad block |
| **`2315 Clamp`** | 4 | 2.5 mm | Pinch screw on each motor-shaft 2315 miter pinion (leave loose for Step 5!) | Tighten w/ Blue Loctite in Step 5 |

#### Step-by-Step Instructions
- [ ] **4.1** Bolt each 312 RPM 5203 motor onto a 1201 quad block using 4x M4x8 SHCS with a tiny drop of blue Loctite on each screw.
- [ ] **4.2** Mount M1 (FL) and M2 (BL) inside the left rail and M3 (FR) and M4 (BR) inside the right rail using 4x M4x8 SHCS per quad block, verifying rear wires exit DOWN.
- [ ] **4.3** Slide one 2315 miter pinion onto each motor's 8 mm REX shaft — leave its clamping screw slightly loose so you can phase the gears in Step 5.

---

### Step 5 — Install Wheel Axles, Miter Gears, Thrust Bearings & Mecanum Wheels
*Phase All 4 Miter Pairs for Zero Bind & Check X-Pattern Wheel Rollers*

> **CRITICAL NOTE:** MECANUM ROLLER PATTERN: Looking straight DOWN from above the robot, the top rollers on all 4 wheels MUST form an 'X' pointing toward the robot's center — otherwise strafing will spin instead of strafe!

![Step 5 — Complete 4-wheel mecanum drivetrain](./assembly_images/step_02_drivetrain.png)
*Step 5 — Complete 4-wheel mecanum drivetrain*

![Step 5 Detail (Underside) — Exact 2315 miter mesh + 1613 thrust bearing stack](./assembly_images/step_02b_miter_closeup.png)
*Step 5 Detail (Underside) — Exact 2315 miter mesh + 1613 thrust bearing stack*

#### Parts Needed
| Qty | Part |
|---:|---|
| 8 | 8 mm REX Flanged Ball Bearings (1611-0514-4008) |
| 4 | 30T Steel Axle Miter Gears (2315-4008-0030) |
| 4 | 8 mm Thrust Bearings — 2 washers + ball cage each (1613-0516-0008) |
| 4 | Cut 8 mm REX Wheel Axles + 4x Hyper Hubs (1310-0016-4008) |
| 4 | 96 mm Mecanum Wheels (2 LH + 2 RH, 3213-3606-0002) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`2315 Clamp`** | 8 | 2.5 mm | Clamping screws on all 4 motor pinions + 4 axle miters after phasing | BLUE LOCTITE 242 · torque tight |
| **`M4x12 SHCS`** | 16 | 3 mm | 4 per wheel bolting each 96 mm mecanum wheel to its 1310 Hyper Hub | BLUE LOCTITE 242 · metal threads |
| **`1310 Clamp`** | 4 | 3 mm | Clamping pinch screw on each 1310 Hyper Hub onto REX wheel axle | BLUE LOCTITE 242 |

#### Step-by-Step Instructions
- [ ] **5.1** Press 2x 1611 flanged bearings into the inner and outer walls of the 17-hole rails at X=+168 mm (front) and X=-144 mm (rear).
- [ ] **5.2** Nest a 1613 thrust bearing (washer-cage-washer) into the dished back face of each axle 2315 miter gear, then slide the REX wheel axle through both bearings and the gear.
- [ ] **5.3** Slide each motor pinion into full tooth mesh, spin by hand to verify silky-smooth zero-bind rotation, and lock all 8x 2315 clamps with blue Loctite.
- [ ] **5.4** Mount all 4x 96 mm mecanum wheels onto 1310 Hyper Hubs (4x M4x12 + Loctite each) and verify the top-down 'X' roller pattern.

---

## STAGE 3 — LOWER ELECTRONICS & BATTERY

### Step 6 — Pre-Assemble REV Hubs on Printed Plates (ORDER TRAP #2!)
*Bolt Hubs to Insulating Plates & Drop Captive M4 Nuts BEFORE Mounting to Towers*

> **RED ORDER TRAP:** ORDER TRAP #2: Bolt BOTH REV hubs onto their printed plates AND drop/tape the 2x 2.8 mm metal M4 nuts into the left plate's captive pockets at (-28,112)/(4,112) BEFORE bolting plates to the towers!

![Steps 6-7 — REV hubs on insulated plates, Pinpoint v2, and rear 12V battery bay](./assembly_images/step_03_electronics_battery.png)
*Steps 6-7 — REV hubs on insulated plates, Pinpoint v2, and rear 12V battery bay*

![Step 6 Detail — WHY the 2x captive M4 square nuts go in the left Expansion Hub plate (for Step 30's lower sign rail!)](./assembly_images/exp_hub_square_nuts_closeup.png)
*Step 6 Detail — WHY the 2x captive M4 square nuts go in the left Expansion Hub plate (for Step 30's lower sign rail!)*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | REV Control Hub (Right, -Y) + rev_control_hub_mount_plate_right.3mf |
| 1 | REV Expansion Hub (Left, +Y) + rev_expansion_hub_mount_plate_left.3mf |
| 2 | Metal M4 Square Nuts (2803-0007-0007) OR 2x plain M4 hex nuts filed to 2.8 mm |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x20 SHCS`** | 8 | 2.5 mm | 4 per hub (corners) through REV hub into printed insulating plate | M3 nylock behind plate (B0CX16JZ6Z) |
| **`M4x10 BH`** | 8 | 2.5 mm | Driven from INSIDE the vertical towers into printed plate M4 inserts (Z>=110) | Low-profile BH · threads into M4 inserts |

#### Step-by-Step Instructions
- [ ] **6.1** Confirm all Ruthex M4 inserts are pressed into both hub plates (including the 2x M4 top-tab inserts at (-28,208)/(4,208) on the left plate).
- [ ] **6.2** Drop 2x metal M4 square nuts (sanded 0.2 mm to 2.8 mm thick — or 2x plain M4 hex nuts filed to 2.8 mm) into the left plate's lower pockets at (-28,112)/(4,112) and tape them in place. WHY: The Expansion Hub sits directly behind this 2.8 mm wall, so Step 30's lower-left sign rail M4x60 bolts thread into these flush captive nuts instead of hitting the Hub!
- [ ] **6.3** Bolt the Control Hub onto the right plate and Expansion Hub onto the left plate using 4x M3x20 SHCS + M3 nylock behind each plate (provides R605 electrical insulation!).
- [ ] **6.4** Bolt both pre-assembled hub plates onto the INNER faces of the mid/rear vertical towers using 4x M4x10 BH per side from inside the tower channels.

---

### Step 7 — Mount Pinpoint v2, 2x 4-Bar Odometry Pods (Zero Cradles!) & Battery
*Bolt 3110-0001-0002 4-Bar Pods DIRECTLY to Rear 1120 Crossbar + 1209 Battery Mount*

> **CRITICAL NOTE:** ZERO PRINTED ODOMETRY CRADLES NEEDED: goBILDA 4-Bar Pods (3110-0001-0002) bolt straight to 1120 U-channel at exact 96 mm mecanum height (Z=-0.2 mm). Pod Y drops INSIDE the open-bottom rear crossbar; Pod X bolts to its front face!

![Step 7 Detail (Underside) — Real goBILDA 4-Bar Pods (3110-0001-0002): Pod Y inside rear crossbar & Pod X bolted to its front face](./assembly_images/step_03b_odom_underside.png)
*Step 7 Detail (Underside) — Real goBILDA 4-Bar Pods (3110-0001-0002): Pod Y inside rear crossbar & Pod X bolted to its front face*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | goBILDA Pinpoint v2 (3110-0002-0002) + pinpoint_v2_mount_plate.3mf |
| 2 | goBILDA 4-Bar Odometry Pods (3110-0001-0002, 32 mm wheel — NO printed cradles!) |
| 1 | 1209 Nested Battery Mount + 12V NiMH Battery (3100-0012-0020) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | 3 | 3 mm | Pinpoint spacer plate into mid cross-channel | M4 nylock inside channel |
| **`M4x20 SHCS`** | 2 | 3 mm | Pinpoint v2 overhang mounting corners through spacer | M4 nylock |
| **`M4x10 BH`** | 2 | 2.5 mm | Pinpoint v2 remaining 2 corners thread-forming into PETG pilots | Stops clear of channel web |
| **`M4x6 SHCS`** | 4 | 3 mm | Pod X (Forward): rear crossbar front wall (X=-168, Y=+84) into pod back face | Included in goBILDA box! |
| **`M4x6 SHCS`** | 4 | 3 mm | Pod Y (Strafe): dropped INSIDE open-bottom rear crossbar (X=-192, Y=-12) | 2 front + 2 rear (included!) |
| **`M4x12 SHCS`** | 4 | 3 mm | 1209 Nested Battery Mount onto top web of rear 10-hole crossbar (X=-192) | M4 nylock inside crossbar |

#### Step-by-Step Instructions
- [ ] **7.1** Bolt pinpoint_v2_mount_plate and Pinpoint v2 onto the mid cross-channel (3x M4x12 + nylock, 2x M4x20 + nylock at overhang corners, 2x M4x10 BH into PETG pilots).
- [ ] **7.2** POD X (Forward): Hold 4-Bar Pod X flush against the FRONT (+X) wall of the rear 1120 crossbar centered at Y=+84 mm (wheel rolls X) and drive 4x included M4x6 SHCS from inside the open-bottom crossbar into its back face.
- [ ] **7.3** POD Y (Strafe): Drop 4-Bar Pod Y straight INSIDE the open-bottom rear 1120 crossbar centered at Y=-12 mm (wheel rolls Y out the bottom!) and drive 4x included M4x6 SHCS (2 front wall + 2 rear wall) into its tapped side faces.
- [ ] **7.4** Bolt the 1209 Nested Battery Mount on top of the rear crossbar (4x M4x12 + nylock); slide in the 12V battery with its XT30 lead exiting rear-left (+Y) and plug both pod cables into Pinpoint X & Y.

---

## STAGE 4 — FLOATING COMPLIANT INTAKE

### Step 8 — Mount Intake Uprights & Left/Right Bearing-Stop Plates
*Bolt 4-Hole Uprights to Front Rails & Install Bearing Plates (Front Hole First)*

> **CRITICAL NOTE:** WHY THE 10 mm EXTERNAL SPACER ON RIGHT FRONT? Your already-printed right stop plate + upright is 56 mm thick; adding the printed 10 mm spacer under the M4x75 head outside the web leaves exactly 9.0 mm inboard for the nylock — 7 mm clear of the intake arm!

![Steps 8-9 — Intake uprights, bearing/stop plates & anchored upper/lower hard stops](./assembly_images/step_04_intake_uprights_stops.png)
*Steps 8-9 — Intake uprights, bearing/stop plates & anchored upper/lower hard stops*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | 4-Hole U-Channel Intake Uprights, 120 mm (1120-0004-0120) |
| 2 | intake_upright_bearing_and_stop_plate_left/right.3mf |
| 2 | 8 mm REX Flanged Bearings (1611-0514-4008) |
| 1 | right_stop_plate_head_spacer_10mm.3mf (PRINTED 10 mm spacer — front hole!) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x12 SHCS`** | 8 | 3 mm | 4 per side bolting 4-hole uprights vertically to front of 17-hole rails (X=+156) | M4 nylock inside rail |
| **`M4x16 SHCS`** | 1 | 3 mm | LEFT bearing/stop plate FRONT hole at (172, 136) | M4 nylock inside |
| **`M4x75 SHCS`** | 1 | 3 mm | RIGHT bearing/stop plate FRONT hole (172,136) + printed 10mm external head spacer | M4 nylock inboard (7mm clear of arm!) |

#### Step-by-Step Instructions
- [ ] **8.1** Bolt both 4-hole intake uprights vertically onto the front of the left & right 17-hole rails at X=+156 mm (4x M4x12 + M4 nylock per side).
- [ ] **8.2** Press one 1611 flanged bearing into each printed bearing/stop plate.
- [ ] **8.3** Mount the LEFT plate's front hole (172,136) with 1x M4x16 SHCS + M4 nylock (leave rear hole (140,136) open for Step 9!).
- [ ] **8.4** Mount the RIGHT plate's front hole (172,136) with 1x M4x75 SHCS + printed 10 mm head spacer OUTSIDE the right upright web + M4 nylock inboard (leave rear hole open for Step 9!).

---

### Step 9 — Install Printed-Sleeve + Steel-Bolt Intake Hard Stops
*Upper Stops at (140, 136) & Lower Stops at (164, 104) — Steel Core Carries 100% of Load!*

> **CRITICAL NOTE:** LEFT BELT CLEARANCE: On the LEFT side, make sure the M4x40 screw tips do NOT poke past the nylocks at Y=+95 mm (the stage-2 intake belt runs at Y=+92 mm — flush gives 3 mm clean clearance!).

![Step 9 Reference — All 49 pieces on ALL_PRINTED_HARDWARE_KIT_PLATE.3mf](./assembly_images/printed_hardware_plate_preview.png)
*Step 9 Reference — All 49 pieces on ALL_PRINTED_HARDWARE_KIT_PLATE.3mf*

![Step 9 Cross-Section (Panels 1 & 3) — Exactly how steel screws lock inside printed hard-stop sleeves](./assembly_images/printed_sleeves_and_washers_explainer.png)
*Step 9 Cross-Section (Panels 1 & 3) — Exactly how steel screws lock inside printed hard-stop sleeves*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | intake_upper_stop_sleeve_24mm.3mf (4.3 ID x 8.0 OD x 24 mm, 100% infill) |
| 1 | intake_lower_stop_sleeve_left_32mm.3mf (4.3 ID x 10.0 OD x 32 mm, 100% infill) |
| 1 | intake_lower_stop_sleeve_right_75mm.3mf (4.3 ID x 10.0 OD x 75 mm, 100% infill) |
| 2 | Cut M4-0.7 Steel Threaded Rod (85-90 mm) OR M4x90 screws for RIGHT stops |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x40 SHCS`** | 1 | 3 mm | LEFT UPPER stop at (140,136): upright -> stop plate -> 24 mm printed sleeve | M4 nylock at Y=+95 (39.4mm stack) |
| **`M4x40 SHCS`** | 1 | 3 mm | LEFT LOWER stop at (164,104): upright inner web -> 32 mm printed sleeve | M4 nylock at Y=+95 (trim flush, 3mm clear of belt!) |
| **`M4x90 / Rod`** | 1 | 7 mm | RIGHT UPPER stop at (140,136): 56 mm upright+plate -> 24 mm printed sleeve | M4 nylock on BOTH ends (or bolt head + nylock) |
| **`M4x90 / Rod`** | 1 | 7 mm | RIGHT LOWER stop at (164,104): across 48 mm upright + 27 mm arm stop (75 mm sleeve) | M4 nylock on BOTH ends (at Y=-180 & Y=-97.5) |

#### Step-by-Step Instructions
- [ ] **9.1** LEFT UPPER (140,136): Push 1x M4x40 SHCS (already in shop!) through upright + left stop plate + 24 mm printed sleeve and lock with M4 nylock.
- [ ] **9.2** LEFT LOWER (164,104): Push 1x M4x40 SHCS through upright inner web + 32 mm printed 10 mm OD sleeve and lock flush with M4 nylock.
- [ ] **9.3** RIGHT UPPER (140,136): Run an 88 mm cut piece of M4-0.7 steel threaded rod (or M4x90 screw) through the 56 mm upright+plate + 24 mm printed sleeve; lock with M4 nylock on both ends.
- [ ] **9.4** RIGHT LOWER (164,104): Run an 85 mm cut piece of M4-0.7 steel threaded rod through the upright + 75 mm printed 10 mm OD sleeve; lock with M4 nylock on both ends.

---

### Step 10 — Mount M7 Intake Motor in Cylindrical Split-Clamp Saddle
*1150 RPM Motor Clamped in Ø36.4 mm PETG-CF Collar with STEEL Pinch Washers*

> **CRITICAL NOTE:** METAL WASHERS ONLY + REAR HEADS: Use STEEL M4 washers (never plastic!) on both sides of the M7 pinch bolts so heat + clamp torque never relaxes them, and put bolt heads on the -X (REAR) side for clear hex-key access!

![Steps 10-11 — M7 cylindrical split-clamp saddle, floating TPU roller & 2-stage HTD-5M belts](./assembly_images/step_05_intake_roller_m7.png)
*Steps 10-11 — M7 cylindrical split-clamp saddle, floating TPU roller & 2-stage HTD-5M belts*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | m7_intake_motor_clamp_saddle_left.3mf (MUST BE PETG-CF or PETG!) |
| 1 | 5203 Yellow Jacket 1150 RPM Motor M7 (5203-2402-0005) |
| 1 | Printed HTD-5M 20T Pulley (htd5m_20t_9mm_rex8.3mf w/ 2x M3 nuts + M3x6 grubs) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x10 BH`** | 4 | 2.5 mm | Saddle base to left 17-hole rail top (low-profile clears M1 motor inside rail!) | M4 nylock inside rail |
| **`M4x30/35 SHCS`** | 2 | 3 mm | Split-clamp pinch bolts across 20 mm collar ears — HEADS ON -X (REAR) SIDE! | 4x METAL M4 washers + 2x M4 nylock |
| **`M3x6 Set Screw`** | 2 | 1.5 mm | M7 shaft 20T pulley at Y=+61.6 mm (tighten on REX flats) | Engages captive M3 hex nuts |

#### Step-by-Step Instructions
- [ ] **10.1** Bolt m7_intake_motor_clamp_saddle_left onto the left 17-hole rail using 4x M4x10 BH + M4 nylock (low-profile heads clear M1 inside the rail).
- [ ] **10.2** Slide M7 (1150 RPM) into the Ø36.4 mm cylindrical split-clamp collar (clamping 10..31 mm back from the motor face).
- [ ] **10.3** Insert 2x M4x30 (or M4x35) SHCS from the -X (REAR) side with METAL M4 washers on both sides and tighten into M4 nylocks until M7 cannot rotate by hand.
- [ ] **10.4** Slide one printed 20T HTD-5M pulley onto M7's REX shaft (centered at Y=+61.6 mm) and tighten both M3x6 set screws onto the REX flats.

---

### Step 11 — Assemble Floating TPU Compliant Roller & 2-Stage HTD-5M Belts
*5x Spoked TPU Wheels + Swing Arms + 215 mm & 260 mm Belts*

![Step 11 — Floating 5-wheel TPU intake & left-side 215 mm + 260 mm HTD-5M belts](./assembly_images/step_05_intake_roller_m7.png)
*Step 11 — Floating 5-wheel TPU intake & left-side 215 mm + 260 mm HTD-5M belts*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | floating_intake_swing_arm_left/right.3mf |
| 5 | Spoked TPU 95A Compliant Wheels (floating_spoked_compliant_wheel_1.3mf x5) |
| 3 | Printed HTD-5M 20T Pulleys (2x on left pivot stub, 1x on front roller shaft) |
| 1+1 | 215 mm Belt (3412-0009-0215) & 260 mm Belt (Goodyear 260-5M-9) |
| 4 | 8 mm REX Flanged Bearings (1611) + Front REX Shaft + Pivot Stubs + Collars |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | 6 | 1.5 mm | 2 per printed 20T pulley (left pivot inboard Y=61.6, outboard Y=92.0, front Y=92.0) | Tighten onto REX flats |
| **`2910 Collars`** | 4 | 2.5 mm | Shaft clamping collars retaining pivot stubs & front roller axle axially | BLUE LOCTITE 242 |

#### Step-by-Step Instructions
- [ ] **11.1** Seat 2x 1611 flanged bearings into each floating_intake_swing_arm (upper pivot bore & lower front roller bore).
- [ ] **11.2** Slide the 5x spoked TPU compliant wheels + 1x 20T pulley (at Y=+92.0 mm) onto the front REX shaft and capture between both swing arms.
- [ ] **11.3** Feed the left upper pivot stub shaft through the left upright bearing and swing arm while loading 2x 20T pulleys AND looping both belts simultaneously: 215 mm belt (M7 -> pivot, Y=+61.6) and 260 mm belt (pivot -> front roller, Y=+92.0).
- [ ] **11.4** Install the right pivot stub + collars, align pulleys coplanar, lock all 6x M3x6 set screws, and confirm the intake swings freely between the Step 9 upper & lower hard stops.

---

### Step 12 — Mount Funnel Wings, S1 Guard Cage & G407 Lip Blocker
*Asymmetrical Entry Guides + Protected Front Servo + 4-Ball Blocker Gate*

> **CRITICAL NOTE:** DON'T LOCK S1 YET: Leave S1's 4001 servo-to-REX coupler slightly loose until Step 25 when you power up HiveQueenHardwareTest and set the calibrated rest stop!

![Step 12 — Funnel wings, S1 impact guard cage & G407 front lip blocker gate](./assembly_images/step_06_funnel_s1_blocker.png)
*Step 12 — Funnel wings, S1 impact guard cage & G407 front lip blocker gate*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | asymmetrical_funnel_wing_left_long.3mf & _right_short.3mf |
| 1 | s1_servo_guard_cage.3mf + S1 Servo (2000-0025-0002) + 4001 Coupler |
| 1 | g407_front_lip_blocker_gate.3mf + 2x 1611 Bearings + REX Stubs |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | 4+ | 3 mm | Funnel wings onto front ends of left & right 17-hole rails | M4 nylock (add M4 washer if reusing n) |
| **`M3x8 SHCS`** | 4 | 2.5 mm | S1 servo mounting ears into s1_servo_guard_cage M3 inserts | Into Ruthex M3 inserts |
| **`M4x12 SHCS`** | 4 | 3 mm | s1_servo_guard_cage onto front face of left intake upright | M4 nylock inside upright |
| **`4001 Clamp`** | 1 | 2.5 mm | S1 4001 REX coupler clamp (leave LOOSE until Step 25 servo calibration!) | Tighten w/ Blue Loctite in Step 25 |

#### Step-by-Step Instructions
- [ ] **12.1** Bolt asymmetrical_funnel_wing_left_long (X_max=228) and _right_short (X_max=222) onto the front ends of the rails (M4x16 + M4 nylock).
- [ ] **12.2** Fasten S1 (lipGate) inside s1_servo_guard_cage using 4x M3x8 SHCS into its ear inserts.
- [ ] **12.3** Bolt s1_servo_guard_cage onto the front face of the left intake upright using 4x M4x12 SHCS + M4 nylock.
- [ ] **12.4** Seat the G407 blocker bearings at (156,168), install g407_front_lip_blocker_gate on its REX stubs, and slide the 4001 coupler onto S1's spline (keep loose for Step 25).

---

## STAGE 5 — J-CHUTE & SPRUNG MAGAZINE

### Step 13 — Pre-Mount S3 Indexer Servo Bracket (ORDER TRAP #3!)
*Bolt S3 Under the Future J-Chute Bend BEFORE Dropping J-Chute Pieces In*

> **RED ORDER TRAP:** ORDER TRAP #3: Mount s3_indexer_servo_bracket + S3 onto the mid cross-channel NOW! Once J-chute part 2 drops in (Step 14), these 4 channel bolts are completely covered.

![Steps 13-14 — S3 servo pre-mounted under bend + bolted 5-piece J-chute & 3-prong gate](./assembly_images/step_07_s3_jchute.png)
*Steps 13-14 — S3 servo pre-mounted under bend + bolted 5-piece J-chute & 3-prong gate*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | s3_indexer_servo_bracket.3mf |
| 1 | goBILDA Dual Mode Servo S3 (2000-0025-0002) + 4001-0025-4008 Coupler |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x10 SHCS`** | 4 | 2.5 mm | S3 servo ears into s3_indexer_servo_bracket M3 inserts | Into Ruthex M3 inserts |
| **`M4x16 SHCS`** | 4 | 3 mm | s3_indexer_servo_bracket flange onto mid 10-hole cross-channel (X=-24) | M4 nylock inside cross-channel |

#### Step-by-Step Instructions
- [ ] **13.1** Fasten S3 (indexerGate) into s3_indexer_servo_bracket using 4x M3x10 SHCS into the bracket's ear inserts (spline facing the ball corridor).
- [ ] **13.2** Bolt s3_indexer_servo_bracket onto the mid cross-channel using 4x M4x16 SHCS + M4 nylock.
- [ ] **13.3** Slide the 4001 coupler loosely onto S3's spline so it is ready to receive the indexer shaft in Step 14.

---

### Step 14 — Bench-Assemble 5-Piece J-Chute, Lip Sensor & 3-Prong Gate
*Join Parts 1-3 on the Bench, Drop In onto Step 3 Hangers, & Install Indexer Gate*

> **CRITICAL NOTE:** WHERE THE 6x HANGER M3 INSERTS GO: Press 3x Ruthex M3 inserts into EACH horizontal side arm of j_chute_part3_front_ramp (4.0 mm holes) — NOT into part4! Then drive 6x M3x12 TOP-DOWN through part4 into part3.

![Step 14 — Complete 5-piece bolted J-chute with lipColor V3 and 3-prong indexer gate](./assembly_images/step_07_s3_jchute.png)
*Step 14 — Complete 5-piece bolted J-chute with lipColor V3 and 3-prong indexer gate*

![Step 14 Detail — 6x M3x12 drop top-down through part4 into part3's 6x Ruthex M3 inserts](./assembly_images/jchute_hanger_inserts_closeup.png)
*Step 14 Detail — 6x M3x12 drop top-down through part4 into part3's 6x Ruthex M3 inserts*

#### Parts Needed
| Qty | Part |
|---:|---|
| 3 | j_chute_part1_upper_wall, part2_bend_lower_ramp, part3_front_ramp.3mf |
| 1 | REV Color Sensor V3 (lipColor, REV-31-1557) |
| 1 | indexer_stopper_gate_3prong_fingers.3mf + 8 mm REX Shaft |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x12 SHCS`** | 8 | 2.5 mm | 4 at Seam A (part1<->part2 splice) + 4 at Seam B (part2<->part3 bosses) | Into 8x Ruthex M3 inserts |
| **`M3x8 SHCS`** | 2 | 2.5 mm | lipColor V3 sensor onto j_chute_part3 front-left pad | Into printed M3 inserts |
| **`M3x12 SHCS`** | 6 | 2.5 mm | TOP-DOWN through Step 3 part4 hanger 3.4 mm lap holes (3/side) into part3 front arms | Into 6x Ruthex M3 inserts pressed into part3 arms! |
| **`M4x10 BH`** | 2 | 2.5 mm | j_chute_part1 rear collar to upper rear crossbar (Z=192) | Into part1 M4 inserts |
| **`M4x16 SHCS`** | 2 | 3 mm | j_chute_part2 mid saddle onto mid cross-channel | M4 nylock inside channel |

#### Step-by-Step Instructions
- [ ] **14.1** On the bench, bolt j_chute_part1 + part2 + part3 together using 4x M3x12 at Seam A and 4x M3x12 at Seam B (verify the ball track seams feel completely smooth inside!).
- [ ] **14.2** Verify 6x Ruthex M3 inserts (3 left, 3 right) are pressed into j_chute_part3's horizontal side arms, and bolt lipColor V3 onto part3's front-left pad using 2x M3x8 SHCS.
- [ ] **14.3** Lower the chute into the chassis: slide part3's arms UNDER Step 3's part4 hangers, drive 6x M3x12 TOP-DOWN through part4 into part3's inserts, bolt rear collar (2x M4x10 BH), and mid saddle (2x M4x16 + nylock).
- [ ] **14.4** Slide indexer_stopper_gate_3prong_fingers onto its REX shaft below part2 (3 fingers centered in floor slits) and engage S3's 4001 coupler (leave loose for Step 25).

---

### Step 15 — Mount Magazine Shrouds & Gecko 1 Printed-Sleeve Spring Pin
*Install Left & Right Violet Shrouds + Anchored 18 mm Printed Sleeve on Right Shroud*

> **CRITICAL NOTE:** M3 WASHER REQUIRED ON GECKO 1 PIN: Put a 7 mm OD M3 flat washer (from your Amazon B0FGV5FCBN kit) under the M3x25 head so it retains the 6.0 mm OD printed sleeve AND keeps the extension-spring hook from slipping off!

![Steps 15-16 — Magazine shrouds, Gecko 1 & 2 arms, M8 split-clamp & HTD-3M belts](./assembly_images/step_08_magazine_geckos_m8.png)
*Steps 15-16 — Magazine shrouds, Gecko 1 & 2 arms, M8 split-clamp & HTD-3M belts*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | sprung_magazine_shroud_left.3mf & _right.3mf (Violet/Translucent PETG or PLA+) |
| 1 | gecko1_spring_pin_sleeve_18mm.3mf (PRINTED 3.3 ID x 6.0 OD x 18 mm, 100% infill) |
| 2 | 8 mm REX Flanged Bearings (1611, seated in J2 shroud bores at 32.2, 158.4) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x25 SHCS`** | 1 | 2.5 mm | Gecko 1 fixed spring pin at (145.4, -61, 81.6) on right shroud + 18 mm printed sleeve | 1x M3 flat washer under head -> 8.0 mm blind M3 insert (6.5 mm in!) |
| **`M3x12 SHCS`** | 6+ | 2.5 mm | Shroud lower/side flanges into J-chute mating M3 inserts | Snug into Ruthex M3 inserts |

#### Step-by-Step Instructions
- [ ] **15.1** Confirm the 8.0 mm deep blind M3 insert is seated flush in sprung_magazine_shroud_right at (145.4, -61, 81.6).
- [ ] **15.2** Slide 1x M3 flat washer + gecko1_spring_pin_sleeve_18mm onto 1x M3x25 SHCS and thread snugly into that blind M3 insert (6.5 mm engagement, 1.5 mm bottom clearance).
- [ ] **15.3** Seat the 2x 1611 bearings in the J2 jackshaft bores at (32.2, 158.4), then bolt both violet shrouds cleanly onto the J-chute sides (Y=+-51 mm inner ball corridor).

---

### Step 16 — Install M8 Split-Clamp, Gecko 1 & 2 Arms, Springs & 3 HTD-3M Belts
*M8 1150 RPM Cylindrical Collar + Coaxial Sprung Gecko Feeders + 3 Exact Belts*

> **CRITICAL NOTE:** 3-BELT LANE ORDER: Inboard lane (Y=-59.8 mm) holds BOTH 213-3M-06 belts (B1: M8 33T -> G1 33T, and B3: J2 33T -> G2 33T). Outboard lane (Y=-75.2 mm) holds the 258-3M-06 belt (B2: M8 32T -> J2 32T).

![Step 16 Detail (Right Side, wheel/hub hidden) — Exact 3-belt HTD-3M stack & Gecko 1/2 springs](./assembly_images/step_08b_magazine_belts_closeup.png)
*Step 16 Detail (Right Side, wheel/hub hidden) — Exact 3-belt HTD-3M stack & Gecko 1/2 springs*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | 5203 1150 RPM M8 + m8_magazine_motor_clamp_saddle_right + magazine_outboard_double_shear_plate_right (PETG-CF!) |
| 2+3 | 2x 72 mm Gecko Wheels (3612-4008-0072) + 3x Coaxial Swing Arms (1x G1, 2x G2) |
| 4+2 | Printed HTD-3M Pulleys: 4x 33T + 2x 32T (with M3 nuts + M3x6 set screws) |
| 2+1 | Gates 6 mm Belts: 2x 213-3M-06 (B1 & B3) + 1x 258-3M-06 (B2) |
| 1+1 | Gecko 1 Extension Spring + Gecko 2 Torsion Spring (90 deg legs on J2 stub) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x10 BH`** | 4 | 2.5 mm | m8_magazine_motor_clamp_saddle_right onto right 17-hole rail top | M4 nylock inside rail (clears M3 motor!) |
| **`M4x30/35 SHCS`** | 2 | 3 mm | magazine_outboard_double_shear_plate_right Ø36.4 mm split-clamp pinch bolts | 4x METAL M4 washers + 2x M4 nylock |
| **`M3x6 Set Screw`** | 12 | 1.5 mm | 2 per each of the 6 printed HTD-3M pulleys (tighten onto REX flats) | Engages captive M3 hex nuts |
| **`6x14 Dowel`** | 1 | press | Trim 6x20 steel dowel to 14 mm; press/epoxy into Gecko 1 arm 6.1 mm bore | Spring anchor pin |

#### Step-by-Step Instructions
- [ ] **16.1** Bolt M8's rail saddle onto the right rail (4x M4x10 BH + nylock), seat M8 (1150 RPM), and slide magazine_outboard_double_shear_plate_right's Ø36.4 mm split-clamp collar onto M8's gearbox (6..31 mm from face); torque 2x M4x30/35 pinch bolts with METAL M4 washers + nylocks.
- [ ] **16.2** Install Gecko 1 & Gecko 2 72 mm wheels on their coaxial swing arms with bearings & REX shafts.
- [ ] **16.3** Loop B1 & B3 (213-3M-06) in the inboard lane (Y=-59.8) and B2 (258-3M-06) in the outboard lane (Y=-75.2), align all 6 pulleys, and tighten all 12x M3x6 set screws.
- [ ] **16.4** Hook the Gecko 1 extension spring onto the Step 15 printed sleeve pin, and install the Gecko 2 torsion spring on J2's outboard stub (Y=-82.5; bend leg to 90 deg if needed). Verify smooth lift for 92 mm NECTAR & firm snap-back for 71 mm POLLEN.

---

## STAGE 6 — ACRYLIC TURRET & SHOOTER

### Step 17 — Hand-Tap Acrylic Deck & Pre-Mount 3125 Injector (ORDER TRAP #4!)
*Tap 9x 3.3 mm Holes w/ Soapy Water ONLY & Bolt 3125 UNDER Deck First*

> **RED ORDER TRAP:** ORDER TRAP #4 & ACRYLIC RULE: (1) Hand-tap the 9x 3.3 mm deck holes M4x0.7 using SOAPY WATER ONLY (never oil/solvent!). (2) Bolt the 3125 Injector UNDER the deck NOW before bolting the deck to the towers! NEVER use Loctite near cast acrylic.

![Steps 17-18 Exact 32-Hole Screw Map — Every single hole on the cast acrylic turret deck](./assembly_images/screw_map_turret_deck.png)
*Steps 17-18 Exact 32-Hole Screw Map — Every single hole on the cast acrylic turret deck*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | 149_turret_deck_QTY1 (1/4 in / 6.35 mm Cast Acrylic — REUSED from v111426zc!) |
| 1 | goBILDA Servo Power Injector (3125-0001-0001) |
| 4 | acrylic_m4_washer_1mm.3mf (PRINTED 1 mm M4 washers) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x14 SHCS`** | 4 | 3 mm | 3125 Injector UNDERNEATH deck at (6,114.2), (6,82.2), (-26,114.2), (-26,82.2) | 4x PRINTED M4 washers · DRY & SNUG ONLY · ZERO Loctite! |

#### Step-by-Step Instructions
- [ ] **17.1** Using an M4x0.7 tap + soapy water (backing out every half-turn), tap all 9x 3.3 mm holes shown on the Deck Screw Map, then rinse & dry thoroughly.
- [ ] **17.2** Flip the deck upside down and bolt 3125-0001-0001 Servo Power Injector to the 4 tapped holes at (6/-26, 82.2/114.2) using 4x M4x14 SHCS + 4x PRINTED 1 mm M4 washers.
- [ ] **17.3** Tighten dry and SNUG ONLY (finger-tight + 1/4 turn) — over-tightening cracks cast acrylic!

---

### Step 18 — Mount Cast Acrylic Turret Deck onto the 4 Vertical Towers
*Fasten Open Clearance Holes w/ Washers & Nylocks + Blocked Holes Upward Into Taps*

> **CRITICAL NOTE:** ACRYLIC TORQUE RULE: Put a printed 1 mm M4 washer under EVERY screw head and EVERY nylock nut that touches cast acrylic. Snug only (finger-tight + 1/4 turn), zero Loctite!

![Step 18 — Cast acrylic turret deck mounted onto towers (3125 injector pre-mounted beneath)](./assembly_images/step_09_deck_injector.png)
*Step 18 — Cast acrylic turret deck mounted onto towers (3125 injector pre-mounted beneath)*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | Pre-assembled Turret Deck + Under-Deck 3125 Injector (from Step 17) |
| 4 | acrylic_m4_washer_1mm.3mf (PRINTED 1 mm M4 washers) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | 2 | 3 mm | Open deck-to-chassis holes at (-144,-0.7) & (-152,124) | PRINTED M4 washers BOTH sides + M4 nylock · Snug only |
| **`M4x8 SHCS`** | 2 | 3 mm | Driven UPWARD from inside left tower/channel into tapped deck holes (8.9,168) & (8.9,104) | Dry & snug only · ZERO Loctite! |

#### Step-by-Step Instructions
- [ ] **18.1** Set the cast acrylic turret deck cleanly atop the 4 vertical towers and upper rear crossbar (deck Z = 216.0..222.35 mm).
- [ ] **18.2** Fasten the open clearance holes at (-144, -0.7) and (-152, 124) with M4x16 SHCS + printed M4 washers on top & bottom + M4 nylock.
- [ ] **18.3** Reach inside the front-left tower channel and drive 2x M4x8 SHCS UPWARD into the tapped deck holes at (8.9, 168) and (8.9, 104) (leave M5/M6 saddle holes open for Step 20!).

---

### Step 19 — Mount Acrylic Shooter Side Plates, Feet & Printed-Sleeve Spring Pins
*RECUT v111426zf Side Plates + Hand Slip-Fit Bearings + 1-Bolt Printed Spring Pins*

> **CRITICAL NOTE:** NEVER HAMMER BEARINGS INTO ACRYLIC: All 6x 1611 flanged bearings must slide into the 14.1 mm bores by hand! If slightly loose, wrap 1 layer of Kapton tape — NEVER CA glue!

![Step 19 Reference — Exact screw & bearing map for all 4 cast acrylic shooter plates](./assembly_images/screw_map_shooter_plates.png)
*Step 19 Reference — Exact screw & bearing map for all 4 cast acrylic shooter plates*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | 149_shooter_side_plate_LEFT/RIGHT_QTY2 (RECUT v111426zf!) |
| 2 | turret_side_plate_foot_bracket_left/right.3mf |
| 6 | 8 mm REX Flanged Ball Bearings (1611-0514-4008, hand slip-fit!) |
| 2 | shooter_spring_pin_sleeve_12mm.3mf (PRINTED 4.3 ID x 6.5 OD x 12 mm) |
| 4 | acrylic_m4_washer_1mm.3mf (PRINTED 1 mm M4 washers) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x12 SHCS`** | 6 | 2.5 mm | 3 per side FROM INSIDE shooter box through acrylic side plate -> printed foot | 6x M3 flat washers (B0FGV5FCBN) -> foot M3 inserts |
| **`M3x20 SHCS`** | 4 | 2.5 mm | 2 per side through printed foot -> acrylic deck -> magazine shroud top inserts | 4x M3 flat washers · snug only |
| **`M4x25 SHCS/BH`** | 2 | 3/2.5mm | Spring pin at (-76,300) INBOARD -> acrylic -> 12mm printed sleeve -> OUTBOARD | 2x PRINTED M4 washers/side + M4 nylock outboard! |

#### Step-by-Step Instructions
- [ ] **19.1** Slide 3x 1611 flanged bearings by hand into each recut acrylic shooter side plate (flanges facing OUTBOARD).
- [ ] **19.2** Bolt each side plate to its printed foot bracket using 3x M3x12 SHCS + M3 washers driven from INSIDE the shooter box into the foot's M3 inserts.
- [ ] **19.3** Set both side-plate/foot assemblies onto the acrylic deck and drive 2x M3x20 SHCS + M3 washers per side down through foot + deck into the magazine shroud top inserts.
- [ ] **19.4** Install BOTH shooter spring pins at (-76, 300): drive 1x M4x25 (BH or SHCS) + printed M4 washer INBOARD -> acrylic -> 12 mm printed sleeve -> printed M4 washer + M4 nylock OUTBOARD (leave outboard nylock finger-tight so you can hook the spring in Step 22!).

---

### Step 20 — Mount M5 & M6 1620 RPM Flywheel Motors in Split-Clamp Saddles
*PETG-CF Cylindrical Collars Bolted Through Acrylic Deck + STEEL Pinch Washers*

> **CRITICAL NOTE:** CHECK MOTOR RPM! Confirm BOTH M5 (left) and M6 (right) are the 1620 RPM (3.7:1, 103.8 PPR) 5203-2402-0003 motors — NOT the 1150 RPM or 312 RPM motors!

![Step 20 — Acrylic shooter walls, anchored spring pins & M5/M6 1620 RPM cylindrical clamps](./assembly_images/step_10_turret_walls_m5m6.png)
*Step 20 — Acrylic shooter walls, anchored spring pins & M5/M6 1620 RPM cylindrical clamps*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | turret_flywheel_motor_saddle_left_m5.3mf & _right_m6.3mf (MUST BE PETG-CF!) |
| 2 | 5203 Yellow Jacket 1620 RPM Motors (5203-2402-0003, M5 Left & M6 Right) |
| 10 | acrylic_m4_washer_1mm.3mf (PRINTED washers for deck holes) + 8x METAL M4 washers (pinch!) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x25 SHCS`** | 5 | 3 mm | Open deck through-holes: M5 (-56.1,168/104) & M6 (-75.2,-109/-173), (-140.2,-173) | PRINTED M4 washers BOTH sides + M4 nylock · Snug only |
| **`M4x14 SHCS`** | 3 | 3 mm | Tapped deck holes under M6 saddle (-160,-68), (-128,-124), (-140.2,-109) | 3x PRINTED M4 washers · DRY & SNUG · ZERO Loctite! |
| **`M4x30/35 SHCS`** | 4 | 3 mm | 2 per saddle across the 20 mm cylindrical split-clamp ears | 8x METAL M4 washers + 4x M4 nylock (tight!) |

#### Step-by-Step Instructions
- [ ] **20.1** Position turret_flywheel_motor_saddle_left_m5 (left, +Y) and _right_m6 (right, -Y) on the acrylic deck.
- [ ] **20.2** Bolt the 5 open clearance holes using M4x25 SHCS + printed M4 washers top & bottom + M4 nylock, and the 3 tapped holes using M4x14 SHCS + printed M4 washers (dry & snug only).
- [ ] **20.3** Slide M5 and M6 (1620 RPM) into their Ø36.4 mm collars (clamping 10..31 mm back from gearbox face, motor shafts pointing INWARD toward the shooter box).
- [ ] **20.4** Tighten 2x M4x30 (or M4x35) SHCS per saddle with METAL M4 washers on both sides + M4 nylocks until both motors are rock-solid.

---

### Step 21 — Build Dual-Steel Flywheel Inertia Stacks & Main Rhino Shaft
*Drill 1313 Hubs to 4.2 mm, Stack 4x Steel Plates Flush & Load 96 mm Rhino Wheel*

> **CRITICAL NOTE:** FLUSH COUNTERBORES: Both 3628 steel plates on each side MUST have their counterbores facing OUTWARD (clocked 45 deg apart) so the M4x16 heads & nylocks sit completely flush and clear the acrylic side walls!

![Steps 21-22 — Dual-steel flywheels, 96 mm Rhino, counter-wheel arms & HTD-5M belts](./assembly_images/step_11_flywheels_counter_belts.png)
*Steps 21-22 — Dual-steel flywheels, 96 mm Rhino, counter-wheel arms & HTD-5M belts*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | 1313-1632-4008 Hyper Hubs (DRILL the 4 tapped M4 holes through to 4.2 mm!) |
| 4 | 3628-0032-0082 Steel Flywheel Plates (82 mm, 152 g each — 2 per side) |
| 1+1 | 96 mm Rhino Wheel (3619-0014-0096) + 1310-0016-4008 Hyper Hub |
| 1 | Main 8 mm REX Shaft (at X=32, Z=324) + Inner Shaft Spacers |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | 8 | 3 mm | 4 per side clamping 2x 3628 steel plates (counterbores OUTWARD, clocked 45 deg) to drilled 1313 hub | M4 nylock · flush inside counterbores! |
| **`M4x12 SHCS`** | 4 | 3 mm | 96 mm Rhino wheel onto its 1310 Hyper Hub | BLUE LOCTITE 242 |
| **`Hub Clamps`** | 3 | 3 mm | Clamping pinch screws on 1x 1310 + 2x 1313 hubs onto main REX shaft | BLUE LOCTITE 242 |

#### Step-by-Step Instructions
- [ ] **21.1** Drill the 4 threaded M4 holes on each 1313-1632-4008 hub through with a 4.2 mm (or 11/64 in) drill bit so M4x16 screws pass straight through.
- [ ] **21.2** Stack 2x 3628 steel plates onto each drilled 1313 hub (counterbores facing OUTWARD, clocked 45 deg) and tighten 4x M4x16 SHCS + M4 nylock per side.
- [ ] **21.3** Mount the 96 mm Rhino wheel to its 1310 Hyper Hub (4x M4x12 + blue Loctite).
- [ ] **21.4** Slide the main 8 mm REX shaft through the acrylic side-plate bearings at (32, 324) while centering the Rhino wheel + both steel flywheel stacks + spacers inside the box; lock all 3 hub clamps with blue Loctite.

---

### Step 22 — Install Coaxial Counter-Wheel, Return Springs & Shooter Belts
*67.5 mm Rest Nip + Left 20T:20T (260 mm) + Right 32T:16T Overdrive (245 mm)*

> **CRITICAL NOTE:** 16T BACKUP PULLEY CHECK: Before wrapping the 245 mm belt onto printed htd5m_16t_9mm_rex8.3mf, look into both radial holes and confirm the M3x6 set-screw tips sit recessed below the tooth groove bottom (file 0.5 mm off screw tip if proud)!

![Step 22 Detail (Right Side) — M6 32T->16T 245 mm belt, recut arc slot & return spring](./assembly_images/step_11b_shooter_right_closeup.png)
*Step 22 Detail (Right Side) — M6 32T->16T 245 mm belt, recut arc slot & return spring*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1+2 | 72 mm Counter-Wheel (3612-4008-0072) + shooter_coaxial_swing_arm_left/right.3mf |
| 4 | 8 mm REX Flanged Bearings (1611) + Counter REX Shaft + M6 Coupler Stub |
| 2 | Shooter Return Springs (30-32 mm free length from AMZ-B0GJZ8Q32D, ~4-8 N/side) |
| 4 | Pulleys: 2x 20T (L), 1x 32T (M6), 1x 16T (htd5m_16t_9mm_rex8.3mf PETG-CF backup) |
| 1+1 | 260-5M-9 (left 1:1) & 3412-0009-0245 (right 2:1 overdrive) HTD-5M 9 mm Belts |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x6 Set Screw`** | 8 | 1.5 mm | 2 per shooter pulley (2x 20T left Y=+77.2; 32T & 16T right Y=-81.2) | On 16T: CHECK tip sits BELOW groove root! |
| **`6x14 Dowel`** | 2 | press | Trim 2x 6x20 steel dowels to 14 mm; press/epoxy into swing arm 6.1 mm bores | Spring anchor pins |
| **`M4 Nylock`** | 2 | 7 mm | Re-tighten Step 19 outboard nylocks on (-76,300) pins AFTER hooking springs! | Traps spring hooks cleanly |

#### Step-by-Step Instructions
- [ ] **22.1** Seat 1611 bearings in shooter_coaxial_swing_arm_left & _right, press/epoxy trimmed 6x14 mm steel dowel pins into their spring holes, and assemble the 72 mm counter-wheel between the arms.
- [ ] **22.2** Mount the coaxial arm assembly pivoting on M6's axis (-107.7, 264.9) with the counter-wheel shaft riding smoothly through the recut 30 mm arc slots (67.5 mm rest nip).
- [ ] **22.3** Install left 1:1 belt (20T on M5 -> 260-5M-9 -> 20T on main shaft, Y=+77.2) and right 2:1 overdrive belt (32T on M6 -> 3412-0009-0245 -> 16T on counter shaft, Y=-81.2); tighten all 8x M3x6 set screws.
- [ ] **22.4** Remove the outboard nylocks from Step 19's (-76,300) pins, hook both 30-32 mm return springs between the arm dowels and printed 12 mm sleeves, and reinstall the washer + nylock. Test feeding a 71 mm POLLEN and 92 mm NECTAR by hand!

---

### Step 23 — Mount Acrylic Double-Shear Plates (FLIPPED Button-Head Bolts!)
*Support Outboard Main-Shaft Bearings on Printed Standoff Tubes — Heads INBOARD!*

> **RED ORDER TRAP:** FLIPPED BUTTON-HEAD DIRECTION: Drive all 4x M4x45/50 BH screws FROM INSIDE THE SHOOTER BOX OUTWARD! The low-profile button head clears 92 mm NECTAR balls inside; the tall nylock sits safely outside the shear plate.

![Steps 23-24 — Double-shear plates on standoff tubes, PETG-CF ribbed hood & S6 servo](./assembly_images/step_12_shear_hood_s6.png)
*Steps 23-24 — Double-shear plates on standoff tubes, PETG-CF ribbed hood & S6 servo*

#### Parts Needed
| Qty | Part |
|---:|---|
| 2 | 149_shear_plate_LEFT (REUSE) & 149_shear_plate_RIGHT (RECUT v111426zf!) |
| 4 | Standoff Tubes: 2x 22.3 mm Left (_-46, _48) & 2x 27.3 mm Right (_-60, _48) |
| 2 | 8 mm REX Flanged Bearings (1611, hand slip-fit into shear plates!) |
| 8 | acrylic_m4_washer_1mm.3mf (PRINTED 1 mm M4 washers) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x45 BH`** | 2 | 2.5 mm | LEFT shear plate standoffs (-46,330) & (48,262) — FLIPPED: BH head INBOARD! | PRINTED M4 washers BOTH sides + M4 nylock OUTBOARD |
| **`M4x50 BH`** | 2 | 2.5 mm | RIGHT shear plate standoffs (-60,240) & (48,262) — FLIPPED: BH head INBOARD! | PRINTED M4 washers BOTH sides + M4 nylock OUTBOARD |

#### Step-by-Step Instructions
- [ ] **23.1** Slide one 1611 flanged bearing by hand into each acrylic double-shear plate's 14.1 mm bore.
- [ ] **23.2** Hold the two 22.3 mm left standoff tubes between the left side plate & left shear plate, slide the left shear plate onto the main shaft end, and drive 2x M4x45 BH + printed M4 washer FROM INSIDE outward -> printed M4 washer + M4 nylock outside (snug only!).
- [ ] **23.3** Repeat on the right side with the two 27.3 mm right standoff tubes and 2x M4x50 BH + printed M4 washers + M4 nylocks.
- [ ] **23.4** Spin both flywheel shafts by hand — they must spin freely with zero binding!

---

### Step 24 — Install PETG-CF Twin-Ribbed Hood & S6 Pitch Servo
*Slip-Fit Hood on REX Hinge Stubs + S6 Cradle on Right Acrylic Side Plate*

![Step 24 — PETG-CF ribbed stowable hood & S6 servo cradle on right side plate](./assembly_images/step_12_shear_hood_s6.png)
*Step 24 — PETG-CF ribbed stowable hood & S6 servo cradle on right side plate*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | variable_pitch_exit_hood_full.3mf (PETG-CF! +0.16 mm slip-fit REX bore) |
| 2 | Cut 8 mm REX Hood Hinge Stub Shafts (left & right at -116, 382) |
| 1 | turret_servo_cradle_s6_hood.3mf + S6 Servo (2000-0025-0002) + 4001 Coupler |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x10 SHCS`** | 4 | 2.5 mm | S6 servo ears into turret_servo_cradle_s6_hood M3 inserts | Into Ruthex M3 inserts |
| **`M3x12 SHCS`** | 3 | 2.5 mm | S6 cradle onto right acrylic side plate at (-127,358), (-139,366), (-139,344) | 3x M3 flat washers · snug only · ZERO Loctite! |
| **`4001 Clamp`** | 1 | 2.5 mm | S6 4001 coupler onto right hood REX stub (leave LOOSE for Step 25!) | Tighten w/ Blue Loctite in Step 25 |

#### Step-by-Step Instructions
- [ ] **24.1** Slide variable_pitch_exit_hood_full onto its left & right 8 mm REX hinge stubs through the top (-116, 382) acrylic side-plate bearings (verify smooth slip-fit with zero boss cracking).
- [ ] **24.2** Mount S6 (hoodPitch) inside turret_servo_cradle_s6_hood using 4x M3x10 SHCS into ear inserts.
- [ ] **24.3** Bolt the S6 cradle onto the right acrylic side plate using 3x M3x12 SHCS + 3x M3 flat washers (snug only!).
- [ ] **24.4** Fit the 4001 coupler onto S6's spline and the right hood REX stub — leave the pinch clamp slightly loose for Step 25!

---

### Step 25 — Power-Up Servo Zero Calibration & Lock All Three 4001 Couplers
*Calibrate S1 (Lip Gate), S3 (Indexer Gate) & S6 (Hood 24-80 deg) Before Tightening!*

> **CRITICAL NOTE:** 24-DEG R102 STOW CHECK: Use a digital angle gauge / protractor on the flat hood face to confirm S6 stows cleanly at 24 deg (height <= 442 mm inside 18 in cube) and sweeps smoothly to 80 deg with zero contact!

![Step 25 — Calibrating S6 hood (shown stowed at 24 deg for R102 18-in sizing cube)](./assembly_images/step_12_shear_hood_s6.png)
*Step 25 — Calibrating S6 hood (shown stowed at 24 deg for R102 18-in sizing cube)*

#### Parts Needed
| Qty | Part |
|---:|---|
| 3 | Previously installed 4001-0025-4008 Couplers on S1, S3 & S6 |
| 1 | Driver Station + Control Hub running HiveQueenHardwareTest |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`4001 Clamps`** | 3 | 2.5 mm | Clamping pinch screws on S1 (lipGate), S3 (indexerGate) & S6 (hoodPitch) | BLUE LOCTITE 242 — lock ONLY after zeroing! |

#### Step-by-Step Instructions
- [ ] **25.1** Temporarily connect Battery -> Switch -> Hubs -> 3125 Injector -> S1, S3, S6 and run HiveQueenHardwareTest.
- [ ] **25.2** Command S1 to LIP_GATE_OPEN, hold the G407 blocker cleanly stowed, and lock S1's 4001 clamp with blue Loctite.
- [ ] **25.3** Command S3 to INDEXER_CLOSED, hold the 3-prong fingers blocking the bend floor, and lock S3's 4001 clamp with blue Loctite.
- [ ] **25.4** Command S6 to HOOD_STOW_POS (24 deg), set the flat hood face to 24 deg with a protractor, lock S6's 4001 clamp with blue Loctite, and test full 24 -> 62 -> 80 deg sweep.

---

## STAGE 7 — SENSORS, WIRING & SIGNS

### Step 26 — Mount Left-Shroud Ball Sensors (Slots 1, 2 & 3)
*throatColor V3 + ballCount1 & ballCount2 2m Distance Sensors Behind Left Windows*

![Step 26 Detail (Left Shroud, outer frame hidden) — All 4 ball sensors cleanly aligned](./assembly_images/step_13a_left_sensors.png)
*Step 26 Detail (Left Shroud, outer frame hidden) — All 4 ball sensors cleanly aligned*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | REV Color Sensor V3 (throatColor, queue slot 1, REV-31-1557) |
| 2 | REV 2m Distance Sensors (ballCount1 slot 2, ballCount2 slot 3, REV-31-1505) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x8 SHCS`** | 2 | 2.5 mm | throatColor V3 behind upper left shroud window (slot 1) | Into printed shroud M3 inserts |
| **`M3x8 SHCS`** | 4 | 2.5 mm | ballCount1 (mid window, slot 2) & ballCount2 (lower window, slot 3) | Into printed shroud M3 inserts |

#### Step-by-Step Instructions
- [ ] **26.1** Verify lipColor V3 (Step 14) is seated cleanly at the front-left intake mouth.
- [ ] **26.2** Bolt throatColor V3 behind the UPPER left violet shroud window using 2x M3x8 SHCS.
- [ ] **26.3** Bolt ballCount1 (mid window) and ballCount2 (lower window) behind the left shroud windows using 2x M3x8 SHCS each.
- [ ] **26.4** Peer through the corridor from the front to confirm all 4 sensor lenses sit centered in their windows with unobstructed sightlines.

---

### Step 27 — Mount HuskyLens AI Camera on Right Acrylic Shear Plate
*38-Deg Nose-Up L-Bracket Aimed at Overhead BIOBUZZ CELL AprilTag Clusters*

> **CRITICAL NOTE:** RE-PIN HUSKYLENS CABLE BEFORE POWER-ON! DFRobot Gravity 4-pin order does NOT match REV JST-PH order — carefully lift the locking tabs on the 100 cm REV-31-1409 cable and match (+, -, SDA/T, SCL/R) pin-for-pin!

![Step 27 Detail (Right Shear Plate) — HuskyLens pitched 38 deg nose-up on L-bracket](./assembly_images/step_13b_huskylens.png)
*Step 27 Detail (Right Shear Plate) — HuskyLens pitched 38 deg nose-up on L-bracket*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | DFRobot HuskyLens AI Camera (SEN0305) |
| 1 | dfrobot_huskylens_mount_block.3mf |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x10 SHCS`** | 2 | 2.5 mm | HuskyLens mounting ears into dfrobot_huskylens_mount_block M3 inserts | Into Ruthex M3 inserts |
| **`M3x20 SHCS`** | 2 | 2.5 mm | L-bracket onto outboard face of right acrylic shear plate at (50,330.5) & (45,319.5) | 4x M3 flat washers + 2x M3 nylock · Snug only! |

#### Step-by-Step Instructions
- [ ] **27.1** Bolt the HuskyLens onto dfrobot_huskylens_mount_block using 2x M3x10 SHCS into its ear inserts (camera pitched 38 deg nose-up).
- [ ] **27.2** Bolt the L-bracket onto the outboard face of the right acrylic double-shear plate at (50, 330.5) and (45, 319.5) using 2x M3x20 SHCS + M3 flat washers on both sides + M3 nylocks (snug only!).
- [ ] **27.3** Re-pin one 100 cm REV-31-1409 cable to Gravity order, verify polarity with a multimeter, and route cleanly to Control Hub I2C Bus 2.

---

### Step 28 — Mount Guarded Main Power Switch & G409 Sloped Deck Shed Shields
*R603.B Protected Switch Housing + 40-Deg Ball-Shedding Roofs on Acrylic Deck*

![Step 28 — Guarded R603.B main power switch & G409 40-deg sloped deck shed shields](./assembly_images/step_14_switch_sheds.png)
*Step 28 — Guarded R603.B main power switch & G409 40-deg sloped deck shed shields*

#### Parts Needed
| Qty | Part |
|---:|---|
| 1 | REV Main Power Switch (REV-31-1387) |
| 1+1 | rev_main_power_switch_housing.3mf + main_power_switch_impact_guard_cage.3mf |
| 2 | g409_sloped_deck_shed_shield_left.3mf & _right.3mf (2 pieces in right 3MF) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M3x12 SHCS`** | 12 | 2.5 mm | Driven UPWARD from underneath acrylic deck into switch housing, guard cage & G409 shield M3 inserts | 12x M3 flat washers under acrylic · Snug only! |
| **`M3x8 SHCS`** | 3 | 2.5 mm | REV-31-1387 switch faceplate into rev_main_power_switch_housing | Into housing M3 inserts |

#### Step-by-Step Instructions
- [ ] **28.1** Place rev_main_power_switch_housing, main_power_switch_impact_guard_cage, and both G409 sloped shed shields over their matching 3.4 mm deck holes (see Step 17 Deck Screw Map).
- [ ] **28.2** Drive M3x12 SHCS + M3 flat washers upward from beneath the acrylic deck into every printed M3 insert (snug only — zero Loctite!).
- [ ] **28.3** Feed the REV-31-1387 switch cables down through the filleted deck wire-pass cutout and fasten the switch faceplate into the housing with 3x M3x8 SHCS.

---

### Step 29 — Complete Power, Motor, Servo & 6-Bus I2C Wiring Harness
*Every Sensor on Its Own I2C Bus  |  Zip-Tied Every 80 mm  |  Zero Belt/Corridor Crossings*

> **RED ORDER TRAP:** 6 SEPARATE I2C BUSES (NO SHARED DUPLICATE ADDRESSES!): Ctrl Hub I2C 0=IMU, I2C 1=pinpoint (0x31), I2C 2=huskylens (0x32 re-pinned!). Exp Hub I2C 0=lipColor (0x52), I2C 1=throatColor (0x52), I2C 2=ballCount1 (0x29), I2C 3=ballCount2 (0x29).

![Step 29 — Keep all harnesses off the G409 shed roofs, clear of all 7 belts & out of the 102 mm corridor](./assembly_images/step_14_switch_sheds.png)
*Step 29 — Keep all harnesses off the G409 shed roofs, clear of all 7 belts & out of the 102 mm corridor*

#### Parts Needed
| Qty | Part |
|---:|---|
| 3+1 | 3x 50 cm XT30 Power Cables (REV-31-1394-PK2) + 50 cm RS485 (REV-31-1418-PK2) |
| 8+4 | 8x Motor Power Kits + 4x Encoder Cables (REQUIRED on M5, M6, M7, M8!) |
| 6+6 | 6x Servo Leads (via 3125 Injector) + 6x I2C Cables + 2x 600 mm Pod Cables |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`Zip Ties`** | 30+ | flush cut | Clip every wire bundle every ~80 mm; keep drive leads >=15 mm above floor | Trim tails flush (no sharp edges!) |

#### Step-by-Step Instructions
- [ ] **29.1** Wire 12V XT30 daisy chain: Battery -> Main Switch -> Exp Hub XT30 #1 -> Exp Hub XT30 #2 -> Ctrl Hub XT30 #1 -> Ctrl Hub XT30 #2 -> 3125 Injector XT30, plus 50 cm RS485 between hubs.
- [ ] **29.2** Wire Left Motors to Expansion Hub (0=fl, 1=bl, 2=shooterFront, 3=intake) and Right Motors to Control Hub (0=fr, 1=br, 2=shooterRear, 3=magazine); plug encoders on M5, M6, M7, M8.
- [ ] **29.3** Wire Servos from Exp Hub 0/1/2 -> 3125 Injector In 1/2/3 -> Out 1=lipGate (600mm), Out 2=indexerGate (300mm), Out 3=hoodPitch (900mm).
- [ ] **29.4** Plug all 6 I2C sensors onto their exact buses (Reference Page 34), plug X/Y odometry pods into Pinpoint, label both ends of every wire, and test frame-to-GND = OL (R605) with a multimeter!

---

### Step 30 — Mount Alliance 149 Robot Signs & Complete Build!
*Right Direct-Mount Rails + Left Spacer-Tube Rails (3x Washers Under Bottom Heads!)*

> **CRITICAL NOTE:** 3x HEAD WASHERS ON LEFT BOTTOM SIGN RAIL: Stack 3x printed 1 mm M4 washers under BOTH lower-left M4x60 heads so the screw tips seat cleanly in the Step 6 captive M4 nuts without hitting the Expansion Hub!

![Step 30 Left Sign Rail Cross-Section — 3x 1 mm washers + M4x60 -> 45.5 mm spacers -> Step 6 captive square nuts!](./assembly_images/exp_hub_square_nuts_closeup.png)
*Step 30 Left Sign Rail Cross-Section — 3x 1 mm washers + M4x60 -> 45.5 mm spacers -> Step 6 captive square nuts!*

![COMPLETED HIVE-QUEEN v111426zf — Front-Left Isometric](./assembly_images/step_15_signs_final_front_left.png)
*COMPLETED HIVE-QUEEN v111426zf — Front-Left Isometric*

#### Parts Needed
| Qty | Part |
|---:|---|
| 4 | Printed Sign Slide Rails (Left Top/Bottom, Right Top/Bottom) |
| 4 | sign_rail_bolt_spacer_left_*.3mf (45.5 mm spacer tubes) |
| 4 | AMS Multi-Color 149 Sign Plates (2x Red, 2x Blue — R401-R403) |
| 6 | acrylic_m4_washer_1mm.3mf (PRINTED 1 mm M4 washers — 3 per left-bottom bolt head!) |

#### Exact Screw & Fastener Map (Where Every Screw Goes)
| Screw / Fastener | Qty | Driver | Exact Hole Location & Direction | Washer / Nut / Insert / Loctite |
|---|---:|---|---|---|
| **`M4x16 SHCS`** | 4 | 3 mm | Right top & bottom sign rails directly onto right vertical towers | M4 nylock inside towers |
| **`M4x60 SHCS`** | 2 | 3 mm | Left TOP sign rail -> 45.5 mm spacer tubes -> Exp Hub plate top-tab inserts (-28,208)/(4,208) | Threads into M4 inserts |
| **`M4x60 SHCS`** | 2 | 3 mm | Left BOTTOM sign rail -> 45.5 mm spacer tubes -> Step 6 captive M4 nuts (-28,112)/(4,112) | 3x PRINTED M4 washers under EACH head! |

#### Step-by-Step Instructions
- [ ] **30.1** Bolt the right top and bottom sign slide rails directly onto the right towers using 4x M4x16 SHCS + M4 nylock.
- [ ] **30.2** Bolt the left TOP sign rail using 2x M4x60 SHCS through the upper 45.5 mm spacer tubes into the Expansion Hub plate's top-tab M4 inserts.
- [ ] **30.3** Stack 3x printed M4 washers under EACH head of 2x M4x60 SHCS and drive them through the left BOTTOM sign rail + lower 45.5 mm spacer tubes into the Step 6 captive M4 nuts.
- [ ] **30.4** Slide the Red or Blue 149 signs into both rails (visible 174x72 mm plate, 57.5 mm numerals — 100% R401-R403). Proceed to Page 34 for Final Pre-Match Bench Sign-Off!

---

## Reference — Complete Wiring Map & Pre-Match Bench Sign-Off

| Subsystem | Device / Config Name | Hub & Port | Cable & Critical Notes |
|---|---|---|---|
| **Power (12V)** | Battery → Switch → Exp → Ctrl → 3125 | XT30 chain + RS485 Exp↔Ctrl | 3× 50 cm XT30 (`REV-31-1394-PK2`), 50 cm RS485 |
| **Motors (Left)** | `fl` (M1), `bl` (M2), `shooterFront` (M5), `intake` (M7) | **Expansion Hub** Motors `0, 1, 2, 3` | Encoders REQUIRED on M5 & M7 (300 mm) |
| **Motors (Right)** | `fr` (M3), `br` (M4), `shooterRear` (M6), `magazine` (M8) | **Control Hub** Motors `0, 1, 2, 3` | Encoders REQUIRED on M6 (600 mm) & M8 (300 mm) |
| **Servos (6V)** | `lipGate` (S1), `indexerGate` (S3), `hoodPitch` (S6) | **Exp Hub** `0,1,2` → **3125** Out `1,2,3` | 600 / 300 / 900 mm ext + 3× 300 mm input leads |
| **I2C (Ctrl Hub)** | `pinpoint` (`0x31`) · `huskylens` (`0x32`) | **Ctrl Hub** I2C `1` · I2C `2` *(Bus 0=IMU)* | 300 mm JST-PH · **100 cm RE-PINNED JST-PH!** |
| **I2C (Exp Hub)** | `lipColor`, `throatColor` (`0x52`), `ballCount1/2` (`0x29`) | **Exp Hub** I2C `0, 1, 2, 3` *(4 buses!)* | 50 / 30 / 30 / 50 cm JST-PH |
| **Odometry** | Left X-Pod · Rear Y-Pod | **Pinpoint v2** X & Y ports | 2× 600 mm JST-PH to XH (`3801-0709-0600`) |

### Final Pre-Match Bench Checklist
- [ ] **R605 Isolation:** Multimeter reads open circuit (`OL`) between battery GND and aluminum chassis.
- [ ] **R102 Starting Cube:** With S6 hood stowed at **`24°`**, robot drops cleanly inside the **18 in (457.2 mm)** sizing box (`444.0 × 447.6 × 441.6 mm`).
- [ ] **R203 Power-Off Removal:** With power OFF, every ball can be pulled out by hand without tools.
- [ ] **`HiveQueenHardwareTest`:** All 8 motor directions verified; M5/M6/M7/M8 encoders read RPM; Pinpoint X/Y counts match push; S1/S3/S6 sweep within limits; all 4 ball sensors & HuskyLens report cleanly.
- [ ] **Shooter Calibration:** Tune `POLLEN` (`78.0°`) & `NECTAR` (`80.0°`) across `0.75 / 1.00 / 1.25 / 1.50 m` on a real HIVE CELL.
- [ ] **Driver Station:** Select **`HIVE-QUEEN TeleOp`** / **`HIVE-QUEEN Auto Red/Blue`** *(NOT legacy `Into The Deep 24-25`)*. 
