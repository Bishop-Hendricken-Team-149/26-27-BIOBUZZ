# HIVE-QUEEN (FTC 149) — Final Red-Team Sign-Off Hand-Off (`HIVE QUEEN v111426ze`)

**Your job:** perform the **final, adversarial, independent sign-off** of **`HIVE QUEEN v111426ze`** before the team submits the laser-cut acrylic order, places the goBILDA hardware/motor order, and prints the final 25 parts.

> **Stop-if-clean rule:** Three focused review passes have already run (`v111426zc` full CAD/acrylic/BOM review → `v111426zd` stowable 159 mm hood + 67.5 mm nip → `v111426ze` 1620 RPM shooter upgrade + real Ø36.4 mm cylindrical motor clamps + anchored spring/hard-stop pins + PETG-CF ribbed hood + R102 hood stow). **Do NOT make cosmetic changes or churn printed parts.** Only modify CAD/code/BOM if you prove a **real mechanical, buildability, print, electrical, rule, or ballistic failure** from live Fusion geometry, COTS manufacturer specs, or physics. If everything genuinely passes, sign off cleanly on `HIVE QUEEN v111426ze` without bumping the version.

---

## 1. Current Verified State (`HIVE QUEEN v111426ze`)

| Item | Verified Value |
|---|---|
| Saved Fusion 360 master | **`HIVE QUEEN v111426ze`** (`BHHS FTC 149 / Default Project / FTC 26-27`) — all 12 gates + audits pass |
| Never touch | **`HIVE QUEEN v111326`** (clean baseline), **`docs/04_OPUS_FUSION360_REMEDIATION_SPEC.md`**, `FtcRobotController/`, `build.gradle` |
| Already printed baseline | **v111426n = git `6e47eb2`** (`cad/reprint/reprint_diff.json` diffs against `6e47eb2`) |
| Repo & branch | `C:/Users/danu0/Downloads/26-27-BIOBUZZ`, branch `master` (HEAD `831be6a`; `zc/zd/ze` changes are in the working tree — do not commit/push unless asked) |
| Mass & CG (`cad/out/v12_mass_cg.json`) | **12.44 kg (27.4 lb)**, CG **`[-10.7, +0.7, 134.1] mm`**, 42.7% / 57.3% front/rear, 0.99 g tip (`44.8°` backward) |
| Envelopes (`cad/out/v12_gate_report.json`) | Stowed (R102, hood `24°`): **`444.0 × 447.63 × 447.8 mm`** (`≤ 457.2 mm`); Expanded (R105, intake `Z_high = 116.5`, hood `80°`): **`470.62 × 447.63 × 530.9 mm`** (`<< 609.6 × 457.0 × 736.6 mm`) |
| Geometry & audits | `1,812` bodies · **0** unfiltered B-Rep overlaps · `183/183` single-lump custom bodies · **7/7** full-travel mechanism sweeps `0` collisions · **7/7** exact belts (`0.000 mm`) · `fastening_audit`: 67 checked, **0 unfastened**, 15 pivoting · `cots_mount_audit`: **0 COTS without paths** · **60/60** 3MFs pass `print_audit.py` |
| Laser-cut acrylic (not cut yet) | `cad/LASER/FTC149_laser_cut_acrylic_plates.zip` (8 files: 5 DXFs = 9 parts, 1/4 in cast acrylic, 0 sharp inside corners, `ORDER_SHEET.md`, `149_laser_plates_preview.png`) |
| BOM (`cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.xlsx`) | **`$2,696.43`** across **130 rows** (0 uncovered); motors: `4× 312 RPM` (stock), `2× 1620 RPM` (`5203-2402-0003`, M5/M6), `2× 1150 RPM` (`5203-2402-0005`, M7/M8, 1 stock + 1 order) |
| `TeamCode` self-test | `HiveQueenLogicSelfTest`: **273 passed, 0 failed** (pure-Java offline test; see §3 item 7 about full Android Gradle build) |

---

## 2. Summary of What `v111426ze` Changed (Your Primary Audit Targets)

Every change below was introduced in `v111426ze` and **has not yet been audited by a fresh set of eyes**:

1. **Shooter motors upgraded M5/M6 → `5203-2402-0003` (1620 RPM, 3.7:1, 103.8 PPR, `$54.99`):**
   - `1150 RPM` (`1050 RPM` cap) failed NECTAR at every distance (`48.7"` apex vs `53.50"` lip) once oblique hood bounce loss and downward Magnus lift were modeled.
   - `ShotTable.java` now uses steep near-vertical trajectories (`79.0°` POLLEN, `80.0°` NECTAR → `72–73°` launch, `55–69°` drop-in entry, `91–93%` speed retention, `11–33%` RPM headroom across `D = 0.75–1.50 m`).
