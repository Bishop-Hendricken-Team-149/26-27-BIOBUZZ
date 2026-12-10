# HIVE-QUEEN (FTC 149) — Shooter hood / POLLEN contact: verify and fix hand-off

**Your job:** independently verify a suspected shooter design flaw, decide what the **best minimal-change fix** is
(the proposal below is a starting point, not an answer), and either implement it in the CAD or report back why
something else is better. Don't take any number in this file on trust — re-derive it from the live CAD.

Read `cad/HANDOFF_CAD_REVIEW.md` first: it has the project rules, the Fusion bridge and build pipeline, and the
current reprint list (team last printed from **CAD v111426n = git `6e47eb2`**). Everything there applies here.
Another review pass may have saved **v111426zc** (check `TARGET_NAME` in `cad/finalize_v12.py` and `git status`);
build on the latest saved version and don't undo its changes.

---

## 1. The suspected problem

**How the shooter works** (`cad/v12_design.py` "Shooter (B4/B5)", `cad/run_full_robot_upgrade.py` hood block ~L753):
- Front wheel: Rhino Ø96 at **(X 32, Z 324)**, fixed. Counter-wheel: Ø72 at rest **(−123.5, 324)** on coaxial swing arms about
  M6 **(−107.71, 264.90)**, R 61.175, arc slot 104.96° → 128.5°, extension springs pull it to the 104.96° end (rest).
- Both wheel centres sit at the same height, so a ball pinched between them leaves **vertically** (+Z).
- The hood (`variable_pitch_exit_hood_full`) is a 5.5 mm flat plate, from 6 to 60 mm along a line 20° forward of vertical, from the hinge
  **(−116, 382)**. S6 pitches it about the hinge; docs say the launch range is **62–72°**. The hood is the only thing that
  turns the vertical exit into a forward arc, so **every ball must hit its face**.
