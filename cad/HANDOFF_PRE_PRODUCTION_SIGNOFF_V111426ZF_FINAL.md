# HIVE-QUEEN (FTC 149) — Pre-Production Final Gate Review Hand-Off (`HIVE QUEEN v111426zf`, Post-Audit Rev 2)

**Your job:** conduct one **final, adversarial, pre-production gate review** of **`HIVE QUEEN v111426zf` (Rev 2)** immediately before the team:
1. Uploads `cad/LASER/FTC149_laser_cut_acrylic_plates.zip` to the laser cutter,
2. Places the goBILDA / REV / Amazon / McMaster hardware orders from `cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.xlsx`, and
3. Slices and prints the 35 changed/new parts (+ 13–14 PETG-CF HTD pulleys + red/blue `149` signs) on the Bambu AMS 2 Pro printers.

> **Strict Stop-If-Clean Rule:** Five full engineering passes have now run (`v111426zc` → `zd` → `ze` → `zf` → **`zf` Independent Adversarial Audit Rev 2**). **Do NOT make cosmetic edits, refactor clean files, or churn the 21 already-printed parts (`6e47eb2`).** Only bump CAD to `v111426zg` or modify files if you prove a **real, concrete failure** (collision, stripped/bottomed thread, unprintable geometry, DXF defect, out-of-stock/wrong-spec SKU, wiring/software bug, or BIOBUZZ rule violation) backed by live tool output, vendor specs, or code execution. If every check below passes, issue an unconditional **PRODUCTION GO**.

---

## 1. Current Verified State (`HIVE QUEEN v111426zf`, Rev 2)

| Item | Verified Value |
|---|---|
| Saved Fusion 360 master | **`HIVE QUEEN v111426zf`** (`BHHS FTC 149 / Default Project / FTC 26-27`) — zero CAD geometry changes needed in Rev 2 |
| Never touch | **`HIVE QUEEN v111326`** (clean baseline), **`docs/04_OPUS_FUSION360_REMEDIATION_SPEC.md`**, `FtcRobotController/`, `build.gradle` |
| Already-printed baseline | **v111426n = git `6e47eb2`** (`cad/reprint/reprint_diff.json`: **21 unchanged, 28 changed, 7 new = 35 custom parts to print**) |
| Repo & branch | `C:/Users/danu0/Downloads/26-27-BIOBUZZ`, branch `master` (HEAD `831be6a`; `zc/zd/ze/zf/rev2` edits are in the working tree — do not commit/push unless asked) |
| Mass & CG (`cad/out/v12_mass_cg.json`) | **12.44 kg (27.4 lb)**, CG **`[-10.7, +0.6, 134.1] mm`**, 42.7% / 57.3% front/rear, 0.99 g tip (`44.8°` backward) |
| Envelopes (`cad/out/v12_gate_report.json`) | Stowed (R102, hood `24°`): **`444.0 × 447.63 × 441.6 mm`** true floor contact (`15.6 mm` under `457.2 mm`; raw NURBS AABB `Z_min = -6.32 mm` on pod plate `Side:1:2/Body1`); Expanded (R105, intake `Z_high = 116.5`, hood `80°`): **`470.62 × 447.63 × 530.9 mm`** (`<< 609.6 × 457.0 × 736.6 mm`) |
| CAD & Print Audits | `1,812` bodies · **0** unfiltered B-Rep overlaps · `183/183` single-lump custom bodies · **7/7** full-travel mechanism sweeps `0` collisions · **7/7** exact belts (`0.000 mm`) · `fastening_audit`: 67 checked, **0 unfastened** · `cots_mount_audit`: **0 COTS without paths** · **`print_audit.py`: 61/61 `.3mf` PASS** (56 robot/sign `.3mf` + **5 verified HTD pulley `.3mf`**, incl. 16T backup) |
| Laser-Cut Acrylic Package | `cad/LASER/FTC149_laser_cut_acrylic_plates.zip` (**8 files**: 5 DXFs = 9 parts in 1/4 in cast acrylic, `ORDER_SHEET.md`, soapy-water-only `CUT_SPEC_technical.md`, `149_laser_plates_preview.png` labeled `v111426zf`) |
| BOM (`cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.xlsx`) | **`$2,723.13`** across **136 rows** (`83` `To Order` / `Partial`) · **0 unpriced `To Order` rows** · **0 uncovered CAD bodies** · **0 blocking OOS items** (with `htd5m_16t_9mm_rex8.3mf` ready while `3417-4008-0016` restocks) |
| `TeamCode` Verification | `HiveQueenLogicSelfTest`: **273 passed, 0 failed** · Full Android Gradle `:TeamCode:compileDebugJavaWithJavac`: **BUILD SUCCESSFUL** (0 errors) |
| Docs & Reprint Visual | `docs/08_BUILD_GUIDE.md` · `docs/06_WIRING_PLAN.md` · `docs/05_COMPETITION_READINESS_CHECKLIST.md` · `cad/out/reprint_v111426zf/_REPRINT_SHEET.png` |