2. **Real `Ø36.4 mm` cylindrical split-clamp collars on M5, M6, M7, and M8:**
   - Replaced bogus square side-screw sleeves (real goBILDA 5203 motors have **no** side M4 holes — the CAD 312 RPM model's radial holes are factory case screws, and 1-stage 1150/1620 RPM gearboxes are only `32.7 mm` long).
   - Affected parts: `turret_flywheel_motor_saddle_left_m5`, `turret_flywheel_motor_saddle_right_m6`, `m7_intake_motor_clamp_saddle_left`, `magazine_outboard_double_shear_plate_right` (`10..31 mm` from gearbox face, `2× M4×16 + nylock` pinch bolts per collar).
   - `cad/cots_mount_audit.py` and `cad/fastening_audit.py` were updated to verify the coaxial `Ø36.4 mm` bore + pinch bolts.
3. **All 4 previously floating pin families anchored with COTS standoffs / bosses:**
   - **Shooter spring fixed pins (`(-76.0, 300.0)`):** explicit `Ø4.5 mm` M4 holes added to both uncut laser-cut acrylic side plates + goBILDA `1501-0006-0120` (6×12 mm M4 standoff) bolted inboard with `M4×12 BH + washer` and outboard with `M4×10 BH + washer` spring-hook keeper.
   - **Gecko-1 spring fixed pin (`Y = -61..-78.5`):** `6 mm` outboard boss + blind M3 heat-set insert added to `sprung_magazine_shroud_right` (already must-print) for `M3×25` + 5 mm spacer.
   - **Intake hard stops:** relocated to real goBILDA upright M4 holes `(164.0, 104.0)` (lower: `1516-4008-0320` left, `1516-4008-0430` + `-0320` right, sleeved with `1522-0010-0120` 10 mm OD spacers, keeping `INTAKE_SHAFT_Z_LOW = 76.5 mm` unchanged) and `(140.0, 136.0)` (upper: `1516-4008-0240` on extended stop-plate bolt, `INTAKE_SHAFT_Z_HIGH = 116.5 mm`).
4. **Twin rear-ribbed PETG-CF hood (`variable_pitch_exit_hood_full`):**
   - Added twin `4.5 × 6.0 mm` rear stiffening ribs along `|Y| = 49.5–54.0 mm` (`HOOD_RIB_H = 6.0`), changed material to **Bambu PETG-CF** (`Z_max = 441.5 mm` at `24°` stow; robot `size_Z = 447.8 mm`).
5. **R102 hood stow in `TeamCode`:**
   - Added `HOOD_STOW_DEG = 24.0` / `HOOD_STOW_POS` to `RobotConstants.java`, widened `ServoLimits.hood()` to `24–80°`, and updated `Shooter.applyStartPositions()` to command `HOOD_STOW_POS` in INIT.

---

## 3. Specific Red-Team Checks You MUST Verify (High-Value Failure Modes!)

Do not rubber-stamp `v111426ze`. Actively try to break these **8 specific areas** in live Fusion CAD, meshes, BOM, and `TeamCode`:

1. **M5 / M6 / M7 / M8 cylindrical split-clamp collar buildability, hex-key access & printability:**
   - Check **M4×16 pinch-bolt + nylock installation and hex-key clearance** on all 4 split-clamp collars in live Fusion CAD (`m5` saddle, `m6` saddle, `m7` saddle, `m8` outboard shear plate):
     - Does the pinch-bolt head or nylock nut on **M8** (`Z = 93.5`, bottom ears `Z = 88..101`, `Y = -111..-91`) collide with the **1120 rail, M8 saddle, gecko belts, or drive motor**, and can you actually get a 3 mm hex driver + 7 mm wrench onto the M4×16 + nylock?
     - Does the pinch-bolt head or nut on **M5 / M6 / M7** (`Z = mc[1] + 27.5`, top ears) clear adjacent pulleys, belts, side plates, and the S6 cradle, and is **`M4×16` the right screw length** for `20 mm` wide split ears (`X = mc[0] - 10 .. +10`)?! *(**RED FLAG — CHECK THIS IMMEDIATELY!!** Ear thickness is `20.0 mm` outer-to-outer minus `2.4 mm` split = `17.6 mm` solid + `2.4 mm` gap = **`20.0 mm` span**! An **`M4×16` screw is ONLY 16 mm long and WILL NOT EVEN REACH A NYLOCK NUT ACROSS 20 mm EARS!!** Verify exact ear width in `cad/run_full_robot_upgrade.py` and fix screw length to `M4×25` + nylock or add counterbores/hex pockets if needed!)*
   - Check **3D-print layer orientation & hoop strength** of all 4 split-clamp collars: if printed flat on Z (motor axis = Y), the split ears and collar ring print in the XZ plane with **continuous horizontal perimeters wrapping around the Ø36.4 mm bore** (strongest possible orientation!) — verify whether any overhang needs support or hits thin walls (`< 2 mm`) around the M4 holes.
2. **Right intake lower hard-stop standoff stackup (`1516-4008-0430` + `1516-4008-0320` at `(164, 104)`):**
   - Look closely at how the right side spans from the outer upright web (`Y = -177.5`) across the open channel interior (`-177.5 .. -134.5`) to the intake arm (`Y = -102.5`):
     - Does the BOM actually include the **M4 stud / set screw** needed to join `1516-4008-0430` (female-female) and `1516-4008-0320` (female-female) together?! *(**RED FLAG — CHECK THIS!!** Two female-threaded goBILDA 1516 standoffs cannot join without a threaded M4 stud/coupler or a long M4 screw, and `43 + 32 = 75 mm` puts the joint right inside the channel wall at `Y = -134.5`! Verify exact Y coordinates of the mirrored right upright webs in live CAD and make sure the BOM + Build Guide list every exact screw/stud needed!)*
   - Also check **left upper hard stop (`140, 136`)**: the stop plate is `6 mm` thick + upright web `2.5 mm` = `8.5 mm` stack before threading into `1516-4008-0240`. Verify `M4×16` vs `M4×20` engagement depth (minimum `6 mm` thread engagement) on **both** left (`M4×16/20`) and right (`M4×60` through the printed bosses).
3. **`shooter_spring_fixed_pin` inboard & outboard hardware stackup (`(-76, 300)`):**
   - Verify exact thickness stack: `1501-0006-0120` is `12 mm` long with female M4 threads (`~5 mm` thread depth each end or through-tapped — verify on goBILDA's `1501-0006-0120` product page!).
   - With `6.35 mm` acrylic + `0.8 mm` M4 flat washer (`7.15 mm` stack), an **`M4×12 BH`** protrudes `4.85 mm` into the `12 mm` standoff, and the outboard **`M4×10 BH`** + `0.8 mm` washer protrudes `9.2 mm` — **`4.85 + 9.2 = 14.05 mm > 12.0 mm`! THEY WILL COLLIDE INSIDE A THROUGH-TAPPED 12 mm STANDOFF!!** *(**RED FLAG — VERIFY THIS!!** Use **`M4×8 BH`** or **`M4×6 BH`** outboard, or check thread depth of `1501-0006-0120` so the two screws never bottom against each other AND the outboard button-head + washer still clears the right shooter belt at `Y = -75.2`!! Wait: `61.35 + 12.0 = 73.35 mm`, leaving only **`1.85 mm`** to the right belt at `75.2 mm`! An M4 button head is `2.2 mm` tall + `0.8 mm` washer = **`3.0 mm` → `76.35 mm` COLLIDES WITH THE RIGHT BELT BY `1.15 mm`!!** Check this live right now!!)*
4. **`gecko1_spring_fixed_pin` BOM & assembly completeness:**
   - Look at `cad/build_bom_v12.py`: `gecko1_spring_fixed_pin` is listed as `"5 mm OD x 17.5 mm spacer on M3x25"` inside a McMaster dowel row (`98381A`, unpriced) instead of a real priced spacer SKU (or printed PETG-CF sleeve / COTS M3 standoff), and verify `M3×25` engagement: `17.5 mm` spacer + `5.5 mm` blind M3 insert boss = `23.0 mm` (so `M3×25` bottoms out by `2 mm` into the ball corridor!!). Check exact boss depth in `run_full_robot_upgrade.py` (`-61.0` to `-55.5` = `5.5 mm` blind hole!) vs screw length (`M3×22` or `M3×20`!).
5. **POLLEN tip safety margin at `pe = 79.0°` (`ShotTable.java`):**
   - Look at our `v111426ze` ballistics printout: at `pe = 79.0°`, POLLEN's worst-case `tip_mgn` (`145.0 - s_hit` at `D_ball = 70.12 mm`) was **`6.9 mm`** (vs `14.2 mm` in Gate 12 — verify why Gate 12 reported `14.2 mm` while the physics script reported `6.9 mm`!).
   - With `±1°` S6 servo backlash/calibration error (`pe = 80.0°`), **does POLLEN miss the tip of the 159 mm hood completely**?! If `pe = 78.0°` or `78.5°` gives `> 13 mm` tip margin AND still achieves `18/18` scatter (just `+15 RPM`), strongly consider capping `POLLEN_HOOD_DEG` at `78.0–78.5°` so `1°` of servo slop can never cause a fly-over miss!
6. **Stowed hood (`24°`) with new `6 mm` rear ribs — printability & R102 margin:**
   - Inspect `cad/3MF/v12/variable_pitch_exit_hood_full.3mf` (volume `101.8 cm³`, bbox `72.3 × 108.8 × 150.0 mm`): verify optimal print orientation on a `256 mm` Bambu bed (side-on on `Y` cheek? flat on rear ribs?), overhang angles, support requirement, and `8 mm` REX bore tolerance (`8.1–8.2 mm` fit on REX shaft).
   - Verify Gate 3 `size_Z = 447.8 mm` (`9.4 mm` under `457.2 mm` R102): what exact part sets `Z_max` and `Z_min`? Confirm `Z_max - Z_min = 447.8 mm` is genuinely from the wheel bottom to the hood/turret top and has real margin even if S6 sags `1–2°` unpowered.
7. **`TeamCode` full compilation + OpMode INIT→START flow check:**
   - The previous pass ran only the pure-Java offline `HiveQueenLogicSelfTest` (`273/273` passed) because `./gradlew` failed (`ClassNotFoundException: GradleWrapperMain` — check whether Gradle is installed system-wide or in Android Studio, and verify **every** `.java` file in `hivequeen/` compiles cleanly against the FTC SDK if possible, or inspect every caller of `Shooter.applyStartPositions()`, `RobotConstants.HOOD_*`, and `ShotTable.*`!).
   - Specifically verify: when Auto or TeleOp transitions from `INIT` (hood stowed at `24°` via `applyStartPositions()`) to `START`, does `Shooter.update()` immediately command the hood up to `62–80°`, or does it stay stuck at `24°` until the first fire button press?! (If it stays at `24°` until fire, is that desirable or does it add servo slew delay on the first shot? Check `Shooter.java` + `HiveQueenTeleOp.java` + `HiveQueenAutoBase.java`!)
   - Check `FlywheelController.java` and `BurstPolicy.java` for any remaining `1150 RPM` / `1050 RPM` / `145.1 PPR` assumptions!
8. **Final BOM, Laser Zip, and Reprint Sheet sanity check:**
   - Verify every single `To Order` row in `cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.xlsx` has a real live SKU/pack/price (flag or price any unpriced rows that should be goBILDA/Amazon instead of McMaster).
   - Verify `cad/LASER/FTC149_laser_cut_acrylic_plates.zip` contents match `cad/LASER/*.dxf` timestamps and `ORDER_SHEET.md` hole counts, and visually inspect the new `m7`, `m8`, `m5`, `m6`, and `hood` `.png` renders in `cad/out/reprint_v111426ze/`.

---

## 4. Toolchain & Exact Commands

- **Fusion 360 live bridge:** `http://127.0.0.1:18149` (`/status`, `/exec`, `/screenshot`).
  - Run probe: `python cad/fusion_cli.py run-file cad/tmp/<probe>.py --timeout 180` (use `adsk.doEvents()`, never `app.doEvents()`; dismiss cloud modals with ESC `0x1B` only).
- **If you need to modify CAD (bump `TARGET_NAME` in `cad/finalize_v12.py` to `HIVE QUEEN v111426zf`):**
  - Full pipeline (~13 min): `bash cad/build_pipeline.sh full`
  - Reprint diff & sheet:
    ```bash
    uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy python cad/reprint/reprint_diff.py > cad/reprint/reprint_diff.json
    REPRINT_VER=v111426zf uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy --with pyvista --with pillow python cad/reprint/reprint_render.py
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

---

## 5. What to Deliver (Final Go / No-Go Sign-Off)

1. **Verdict on all 8 Red-Team Checks** (explicit PASS / FIXED with exact live-CAD / hardware numbers — especially the M4×16 pinch-bolt length, `1501-0006-0120` belt clearance & double-ended screw collision, right intake lower stop stud, gecko1 M3×25 depth, and POLLEN `79.0°` tip margin!).
2. **Any fixes applied** (or explicit confirmation that `HIVE QUEEN v111426ze` needed zero CAD changes and is ready to manufacture as-is; if you bumped to `v111426zf`, include full 12-gate + audit + laser + 60/60 print + reprint sheet + BOM + `TeamCode` verification).
3. **Final Go-to-Order Checklist** (exact confirmed zip path for laser shop, exact must-print count & list vs `6e47eb2`, final BOM total, and final saved Fusion document name).