- Hinge pins/bosses are at |Y| 49.5–66.5; balls are |Y| ≤ 46 (NECTAR Ø91.95, POLLEN Ø71.12, both polyethylene "Gopher
  ResisDent", "not perfectly spherical, may vary" — manual §9.8). Only the plate (|Y| ≤ 54) can touch a ball.

**Finding 1 — POLLEN mostly misses the hood.** POLLEN rises in the column X ≈ −87.3…−16.2 (its centre is ~fixed by the
front wheel: X = −16 − R). The hood tip only reaches X −95.5 at 70°. 2D result (exact, the region is prismatic in Y):

| Hood | POLLEN | NECTAR |
|---|---|---|
| 62° | grazes the tip **corner** only (1.9 mm) | hits the face (first touch 24 mm along) |
| 66° | misses by 1.8 mm | hits the face |
| 70° | misses by 5.6 mm | hits the face |
| 72° | misses by 7.5 mm | hits the face |

**Finding 2 — POLLEN gets no grip at rest.** The rest nip gap is **71.5 mm**, while POLLEN is 71.12 mm (0.38 mm clearance).
`BIOBUZZ_Robot_Design_and_Strategy_Guide.md` §3 says the intent was about **4 mm** of compression on POLLEN. Because the counter-wheel
is sprung, the rest gap sets the spring **preload (grip force)**, not the ball path. Spring rates are UNVERIFIED.

**Why no gate caught it:** gate 5 (`cad/verify_v12_gates.py`, NECTAR swept spheres) only forbids hitting the hood's
**hinge zone**; nothing checks that a ball actually touches the hood face. Gate 4 uses `R105_MAX = (609.6, 457.0, 736.6)`;
the robot must still **start inside an 18 in (457.2 mm) cube**, and the hood is already the highest point (Z ≈ 439).

## 2. Proposed fix (to evaluate, not to accept)

Keep the shooter; **relocate and lengthen the flat hood**, and **close the rest gap to 67.5 mm** (slot end ≈ 101.1°):
- hinge (−116, 382) → about **(−105, 380)**; plate from −16 to 72 mm along its line (88 mm long, part of it below the hinge);
- across 62–72°, with POLLEN at 70.12–72.12 mm, the 2D search gives:
  - POLLEN first touches the face **≥ 12 mm before the tip**;
  - NECTAR first touches **≥ 5 mm above the plate's lower end**;
  - counter-wheel clearance through its full swing ≥ 3–5 mm;
  - top Z ≈ 449.
- Other feasible layouts: (−104, 382) with s −20…70; (−108, 371) with s −6…82; (−100, 394) with s −32…58. **No layout keeps the hinge
  where it is.** Every feasible layout is pinned against the limits I picked (top ≤ 450, lower end ≥ 362, root margin ≥ 5, wheel
  clearance ≥ 3), so it is **tight**.
- Parts it touches:
  - the hood (already on the rework list, so it becomes a reprint);
  - `turret_servo_cradle_s6_hood` (already on the must-print list) and the S6 servo/coupler position;
  - the hinge bearing bores and the counter-wheel slot end in the acrylic side plates, plus the slot in the right shear plate (laser recut).
- Scripts:
  - `cad/analysis/shooter_hood/hood_search.py` (2D search: run from the repo root, about 2 min);
  - `cad/analysis/shooter_hood/hood_contact_probe_fusion.py` (live-CAD probe: real wheel gap plus sphere-vs-hood overlap through the pitch range).

## 3. Assumptions you must check (any of them can change the answer)

1. **Exit is vertical.** Confirm from the live wheel positions (line of centres, Z of both wheels; the counter-wheel at its rest and its
   POLLEN-open position) — and whether the speed difference (v_rear 8.67 vs v_front 5.78 m/s) skews the exit.
2. **POLLEN centre X ≈ −16 − R + 0.5.** Check the real Rhino and counter-wheel OD in the COTS models, and the 0.5 mm compression share.
3. **Hood = flat 5.5 mm plate, square ends.** Measure the live body, including the v111426zc fillet changes.
4. **Launch angle.** A flat deflector bounces the ball off at a flatter angle than the plate (restitution, friction, topspin). Estimate
   the launch angle for e ≈ 0.4–0.7. If the plate has to sit steeper than 72° to get a 62–72° launch, the contact checks must cover
   **that** plate-angle range (a steeper plate reaches less far forward, so POLLEN contact gets harder).
5. **The limits I picked:**
   - start height: is 450 mm the right margin under 457.2?
   - lower end ≥ 362: the pre-nip ball path, real or not?
   - what else lives between the side plates at Z 360–450 (the S6 coupler, hood stubs, side-plate top Z 388 and its R12 hinge boss)?
6. **Spring force at a 67.5 mm rest gap:** does it give a sensible grip force on POLLEN without stopping NECTAR from opening the arm
   (the arm must still reach the gap NECTAR needs, about 93.7 mm, with the belt still concentric)?

## 4. Alternatives to compare (pick the best minimal-change one, with numbers)

| Option | Idea | Expected cost |
|---|---|---|
| A (proposed) | Relocated longer flat hood + 67.5 mm rest gap | hood + S6 cradle (both already being remade), laser recut |
| B | Curved/kinked hood on the existing or a moved hinge | hood (+ cradle); check NECTAR doesn't hit an edge |
| C | Spring-loaded/compliant hood: sits in POLLEN's path, NECTAR pushes it back; S6 sets the stop | hood + spring + cradle; tuning risk |
| D | Move the front wheel rearward so both ball columns shift toward the hood | main shaft, M5 + belt, saddles, plates: large |
| E | Tilt the nip (counter-wheel higher, so the wheels launch at ~66° and the hood only trims) | whole shooter redesign: the "proper" fix, largest change |
| F | Anything better you find | — |

Rank them on:
1. both balls contacting the face across the real launch range, with ball-size variation;
2. shot consistency;
3. the number of **newly** reprinted parts beyond the current list (`cad/HANDOFF_CAD_REVIEW.md` §4) and new laser cuts;
4. start-size margin and risk.

**Prefer the option that changes the fewest parts that aren't already being remade.**

## 5. If you implement

- Put the geometry change in `cad/run_full_robot_upgrade.py` / `cad/v12_design.py` (`HOOD_HINGE`, `HOOD_LEN`, the hood bar, `COUNTER_A_REST`/slot,
  the S6 position and its cradle). Keep it minimal.
- **Add a gate** to `cad/verify_v12_gates.py`: for POLLEN (D ± 1 mm) and NECTAR, at both ends and the middle of the plate-angle
  range, a sphere rising along its exit column must first touch the hood **face** (not the root or tip edge), with a margin.
  Also add the hood sweep against the counter-wheel through its full swing.
- Run `bash cad/build_pipeline.sh full`. All gates and audits must pass. Then re-run the gap scan (`cad/tmp/gap_scan.py`) on the
  shooter region, and `laser_dxf_check`.
- Regenerate the reprint diff and images with `cad/reprint/` (base `6e47eb2`), and re-zip the laser package if a DXF changed.
- Update `docs/02` §8 and the build guide; don't touch docs/04.

## 6. Report back (one message)

1. **Verified or not:** your own numbers for findings 1 and 2, and which of my assumptions were wrong.
2. **The best fix and why**, with the comparison table filled in. If it's not option A, explain why.
3. **What changed:** the saved Fusion version and the pipeline result.
4. **The complete list of parts to (re)print**, compared with v111426n:
   - the current list from `cad/HANDOFF_CAD_REVIEW.md` §4, plus any part your fix touches;
   - keep the rework-instead-of-reprint parts separate;
   - list the laser plates to (re)cut and any hardware or spring changes.
5. **What the team must tune on the real robot** (for example, the S6 angle-to-launch map).
