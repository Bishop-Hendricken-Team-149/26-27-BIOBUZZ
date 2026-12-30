# HIVE-QUEEN (FTC Team 149) — Independent Full-Robot Review Hand-Off

**Your role:** Conduct a **fresh, adversarial, independent mechanical, assembly-order, electrical, and FTC-rules review** of FTC Team 149's **`HIVE QUEEN v111426zf`** BIOBUZZ robot directly against the **live Autodesk Fusion 360 master model**, the **`.3mf` print files**, the **61-substep LEGO Assembly Manual (`docs/09_LEGO_ASSEMBLY_MANUAL.md` / `cad/lego_substeps_catalog.py`)**, the **cast acrylic laser-cut plates (`cad/LASER/`)**, and **`TeamCode`**.

---

## 0. Hard Real-World Constraints (READ FIRST!)

1. **MINIMIZE REPRINTS & NEW PURCHASES (CRITICAL):**
   - The team is **mid-physical build** and has **already printed nearly all custom parts, laser-cut all 9 cast acrylic plates, and purchased the hardware**.
   - **Do NOT suggest cosmetic tweaks, re-exports, or buying new hardware unless you prove a REAL physical, structural, assembly-order, electrical, or FTC-rule failure from live Fusion B-Rep geometry or vendor specs.**
   - Whenever a fix is genuinely needed, **exhaust zero-reprint / zero-purchase shop workarounds first** (flipping orientation, washers/spacers, VHB/zip-tie, or a tiny `<10 g` bolt-on adapter) before ever recommending a large reprint or purchase.
2. **Physical Build Progress Already Completed (DO NOT break already-assembled stages!):**
   - **Steps `1.1` through `14.2`** of `docs/09_LEGO_ASSEMBLY_MANUAL.md` are **ALREADY PHYSICALLY ASSEMBLED** on the real robot (drivetrain channels, M1–M4 motors, 4-Bar Odometry Pods, Pinpoint V2, Expansion/Control Hubs, intake uprights & stop plates, M7 motor, S1 servo guard cage, J-Chute Parts 1–4, S3 servo bracket) — **EXCEPT every step involving cut 8 mm REX shafts** (`5.2`, `11.1–11.2`, `12.3`, `14.3`, `16.2–16.3`, `21.2`, `22.1–22.2`, `24.1`), which are being cut right now from the team's existing stock using `docs/HIVE_QUEEN_149_REX_SHAFT_CUT_SHEET.pdf`.
   - **Already printed & NOT yet bolted on:** upper shooter parts, right magazine shroud, printed hardware kit (49-pc washers/sleeves).
   - **Waiting to print right now:** redesigned `sprung_magazine_shroud_left.3mf`, `rev_sensor_clamp_tabs_4x.3mf`, and `lip_color_sensor_flipped_adapter.3mf`.
3. **Cast Acrylic Fabrication Rule (VERBATIM):**
   - *"After cutting, the team hand-taps the 3.3 mm holes M4 × 0.7 (soapy water only — NEVER petroleum cutting oil or solvent, which crazes and cracks cast acrylic; back the tap out every half-turn). No heat-set inserts in acrylic."* Also **ZERO Loctite** near cast acrylic!
4. **Git & Repo Safety:**
   - Repo: `C:/Users/danu0/Downloads/26-27-BIOBUZZ` (branch `master`).
   - **Never touch:** `HIVE QUEEN v111326` (baseline), `docs/04_OPUS_FUSION360_REMEDIATION_SPEC.md`, `FtcRobotController/`, `build.gradle`.
   - Do **not** commit or push unless the user asks (note: non-interactive `git push` hangs on Windows GCM; user pushes via GitHub Desktop).

---

## 1. Current Verified State of Live Fusion 360 (`HIVE QUEEN v111426zf`)

Everything below is **already synced and saved** in live Autodesk Fusion 360 (`HIVE QUEEN v111426zf`) and in `cad/3MF/v12/`:

