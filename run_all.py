from pathlib import Path
import json
import subprocess
import sys

if not __debug__:
    raise SystemExit('Run with assertions enabled')
root=Path(__file__).resolve().parent
for label in ['starter','trial','reference']:
    r=subprocess.run([sys.executable,'-I','-B','tests/verify.py',label],cwd=root,timeout=60)
    report=json.loads((root/'reports'/(label+'.json')).read_text(encoding='utf8'))
    expected=1 if label=='starter' else 0
    if r.returncode!=expected or report['exit']!=expected or (label=='starter' and not report['blocking']):
        raise SystemExit('Unexpected result '+label)
print('All local variants reproduced', flush=True)
if (root/'scorecard.py').is_file() and (root/'SHA256SUMS.json').is_file():
    subprocess.run([sys.executable,'-I','-B','scorecard.py'],cwd=root,timeout=15,check=True)
