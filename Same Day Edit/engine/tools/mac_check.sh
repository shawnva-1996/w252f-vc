#!/usr/bin/env bash
# One-command Mac readiness check for the SDE engine (no Claude needed, ~10-15 min, synthetic media only).
#   bash "Same Day Edit/engine/tools/mac_check.sh" [work root, default ~/SDE_rehearsal]
# Prints the doctor result and the measured rehearsal timings; full report in <root>/rehearsal_report.json.
set -euo pipefail
ENG="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="${1:-$HOME/SDE_rehearsal}"
command -v ffmpeg >/dev/null || { echo "ffmpeg missing: brew install ffmpeg"; exit 1; }
python3 -c "import numpy, PIL, cv2" 2>/dev/null || python3 -m pip install --user -q numpy pillow opencv-python-headless
mkdir -p "$ROOT"
python3 "$ENG/sde_run.py" doctor --work "$ROOT/doctor" | tee "$ROOT/doctor.json"
rm -rf "$ROOT/reh"
time python3 "$ENG/rehearsal/run_rehearsal.py" --root "$ROOT/reh" > "$ROOT/rehearsal_log.txt" 2>&1 || true
python3 - "$ROOT/reh/rehearsal_report.json" <<'EOF'
import json, sys
r = json.load(open(sys.argv[1])); S = r.get('steps', r)
keys = ['ingest_round1', 'render_all_1', 'resume_machine2', 'T_ingest_late', 'T_render_changed', 'T_assemble_qa', 'T_total_to_checked_master_s']
for k in keys:
    v = S.get(k)
    print(k, v[1] if isinstance(v, list) else v)
qa = S.get('T_assemble_qa', [{}])[0]
print('qa_pass', qa.get('qa_pass'), 'fails', qa.get('fails'))
EOF