| Subsystem / Part | Verified Current Live CAD & `.3mf` State |
|---|---|
| **Live Fusion Master** | **`HIVE QUEEN v111426zf`** (`http://127.0.0.1:18149` via `python cad/fusion_cli.py`) — custom printed bodies live under `HIVE_QUEEN_v12_Remediation:1` |
| **Odometry & Pinpoint V2** | Native goBILDA **4-Bar Odometry Pods X & Y** (`3110-0001-0002`) on rear `1120` crossbar; **`official_gobilda_pinpoint_v2:1`** slid `-32 mm` in X (`X=[-44,-4], Y=[-98,-55.5]`) sitting 100% flush atop mid `1120` U-channel (mounted w/ 3M VHB / Dual-Lock + zip-tie, `0.0 mm³` collision, zero overhang). |
| **Battery Mount** | Custom printed **`battery_velcro_cradle_12v`** (`cad/3MF/v12/battery_velcro_cradle_12v.3mf`, `X=[-216,-168], Y=[-84,+84], Z=[72,114]`, recessed M4 counterbores at `Y=±44/±76`, Velcro strap tunnels). Old COTS `1209` mount hidden. |
| **Symmetric Intake Uprights** | BOTH left & right `4-hole` intake uprights (`1120-0004-0120`) have solid aluminum webs **INBOARD (`Y = ±132.0 mm`)** (`web_inboard=True` verified on right upright at `X=[132,180], Y=[-180,-132]`), paired with flat Y-mirrored **`intake_upright_bearing_and_stop_plate_right_mirrored.3mf`** (`Y=[-131.9,-124.0]`). Eliminated `M4×75`, `10 mm` spacer, and `90 mm` threaded rods! |
| **M7 & M8 Rail Saddles** | Both **`m7_intake_motor_clamp_saddle_left`** and rebuilt full-height flush **`m8_magazine_motor_clamp_saddle_right`** (`Y=-132.5`, `Ø37.8 mm` PETG-CF split-clamp) use **4× `Ø5.60 × 8.0 mm` blind bottom Ruthex M4×8.1 insert bores** bolted UPWARD from inside the 17-hole rails (`M4×10 BH` required on inner holes due to `4.07 mm` gap to M1/M3 drive motors; outer holes have `8.5 mm` gap). |
| **S1 Servo Guard Cage** | Rebuilt **`s1_servo_guard_cage.3mf`** — open-top drop-in + open-top rear wire notch + fused 3-rib 45° triangular cantilever gusset (`0.0 mm³` overlap, `13.1 mm` above front-left mecanum wheel). *(User printed & super-glued a minor far-inboard flange crack reinforced with wide M4 washers against the upright.)* |
| **All 4 Left-Side REV Sensors + Redesigned Shroud** | Fixed a major CAD bug where all 4 REV sensors were modeled 180° backwards (lens facing outward). Now all 4 (`rev_color_sensor_v3_throat:1`, `ball_count_1:1`, `ball_count_2:1`, `rev_color_sensor_v3_lip:1`) are **flipped 180° lens-inward** in live Fusion! Rebuilt **`sprung_magazine_shroud_left.3mf`** (zero-support flat on `Z=0`, 3× centering cradles + non-port M3 insert towers + wide-open JST-PH I²C cable chutes + side-offset M3 clamp bosses), plus **`rev_sensor_clamp_tabs_4x.3mf`** and bolt-on **`lip_color_sensor_flipped_adapter.3mf`** (so already-bolted `j_chute_part3` needs zero reprint!). |
| **Magazine Shroud Mounting** | Caught manual bug in Step `15.2`: violet shrouds do **NOT** bolt to the J-chute sides — each has **2× vertical `Ø4.00 mm` Ruthex M3 insert bores on its TOP horizontal edge (`Z=216`, `(-47, ±75.2)` & `(-75, ±75.2)`)** and hangs directly underneath the Cast Acrylic Turret Deck via Step `19.2`'s `4× M3×20` bolts. *(Patched in `cad/lego_substeps_catalog.py`, PDF/MD manual not yet rebuilt.)* |
| **Cast Acrylic Turret Deck (Steps 17.1 & 20.1)** | Verified exact live B-Rep holes: **`3125` Servo Power Injector** bolts **UPWARD** from underneath into `4× 3.3 mm` tapped acrylic holes (no nuts on top — M5 saddle sits flat over `(6, 114.2)` & `(-26, 114.2)`!). **M5 & M6 PETG-CF saddles** (`7.7 mm` foot thick) actually use **`4× M4×25` + printed washers + nylocks** (big `4.5 mm` holes: M5 rear 2 + M6 front 2) and **`4× M4×14` + 1 printed washer** straight into `3.3 mm` tapped acrylic (M5 front 2 + M6 rear 2 — manual text still says "5 + 3"!). |
| **REX Shafts (19 Cuts)** | Full cut plan from team's exact stock (`312×3, 287, 265, 145, 105, 82×3` = `1,984 mm`, zero new shafts needed) saved in `docs/HIVE_QUEEN_149_REX_SHAFT_CUT_SHEET.pdf`. |
| **3D-Print Material Tiers** | Only **5 parts MUST be PETG-CF/PETG** (M5, M6, M7, M8 split-clamps + `htd5m_16t_9mm_rex8.3mf`); 5× intake compliant wheels are TPU 95A; exit hood + exterior impact parts prefer PETG/PLA+; all remaining parts are fine in PLA/PLA+. |