---

## 2. What Rev 2 Just Caught & Fixed (Verify Cleanly)

Every fix below was proven from official goBILDA STEP files, live vendor stock checks, and 3D mesh queries—**verify none introduced a regression**:

1. **`1516-4008-0240 / -0320 / -0430` blind-tap fixes (`build_bom_v12.py`, `bom_prices_v126.json`, `build_guide_v12.py`):**
   - Official goBILDA STEP files proved all three `1516` REX standoffs are **blind-tapped only `9.0 mm` full thread (`10.5 mm` drill bottom)** from each end (whereas `1501-0006-0120` is through-tapped all `12.0 mm`, verified PASS).
   - **Right stop-plate rear `M4×75` (`140, 136`):** added a 2nd **`1502-0006-0100`** (`10 mm` spacer, already in the 4-pack, `qty = 2`) + `1× M4 washer` (`0.8 mm`) under the rear head → `75 - 10 - 0.8 - 56 = 8.2 mm` into `1516-4008-0240` (`0.8 mm` clear of tap runout; `6.4 mm` clear of M8, `36.5 mm` above mecanum wheel, `23.8 mm` inside R102).
   - **Left stop-plate rear `M4×20` (`140, 136`):** added `2× M4 washers` (`1.6 mm`) → `8.0 mm` into `1516-4008-0240`.
   - **Right lower hard-stop coupler `2808-0004-0020`:** documented trimming **`20 mm → 16 mm`** (`8.0 mm` per side into `-0430` & `-0320` + blue Loctite, zero gap).
   - **Left & right lower hard-stop upright `M4×12` bolts (`164, 104`):** added `2× M4 washers` each → `7.9 mm` into `-0320 / -0430`.
2. **Acrylic crazing hazard eliminated (`export_laser.py`, `CUT_SPEC.md`, `package_laser.py`, rebuilt `FTC149_laser_cut_acrylic_plates.zip`):**
   - Replaced `"cutting oil or water"` with `"soapy water only — NEVER petroleum cutting oil or solvent, which crazes and cracks cast acrylic"` across source + zip `CUT_SPEC_technical.md`, and updated preview text to `v111426zf`.
3. **Pulley grub screws + live OOS SKU fixes (`make_htd_pulleys.py`, `cad/pulleys/README.md`, `build_bom_v12.py`, `bom_prices_v126.json`, `bom_prices.py`, `build_guide_v12.py`):**
   - Upgraded pulley grub screws from `M3×4` (`AMZ-B012T9JTTW`, barely caught `r = 5.4..8.0 mm` captive nut) to live in-stock **`M3×6` 304 SS cup-point (`AMZ-B09NM4FPPT`, `$9.99/100pk`)** — engages 100% of captive nut (`r = 3.5..9.5 mm`) and stays below every tooth root including 16T (`r_root = 9.69 mm`).
   - Added verified PETG-CF backup **`cad/3MF/v12/pulleys/htd5m_16t_9mm_rex8.3mf`** (`PASS`, watertight, single body, `flange_od = 28.72 mm`, `1.69 mm` wall outside captive nut) because COTS **`3417-4008-0016` is live SOLD OUT** at both goBILDA & ServoCity (and dual-belt `3424-4008-0016` is `21.75 mm` wide vs `20.65 mm` lane gap). Fixed typo `3412-0008-0016` → `3417-4008-0016`.
   - Replaced live-OOS goBILDA **`2800-0004-0010` (`M4×10 SHCS`)** with consolidated live in-stock **`2802-0004-0010` (`M4×10 BH`, `$3.39/25pk`)** at `$0` delta.
