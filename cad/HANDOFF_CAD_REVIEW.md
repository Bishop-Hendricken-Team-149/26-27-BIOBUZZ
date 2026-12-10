# HIVE-QUEEN (FTC 149) — CAD review hand-off

**Your job:** review the robot CAD end to end and make sure it is buildable, fastened, clear of collisions
and ready to manufacture. Fix real mistakes only, with the **smallest possible change**, and finish by telling the
team exactly **which printed parts to (re)print and what else changes** — counting both the parts already on the
reprint list below *and* any part your fixes touch.

> **Minimal-change rule.** The team already printed every part from **CAD v111426n** (git commit `6e47eb2`).
> Every part you modify costs a reprint. Before changing a printed part, ask: can the fix go into a part that is
> already on the reprint list, into a COTS/hardware choice, or into a laser-cut plate instead? Prefer reworking an
> already-printed part (cut, file, drill, washer) over reprinting when it is genuinely as good. Do not "improve"
> things that work. Do not re-style, rename, or regenerate parts that don't need it.

---

## 1. Current state

| Item | Value |
|---|---|
| Fusion master model | **HIVE QUEEN v111426zb** (BHHS FTC 149 / Default Project / FTC 26-27) — all gates and audits pass |
| Last printed from | **v111426n = git `6e47eb2`** ("HuskyLens pitched 38 deg up…") |
| Repo | `C:/Users/danu0/Downloads/26-27-BIOBUZZ`, branch `master` (merge `831be6a`; may not be pushed yet — the user pushes, git push needs his sign-in) |
| Frame | +X front, +Y left, +Z up, mm |
| Battery | goBILDA Nested 3100-0012-0020 |
| Turret plates | 5× **1/4 in (6.35 mm) cast acrylic, laser-cut** (were 5052 aluminium CNC in v111426n) |

## 2. Rules you must follow

- `docs/03_AI_AGENT_FUSION360_AND_CAD_GUIDE.md` and `docs/04_OPUS_FUSION360_REMEDIATION_SPEC.md` govern. **Never edit docs/04.**
- **Never modify the Fusion doc "HIVE QUEEN v111326".** Save new versions only through the pipeline (next name: `v111426zc`, `zd`, … — set `TARGET_NAME` in `cad/finalize_v12.py`).
- Never touch `FtcRobotController/` or `build.gradle`. TeamCode edits only under `TeamCode/.../teamcode/hivequeen/`.
- Acrylic available: **1/8, 1/4, 3/8 in only.** Printed parts: unchanged or minimal change.
- Every claim must come from the live CAD (probe it), not from reading the script. Prices only from live vendor pages, with pack quantity.
- Keep intentional design choices; if you think one is wrong, explain why before changing it.
- Don't commit or push unless the user asks. Never write secrets.

## 3. How to work with the CAD

- **Fusion bridge:** Add-In `HermesFusionBridge` serves `http://127.0.0.1:18149` (`/status`, `/exec`, `/screenshot`).
  Run a probe: `python cad/fusion_cli.py run-file cad/tmp/<probe>.py --timeout 285` (script sets `result = {...}`; `app`, `adsk` are injected — Pyright "unresolved" warnings are false positives).
  One job at a time; probes die at ~290 s, so pre-filter bodies by bounding box. Close Fusion dialogs with **ESC only**.
  Use the occurrence's `bRepBodies` (proxies) for `measureMinimumDistance`, and `isVisible` (not `isLightBulbOn`).
- **Build:** `bash cad/build_pipeline.sh check` (~8 min: import → build → drill → gates → fastening/COTS audits) or
  `full` (~10–16 min: + laser/print exports, mass, BOM, build guide, print audit, cloud save). It stops at the first failure and never saves a failing model. See `cad/PIPELINE.md`.
- **Source of truth:** `cad/run_full_robot_upgrade.py` (all custom geometry), `cad/v12_design.py` (layout constants),
  `cad/drill_fastener_holes.py` (auto screw holes/inserts), `cad/verify_v12_gates.py`, `cad/fastening_audit.py`, `cad/cots_mount_audit.py`,
  `cad/build_bom_v12.py` → `cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.*`, `cad/build_guide_v12.py` → `docs/08_BUILD_GUIDE.md`.