---

## 2. Adversarial Checks You MUST Independently Run (Focus on Unbuilt Stages `14.3 → 30.3` & Every Remaining Trap!)

Actively try to **break the remaining build** in live Fusion 360 so the team hits **zero more surprises** on the bench:

1. **Full Live-Fusion 3D B-Rep Overlap & Clearance Audit (Post-Sync!):**
   - Run an exhaustive 3D B-Rep intersection check across **every single visible body** in the newly synced `HIVE QUEEN v111426zf`, paying special attention to:
     - All **4 newly flipped REV sensors** + `sprung_magazine_shroud_left` + `lip_color_sensor_flipped_adapter` + `4× rev_sensor_clamp_tabs` vs. `j_chute_part1..3`, `gecko2_coaxial_swing_arm_left` (across full swing!), `s3_indexer_servo_bracket`, `M7`, `intake_stage1/2` belts, and left `17-hole` rail.
     - **Symmetric right intake upright (`web_inboard=True`) + `intake_upright_bearing_and_stop_plate_right_mirrored`** vs. right floating intake arm, right hard stops (`24 mm` & `75 mm` sleeves), right front mecanum wheel, right funnel wing, and `G407` blocker gate shaft (`24 mm` right stub). **Verify every right-side bolt length & nut clearance after flipping the right upright inboard!**
     - **`battery_velcro_cradle_12v`** vs. `official_gobilda_12v_battery_14_0014:1` / `gobilda_12v_nimh_nested_battery_3100:1`, rear `1120` crossbar, and **4-Bar Odometry Pod Y** underneath (`Z < 72 mm`).
     - **`official_gobilda_pinpoint_v2:1`** at `X=[-44,-4]` vs. Control Hub (`Y=-99.5`), J-chute (`Y=-55.0`), `sprung_magazine_shroud_right`, and mid `1120` U-channel (`Z=72`).
