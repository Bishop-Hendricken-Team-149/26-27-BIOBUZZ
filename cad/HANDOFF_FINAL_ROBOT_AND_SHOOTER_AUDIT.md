# HIVE-QUEEN (FTC 149) — Final Full-Robot & Shooter Mechanism Audit Hand-Off

**Your job:** perform a final, independent, end-to-end engineering sign-off of the entire robot (**`HIVE QUEEN v111426zd`**) — CAD, fasteners, laser plates, 3D prints, wiring, BOM, and `TeamCode` — with **special deep-dive focus on the shooter mechanism and ballistics**. Verify from first principles and live CAD that the shooter actually launches **both POLLEN and NECTAR** reliably into the upward-angled BIOBUZZ HIVE CELL buckets along a **steep, mostly vertical trajectory**, with real velocity/energy margin and zero mechanical, print, or software traps.

> **Minimal-change / reprint discipline:** The team already printed every part from **CAD v111426n (git `6e47eb2`)**, and has **not yet laser-cut the 5 acrylic plates** (the order zip is ready to send once you sign off). Every printed part you modify beyond the existing reprint list costs a reprint. Before changing an unchanged printed part, ask whether the fix belongs in a part already on the must-print list, in the uncut laser-cut acrylic plates, in COTS hardware/pulleys/motors, or in `TeamCode`. Never "improve" things that already work.

---

## 1. Current State Snapshot

| Item | Value |
|---|---|
| Latest Fusion master model | **`HIVE QUEEN v111426zd`** (`BHHS FTC 149 / Default Project / FTC 26-27`) — **all 12 gates + all audits pass** |
| Never touch | **`HIVE QUEEN v111326`** (clean baseline) and **`docs/04_OPUS_FUSION360_REMEDIATION_SPEC.md`** |
| Last printed from | **v111426n = git `6e47eb2`** |
| Repo & branch | `C:/Users/danu0/Downloads/26-27-BIOBUZZ`, branch `master` (HEAD `831be6a`; `v111426zc` and `v111426zd` edits are in the working tree — do not commit/push unless asked) |
| Frame & mass | `+X` front, `+Y` left, `+Z` up (mm); **12.41 kg (27.4 lb)**, CG `[-11.3, +0.9, 134.3] mm` |
| Size envelopes | Stowed (R102): `444.0 × 447.6 × 446.2 mm` (`≤ 457.2 mm`); Expanded (R105): `464.8 × 447.6 × 530.9 mm` (`<< 609.6 × 457.0 × 736.6 mm`) |
| Turret plates | 5× **1/4 in (6.35 mm) cast acrylic, laser-cut** (`cad/LASER/FTC149_laser_cut_acrylic_plates.zip`, 8 files, 0 sharp inside corners) |
| BOM & prints | `cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.xlsx` (**$2,659.37**, 123 rows, 0 uncovered); **60/60** 3MFs pass `print_audit.py` |
| Prior review passes | `v111426zc` (full CAD/fastener/acrylic/BOM/docs review from `cad/HANDOFF_CAD_REVIEW.md`), `v111426zd` (shooter hood + 67.5 mm rest gap + spring preload from `cad/HANDOFF_SHOOTER_HOOD.md`) |

---

## 2. Hard Rules & Toolchain