4. **BOM & wiring accuracy (`build_bom_v12.py`, `docs/06_WIRING_PLAN.md`):**
   - Updated `M4 washer` CAD count `46 → 56` (still 3 packs = 75 washers, +34% spares); marked `M3×25` as `In Stock (Shared M3 Kit)` to eliminate the `$9.99` double-buy on `AMZ-B0FGV5FCBN`; fixed direct product URLs for `1516-4008-0240/-0320/-0430`; clarified `3100-0012-0020` battery `300 mm` XT30 lead + `REV-31-1387` switch cable reach (`420 mm`).

---

## 3. Fresh Pre-Production Checks You MUST Run (Untested Angles!)

Everything from the previous 7 checks is already verified. Focus your adversarial energy on these **6 remaining pre-production blind spots**:

1. **100% Vendor Cart & Stock Verification (REV, Amazon, McMaster-Carr, & remaining goBILDA SKUs):**
   - Rev 2 audited goBILDA hardware SKUs live, but **REV Robotics**, **Amazon**, and **McMaster-Carr** rows in `cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.csv` have **NOT** had a fresh live stock/price/pack-size check since `2026-11-16`!
   - Specifically verify EVERY `To Order` / `Partial - To Order` non-goBILDA row (`REV-31-*`, `AMZ-*`, `McMaster 9271K / 98381A / 9654K`, belts, bearings, HuskyLens, Ruthex M3/M4 inserts, TPU/PETG-CF filament, etc.) is **in stock**, **correct pack size**, **exact SKU match**, and **no broken/dead URLs**.
   - Also check `AMZ-B0FGV5FCBN` (1120-pc M3 kit): verify it actually includes enough `M3×8`, `M3×10`, `M3×12`, `M3×16`, `M3×20`, `M3×25`, M3 hex nuts, M3 nylocks, and M3 washers for our BOM quantities (note: does `AMZ-B0FGV5FCBN` even include **nylock** nuts, or only standard hex nuts?! **CHECK THIS!** If it only has regular M3 hex nuts and we need `M3 nylocks` on the REV hubs & HuskyLens, verify whether `M3 nylock` has its own BOM line!).
2. **Direct DXF Geometry & Shop-Readiness Audit on `cad/LASER/FTC149_laser_cut_acrylic_plates.zip`:**
   - Parse all 5 `.dxf` files **directly out of the `.zip`** using `ezdxf`:
     - Verify units (`mm`), exact outer bounding box, **every single loop is closed** (0 open polylines, 0 duplicate/overlapping cut lines that double-burn acrylic!), **0 sharp inside corners** (fillet radius `≥ 2.5 mm`), **minimum hole-to-edge and hole-to-hole ligament `≥ 4.0 mm`** (cast acrylic cracks below ~3–4 mm!), and **100% hole-count & diameter match** between the DXFs, `ORDER_SHEET.md`, and `CUT_SPEC_technical.md`.
     - Verify `149_laser_plates_preview.png` visually via `vision_analyze` to confirm clean labels, quantities (`1, 2, 2, 2, 2 = 9`), and no overlapping text.
