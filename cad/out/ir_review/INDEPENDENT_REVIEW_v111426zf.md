# HIVE-QUEEN v111426zf — Independent Physical-Build Review (Dec 18 2026)

Scope: live Fusion master `HIVE QUEEN v111426zf` (1,851 visible solid bodies), `cad/3MF/v12/*`, `cad/LASER/*.dxf`,
`cad/lego_substeps_catalog.py` (61 substeps), BOM CSV, wiring plan, TeamCode. Every number below comes from a live
B-Rep boolean / face query (`cad/tmp/ir_*.py`, outputs in `cad/tmp/ir_*.out|json`) unless marked "vendor" or "doc".

Method: exact `TemporaryBRepManager` intersections over all 1,355 AABB-candidate pairs (ε 0.05 mm), translation/rotation
insertion sweeps for every unbuilt plate/shaft/gate, vertical column scans through all 43 deck holes, shaft-end corridor
scans for all 39 shafts/stubs/pins, belt-length closure, mesh checks on the 3MFs.

## 🔴 Showstoppers (fix before continuing)

| # | Where | Finding (live evidence) | Cheapest fix |
|---|---|---|---|
| R1 | Steps 20.2 → 23.1 (shooter) | **Written order is physically impossible.** Each acrylic DS plate's *closed* Ø23.6 hole encircles the M5/M6 output shaft (motor outboard, pulley inboard). Left DS plate must slide ≥13.2 mm outboard to clear the main-shaft end, but the M5 saddle blocks it at <6 mm (L_out6 = 2,922 mm³). Right DS plate cannot drop past the counter shaft (R_dz5 = 172 mm³) — its arc slot traps the shaft. | **Reorder (zero cost, done in catalog):** saddles empty (20.1) → swing arms on stubs (20.2) → flywheel stacks (21.1) → **both DS plates (21.2)** → main shaft pushed in last from the right (22.1; both corridors clear) → counter shaft from the right + springs (22.2) → **motors slide in from outboard & clamp (23.1)**. |
| R2 | `lip_color_sensor_flipped_adapter.3mf` (not yet printed) | Adapter top-front corner sits **3.5 mm inside TPU intake wheel 5 at rest** (36.6 mm³; +3° = 153.7, +6° = 299 mm³). Wheel spins at intake speed → grinds the adapter/sensor. | Print `cad/out/ir_review/staged_3mf/lip_color_sensor_flipped_adapter_FIXED.3mf` (R26 arc about roller axis): **0 mm³ at rest and 0 at −3…−30° lift**. If already printed: saw/file that corner to the arc. |
| R3 | Shafts with **no axial stop** (11.2, 12.3, 16.2, 20.2, 24.1) | Corridor scans: (a) hood LEFT stub — 4.4 mm in a blind hood bore, nothing outboard; (b) LEFT counter-arm pivot stub — free outboard (left DS plate ends at X −56, stub at X −108); (c) J2 LEFT pin — free both ways, inner end flush with the ball lane, **missing from the cut sheet**; (d) G407 RIGHT stub — sits in a bare 14 mm web hole / stop-plate U-notch, nothing axial; (e) intake front roller + both intake stubs need the "4× 2910 collars" the manual names — **BOM bought only 1× 2910** (used on Gecko 1). | Zero purchase: `rex_retention_collars_10x.3mf` (9× 8 mm + 1× 5 mm printed REX collars, captive M3 nut + M3×6). All 10 envelope positions B-Rep clear. Cut-sheet changes: hood-left 16.5→**21**, counter-left 13.5→**22**, new J2-left pin **20** (82 mm #2). |

## 🟡 Zero-reprint bench fixes & manual corrections (all applied to the catalog)

| # | Step | Was | Correct (evidence) |
|---|---|---|---|
| Y1 | 17.1 | 4× M4×14 + washers into tapped deck | Module stack is ~15.5 mm from its head recess to the deck → M4×14 gets ≤2 mm (or 0) thread. Use the **4× M4×20 SHCS that ship with the 3125** (vendor spec), no washer; tip ends ~1.9 mm below deck top so saddle/DS plate sit flat. |
| Y2 | 18.1 | 2× M4×8 up into (8.9,168) & (8.9,104) | Those are the M5 saddle's tapped holes ((8.9,104) is directly over the 3125). The bottom-up holes are **(−160,−68) & (−128,−124)** — both coaxial with upper-rear-crossbar 4 mm holes, head room clear inside the channel; stack 2.5 + 6.35 → tip 0.85 mm below top. M4×16s at (−144,−0.7)/(−152,124): **printed washer on top only** (both-sides stack = 15.85 mm leaves the nylon unengaged). |
| Y3 | 19.3 | M4×25 + 2 printed washers + 12 mm printed sleeve + nylock | Stack = 25.35 mm before the nylock → nylon never engages. BOM actually bought **1501-0006-0120 standoff + M4×12 BH in / M4×6 BH out** — use that; printed-sleeve fallback needs **M4×30** (3 spares in BOM). |
| Y4 | 20.1 | (handoff claimed 4 + 4) | **Manual's 5 open + 3 tapped is correct** (DXF: 7× 4.5 + 9× 3.3; B-Rep): open = (−56.1,104), (−56.1,168), (−75.2,−109), (−75.2,−173), (−140.2,−173); tapped = (8.9,104), (8.9,168), (−140.2,−109). Never M4×16 at (8.9,104) (hits 3125). Motors stay OUT (R1). |
| Y5 | 14.3 | "slide REX shaft into coupler" | ORDER TRAP: −Y corridor is only 59.5 mm (Control Hub) vs 108 mm needed. Shaft into gate on bench (+Y end flush) → gate up into slits in OPEN pose (−30…−90° + 50 mm drop verified clear) → rotate closed → slide shaft +Y 23 mm into S3 4001 (0/−8/−23 mm positions clear). 4001 clamp is the only axial stop; shaft is cantilevered (no −Y bearing). |
| Y6 | 15.2 | ops/labels still showed "3× M3×12 / side into J-chute" | Render now shows the 4 top-face inserts; text unchanged (already right). Shroud → deck order works: deck vertical drop is clear with shrouds + magazine installed. |
| Y7 | 16.2 | stacking order not stated | M8 shaft: **B2 32T → Gecko 1 arm pivot bearing → B1 33T**; J2-left pin + collar. |
| Y8 | 26.1 | 3 sensors, M3×8 into shroud | 4 lens-inward sensors; tower ears M3×8, port ears clamp tab + M3×8, lip on adapter (M3×25 through ear+tower into part3 insert, M3×6 SHCS in the counterbore). Towers graze the REV case noses 0.23–0.44 mm → staged `_FIXED.3mf` (D-flats, 0 mm³) or file 0.5 mm. All 4 lens windows ray-clear to the ball lane. |
| Y9 | 11.1 | — | TPU wheels: **round Ø7.95 bore on 8 mm REX corners** (0.05 mm grip), no spacers → twist-test; CA if any slips (no acrylic nearby). |
| Y10 | 24.1 | 2 stubs, no retention | Left stub 21 mm + collar outboard (clear). |
| Y11 | CAD sync | — | Fusion `battery_velcro_cradle_12v` body (48×168×42) ≠ printed 3MF (52.5×172×25) → the 1.7 cm³ cradle/battery overlap is a stale body, not the print (46.5 mm bay vs 42.4 mm pack). Fusion `intake_lower_hard_stop_pin_right` still passes 2.5 mm through the solid inboard web (153 mm³) — check the physical sleeve stops at the web. Unnamed `Body193` (right mirrored stop plate) is skipped by renderer prefixes. |
| Y12 | 22.2 | — | Counter shaft −Y stop = 16T pulley 1.5 mm from the acrylic DS plate → keep both set screws tight or it rubs. |

## 🟢 Verified clean

- **Exact overlap audit:** 1,851 bodies / 1,355 pairs → only the hits above (cradle stale body, stale right lower stop pin, adapter×wheel 5, sensor-tower grazes). Pinpoint V2, right web-inboard upright + mirrored plate, cradle vs Pod Y (cradle Z 72 vs pod top 69.66), M7/M8 saddles: 0 mm³.
- **Deck holes (43):** every 3.3/3.4/4.5 hole has a coaxial partner or a covered/blind role (table in `cad/tmp/ir_probe8.out`, `ir_probe12.out`). Foot-bracket M3×20 → deck → shroud inserts coaxial; M3×12 up into switch housing/cage/sheds have ≥36 mm driver room under the deck.
- **Insertion paths:** deck drop, side-plate drop, hood drop/raise, both DS plates (motors out, shafts absent), main & counter shaft corridors, all 4 DS standoff inside bolt paths — clear.
- **Belts (7):** computed length vs nominal within ±0.01 mm, all coplanar (ΔY = 0); coaxial pivots keep center distance constant through swing.
- **Pulleys (5 files):** tooth counts 32/33/20/32 (16T resolves), REX bores, two captive-nut pockets r 5.4–8.5, M3×6 tip-to-flat recessed below root.
- **I²C:** 6 devices on 6 separate buses (CH I2C1 Pinpoint 0x31, CH I2C2 HuskyLens 0x32, EH I2C0–3 two 0x52 + two 0x29) — no shared address.
- **Rules (TU07 manual text):** R102 18 in = 45.70 cm → robot 444.0 × 447.6 × 441.6 mm (balls excluded; printed cradle adds ≤2.3 mm in X → 446.3). R401/R403.A numerals ≈ 2.25 in (5.70 cm) → 57.5 mm signs OK.
- **Software:** `HiveQueenLogicSelfTest` 273/273; `:TeamCode:compileDebugJavaWithJavac --offline` BUILD SUCCESSFUL.

## Files written by this review (nothing in `cad/3MF/v12`, Fusion, or baseline touched)

**UPDATE (user approved):** fixed shroud-left + lip adapter regenerated in `cad/3MF/v12/` via `cad/make_shroud_left_rev_mounts.py` (fixes now in the generator), `rex_retention_collars_10x.3mf` copied to `cad/3MF/v12/`, and both live Fusion bodies updated via `BaseFeature.updateBody` and saved (sensors lifted 0.2 mm: 0 mm³; wheel 5 vs adapter: 0 mm³). Flywheel: team runs a 96 mm GripForce Gecko (24 mm wide, 14 mm bore) instead of the Rhino — fits (see 22.1).

- `cad/out/ir_review/staged_3mf/` — `sprung_magazine_shroud_left_FIXED.3mf`, `lip_color_sensor_flipped_adapter_FIXED.3mf`, `rex_retention_collars_10x.3mf` (generator `cad/ir_stage_fixes.py`).
- `docs/HIVE_QUEEN_149_REX_SHAFT_CUT_SHEET.pdf` (20 cuts; generator `cad/build_rex_cut_sheet.py`).
- `cad/lego_substeps_catalog.py` — 17 substeps corrected (11.1, 11.2, 12.3, 14.3, 15.2, 16.2, 17.1, 18.1, 19.3, 20.1, 20.2, 21.2, 22.1, 22.2, 23.1, 24.1, 26.1) + P_SENSORS visibility.
- Probes: `cad/tmp/ir_*.py` / `.out` / `.json`.

---

## UPDATE Dec 30 — full step-order re-verification (live-CAD straight-path sweep)

Method: for every install unit of Stages 5–7 (21 magazine/intake units + 36 shooter/hood/sensor/sign units), each was withdrawn from its final position along ±X/±Y/±Z in 3 mm steps up to 210 mm against live B-Rep (`cad/tmp/ir_seq_probe*.py`, results `cad/tmp/ir_seq_blockers*.json`, `ir_seq2.json`, `ir_seq7.json`). A unit can go in at a given step iff some direction is blocked only by parts installed later. Compound checks: cage drop, M7 slide, DS-plate tubes. Belts/springs treated as flexible.

| Finding | Evidence | Fix (manual) |
|---|---|---|
| 142 mm Gecko 2 shaft cannot be fed in on the robot | needs 141 mm axial run; right-mid tower at 108 mm, Expansion Hub plate 54 mm, 3125 9 mm | Bench cage: deck + 3125 + feet + both shrouds + Gecko 2 (15.3, 16.1, 16.2) |
| Shrouds float if set in loose (user report) | no J-chute bolts; only deck inserts | Shrouds bolted under the deck on the bench (16.1) |
| Cage drop blocked by M7 | 20T hit at 18 mm, bare shaft 30 mm; 0 hits with 20T off + M7 ≥25 mm outboard | 17.1 pull 20T / slide M7 out; 17.2 re-seat (0 hits) |
| Step 11.2 vs cage / Gecko 1 | left stage-1 20T hits cage at 60 mm; left stub must enter from inboard (S1 cage blocks outboard at 33 mm) and Gecko 1 wheel blocks inboard path | 11.2 done after 17.2, before 18.2 |
| 16.1 timing | DS plate drops in only with J2 shaft + M8 out; Gecko 1 arm needs M8 out; right shroud needs Gecko 1 out | 18.1 saddle + DS plate → 18.2 Gecko 1 + pulleys + J2 from outboard → 18.3 M8 motor LAST (all 0 hits) |
| ballCount2 / throatColor access | bc2 blocked by M7 saddle at 18 mm; throat ~2 mm past Exp Hub | 3 shroud sensors fitted on the bench (16.1); cage+sensors drop 0 hits |
| lip sensor + adapter | wheel 5 3 mm above, funnel wing at side | fitted in 17.2, before 11.2 |
| Right DS tube (-60,240) | runs through a bore in the right foot bracket; boxed in once the plate is down | slide tube in from outboard before the right plate (21.2) |
| Left DS tubes | (-46,330) over M5 20T, (48,262) in front of main 20T | left tubes after left 20Ts + 260 belt (22.1); plates alone drop 0 hits |
| S6 4001 coupler | boxed in by servo + stub + bearing once the cradle is in | coupler onto right hood stub in 24.1, cradle slides on (24.2, 0 hits) |
| Everything else in 19.x–30.x | free direction exists in the written order | unchanged |

Manual: 64 substeps (old 16.3 merged; new 15.3/17.2/18.2/18.3), rebuilt PDF.