1. **Governance:** `docs/03_AI_AGENT_FUSION360_AND_CAD_GUIDE.md` and `docs/04_OPUS_FUSION360_REMEDIATION_SPEC.md` apply. **Never edit `docs/04`**, `FtcRobotController/`, or `build.gradle`. `TeamCode` edits only under `TeamCode/src/main/java/org/firstinspires/ftc/teamcode/hivequeen/`.
2. **Next Fusion save name:** if you change CAD, bump `TARGET_NAME` in `cad/finalize_v12.py` to **`HIVE QUEEN v111426ze`** (`zf`, …). Only save through the verified pipeline (`cad/build_pipeline.sh`).
3. **Fusion 360 live bridge:** `HermesFusionBridge` serves `http://127.0.0.1:18149` (`/status`, `/exec`, `/screenshot`).
   - Probe command: `python cad/fusion_cli.py run-file cad/tmp/<probe>.py --timeout 285` (script sets `result = {...}`; `app`, `adsk`, `root` injected).
   - **Operational pitfalls:**
     - Always use `adsk.doEvents()`, never `app.doEvents()`.
     - Never run B-Rep booleans across the ~95 internal NURBS bodies of the odometry pods (skip `OR:`, `IR:`, `Balls:`, `Cage:`, `Shield:`, `M2.5`, `2800-`, `2812-`, `M(90`).
     - If `/status` stalls after opening a cloud doc, dismiss Fusion's modal `Qt683QWindowIcon` (`Fusion360`) dialog with **ESC (`0x1B`) only**.
     - Use occurrence `bRepBodies` proxies for `measureMinimumDistance`, and `isVisible` (not `isLightBulbOn`).
4. **Build & verification commands:**
   - Check only (~8–9 min): `bash cad/build_pipeline.sh check`
   - Full build + laser package + exports + BOM + guide + print audit + cloud save (~11–14 min): `bash cad/build_pipeline.sh full`
   - Reprint diff & sheet (against `6e47eb2`):
     ```bash
     uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy python cad/reprint/reprint_diff.py > cad/reprint/reprint_diff.json
     REPRINT_VER=v111426ze uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy --with pyvista --with pillow python cad/reprint/reprint_render.py
     ```
5. **Ground truth rule:** Every mechanical claim must be verified from **live Fusion CAD** or physics code, never trusted from comments or earlier docs. Any new BOM SKU price must come from a live vendor page with pack quantity.
6. **Available acrylic:** `1/8`, `1/4`, `3/8 in` cast acrylic only. Never put Loctite/solvents/CA glue on acrylic; use flat washers + nylocks on clearance holes (hand-tapped M4 only where blocked).

---

## 3. Priority #1 — Deep-Dive Shooter Mechanism & Vertical-Path Ballistics Audit

### Target & Game Constraints (verify against BIOBUZZ manual / `docs/01` / `ShotTable.java`)
- **Scoring elements:** hollow perforated polyethylene "Gopher ResisDent" balls (not perfectly spherical, ±1 mm tolerance):
  - **POLLEN:** Ø`71.12 mm` (2.80 in), `24.95 g`
  - **NECTAR:** Ø`91.95 mm` (3.62 in), `41.28 g`
- **Target bucket (upward-angled HIVE CELL):**
  - Tilted **60° upward**, lower mouth lip at **`z_lip = 53.50 in` (`1.359 m`)**, apex clearance **`z_apex ≈ 65.62 in` (`1.667 m`)**, mouth width **`20.0 in` (`508 mm`)**, located `19.27 in` (`0.489 m`) from the HIVE pivot line.
  - Because the bucket opens **upward**, the ball must travel a **mostly vertical, steep parabolic arc** (`~62°–75°+` launch elevation, descending steeply into the upward-angled mouth) rather than a flat horizontal shot, to minimize back-wall bounce-outs.

### Current Shooter Geometry (`HIVE QUEEN v111426zd`)
- **Front wheel:** goBILDA Rhino Ø`96.0 mm` at `(X 32.0, Z 324.0)` (surface `X = -16.0`) + 2× `3628-0032-0082` 82 mm steel flywheel plates (152 g each) per side on `1313-1632-4008` REX hubs; driven `1:1` (`20T:20T`, 260 mm HTD-5M belt) by **M5** (`5203-2402-0005`, 1150 RPM free → `5.78 m/s` surface speed).
- **Counter-wheel:** goBILDA 30A Gecko Ø`72.0 mm` on coaxial swing arms about **M6** `(-107.71, 264.90)`, `R = 61.175 mm`, concentric arc slot **`101.11° → 128.5°`**; driven `2:1` overdrive (`32T:16T`, 245 mm HTD-5M belt) by **M6** (`5203-2402-0005`, 1150 RPM free → `2300 RPM` → `8.67 m/s` surface speed, giving clockwise topspin).
  - Rest pose (`101.11°`): center `(-119.50, 324.93)`, **rest nip gap = `67.50 mm`** (`3.62 mm` compression on POLLEN).
  - Opens to **`94.15 mm`** at `128.5°` (at NECTAR ~88 mm nip, counter-wheel drops 7.0 mm below front wheel → **`-2.34°` rearward exit tilt** toward `-X`).
  - Return springs: 2× extension springs (`|Y| 68.5–74.5`), fixed 6 mm pin at `(-76.0, 300.0)` (`+3.9 mm` preload on a 1.0 in spring at rest; `+18.9 mm` stretch at NECTAR).
