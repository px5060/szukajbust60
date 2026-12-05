"""LOST: wszystkie kombinacje (run_cfgA), limity 1/3/5/7, min 100 cykli, 0 powtórek (LOST nigdy od razu po LOST-cie), ≥1 LOST → kand_<t>_<cel>.json"""
import sys, json, time, numpy as np
R, name, target, out = sys.argv[1:5]; sys.path.insert(0, R); sys.argv = ['search.py']
import search as SR
from engine import *
RULES = [(200, 1), (300, 3), (400, 5), (None, 7)]
codes = SR.seed_codes(); al, step, trig = SR.specs(name)
X = np.array([al.index(c) for c in codes], np.int64); y = np.array([c[TARGET_POS[target]] == '1' for c in al], np.uint8)
STAB, SL = SR.tabs([s for _, s in step], al); TTAB, TL = SR.tabs(trig, al)
ser = np.array([t == 'SERIA' for t, _ in step]); split = int(len(X) * SR.SPLIT)
A = np.array([(a, x) for a in range(len(step)) for x in (range(1, 6) if ser[a] else (1,))], np.int64); nb = len(trig)
t0 = time.time(); keep = []
for i in range(0, len(A), 200):
    a = A[i:i + 200]
    g = np.stack(np.meshgrid(np.arange(len(a)), np.arange(nb), np.arange(1, 8), indexing='ij'), -1).reshape(-1, 3)
    cfg = np.stack([a[g[:, 0], 0], g[:, 1], a[g[:, 0], 1], g[:, 2]], 1).astype(np.int64)
    OUT = np.zeros((len(cfg), NA), np.int64); run_cfgA(STAB, SL, TTAB, TL, cfg, X, y, len(X), split, SR.GAP, OUT)
    cyc = OUT[:, 1] + OUT[:, 2]; bu = OUT[:, 2]; cl = OUT[:, 17]; lim = np.full(len(cfg), -1)
    for mc, mb in reversed(RULES):
        lim[cyc <= mc if mc is not None else cyc >= 0] = mb
    ok = (cyc >= 100) & (bu <= lim) & (bu >= 1) & (cl == 0)
    keep.append(np.concatenate([cfg[ok], cyc[ok, None], bu[ok, None]], 1))
K = np.concatenate(keep); K = K[np.lexsort((-K[:, 4], K[:, 5] / K[:, 4]))]
print(f'{name} {target}: {len(A) * nb * 7:,} kombinacji w {time.time()-t0:.0f}s · 1/3/5/7, 0 powtórek, ≥1 LOST: {len(K):,} · wg LOST: ' +
      ' · '.join(f'{b}: {(K[:, 5] == b).sum():,}' for b in range(1, 8) if (K[:, 5] == b).any()), flush=True)
json.dump({'models': [[step[r[0]][0][0], step[r[0]][1], int(r[2]), trig[r[1]], int(r[3])] for r in K], 'cyc': K[:, 4].tolist(), 'bu': K[:, 5].tolist()},
          open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