2. **Every Single Remaining Assembly Step (`14.3 → 30.3`) — Hole-by-Hole & Fastener-by-Fastener Audit!**
   - **THIS IS WHERE PREVIOUS BUGS HID** (like M7/M8 bottom inserts, Step 15.2 non-existent J-chute bolts, Step 20.1 4+4 vs 5+3 holes, and S1 closed-top cage!).
   - Probe the **ACTUAL live B-Rep hole diameters, depths, blind vs. through status, and back-side nut/driver access** for **every remaining unbuilt step**:
     - **Step `14.3`** (S3 `90.3 mm` indexer shaft + `indexer_stopper_gate_3prong_fingers` + `4001` coupler + right-side bearing/bore in `j_chute_part2`): Can the `90.3 mm` shaft + 3-prong gate physically be inserted with `j_chute_part1..3` already bolted onto the chassis? What retains it axially?
     - **Steps `16.2` & `16.3`** (Gecko 1 `102 mm` cantilever shaft, Gecko 2 `142 mm` coaxial shaft, J2 `40 mm` jackshaft, `magazine_outboard_double_shear_plate_right`, `B1/B2/B3` 3M belts, `18 mm` Gecko 1 spring pin + extension spring): Verify shaft lengths vs. bearing/pulley/swing-arm stackups, confirm **exact order of installing `sprung_magazine_shroud_left/right` vs. Step 16.2–16.3 vs. Step 18.1 Acrylic Deck**! *(Wait: if the shrouds bolt UP into the Acrylic Deck in Step 19.2, how do you install the Gecko 2 / J2 shafts through the shrouds BEFORE the deck goes on? Check this exact sequence!)*
     - **Steps `17.1`, `18.1`, `19.1–19.3`, `20.1–20.2`** (Cast Acrylic Turret Deck onto 4 towers, both Cast Acrylic Shooter Side Plates + foot brackets + `12 mm` shooter spring pins, M5 & M6 saddles + motors): Verify EVERY hole diameter in `cad/LASER/*.dxf` vs. live Fusion B-Rep vs. manual fastener callouts (especially **Step 18.1** deck-to-tower bolts, **Step 19.2** `4× M3×20` foot→deck→shroud stackup thickness, and **Step 20.1** M5/M6 4+4 holes!).
     - **Steps `21.1–24.2`** (Main flywheel `194 mm` shaft + dual `3628` inertia stacks + `96 mm` Rhino wheel, Coaxial counter-wheel `164.5 mm` shaft + swing arms + `6×14 mm` steel spring dowels + extension springs, **2× Shooter 5M belts `260-5M` & `245-5M`** + `16T` / `20T` / `32T` pulleys, **Variable-Pitch Exit Hood** `16.5 mm` / `19.5 mm` REX hinge stubs + **S6 pitch servo cradle** + `4001` coupler):
       - **CRITICAL CHECK:** Can the **`194 mm` flywheel shaft** AND **`164.5 mm` counter-wheel shaft** + **both acrylic double-shear plates** + **both shooter belts** actually be assembled in the order written, AND can the **exit hood's `16.5 mm` / `19.5 mm` hinge stubs** physically slide into the acrylic side-plate bearings + S6 `4001` coupler once the side plates are bolted down?! *(Check for an S1-style "impossible to insert" trap!)*
     - **Steps `25.1–28.1` & `30.1–30.3`** (Left & right acrylic double-shear plates, HuskyLens 38° L-bracket, Main Power Switch housing + guard cage + both G409 deck shed shields, both `149` sign rails): Check EVERY hole diameter, screw length, and back-side nut access!
3. **All 19 REX Shaft Cut Lengths & Axial Retention Audit:**
   - Verify every single one of the **19 cut lengths** in `docs/HIVE_QUEEN_149_REX_SHAFT_CUT_SHEET.pdf` against the **live Fusion 360 shaft body lengths & bearing-to-bearing spans** (`5.2`, `11.1–11.2`, `12.3`, `14.3`, `16.2–16.3`, `21.2`, `22.1–22.2`, `24.1`), AND verify **what stops every single shaft from walking sideways axially** (set-screw pulleys, clamping hubs, collars, couplers, or bearing walls)!
4. **All 13 Printed HTD Pulleys (`cad/3MF/v12/pulleys/`) & Belt Center-Distance Audit:**
   - Verify all 5 pulley `.3mf` files (`htd3m_32t_6mm_rex8`, `htd3m_33t_6mm_rex8`, `htd5m_16t_9mm_rex8`, `htd5m_20t_9mm_rex8`, `htd5m_32t_9mm_rex8`): exact REX bore clearances, tooth counts, belt widths, captive M3 hex-nut pocket depth + `M3×6` set-screw reach to the REX shaft flat (`~4.0 mm` flat radius vs. outer hub radius — remember user already asked about this!), and exact pulley quantities across all 7 belts.