- **Exit hood (`variable_pitch_exit_hood_full`):**
  - Hinged at **`(-116.0, 382.0)`** coaxially on **S6** (`2000-0025-0002`, 280° range, 41 kg·cm, `4001-0025-4008` clamping coupler, cradle has `R = 12.5 mm` relief scoop).
  - **Stowable 159 mm offset flat deflector:** `5.5 mm` thick PETG, normal offset `dn = +4.0 mm` forward, `s = -14..+145 mm`.
  - Stows at **`24°`** (`Z_max = 439.8 mm`, 17.4 mm inside 18" R102 box); pitches to **`62°–80°`** in-match (`Z_max = 524.6 mm << 736.6 mm` R105).
  - Gate 12 verified: `≥ 14.2 mm` POLLEN tip margin (`62–79°`, `D = 70.12–72.12 mm`), `≥ 9.1 mm` NECTAR root margin (`62–80°`, `D = 90.95–92.95 mm`), `≥ 5.64 mm` hood-to-counter-wheel clearance across full swing.

### CRITICAL Shooter Questions You MUST Audit & Prove (Do NOT Skip Any!)

1. **VELOCITY & ENERGY BUDGET AFTER HOOD DEFLECTION (HIGHEST PRIORITY!):**
   - Look closely at `ShotTable.java:25-27`: at the `1050 RPM` motor setpoint cap (`eta = 0.80`), the nip launches balls at **`5.28 m/s`** — leaving **zero RPM headroom** at `D = 1.25 m` (`4.85 m/s` needed at `0.75 m @ 69°`, `5.05 m/s` at `1.00 m @ 65°`, `5.28 m/s` at `1.25 m @ 62°`).
   - **Check what happens AFTER the ball hits the flat hood!** Our `v111426zd` rigid-body bounce sim (`cad/tmp/hood_fast_study.py`) showed a flat deflector at `pe = 72°–78°` (`e = 0.55, μ = 0.20`) retains only **`81–86%` of incoming speed** (losing `14–19%` of velocity on impact) AND strips topspin (`ωR: 1.16 → 0.40–0.65 m/s`)!
   - **Do the full end-to-end 2D trajectory + aerodynamic drag (`Cd ≈ 0.79`, Magnus lift from residual spin!) simulation from the wheel nip → hood impact → parabolic flight → HIVE CELL mouth (`z_lip = 53.5 in`, `z_apex = 65.6 in`, `60°` tilted bucket) for BOTH POLLEN (`24.95 g`) and NECTAR (`41.28 g`)!**
   - **Specifically answer:**
     - With the current `1150 RPM` M5/M6 motors (`20T:20T` front, `32T:16T` rear), **can both POLLEN and NECTAR actually clear the `53.5 in` upward-angled lip AND land inside the bucket from `D = 0.50–1.25 m` AFTER real wheel-transfer efficiency (`0.75–0.85`) AND hood impact loss (`0.81–0.86`)?!**
     - If speed margin is insufficient (very plausible!), evaluate the cleanest minimal-change fix:
       - Swapping M5/M6 motors to **`5203-2402-0003` (1620 RPM, exact same 5203 form factor, 0 CAD changes!!)** — check wheel surface speed (`8.14 / 12.22 m/s`, mean `10.18 m/s`), flywheel stored energy (~2× higher: `~7.9 J` at 1450 RPM!), spin-up time, and current draw!
       - Or changing printed front-wheel pulley ratio (e.g., `24T:16T` or `28T:20T` — check belt exactness & center distance!).
       - Or tuning/eliminating hood bounce loss (e.g., **do we even NEED a large deflection if the robot shoots close to the HIVE at `72°–82°` steep vertical arcs?** Check minimum horizontal distance `D_min` from robot bumper to HIVE base/CELL mouth!).

2. **STEEP / MOSTLY VERTICAL TRAJECTORIES (`70°–82°`) INTO THE UPWARD-ANGLED BUCKETS:**
   - Check the **exact BIOBUZZ HIVE geometry** (base footprint vs CELL mouth overhang — how close can the robot legally park to the HIVE, and what launch angle `α` maximizes entry window into the `60°`-tilted upward bucket while minimizing bounce-outs?).
   - In `v111426zd`, POLLEN hits the flat hood cleanly up to `pe = 79°` (giving `~72.5°` true launch at `e = 0.55`), and **misses above `pe = 79°`** (at `pe = 80°`, POLLEN flies straight up at `~89.8°`!).
   - **Verify:**
     - What is the **true optimal launch elevation window** for shooting into the upward-angled buckets (is `62°–72°` right, or do we actually want `70°–82°` for a mostly vertical drop-in shot)?
     - If we want **`72°–80°+` true launch** for POLLEN *without* POLLEN missing the hood, check whether:
       - A **0° (vertical) or slight-tilt (`78°–85°`) shot** works straight off the wheels if the nip itself is tilted slightly, OR
       - How the hood behaves at `72°–82°` launch angles (remember: if `pe` only has to go to `80°–84°` with a gentler angle, or if a thin TPU/foam liner reduces bounce drop, or if `dn` / `s1` needs small adjustment — keep stowed `Z ≤ 448 mm`!).
     - Check **ball-to-ball launch angle sensitivity** across `e ∈ [0.40, 0.70]`, `μ ∈ [0.15, 0.30]`, and `D ± 1 mm`: does the ball still land inside the `20" × depth` HIVE CELL mouth across that full scatter band?

3. **BALL FEED → NIP ENTRY → COUNTER-WHEEL DYNAMICS:**
   - **Last-ball hand-off & Gecko-2 → Shooter nip transfer:** Verify in `v111426zd` that with the counter-wheel closed to `67.50 mm` (`(-119.50, 324.93)`), **both POLLEN and NECTAR** feed smoothly from Gecko-2 (`G2`) into the narrower `67.50 mm` nip without jamming or stalling M8!
     - Specifically compute the **wedge / bite angle** of a `91.95 mm` NECTAR ball hitting the `67.50 mm` rest nip (does NECTAR push the counter-wheel open cleanly against the 2 extension springs' `~10–25 N` force, or does the contact angle exceed the friction/wedge angle and jam?!).
   - **Return spring kinematics & force:** Verify `fixed_pin = (-76.0, 300.0)` and `arm_pin` (`(-104.6, 306.3)` at `101.11°`, `(-120.1, 304.5)` at `122.8°`):
     - Confirm **how `shooter_spring_fixed_pin_left/right` is physically mounted** to the `6.35 mm` acrylic side plates! *(WAIT — check this!! Earlier `CUT_SPEC.md` showed NO `Ø6 mm` hole at `(-76, 300)` in `turret_side_plate_left/right_clean` — verify in live CAD whether `shooter_spring_fixed_pin_left/right` is actually anchored into a hole or just floating against the outer face of the acrylic side plate!! If it's floating against flat acrylic with no mounting hole/bolt, THAT IS A REAL BUILD-STOPPING BUG — fix it with an M4 bolt + spacer/bushing through a 4.5 mm acrylic hole + washer + nylock!)*
     - Also check `gecko1_spring_fixed_pin` and `shooter_spring_arm_pin_left/right` for the exact same anchoring check!
   - **Flywheel spin-down & rapid-fire recovery:** Check `3628-0032-0082` inertia (2 per side = 4 plates total) + `1313` hub + Rhino wheel inertia when firing 4–5 balls in rapid succession (~2–3 balls/sec): does speed recover fast enough between shots?
   - **Hood structural stiffness & S6 torque under impact:** Verify the 5.5 mm PETG hood (`159 mm` long) + 9 mm side cheeks + 8 mm REX bore + `4001` clamping coupler won't flex, slip on the REX shaft, or backdrive S6 (`41 kg·cm` stall) when a `41.3 g` NECTAR hits at `5.5–8 m/s`. Also check whether `variable_pitch_exit_hood_full` should be **PETG-CF** instead of cyan PETG for stiffness.

4. **SOFTWARE ALIGNMENT (`TeamCode/.../hivequeen/`):**
   - Check `RobotConstants.java` and `ShotTable.java` against `HIVE QUEEN v111426zd`:
     - Does `RobotConstants.java` have a **`HOOD_STOW_POS`** (`24°`) for R102 match start and `HOOD_MIN_DEG / HOOD_MAX_DEG` matching the real calibrated range?
     - Does `ShotTable.java` support **separate hood angles for POLLEN vs NECTAR** (since NECTAR exits `-2.34°` rearward and hits lower on the hood than POLLEN)?
     - Do `ShotTable` RPMs and `TRANSFER_EFFICIENCY` account for hood speed loss + any motor/pulley change you make?
     - Run the existing logic unit test (`HiveQueenLogicSelfTest.java`) if you edit `TeamCode`.

---

## 4. Priority #2 — Full-Robot Final Perfection Check

Don't redo already-verified checks blindly, but **spot-check every subsystem** for anything the previous two passes might have missed:

1. **Spring pins & non-drilled dowel/shaft retention (HIGH SUSPICION — CHECK LIVE!):**
   - Check **every single dowel pin, stub shaft, and bearing** in `HIVE_QUEEN_v12_Remediation:1` (`shooter_spring_fixed_pin_*`, `shooter_spring_arm_pin_*`, `gecko1_spring_fixed_pin`, `gecko1_spring_arm_pin`, `intake_hard_stop_pin_*`, `hood_hinge_stub_shaft_*`, `shooter_coaxial_pivot_stub_*`, `g407_blocker_pivot_stub_*`): how is each physically retained axially and radially? Catch any pin sitting flush against flat acrylic with no hole!
2. **All 5 laser-cut cast acrylic plates (`cad/LASER/`):**
   - Verify every hole diameter, minimum ligament (`≥ 4.3 mm`), 0 sharp inside corners, 14.1 mm bearing slip-fit bores, and that `cad/LASER/FTC149_laser_cut_acrylic_plates.zip` matches the latest DXFs + `ORDER_SHEET.md` + `149_laser_plates_preview.png`.
   - Confirm no metal-press-fit or Loctite/CA instruction remains anywhere.
3. **All 23 must-print parts + 8 rework parts (vs `6e47eb2`):**
   - Spot-check printability (overhangs, bridges, insert boss wall thickness `≥ 1.5 mm`, bed fit `≤ 256 mm`, orientation note) — especially the **new 159 mm hood** (`variable_pitch_exit_hood_full.3mf`) and the **relieved S6 cradle** (`turret_servo_cradle_s6_hood.3mf`).
   - Confirm `shooter_coaxial_swing_arm_left/right` stay identical to `6e47eb2` (`7.227 cm³`, no reprint needed).
4. **Fasteners, tool access & assembly order:**
   - Verify no new screw clash was introduced by `v111426zd` (especially S6 cradle scoop vs S6 mounting screws, `fixed_pin` vs right belt/swing arm/shear plate, and stowed `24°` hood vs top-deck components or HuskyLens FOV!).
   - **Check HuskyLens 38° upward FOV vs the new 159 mm hood** in both `24°` stowed and `62°–80°` shooting poses! (HuskyLens sits at `(X 64.5, Y -88.5, Z 353)` looking forward `+X`, pitched 38° up; hood is behind it at `X ≤ 19.2`, `|Y| ≤ 54.4` — verify zero occlusion!)
5. **Wiring, sensors, battery & legal rules (BIOBUZZ TU07):**
   - R102 (18" stowed cube — verify S6 holds `24°` unpowered or with a simple rubber-band/detent during sizing box inspection!), R104 mass/CG/tipping, R105 expanded box, R401–R403 red/blue team signs, R501–R505 motor/servo/hub limits (8 motors, 3 servos), R601 battery (`3100-0012-0020`), R603 guarded top-deck switch, G407/G408 lip color sensor + S1 blocker, G409 deck shed roofs.
6. **Docs & BOM consistency:**
   - Confirm `docs/01`, `02`, `05`, `06`, `08` and `cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.*` all agree on version number, mass/CG, motor/pulley/hood specs, fastener counts, and total cost.

---

## 5. Current Reprint & Laser Baseline (as of `HIVE QUEEN v111426zd`)

- **Must print (23 parts vs `6e47eb2`):** `j_chute_part1..3`, `j_chute_part4_front_hanger_left/right`, `sprung_magazine_shroud_left/right`, `turret_side_plate_foot_bracket_left/right`, `turret_flywheel_motor_saddle_left_m5/right_m6`, `turret_servo_cradle_s6_hood`, `g409_sloped_deck_shed_shield_left/right`, `rev_main_power_switch_housing`, `main_power_switch_impact_guard_cage`, `rev_control_hub_mount_plate_right`, `rev_expansion_hub_mount_plate_left`, `odom_pod_center_y_strafe_rear_cradle`, `odom_pod_left_x_rail_cradle`, `s1_servo_guard_cage`, `s3_indexer_servo_bracket`, **`variable_pitch_exit_hood_full`**.
- **Rework from `6e47eb2` (8 parts — NO reprint):** `turret_ds_standoff_tube_left_-46`, `_right_-60`, `_left_48` (from `_50`), `_right_48` (from `_50`) [cut 1.7 mm shorter]; `dfrobot_huskylens_mount_block` [elongate top flange hole 1 mm]; `asymmetrical_funnel_wing_left_long/right_short`, `intake_upright_bearing_and_stop_plate_left` [reuse Ø5.6 through-holes w/ M4 + flat washer + nylock].
- **Unchanged / DO NOT reprint:** all other 25 printed parts, including `shooter_coaxial_swing_arm_left/right` (physically identical `7.227 cm³`, only rotated `3.85°` in CAD rest pose).
- **Laser-cut acrylic (not cut yet):** `cad/LASER/FTC149_laser_cut_acrylic_plates.zip` (5 DXFs, 9 parts total, 1/4 in cast acrylic).

---

## 6. What to Hand Back to the Team (One Final Sign-Off Report)

Deliver one clean, factual sign-off message in this exact order:
1. **Shooter & vertical-path ballistics verdict:** exact end-to-end simulation numbers (exit speed after hood loss, residual spin, apex height vs `53.5" / 65.6"` upward-angled CELL lip, POLLEN & NECTAR entry margins across `D = 0.50–1.25 m` and `e = 0.40–0.70`, nip wedge/feed check, and any motor/pulley/hood fix you applied).
2. **Full-robot audit findings & fixes:** every real bug found (e.g. spring-pin anchoring, fasteners, laser plates, software alignment) and how you fixed it with minimal part churn.
3. **Final manufacturing package:**
   - Final **Must-Print** list vs `6e47eb2` (re-run `cad/reprint/` and attach `_REPRINT_SHEET.png`) + **Rework** list kept separate;
   - Final **Laser-cut acrylic zip** (`cad/LASER/FTC149_laser_cut_acrylic_plates.zip`, re-zipped if any DXF changed);
   - Any **BOM / hardware / motor / spring delta** vs `v111426zd` (live-priced);
   - Any **`TeamCode` / docs** updates made.
4. **Saved Fusion version & verification summary:** saved doc name (`v111426zd` or `v111426ze`), all 12 gates, fastening audit, COTS mount audit, shooter gap scan, laser DXF check, and 60/60 print audit.
5. **Remaining bench-only items** the team must verify/tune on physical hardware (S6 calibration, spring selection, real sheet thickness, wiring).
