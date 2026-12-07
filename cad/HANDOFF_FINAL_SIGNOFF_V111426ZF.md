# HIVE-QUEEN (FTC 149) — Independent Final Review Hand-Off (`HIVE QUEEN v111426zf`)

**Your job:** conduct one **final, adversarial, independent sign-off review** of **`HIVE QUEEN v111426zf`** before the team submits the laser-cut acrylic order, places the goBILDA/REV/Amazon hardware order, and prints the final 35 changed/new parts.

> **Stop-if-clean rule:** Four focused engineering passes have already run (`v111426zc` full CAD/acrylic/BOM review → `v111426zd` stowable 159 mm hood + 67.5 mm nip → `v111426ze` 1620 RPM shooter upgrade + real Ø36.4 mm cylindrical motor clamps + anchored spring/hard-stop pins + PETG-CF ribbed hood + R102 hood stow → `v111426zf` pinch-bolt/fastener stackup fixes + 8 mm blind M3 gecko1 boss + PETG-CF slip-fit hood REX bore + `78.0°` POLLEN tip-safety margin + full Android Gradle verification + 100% priced BOM). **Do NOT make cosmetic edits or churn already-printed parts (`6e47eb2`).** Only bump to `v111426zg` / modify files if you prove a **real mechanical, buildability, print, electrical/I2C, rule, or ballistic failure** from live Fusion geometry, vendor specs, or physics. If everything genuinely passes, sign off cleanly on `HIVE QUEEN v111426zf` without modifying CAD.

---

## 1. Current Verified State (`HIVE QUEEN v111426zf`)

| Item | Verified Value |
|---|---|
| Saved Fusion 360 master | **`HIVE QUEEN v111426zf`** (`BHHS FTC 149 / Default Project / FTC 26-27`) — saved cleanly after 100% gate + audit pass |
| Never touch | **`HIVE QUEEN v111326`** (clean baseline), **`docs/04_OPUS_FUSION360_REMEDIATION_SPEC.md`**, `FtcRobotController/`, `build.gradle` |
| Already printed baseline | **v111426n = git `6e47eb2`** (`cad/reprint/reprint_diff.json` diffs against `6e47eb2`: 21 unchanged, 28 changed, 7 new = 35 total) |
| Repo & branch | `C:/Users/danu0/Downloads/26-27-BIOBUZZ`, branch `master` (HEAD `831be6a`; `zc/zd/ze/zf` changes are in the working tree — do not commit/push unless asked) |
| Mass & CG (`cad/out/v12_mass_cg.json`) | **12.44 kg (27.4 lb)**, CG **`[-10.7, +0.6, 134.1] mm`**, 42.7% / 57.3% front/rear, 0.99 g tip (`44.8°` backward) |
| Envelopes (`cad/out/v12_gate_report.json`) | Stowed (R102, hood `24°`): **`444.0 × 447.63 × 447.8 mm`** (note: `Z_min = -6.32 mm` is the untight NURBS AABB of odometry pod side plate `Side:1:2/Body1`; true physical floor contact is `Z = -0.15 mm` → true stowed height **`441.6 mm`**, `15.6 mm` under `457.2 mm`); Expanded (R105, intake `Z_high = 116.5`, hood `80°`): **`470.62 × 447.63 × 530.9 mm`** (`<< 609.6 × 457.0 × 736.6 mm`) |
| Geometry & audits | `1,812` bodies · **0** unfiltered B-Rep overlaps · `183/183` single-lump custom bodies · **7/7** full-travel mechanism sweeps `0` collisions · **7/7** exact belts (`0.000 mm`) · `fastening_audit`: 67 checked, **0 unfastened**, 15 pivoting · `cots_mount_audit`: **0 COTS without paths** · **60/60** 3MFs pass `print_audit.py` |
| Laser-cut acrylic (ready to order) | `cad/LASER/FTC149_laser_cut_acrylic_plates.zip` (8 files: 5 DXFs = 9 parts in 1/4 in cast acrylic, 0 sharp inside corners, `ORDER_SHEET.md`, `CUT_SPEC_technical.md`, `149_laser_plates_preview.png`) |
| BOM (`cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.xlsx`) | **`$2,730.72`** across **137 rows** · **0 unpriced `To Order` rows** · **0 uncovered CAD bodies** · Motors: `4× 312 RPM` (stock), `2× 1620 RPM` (`5203-2402-0003`, M5/M6), `2× 1150 RPM` (`5203-2402-0005`, M7/M8, 1 stock + 1 order) |
| `TeamCode` verification | `HiveQueenLogicSelfTest`: **273 passed, 0 failed** · Full Android Gradle `:TeamCode:compileDebugJavaWithJavac`: **BUILD SUCCESSFUL** (0 errors) |
| Build guide & reprint visual | `docs/08_BUILD_GUIDE.md` · `cad/out/reprint_v111426zf/_REPRINT_SHEET.png` |

