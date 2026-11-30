"""Validate details/icons/icon-manifest.json. Run from repo root: python3 details/icons/validate-manifest.py"""
import json, os, sys
M = json.load(open('details/icons/icon-manifest.json'))
errs = []
def exists_exact(p):
    cur = '.'
    for part in p.split('/'):
        if part not in os.listdir(cur): return False
        cur = os.path.join(cur, part)
    return True
ids = [e['id'] for e in M]
for d in {i for i in ids if ids.count(i) > 1}: errs.append(f'duplicate id: {d}')
keys = {'id','path','description','category','aliases','keywords','legacyPaths'}
for e in M:
    if set(e) != keys: errs.append(f"{e.get('id')}: bad keys {sorted(set(e) ^ keys)}")
    p = e['path']
    if p.startswith('/'): errs.append(f'{p}: leading slash')
    if not exists_exact(p): errs.append(f'{p}: missing (exact case)')
    if os.path.splitext(os.path.basename(p))[0] != e['id']: errs.append(f"{p}: filename != id {e['id']}")
    if p.split('/')[2] != e['category']: errs.append(f"{p}: folder != category {e['category']}")
on_disk = {os.path.join(r, f) for r, _, fs in os.walk('details/icons') for f in fs
           if f.endswith(('.png', '.svg'))}
listed = {'./' + e['path'] if False else e['path'] for e in M}
for f in sorted(on_disk - listed): errs.append(f'unlisted file: {f}')
print(f'{len(M)} entries, {len(set(ids))} unique ids, {len(on_disk)} icon files on disk')
print('PASS' if not errs else 'FAIL\n' + '\n'.join(errs))
sys.exit(1 if errs else 0)