5. **Electrical, Wiring, I²C Bus & Connector Clearance Audit (`docs/06_WIRING_PLAN.md`, `RobotHardware.java`):**
   - Verify **zero I²C address conflicts** across all 6 I²C devices (`Pinpoint v2 0x31`, `HuskyLens 0x32`, `2× REV Color V3 0x52`, `2× REV 2m Distance 0x29`) on Control Hub (`Buses 1–3`) + Expansion Hub (`Buses 0–3`).
   - Verify **physical cable clearance** for ALL 4 newly flipped REV sensors' JST-PH plugs, Control/Expansion Hub USB/RS485/XT30/motor/encoder ports, `3125` Servo Power Injector mounted under the acrylic deck, and HuskyLens Gravity re-pinned cable.
6. **FTC BIOBUZZ Competition Rules & Software Sanity Check (`docs/05_COMPETITION_READINESS_CHECKLIST.md`, `TeamCode/`):**
   - Verify **R102** stowed 18" cube (`<= 457.2 mm` — check that the new `lip_color_sensor_flipped_adapter` + `rev_color_sensor_v3_lip` at `Y_max = 84.3` & new `battery_velcro_cradle_12v` don't violate envelope!), **R105** expansion, **R203** power-off ball removal, **R401–R403** `149` sign numeral height, **R501–R505** battery/hub protection, **R603.B** guarded switch, **G407/G409**.
   - Confirm `HiveQueenLogicSelfTest` (273/273) & Android Gradle `:TeamCode:compileDebugJavaWithJavac` still pass cleanly.