---

## 2. Summary of What `v111426zf` Fixed (Your Primary Verification Targets)

Every change below was introduced in `v111426zf` and **must be independently verified**:

1. **M5 / M6 / M7 / M8 split-clamp pinch bolts & flywheel saddle deck bolts (`build_bom_v12.py`, `build_guide_v12.py`):**
   - Upgraded all 8 pinch bolts across the `20.0 mm` split ears from `M4×16` (9 mm too short!) to **`M4×30` (`2800-0004-0030`) + 2× M4 washers + M4 nylock** (`26.6 mm` stack, `3.4 mm` protrusion). Build guide specifies bolt head on `-X` (rear) side of M7 for unobstructed 3 mm hex-driver clearance.
   - Upgraded the 5 through-deck M5/M6 flywheel saddle bolts from `M4×20` (`20.6 mm` stack) to **`M4×25` (`2800-0004-0025`)**.
2. **Intake hard-stop stackups (`build_bom_v12.py`, `bom_prices_v126.json`, `build_guide_v12.py`):**
   - **Right lower stop `(164, 104)`:** added **`2808-0004-0020`** (M4×20 SS threaded rod, `$1.39/2pk`) to couple in-stock `1516-4008-0430` + `1516-4008-0320` end-to-end (`10 mm` engagement each side + blue Loctite; note goBILDA 72 mm & 80 mm single-piece standoffs are sold out).
   - **Left upper stop `(140, 136)`:** split `2× M4×16` into `1× M4×16` (front + nylock) + `1× M4×20` (rear, `9.6 mm` into `1516-4008-0240`).
   - **Right stop plate `(140, 136)` & `(172, 136)`:** replaced `2× M4×60` (only `4.0 mm` past the `56.0 mm` upright+boss stack!) with **`2× M4×75` (`2800-0004-0075`, `$3.59/10pk`)** — rear threads `19.0 mm` into `1516-4008-0240`; front uses **`1502-0006-0100`** (`10 mm` external head spacer, `$2.29/4pk`) outside the right upright web so bolt protrusion inboard is `9.0 mm` (`5.0 mm` nylock + `4.0 mm` thread, `7.0 mm` clear of the right intake arm) with **zero reprint** of the already-printed right stop plate.
3. **Shooter spring fixed-pin outboard keeper (`build_bom_v12.py`, `bom_prices_v126.json`, `build_guide_v12.py`):**
   - Replaced outboard `M4×10 BH` (collided by `2.05 mm` with inboard `M4×12 BH` inside `1501-0006-0120`) with **`M4×6 BH` (`2802-0004-0006`, `$2.99/25pk`)** + M4 washer (`4.85 + 5.20 = 10.05 < 12.0 mm`, `1.95 mm` internal margin).
4. **`gecko1_spring_fixed_pin` CAD + BOM fix (`run_full_robot_upgrade.py`, `build_bom_v12.py`):**
   - Deepened blind M3 insert hole in `sprung_magazine_shroud_right` from `5.5 mm` (`-61..-55.5`) to **`8.0 mm`** (`-61..-53`, still `2.0 mm` solid wall before the `-51.0` ball corridor) so the `5.7 mm` Ruthex M3 insert seats flush with `2.3 mm` melt clearance and `M3×25` + washer + `18 mm` spacer never bottoms out (`6.5 mm` engagement, `1.5 mm` bottom margin).
   - Updated CAD pin & spring hook to `6 mm OD × 18 mm` (`Y = -79..-61`) and added real in-stock goBILDA **`1502-0006-0180`** (`$2.84/4pk`) to the BOM.
   - Fixed SKU lookup mismatches on `9271K series` (torsion spring) and `98381A series` (dowel pins) so **0 `To Order` rows are unpriced**.