- **Outputs:** print files `cad/3MF/v12/*.3mf`, laser files `cad/LASER/` (+ order zip `FTC149_laser_cut_acrylic_plates.zip`), reports in `cad/out/*.json`.
- **Reprint tooling (in repo):**
  ```
  uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy python cad/reprint/reprint_diff.py > cad/reprint/reprint_diff.json
  REPRINT_VER=v111426zc uv run -q --with trimesh --with lxml --with networkx --with numpy --with scipy --with pyvista --with pillow python cad/reprint/reprint_render.py
  ```
  The diff compares the current 3MFs against `6e47eb2` (v111426n). Add a caption for any newly changed part in `reprint_render.py`'s caption table.
- Checklist reference: `~/AppData/Local/hermes/skills/cad/references/robot-readiness-review.md` (load the `cad` skill).

## 4. Parts already needing reprint (v111426n → v111426zb)

Material/colour per part is in the 3MF and `docs/08_BUILD_GUIDE.md`. Images: `cad/out/reprint_v111426zb/` (+ `_REPRINT_SHEET.png`).

### 4a. Must print (20)

| # | Part (3MF in `cad/3MF/v12/`) | Why |
|---|---|---|
| 1–5 | `j_chute_part1_upper_wall`, `j_chute_part2_bend_lower_ramp`, `j_chute_part3_front_ramp`, `j_chute_part4_front_hanger_left`, `j_chute_part4_front_hanger_right` | **New.** Replace `unified_continuous_j_chute` (too big to print) with screwed splices; hangers recessed 1.5 mm at the front axle ends; part 2 has a 4.6 mm groove for the indexer REX |
| 6–7 | `sprung_magazine_shroud_left/right` | Flange out to \|Y\| 80 with 2 M3 inserts for the turret feet; bridge closes the gecko-2 slot top |
| 8–9 | `turret_side_plate_foot_bracket_left/right` | 8 mm base to \|Y\| 80, 3 inserts for the side plate, 2 deck screw holes (was a plain bracket) |
| 10–11 | `turret_flywheel_motor_saddle_left_m5/right_m6` | Now the actual motor mount: gearbox sleeve + 4× M4×10 into the gearbox (M5/M6 were held by nothing) |
| 12 | `turret_servo_cradle_s6_hood` | Side plate 0.35 mm thicker; 3 joint screws |
| 13–14 | `g409_sloped_deck_shed_shield_left/right` | Sit on the thicker acrylic deck (+0.35 mm), joint holes moved; left also lost its rear strip |
| 15–16 | `rev_main_power_switch_housing`, `main_power_switch_impact_guard_cage` | Same: +0.35 mm deck, joint holes moved |
| 17 | `rev_control_hub_mount_plate_right` | Was screwed only to the hub: flanges on the tower side walls + 8 M4 inserts |
| 18 | `rev_expansion_hub_mount_plate_left` | Same: tabs on the tower webs + 8 M4 inserts |
| 19 | `odom_pod_center_y_strafe_rear_cradle` | Was not attached: 9.5 mm tab, 3 M4 inserts on the crossbar holes |
| 20 | `odom_pod_left_x_rail_cradle` | Same on the left rail; 1.5 mm recess clears the rear-left axle end + bearing |

### 4b. Changed, but the printed v111426n part can probably be reworked instead (9) — verify each

| Part | Change | Proposed rework (verify in CAD / on the old 3MF at `6e47eb2`) |
|---|---|---|
| `turret_ds_standoff_tube_left_-46`, `_right_-60` | Same tube, **1.7 mm shorter** (thicker acrylic) | Cut/sand the printed tube 1.7 mm shorter |
| `turret_ds_standoff_tube_left_48`, `_right_48` (new names) | Identical to the printed `_50` tubes, 1.7 mm shorter; only the X position label moved 50 → 48 | Use the printed `_50` tubes, cut 1.7 mm shorter |
| `variable_pitch_exit_hood_full` | Hinge bosses trimmed 0.4 mm each side (0.2 → 0.6 mm to the acrylic) | File/sand 0.4 mm off each hinge-boss end face |
| `dfrobot_huskylens_mount_block` | One flange screw hole moved 1 mm | Elongate that hole 1 mm with a file |
| `asymmetrical_funnel_wing_left_long/right_short`, `s1_servo_guard_cage`, `s3_indexer_servo_bracket`, `intake_upright_bearing_and_stop_plate_left` | Wall too thin for a heat-set insert → now clearance + nylock | If the old insert pocket is through-wall (Ø5.6), use it as a clearance hole: screw + washer + nylock. Otherwise reprint |

