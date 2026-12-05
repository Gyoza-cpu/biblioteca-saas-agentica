#!/usr/bin/env python3
"""Hook PostToolUse: dopo Edit/Write su data/*.jsonl esegue validate; exit 2 se fallisce."""
import json, os, subprocess, sys

try:
    ev = json.load(sys.stdin)
except Exception:
    sys.exit(0)
path = (ev.get("tool_input") or {}).get("file_path", "") or ""
norm = path.replace("\\", "/")
if "/data/" not in norm or not norm.endswith(".jsonl"):
    sys.exit(0)
root = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
r = subprocess.run([sys.executable, "-I", os.path.join(root, "scripts", "wbs.py"), "validate"],
                   capture_output=True, text=True)
if r.returncode != 0:
    sys.stderr.write("validate fallito dopo la modifica di " + path + ":\n" + r.stdout[-3000:])
    sys.exit(2)
sys.exit(0)