5. **Hood REX bore clearance (`run_full_robot_upgrade.py`):**
   - Widened `variable_pitch_exit_hood_full` REX bore from `+0.04 mm` press-fit to **`7.174 mm` across flats × `8.160 mm` corners (`+0.16 mm` diametral slip-fit)** so PETG-CF won't split the 7.5 mm hinge boss on the steel REX stub.
6. **`TeamCode` ballistic safety & INIT→START flow (`ShotTable.java`, `Shooter.java`, `HiveQueenRobot.java`, `HiveQueenHardwareTest.java`):**
   - Lowered `POLLEN_HOOD_DEG` from `79.0°` to **`78.0°`** (`{78.0, 78.0, 78.0, 78.0, 77.5}`) and updated `POLLEN_RPM` to **`{1125, 1215, 1295, 1380, 1450}`** so even `+1.0°` S6 servo slop keeps **`13.6–14.0 mm`** hood-tip margin (was `1.3 mm` / fly-over miss at `79.0°`).
   - Added `Shooter.applyActiveStartPositions()` so loop-1 active match start pitches S6 straight to the shooting angle instead of briefly commanding `HOOD_STOW_POS` (`24°`) after Autonomous.
   - Updated `HiveQueenHardwareTest` servo limits display to `HOOD_SERVO_MIN_POS..HOOD_SERVO_MAX_POS` (`24–80°`) and cleaned stale `1150/1050 RPM` comments.

---

## 3. Specific Adversarial Checks You MUST Run (Try to Break `v111426zf`!)

Do not rubber-stamp `v111426zf`. Actively probe these **7 high-value areas** — several of these have **NOT** been audited yet:

