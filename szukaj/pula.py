"""LOST: stara pula (stałe numery P) + nowe z kand_*.json na końcu; kryteria domyślne 1/3/5/7, min 100 cykli, min 1 LOST, 0 powtórek."""
import sys, json
R, name, target, kand = sys.argv[1:5]
pf = f'{R}/pool_{name}_{target}.json'; od = json.load(open(pf)); old = od['pool']; nr0 = od.get('nr') or list(range(1, len(old) + 1))
models = json.load(open(kand))['models']; ks = {json.dumps(m, ensure_ascii=False) for m in old}
nowe = [m for m in models if json.dumps(m, ensure_ascii=False) not in ks]; top = max(nr0)
sys.path.insert(0, R); sys.argv = ['search.py']; import search as SR
od.update({'seedN': len(SR.seed_codes()), 'rules': [[200, 1], [300, 3], [400, 5], [None, 7]], 'minCyc': 100, 'minBust': 1, 'maxClose': 0,
           'nr': nr0 + list(range(top + 1, top + 1 + len(nowe))), 'przed': {'n': len(old), 'max': top, 'seedN': od.get('seedN')}, 'pool': old + nowe})
for k in ('zmiana', 'przyciete'): od.pop(k, None)
json.dump(od, open(pf, 'w'), ensure_ascii=False, separators=(',', ':'))
print(f'{name} {target}: stara pula {len(old)} (do P{top}) — z nich spełnia {len(models) - len(nowe)} · nowe P{top + 1}–P{top + len(nowe)} ({len(nowe)})')
