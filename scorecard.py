"""Reviewer aid. Evaluates submitted files, never awards manual points."""
import ast
import hashlib
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
manifest = json.loads((root/'SHA256SUMS.json').read_text(encoding='utf8'))
allowed = {'trial/output/engine.py', 'trial/output/checks.py'}
seen = {p.relative_to(root).as_posix() for p in root.rglob('*')
        if p.is_file() and '.git' not in p.relative_to(root).parts}
mismatches = []
for name, digest in manifest.items():
    if name in allowed or name.startswith('reports/'):
        continue
    path = root / name
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        mismatches.append(name)
extras = sorted(seen - set(manifest) - {'SHA256SUMS.json'})
if mismatches or extras:
    print('Review required for changed or extra files:',sorted(mismatches),extras)
    sys.exit(1)
print('G: only the two candidate files and generated reports may differ from the listed files.')
for key, function in (('engine.py','solve'),('checks.py','verify')):
    path=root/'trial'/'output'/key
    tree=ast.parse(path.read_text(encoding='utf8'))
    funcs=[node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name==function]
    assert len(funcs)==1 and len(funcs[0].args.args)==1
    imports=[node.module if isinstance(node,ast.ImportFrom) else node.names[0].name
             for node in ast.walk(tree) if isinstance(node,(ast.Import,ast.ImportFrom))]
    prints=[node.lineno for node in ast.walk(tree) if isinstance(node,ast.Call)
            and isinstance(node.func,ast.Name) and node.func.id=='print']
    print('H:',key,'entry',function,'docstring',bool(ast.get_docstring(funcs[0])),
          'imports',imports,'direct print lines',prints)
data=json.loads((root/'reports/trial.json').read_text(encoding='utf8'))
print('E: rejected mutations', data['items']['E'].get('result',0), 'of 3')
print('F: review the invariant, isolation, boundaries and scale cost in rubric.md.')
print('Manual points outstanding: 20. This tool neither grades humans nor isolates code.')