3. **3D Printability, Orientation & Structural Sanity of the 35 Must-Print Parts + `htd5m_16t_9mm_rex8.3mf`:**
   - Check the **new `htd5m_16t_9mm_rex8.3mf` backup pulley** at `3240 RPM` (counter-wheel runs at `2×` motor speed = `2300–2900 RPM`!):
     - Is the `1.69 mm` PETG-CF radial wall outside the M3 captive nut pocket strong enough under HTD-5M belt tension + set-screw preload, or would `USE_CAPTIVE_NUT = False` (or slightly reducing `NUT_INNER_R`? Wait: `5.4 - 3.65 = 1.75 mm` inner wall vs `1.69 mm` outer wall is already well-balanced!) be better? Verify whether the M3×6 set screw tip clears the nut slot cleanly without interfering with belt teeth (`r = 3.5 + 6.0 = 9.50 mm` vs `r_root = 9.694 mm` → `0.194 mm` margin — check manufacturing tolerance on M3×6 screw length ±0.2 mm!! **WAIT: if an M3×6 screw is `6.2 mm` long, `3.5 + 6.2 = 9.70 mm` could graze the belt tooth root on the 16T pulley!** Check `M3×5` vs `M3×6` or `r_root` on 16T!).
   - Visually inspect `cad/out/reprint_v111426zf/_REPRINT_SHEET.png` via `vision_analyze` AND verify that all 7 newly added / heavily changed parts (`m5/m6/m7/m8` cylindrical clamps, `variable_pitch_exit_hood_full` ribs + REX boss, `sprung_magazine_shroud_right` 8 mm blind M3 boss, `j_chute_part1..4`) have clean flat print faces, no unsupported floating bosses, and safe wall thickness around every Ruthex M3 (`4.0 mm` hole) and M4 (`5.6 mm` hole) heat-set insert.
4. **Full `TeamCode` Pre-Competition Software & Rule Audit (`TeamCode/src/main/java/org/firstinspires/ftc/teamcode/hivequeen/`):**
   - Previous passes only compiled `TeamCode` and ran `HiveQueenLogicSelfTest` (273 unit tests). **Nobody has done a line-by-line pre-production audit of the actual OpModes & Subsystems!**
   - Read and audit ALL OpModes (`Tele.java` / `HiveQueenTeleOp.java`, `HiveQueenAuto*.java`, `HiveQueenHardwareTest.java`) and Subsystems (`HiveQueenRobot.java`, `Intake.java`, `Magazine.java`, `BallSensors.java`, `Vision.java`, `Drivetrain.java`, `PinpointOdometry.java`, `FlywheelController.java`):
     - **G403 / G404:** Does INIT twitch any motor or servo? Does AUTO→TELEOP transition stay motionless until START? Does AUTO stop all motors cleanly on end?
     - **R103.B & Hood Stow:** Does Auto INIT stow S6 at `24°` (`applyStartPositions()`), and does TeleOp START jump straight to shooting angle (`applyActiveStartPositions()`) without dipping to `24°`?
     - **G407 (4-ball limit) & G408 (opponent NECTAR reject):** Verify `lipGate` closes cleanly at 4 balls, `throatColor` inhibits `indexerGate` on opponent NECTAR, and eject reverses cleanly without locking up the state machine.
     - **Hardware config names & directions:** Cross-check EVERY string constant in `RobotConstants.java` against `docs/06_WIRING_PLAN.md`, and verify `FlywheelController.java` PPR (`103.8` for `5203-2402-0003` 1620 RPM? **CHECK THIS!** If `FlywheelController` still has `145.1 PPR` from the old 1150 RPM motor, measured RPM will be off by 40%!!), encoder fault fallback, and `PinpointOdometry` pod offsets vs CAD `v12_buildability_probe.json` (`OdomX` & `OdomY` coordinates!).
5. **Tool-Access & Assembly-Sequence Dry Run (`docs/08_BUILD_GUIDE.md`, Steps 1–10):**
   - Walk through Steps 1–10 checking wrench/driver access for every bolt installed *after* adjacent components (especially: M5/M6 saddle `M4×25` under-deck nylocks, M7/M8 `M4×30` split-clamp pinch bolts, M7/M8 `M4×10 BH` rail bolts next to drive motor cans, left/right REV hub plate tower bolts, S3 servo bracket before J-chute, right stop-plate `M4×75` bolts with `1502-0006-0100` external spacers).
   - Verify the **Step 10 commissioning checklist** matches actual motor specs (`1620 RPM` / `103.8 PPR`), servo angles (`24–80°`), and sensor I2C ports.