1. **Right intake stop-plate external `1502-0006-0100` spacer + `M4×75` head clearance at `(172, -180..-194, 136)`:**
   - The `10 mm` external head spacer sits at `Y = -190..-180` plus a `4 mm` M4 SHCS head at `Y = -194` (total `X = 172, Y = -194..-180, Z = 136`).
   - **Check in live Fusion CAD:** does `(172, -194..-180, 136)` clear the **front-right 96 mm mecanum wheel** (`X = 168`, `Z_max = 96 mm`, `Y = -218.6..-180`), the **right funnel wing**, the **1120 rail**, and the **G407 blocker sweep**, AND stay well inside R102 width (`Y_min = -218.63 mm`)?
   - Also check the **rear bolt `(140, 136)`** with `M4×75`: does `19.0 mm` engagement inside goBILDA `1516-4008-0240` (`24 mm` standoff) fit inside its actual internal thread depth, or is `1516-4008-0240` only tapped ~12–15 mm from each end?! *(**CHECK THIS ON GOBILDA'S `1516-4008-0240` DRAWING/SPECS!** If `1516-4008-0240` is through-tapped M4 all the way through its 24 mm length, `19 mm` fits easily; if it's blind-tapped only 12 mm per end, `19 mm` will bottom out and you'll need a `1502-0006-0100` spacer under BOTH right stop-plate bolt heads — `75 - 10 - 56 = 9.0 mm` into `1516-4008-0240` — and you already get 4 spacers in the 4-pack!)*
2. **`1522-0010-0120` (8 mm ID spacer) over `1516-4008-0320` (8 mm REX standoff) AND `1502-0006-0180` (4 mm ID spacer) on `M3×25`:**
   - Verify on goBILDA's specs that `1522-0010-0120` (8 mm round ID) actually slides freely over `1516` 8 mm REX standoffs (8.00 mm OD across corners).
   - Verify on `gecko1_spring_fixed_pin`: `1502-0006-0180` has `4.0 mm` ID × `6.0 mm` OD on an `M3×25` screw (`3.0 mm` OD, SHCS head `5.5 mm` OD). With an **M3 flat washer (`7.0 mm` OD)** under the SHCS head, does the washer cleanly retain the `6.0 mm` OD spacer AND prevent the extension-spring hook from slipping off? Check that `7.0 mm` OD washer clears everything at `(145.4, -79.5, 81.6)`!
3. **Electrical, Wiring, & I2C Bus Address Conflict Audit (`docs/06_WIRING_PLAN.md`, `RobotHardware.java`, BOM Section 6):**
   - **THIS HAS NOT BEEN AUDITED IN `zd/ze/zf`!**
   - Check EVERY I2C device on the robot:
     - `goBILDA Pinpoint v2` (`0x31`)
     - `DFRobot HuskyLens` (`0x32`)
     - `2× REV Color Sensor V3` (`REV-31-1557`, fixed I2C address `0x52` — **CANNOT share an I2C bus!**)
     - `2× REV 2m Distance Sensor` (`REV-31-1505`, VL53L0X fixed default I2C address `0x29` — **CANNOT share an I2C bus!**)
   - Count total I2C buses available on Control Hub (4 buses: `0, 1, 2, 3`, note Bus 0 is internal IMU) + Expansion Hub (4 buses: `0, 1, 2, 3`) = **7 external I2C buses** for **6 I2C devices**. Verify `docs/06_WIRING_PLAN.md` assigns every duplicate-address sensor to a DIFFERENT bus AND that all cable lengths in BOM Section 6 (30/50/100 cm JST-PH, 300/600 mm encoder, 300/600/900 mm servo, 300 mm bullet extensions, 50 cm XT30) actually reach from the assigned hub!
   - Also check **motor power & encoder polarity/ports**, **3125 Servo Power Injector wiring** (3 servos S1/S3/S6 on 6 V), and **REV Control Hub / Expansion Hub mounting & USB/RS485/XT30 connector clearance** inside the robot!
4. **Printed HTD Pulleys (`cad/3MF/v12/pulleys/` & `cad/pulleys/`) Audit:**
   - Inspect all 4 printable pulley `.3mf` files (`htd3m_32t_6mm_rex8.3mf`, `htd3m_33t_6mm_rex8.3mf`, `htd5m_20t_9mm_rex8.3mf`, `htd5m_32t_9mm_rex8.3mf`):
     - Do they match the exact belt ledger tooth counts, widths (`8.5 mm` for 3M, `12.0 mm` for 5M), REX bore tolerances, and M3 captive-nut + M3×4 grub screw dimensions?
     - Are the total pulley quantities in `docs/08_BUILD_GUIDE.md` & BOM (`2 + 4 + 6 + 1 = 13` printed + `1` COTS goBILDA `3417-4008-0016` = 14 pulleys across 7 belts) 100% exact?
5. **Shooter Ballistics `D = 1.50 m` Window & NECTAR Scatter Reality Check (`ShotTable.java`, `RobotConstants.java`):**
   - Look closely at `v111426zf`'s `ShotTable.java`: `SHOT_RELIABLE_MAX_D_MM = 1500.0`, yet in our strict 18-corner scatter test (`e = 0.45..0.65`, `mu = 0.15..0.28`, `D_ball ± 1 mm`), at `D = 1.50 m`, POLLEN passed `15/18` and NECTAR passed `12/18` (whereas `D = 0.75–1.00 m` was `18/18` for both, and `D = 1.25 m` was `18/18` POLLEN / `15/18` NECTAR).
   - Check WHY the 3–6 corners failed at `D = 1.25–1.50 m` (is it simply high-restitution `e = 0.65` overshooting the upper lip or low-restitution `e = 0.45` clipping the lower lip, and can a better RPM/angle at `1.25–1.50 m` push NECTAR to `18/18`, OR should `SHOT_WARN_MAX_D_MM` warn drivers beyond `1.25–1.35 m` while still shooting out to `1.50 m`?).
6. **FTC BIOBUZZ Competition Manual Rules Cross-Check:**
   - Verify compliance against `docs/05_COMPETITION_READINESS_CHECKLIST.md` (and `TeamCode`): R102 (18" cube, 3 preloads in mag + 1 on tiles), R103.B (INIT servo pre-position), R105 (expansion limits), R203 (power-off ball removal), R401–R403 (red & blue `149` signs ≥ 2.5 in? Check exact numeral height `57.5 mm = 2.26 in` vs R402 rule requirement!! *(**CHECK R402 NUMERAL HEIGHT RIGHT NOW!**)*), R501–R505 (hub/battery protection), R603.B (guarded main power switch), G403/G404 (motionless transition), G407 (4-ball limit), G408 (opponent NECTAR), G409 (deck shed shields).
7. **Final Assembly Order & Tolerance Trap Walk-Through (`docs/08_BUILD_GUIDE.md` + `cad/out/reprint_v111426zf/_REPRINT_SHEET.png`):**
   - Walk through all 10 assembly steps in `docs/08_BUILD_GUIDE.md` and verify there are **zero hidden build-order traps** (e.g., installing a bolt whose nut is blocked by an earlier subassembly, or an acrylic plate hole that contradicts `cad/LASER/CUT_SPEC.md` / `ORDER_SHEET.md`).
   - Verify every single `To Order` SKU in `cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.xlsx` has no glaring stock/quantity/pack-size mistake (e.g., check `2800-0004-0010` which had an old note `"OUT OF STOCK on 2026-11-16"`, check total `M4 washer` count vs actual acrylic + pinch-bolt + sign-rail usage).

---

## 4. Toolchain & Exact Commands

- **Fusion 360 live bridge:** `http://127.0.0.1:18149` (`/status`, `/exec`, `/screenshot`).
  - Run probe: `python cad/fusion_cli.py run-file cad/tmp/<probe>.py --timeout 180` (use `adsk.doEvents()`, never `app.doEvents()`; dismiss cloud modals with ESC `0x1B` only).
- **Only if you prove a real CAD failure (bump `TARGET_NAME` in `cad/finalize_v12.py` to `HIVE QUEEN v111426zg`):**
  - Full pipeline (~12 min): `bash cad/build_pipeline.sh full`
  - Reprint diff & sheet:
    ```bash
    uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy python cad/reprint/reprint_diff.py > cad/reprint/reprint_diff.json
    REPRINT_VER=v111426zg uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy --with pyvista --with pillow python cad/reprint/reprint_render.py
    ```
- **Pure-Java offline logic self-test:**
  ```bash
  M=TeamCode/src/main/java/org/firstinspires/ftc/teamcode/hivequeen
  javac --release 17 -d TeamCode/build/hq-selftest $M/RobotConstants.java $M/game/*.java \
      $M/util/MathUtil.java $M/util/Pose.java $M/util/EdgeDetector.java \
      $M/subsystems/ShotTable.java $M/subsystems/HeadingLock.java $M/subsystems/TargetObservation.java \
      TeamCode/src/test/java/org/firstinspires/ftc/teamcode/hivequeen/HiveQueenLogicSelfTest.java \
  && java -cp TeamCode/build/hq-selftest org.firstinspires.ftc.teamcode.hivequeen.HiveQueenLogicSelfTest
  ```
- **Full Android Gradle compile (uses Android Studio JBR + cached Gradle 9.1.0):**
  ```bash
  JAVA_HOME="C:/Program Files/Android/Android Studio/jbr"
  export JAVA_HOME
  GRADLE_BIN=$(find "$USERPROFILE/.gradle/wrapper/dists" -name "gradle" | grep "/bin/gradle$" | head -1)
  "$GRADLE_BIN" :TeamCode:compileDebugJavaWithJavac --offline --no-daemon
  ```

---

## 5. What to Deliver (Final Manufacturing Release Sign-Off)

1. **Verdict on all 7 Adversarial Checks** (explicit PASS / FIXED with live-CAD, vendor-spec, wiring, rule, or physics numbers — especially `1516-4008-0240` thread depth & `(172, -194, 136)` external spacer clearance, I2C bus assignments, R402 sign numeral height, printed pulleys, and `D = 1.25–1.50 m` scatter!).
2. **Final Release Status:** either clean **GO on `HIVE QUEEN v111426zf`** with zero CAD changes, or (only if a real failure was proven) full verified **`HIVE QUEEN v111426zg`** with all 12 gates, audits, laser zip, 60/60 print, reprint sheet, BOM, and Gradle + 273/273 self-test passing.
3. **Confirmed Order & Print Manifest** (laser zip path, exact BOM total & row count, exact must-print count vs `6e47eb2`, and saved Fusion document name).