7. **Full 61-Substep LEGO Build Guide Audit, Fixes & Improvement (`cad/lego_substeps_catalog.py`, `docs/09_LEGO_ASSEMBLY_MANUAL.md`, `docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf`):**
   - **Audit EVERY single substep (`1.1 → 30.3`)** against live Fusion 360 B-Rep geometry (especially every remaining unbuilt step `14.3 → 30.3` + every skipped REX-shaft step `5.2`, `11.1–11.2`, `12.3`, `14.3`, `16.2–16.3`, `21.2`, `22.1–22.2`, `24.1`) and **fix every mistake directly** in `cad/lego_substeps_catalog.py`:
     - Exact hole counts, screw lengths, screw head types (`SHCS` vs. `BH`), blind Ruthex insert vs. nylock through-bolt, and exact insertion direction (top-down vs. bottom-up!).
     - Exact assembly order (add explicit **`ORDER TRAP`** callouts anywhere installing Part A blocks installing/fastening Part B — e.g. `sprung_magazine_shroud_right` vs. Step `14.3` `90.3 mm` indexer shaft, acrylic deck vs. magazine shafts/belts, flywheel/counter-wheel shafts vs. double-shear plates, exit hood stubs vs. side plates!).
     - Known manual discrepancies already discovered that MUST be fixed & re-rendered:
       - **Step `15.2` / `16.2–16.3` / `18.1` BUILD-ORDER FIX (VERIFIED IN LIVE FUSION):** Because both shrouds hang from TOP `Z=216` M3 inserts into the acrylic deck (NO J-chute bolts!), trying to do `16.2–16.3` before `18.1` leaves both shrouds free-floating! Verified via live Fusion vertical `-Z` sweep (`dz=20..160 mm`, **0 hits**) that the exact rigid build order is: **Step `14.3` (`90.3 mm` indexer shaft) → bolt BOTH shrouds under the Cast Acrylic Turret Deck (`4× M3×20` w/ foot brackets) → drop Deck+Shrouds straight DOWN (`-Z`) over the J-Chute onto the 4 towers (`Step 18.1`) → THEN install `Gecko 2 / Gecko 1 / J2` shafts & belts (`Steps 16.2–16.3`) with rock-solid shrouds!** Reorder these steps cleanly in the manual & re-render `studio_15_2.png`!
         - **DONE + CORRECTED (Dec 30 live-CAD straight-path sweep of every Stage 5–7 install unit):** the deck+shroud drop alone is NOT enough — (a) the `142 mm` Gecko 2 shaft can never be fed in on the robot (right-mid tower leaves `108 mm`, Expansion Hub plate `54 mm`, 3125 `9 mm` of the `141 mm` run), so Gecko 2 must be threaded into the shrouds on the bench BEFORE the drop; (b) the cage hits M7's 20T at `18 mm` and its bare shaft at `30 mm` (20T off + M7 slid `≥25 mm` outboard → `0` hits), and the left stage-1 pivot 20T (Step `11.2`) at `60 mm`. Manual now: `14.3 → 15.1–15.3/16.1–16.2 bench cage (deck+3125+feet+shrouds+3 shroud sensors+Gecko 2) → 17.1 pull M7 20T/slide M7 out, drop cage → 17.2 re-seat M7 + lip sensor → 11.2 → 18.1 M8 saddle + DS plate → 18.2 Gecko 1 + pulleys + J2 shaft (from outboard) → 18.3 M8 motor LAST`. Also fixed: right DS tube `(-60,240)` through the foot-bracket bore before the right DS plate, left tubes after the left 20Ts (21.2/22.1); S6 4001 coupler on the hood stub before the S6 cradle (24.1/24.2).
       - **Step `17.1`** (`3125` screws driven **UPWARD** from underneath into `4× 3.3 mm` tapped acrylic holes, NO nuts on top so M5 saddle sits flat!).
       - **Step `20.1`** (`4× M4×25` + nylocks on big `4.5 mm` holes [M5 rear 2 + M6 front 2] and `4× M4×14` + 1 printed washer into `3.3 mm` tapped acrylic [M5 front 2 + M6 rear 2] — NOT `5 + 3`!).
       - **Step `26.1`** (all 4 REV sensors flipped 180° lens-inward using redesigned `sprung_magazine_shroud_left.3mf` + `lip_color_sensor_flipped_adapter.3mf` + `4× rev_sensor_clamp_tabs_4x.3mf`, zero I²C blocking!).
       - **Step `12.2`** (`s1_servo_guard_cage` open-top drop-in w/ 3-rib 45° gusset — re-render `studio_12_2.png` if still showing old closed-top cage!).
       - **Step `6.x` / `7.x` (Pinpoint V2 & Battery Cradle):** Ensure Pinpoint V2 shows zero-overhang flush VHB + zip-tie mount on mid `1120` U-channel (`X=[-44,-4]`) and Battery Cradle shows `battery_velcro_cradle_12v` (recessed M4 counterbores + Velcro straps).
   - **Improve clarity & usability for a real shop builder:**
     - Make every step's callouts unmistakable ("which screws go into which holes", "which way the bearing flange faces", "how pulley M3 captive hex nuts + `M3×6` set screws lock onto the REX shaft flat", exact hex driver sizes, exact shaft cut lengths matching `docs/HIVE_QUEEN_149_REX_SHAFT_CUT_SHEET.pdf`).
     - Re-render any outdated `docs/assembly_images/lego_substeps/studio_*.png` images in live Fusion (`cad/render_all_lego_substeps.py` + `cad/composite_all_lego_substeps.py`), inspect visually with `vision_analyze`, and **rebuild BOTH `docs/09_LEGO_ASSEMBLY_MANUAL.md` AND `docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf`** cleanly via `cad/build_lego_substep_manual.py`!

---

## 3. Live Toolchain & Exact Commands