6. **Consumables, Tools & Competition Spares Sanity Check:**
   - Confirm the BOM covers real shop/competition essentials: Blue Loctite 242, soapy water + M4×0.7 tap for cast acrylic, Ruthex M3/M4 inserts + soldering tips, spare belts (check if any of the 7 belt sizes has `0` spares!), spare 3D-printed high-wear parts (hood, 16T/20T pulleys, intake spoked TPU wheels, indexer fingers), extra XT30/JST-PH/encoder cables, zip ties, 20 A ATM mini blade fuses for the goBILDA Nested Battery (`3100-0012-0020`).

---

## 4. Exact Verification Commands

- **Print audit (expect `61/61`):**
  ```bash
  uv run -q --with trimesh --with lxml --with networkx --with numpy python cad/print_audit.py
  ```
- **Pulley generator + verification (expect `5/5 PASS`):**
  ```bash
  uv run -q --with numpy --with trimesh --with manifold3d --with shapely --with lxml --with networkx --with scipy python cad/pulleys/make_htd_pulleys.py
  ```
- **Reprint diff vs `6e47eb2` (expect `21` same, `28` changed, `7` new):**
  ```bash
  uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy python cad/reprint/reprint_diff.py
  ```
- **BOM + Build Guide regeneration (only if modified):**
  ```bash
  uv run -q --with openpyxl python cad/build_bom_v12.py && python3 cad/build_guide_v12.py
  ```
- **Laser zip rebuild (only if modified):**
  ```bash
  uv run -q --with ezdxf --with matplotlib python cad/package_laser.py
  ```
- **Pure-Java logic self-test (expect `273 passed, 0 failed`):**
  ```bash
  M=TeamCode/src/main/java/org/firstinspires/ftc/teamcode/hivequeen
  mkdir -p TeamCode/build/hq-selftest
  javac --release 17 -d TeamCode/build/hq-selftest $M/RobotConstants.java $M/game/*.java \
      $M/util/MathUtil.java $M/util/Pose.java $M/util/EdgeDetector.java \
      $M/subsystems/ShotTable.java $M/subsystems/HeadingLock.java $M/subsystems/TargetObservation.java \
      TeamCode/src/test/java/org/firstinspires/ftc/teamcode/hivequeen/HiveQueenLogicSelfTest.java \
  && java -cp TeamCode/build/hq-selftest org.firstinspires.ftc.teamcode.hivequeen.HiveQueenLogicSelfTest
  ```
- **Full Android Gradle compile (expect `BUILD SUCCESSFUL`):**
  ```bash
  JAVA_HOME="C:/Program Files/Android/Android Studio/jbr"
  export JAVA_HOME
  GRADLE_BIN=$(find "$USERPROFILE/.gradle/wrapper/dists" -name "gradle" | grep "/bin/gradle$" | head -1)
  "$GRADLE_BIN" :TeamCode:compileDebugJavaWithJavac --offline --no-daemon
  ```
- **Fusion 360 live bridge** (only if Fusion is open and you prove a real CAD defect; `http://127.0.0.1:18149`):
  ```bash
  python cad/fusion_cli.py run-file cad/tmp/<probe>.py --timeout 180
  ```

---

## 5. Final Deliverable Expected From You

1. **Pass/Fixed verdict on all 6 Pre-Production Checks** with exact numbers, live vendor/SKU checks, DXF loop/ligament measurements, 16T pulley set-screw clearance math, and `TeamCode` PPR / Pinpoint offset / state-machine verification.
2. **Production Release Decision:** either an unconditional **PRODUCTION GO on `HIVE QUEEN v111426zf`** (ready to order laser plates, place vendor carts, and start printing), OR exact verified fixes applied + re-audited to 100% green.
3. **Final One-Page Action Sheet for Team 149:** exact upload file for laser shop, exact cart totals by vendor (goBILDA / REV / Amazon / McMaster), exact print queue counts by filament (PETG-CF / PETG / TPU / clear / AMS), and any shop-floor assembly notes (e.g., trim `2808-0004-0020` to `16 mm`, soapy-water-only tapping on cast acrylic).
