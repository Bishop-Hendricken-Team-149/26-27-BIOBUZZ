#!/bin/bash
# HIVE-QUEEN CAD pipeline (Fusion 360 must be running with the HermesFusionBridge add-in).
#   bash cad/build_pipeline.sh check            fresh import -> build -> drill -> gates -> fastening/COTS audits   (~8 min)
#   bash cad/build_pipeline.sh full             check + laser/print exports, mass, BOM, guide, print audit, cloud save (~10.5 min)
#   RENDER=1 bash cad/build_pipeline.sh full    also re-renders the doc figures (+2 min)
# The save target is TARGET_NAME in cad/finalize_v12.py. Every step's output lands in cad/tmp/*.json; the run stops at the
# first failing gate/audit and never saves a failing model.
set -u
MODE=${1:-check}
cd "$(dirname "$0")/.."
R=$(pwd -W 2>/dev/null || pwd)
SCR=${TMPDIR:-$LOCALAPPDATA/Temp}
T0=$(date +%s)
step() { echo "[$(( $(date +%s) - T0 ))s] $*"; }
fus() {  # fus <script> <timeout> <out>
  timeout "$2" python cad/fusion_cli.py run-file "$1" --timeout $(( $2 - 20 )) > "$3" 2>&1
}
mkdir -p cad/tmp
(python cad/pipeline/modal_watch.py 300 > cad/tmp/modal.log 2>&1 &)
step "import";  fus cad/pipeline/import_base.py 600 cad/tmp/import.json
sleep 3
step "build";   fus cad/run_full_robot_upgrade.py 900 cad/tmp/v12_run.json
python -c "import json;d=json.load(open('cad/tmp/v12_run.json'));print('BUILD', d.get('status'), d.get('bodies'), 'multi', d.get('multi_lumps'), 'tiny', d.get('tiny_bodies'))" || { echo "BUILD FAILED"; exit 1; }
step "drill";   fus cad/drill_fastener_holes.py 1800 cad/tmp/drill.json
python -c "import json;d=json.load(open('cad/tmp/drill.json'));print('DRILL', {k:v for k,v in d.items() if k not in ('holes','detail','by_radius','skipped_no_head_room','thin_log','thin_nut_log','insert_wall_log')}, 'no-head-room', len(d.get('skipped_no_head_room',[])))"
step "gates";   fus cad/verify_v12_gates.py 1200 cad/tmp/gates.json
python - <<'PY' || { echo "GATES FAILED"; exit 1; }
import json, sys
d = json.load(open('cad/out/v12_gate_report.json'))
bad = {k: d[k] for k in d if k.endswith('_pass') and not d[k]}
print('GATES', d['all_quantitative_pass'], bad); sys.exit(0 if d['all_quantitative_pass'] else 1)
PY
step "audits";  fus cad/fastening_audit.py 600 cad/tmp/fa.json; fus cad/cots_mount_audit.py 600 cad/tmp/cots_a.json
cp cad/tmp/fa.json cad/out/fastening_audit.json; cp cad/tmp/cots_a.json cad/out/cots_mount_audit.json
python - <<'PY' || { echo "AUDITS FAILED - not saving"; exit 1; }
import json, sys
fa = json.load(open('cad/out/fastening_audit.json')); co = json.load(open('cad/out/cots_mount_audit.json'))
bad_c = [k for k, v in co.items() if v.get('screw_paths', 0) == 0 and 'g407_lip_gate_assembly' not in k]
print('AUDIT fastening checked', fa['checked'], 'unfastened', fa['unfastened'], 'pivoting', len(fa['pivoting_on_bores']), 'cots-without-paths', bad_c)
sys.exit(0 if not fa['unfastened'] and not bad_c else 1)
PY
[ "$MODE" = "check" ] && { step "check done (no exports, not saved)"; exit 0; }
step "laser";   fus cad/export_laser.py 400 cad/tmp/laser.json
python -c "import json,sys;d=json.load(open('cad/out/laser_export.json'));bad=[k for k,v in d.items() if not (isinstance(v,dict) and v['flat_2d'] and v['dxf'] and v['step'])];print('LASER',len(d),'bad',bad);sys.exit(1 if bad or len(d)!=5 else 0)" || { echo "LASER EXPORT FAILED - not saving"; exit 1; }
(cd "$SCR" && uv run -q --with ezdxf --with shapely python "$R/cad/laser_dxf_check.py") > cad/tmp/laser_dxf_check.txt 2>&1 || { echo "LASER DXF CHECK FAILED"; cat cad/tmp/laser_dxf_check.txt; exit 1; }
(cd "$SCR" && uv run -q --with ezdxf --with matplotlib python "$R/cad/package_laser.py") || { echo "LASER PACKAGE FAILED"; exit 1; }
step "mass";    fus cad/mass_cg_v12.py 600 cad/tmp/mass.json; cp cad/tmp/mass.json cad/out/v12_mass_cg.json
if [ "${RENDER:-0}" = "1" ]; then step "render"; fus cad/render_v12.py 600 cad/tmp/render.json; fi
step "export";  fus cad/export_v12.py 1700 cad/tmp/export.json
(cd "$SCR" && uv run -q --with trimesh --with lxml --with networkx --with numpy python "$R/cad/build_sign_3mf.py") > cad/tmp/sign.log 2>&1
fus cad/pipeline/extract_parts.py 400 cad/tmp/extract.json
(cd "$SCR" && uv run -q --with openpyxl python "$R/cad/build_bom_v12.py") > cad/tmp/bom.log 2>&1 || { echo "BOM FAILED"; cat cad/tmp/bom.log; exit 1; }; tail -2 cad/tmp/bom.log
python cad/build_guide_v12.py | tail -1 || { echo "BUILD GUIDE FAILED"; exit 1; }
(cd "$SCR" && uv run -q --with trimesh --with lxml --with networkx --with numpy python "$R/cad/print_audit.py") > cad/tmp/print.json 2>&1
python -c "import json,sys;d=json.load(open('cad/tmp/print.json'));print('PRINT',d['files'],d['ok'],d['problems']);sys.exit(0 if d['files']==d['ok'] else 1)" || { echo "PRINT FAILED - not saving"; exit 1; }
step "save";    fus cad/finalize_v12.py 900 cad/tmp/finalize.json
python -c "import json;d=json.load(open('cad/tmp/finalize.json'));print('SAVE', d.get('save'), d.get('doc_name'))"
step "done"