- **Fusion 360 Live API Bridge (`http://127.0.0.1:18149`):**
  - Status: `curl -s http://127.0.0.1:18149/status`
  - Run script: `python cad/fusion_cli.py run-file cad/tmp/<script>.py --timeout 180`
  - **CRITICAL Fusion `ParametricDesignType` Rules (NEVER break these!):**
    1. Clear `root.rigidGroups`, `root.asBuiltJoints`, and parent subassembly `rigidGroups/asBuiltJoints` + set `occ.isGrounded = False`, `occ.isGroundToParent = False` before setting `occ.transform2`.
    2. Fusion `Matrix3D.transformBy` note: **`A.transformBy(B)` computes `A = B * A`** (pre-multiplies by `B`, so `m = occ.transform2.copy(); m.transformBy(world_xf); occ.transform2 = m` applies `world_xf` in world space when parent is ROOT/identity!). Always verify `occ.boundingBox` after `des.snapshots.add()`!
    3. Create/delete ALL B-Rep bodies (`removeFeatures.add`, `baseFeatures`) **BEFORE** changing `occ.transform2`, then commit via `des.snapshots.add()`.
    4. **NEVER** call `body.deleteMe()` on a body inside a `BaseFeature` (deletes the whole `BaseFeature`!) — always use `comp.features.removeFeatures.add(body)`.
    5. In `exec()` scripts, never use `nonlocal` at top-level scope — use a 1-element list (`ov = [0.0]`).
    6. Use `adsk.doEvents()`, never `app.doEvents()`.
- **Rebuild LEGO Manual (Markdown + 65-page PDF):**
  - `uv run -q --with reportlab --with pillow python cad/build_lego_substep_manual.py`
  - *(To re-render a single updated studio substep image in Fusion: `cad/render_all_lego_substeps.py` + `cad/composite_all_lego_substeps.py`.)*
- **Java Logic Self-Test & Full Android Gradle Compile:**
  ```bash
  M=TeamCode/src/main/java/org/firstinspires/ftc/teamcode/hivequeen
  javac --release 17 -d TeamCode/build/hq-selftest $M/RobotConstants.java $M/game/*.java \
      $M/util/MathUtil.java $M/util/Pose.java $M/util/EdgeDetector.java \
      $M/subsystems/ShotTable.java $M/subsystems/HeadingLock.java $M/subsystems/TargetObservation.java \
      TeamCode/src/test/java/org/firstinspires/ftc/teamcode/hivequeen/HiveQueenLogicSelfTest.java \
  && java -cp TeamCode/build/hq-selftest org.firstinspires.ftc.teamcode.hivequeen.HiveQueenLogicSelfTest
  ```
  ```bash
  JAVA_HOME="C:/Program Files/Android/Android Studio/jbr"
  export JAVA_HOME
  GRADLE_BIN=$(find "$USERPROFILE/.gradle/wrapper/dists" -name "gradle" | grep "/bin/gradle$" | head -1)
  "$GRADLE_BIN" :TeamCode:compileDebugJavaWithJavac --offline --no-daemon
  ```

---

## 4. What to Deliver to the User

1. **Brutally Honest, Ranked Findings Table** split clearly into:
   - **🔴 SHOWSTOPPERS** (must fix before continuing assembly — real physical collisions, impossible insertion order, missing axial shaft retention, electrical/I²C failure, or FTC rule failure)
   - **🟡 ZERO-REPRINT BENCH FIXES & MANUAL CORRECTIONS** (wrong bolt length/count, wrong assembly order in `docs/09_LEGO_ASSEMBLY_MANUAL.md`, washer/spacer workarounds requiring **zero** new purchases or reprints)
   - **🟢 VERIFIED CLEAN** (all audited subsystems & remaining steps confirmed physically buildable with real B-Rep numbers)
2. **Minimum-Cost Action Plan:** For every 🔴 issue (if any), give the **cheapest, fastest zero-reprint / zero-purchase fix first** — only propose a new `.3mf` print or hardware purchase if mathematically unavoidable, and **ask before modifying CAD or committing**.
3. **Updated, Verified LEGO Build Guide:** Apply all verified manual fixes & clarity improvements directly to `cad/lego_substeps_catalog.py`, re-render every changed `studio_*.png` in live Fusion 360, rebuild `docs/09_LEGO_ASSEMBLY_MANUAL.md` and `docs/HIVE_QUEEN_149_LEGO_ASSEMBLY_MANUAL.pdf`, and summarize every step that was corrected or improved.