Not printed any more: `unified_continuous_j_chute` (replaced by the 5 chute parts).

### 4c. Not printed, but changed since v111426n
- **Laser-cut acrylic (new):** `cad/LASER/FTC149_laser_cut_acrylic_plates.zip` — turret deck ×1, side plates L/R ×2 each, shear plates L/R ×2 each (one spare set). 1/4 in cast acrylic; clearance holes for nylocks, 3.3 mm holes hand-tapped M4. Replaces the aluminium CNC set.
- **Hardware:** see the BOM checklist (`cad/out/HIVE_QUEEN_149_BOM_CHECKLIST.xlsx`, ~$2,662) — notably M3/M4 heat-set inserts, M3×12, M3×20, M4×10 (saddles), M4×8 into the tapped deck, nylocks, an M4 tap. Produce a hardware delta vs `6e47eb2`'s BOM if you change anything.

## 5. Review checklist

Already verified in v111426zb (re-check after any change; don't redo from scratch):
- Gate report: 0 solid overlaps; belts/clearances/mechanism sweeps pass (`cad/out/v12_gate_report.json`).
- Fastening: 67 custom parts, 0 unfastened, 15 pivoting (`fastening_audit.json`). Inserts have ≥ 1.5 mm wall; no inserts in walls thinner than the insert; every plate joint has head/key room.
- COTS mounting: hubs, Pinpoint, servos S1/S3/S6, **all eight 5203 motors**, sensors, switch, HuskyLens, battery have screw paths into their own tapped holes (`cots_mount_audit.json`). 108 transferred hole pairs coaxial within 0.1 mm (4 S6 ear holes at 0.6 mm, inside the ear clearance).
- Print audit 60/60; laser DXF check 5 plates OK.
- Robot-wide near-gap scan (custom parts 0.005–0.3 mm from anything): the 4 moving-vs-printed rubs were fixed; the rest are modelling clearances (shaft in bearing, belt on pulley, mating faces). Probe: `cad/tmp/gap_scan.py`.

Still worth checking (open / unverified):
1. **M8 motor mount:** the COTS audit finds only 2 screw paths (designed 4×M4 into the gearbox). Confirm all 4 are real.
2. **Moving parts through their full travel**, not just the static pose: gecko 1/2 lift arcs, counter-roller arm, hood pitch range, indexer gate swing, stinger arm, odometry pod swing — against printed parts, wires and the acrylic.
3. **Screw access with real tools:** hex-key/driver reach to every screw in the assembled order (`docs/08_BUILD_GUIDE.md`), especially inside the turret box and under the hubs.
4. **Fastener lengths vs grip** in the BOM (acrylic is 6.35 mm, not 6.0).
5. **Acrylic stress risers:** screw holes ≥ 1.5 × diameter from edges; no sharp inside corners; nylocks not over-torqued on acrylic (washers).
6. **Wiring routing** (`docs/06_WIRING_PLAN.md`) vs the new hub plates, cradles and chute pieces.
7. **Printability** of the new/changed parts: orientation, supports, insert bosses, bed fit (Bambu, two AMS 2 Pro, PETG-CF / PETG / TPU per part).
8. Mass / CG (`cad/out/v12_mass_cg.json`) and the 18 in sizing box with the turret at all angles.
9. Docs consistency: 01/02/05/08 describe the acrylic plates, saddles-as-motor-mounts, hub plates and cradles.

Known false alarms: `adsk`/`app` unresolved in probe scripts; COTS sub-bodies (sensor PCB/lens/JST) with 0 screw paths; tiny (< 0.05 mm³) gearbox-face/plate contacts.

## 6. What to hand back to the team

One message, in this order:
1. **Final reprint list** = section 4a + any part your fixes changed, each with a one-line reason; keep the section 4b rework list separate (and move a part to "must print" only if the rework won't do). Regenerate the diff and images with `cad/reprint/` and attach `_REPRINT_SHEET.png`.
2. **Everything else that changed:** laser plates (re-zip if any DXF changed), hardware delta, docs.
3. **What you checked and found fine**, and anything still unverified.
4. The saved Fusion version name and the pipeline result (gates / fastening / COTS / print / laser).

Keep the number of newly modified printed parts as small as possible, and say for each one why the fix couldn't go elsewhere.
