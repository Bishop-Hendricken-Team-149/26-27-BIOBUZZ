# CAD build pipeline

Fusion 360 must be open with the `HermesFusionBridge` add-in (it starts with Fusion and serves `http://127.0.0.1:18149`).

```bash
bash cad/build_pipeline.sh check            # import -> build -> drill -> gates -> fastening/COTS audits     ~9 min, nothing saved
bash cad/build_pipeline.sh full             # check + laser/print exports, mass, BOM, guide, print audit, save ~11 min
RENDER=1 bash cad/build_pipeline.sh full    # also re-render the doc figures                                 +2 min
```

- The cloud save name is `TARGET_NAME` in `cad/finalize_v12.py`; the run stops at the first failing gate or audit and never saves a
  failing model. Step outputs land in `cad/tmp/*.json` (gitignored); the audits are copied to `cad/out/`.
- Design numbers live in `cad/v12_design.py`; the builder is `cad/run_full_robot_upgrade.py`; holes are added by
  `cad/drill_fastener_holes.py` (plate joints need head room on the plate's far side; plates get clearance holes only).
- Laser-cut plates: `cad/export_laser.py` writes `cad/LASER/` (DXF in mm + STEP + `CUT_SPEC.md`); `cad/laser_dxf_check.py` measures
  hole ligaments on the DXFs (arc-aware).
- Where the time goes (full run): import 100 s, build 180 s, drill 60 s, gates 100 s, audits 70 s, laser + mass 45 s,
  print export 85 s, BOM/guide/print audit 10 s, save 35 s. Use `check` while iterating and `full` once at the end; quick
  what-if questions are answered faster by probing the open model than by rebuilding.
