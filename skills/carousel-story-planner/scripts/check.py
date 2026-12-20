"""Use Node when it starts successfully, otherwise use the bundled Python validator."""
from pathlib import Path
import shutil
import subprocess
import sys

if len(sys.argv) != 2:
    raise SystemExit('Usage: python3 scripts/check.py brief.json')
here = Path(__file__).resolve().parent
node = shutil.which('node')
if node:
    try:
        ready = subprocess.run([node, '--version'], capture_output=True, timeout=8)
        if ready.returncode == 0:
            result = subprocess.run([node, here/'validate.cjs', sys.argv[1]])
            if result.returncode >= 0:
                raise SystemExit(result.returncode)
    except (OSError, subprocess.TimeoutExpired):
        pass
print('Node unavailable. Using Python validation.', flush=True)
raise SystemExit(subprocess.run([sys.executable, here/'validate.py', sys.argv[1]]).returncode)
