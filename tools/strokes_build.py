"""Stroke numbers on the big character in the For-teaching view.

Stroke shapes come from Make Me a Hanzi (hanzi-writer-data, Arphic Public License), which follows
mainland China's character forms and stroke order. The Taiwan stroke order is taken from 全字庫
(CNS11643): one stroke type per stroke (1 橫/提, 2 豎, 3 撇, 4 點/捺, 5 折).

For each character with the same stroke count in both, every Taiwan stroke is matched to a
Make Me a Hanzi stroke whose direction fits its type:
  * same order where possible;
  * a stroke may move at most 2 places, at most 4 strokes may move, and strokes of the same type
    keep their relative order, and a moved stroke must be the only one of its type within 2 places (Taiwan/mainland order differences such as 必, 皮, 出, the 點/撇 of 戈);
  * a 橫/提 drawn leftward in the mainland form (撇 there, e.g. 比 北 老 化 反) is numbered at its
    other end, where the Taiwan stroke starts.
Characters with a different stroke count (艹 辶 者 以 …) keep the stroke list instead.
Writes site/strokes/<hex>.json = {"s": [svg paths], "m": [[x, y] start of each stroke],
"d": [stroke centre lines, used to animate each stroke being written]} and
adds the covered characters to site/teacher.json as "SO".
"""
import json, math, os
import numpy as np
from scipy.optimize import linear_sum_assignment
HWD = os.environ.get('HWD', '/tmp/hwd/package')
OUT = os.environ.get('STROKES_OUT', '../site/strokes')
TJ = os.environ.get('TEACHER_JSON', '../site/teacher.json')
t = json.load(open(TJ))

def inr(a, lo, hi):
    a %= 360; lo %= 360; hi %= 360
    return lo <= a <= hi if lo <= hi else (a >= lo or a <= hi)
def fit(tp, med):
    """0 = fits as drawn, 1 = fits drawn the other way round, None = does not fit"""
    a, b = med[0], med[-1]
    ang = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))      # 0 right, 90 down
    L = math.dist(a, b)
    if tp == '1':
        if inr(ang, -70, 25) or (L < 200 and inr(ang, 25, 50)): return 0
        return 1 if inr(ang, 120, 190) else None
    if tp == '2': return 0 if inr(ang, 55, 125) else None
    if tp == '3': return 0 if inr(ang, 55, 230) else None
    if tp == '4': return 0 if (L < 170 or inr(ang, 10, 85) or (L < 260 and inr(ang, 10, 140)) or (L < 420 and inr(ang, -85, 25))) else None
    return 0

def match(seq, med):
    n = len(seq); C = np.full((n, n), 1e6); F = {}
    for i, tp in enumerate(seq):
        for j in range(max(0, i - 2), min(n, i + 3)):
            o = fit(tp, med[j])
            if o is not None: C[i, j] = abs(i - j) + 0.3 * o; F[i, j] = o
    r, p = linear_sum_assignment(C)
    if C[r, p].sum() >= 1e6 or sum(i != j for i, j in enumerate(p)) > 4: return None
    for i in range(n):
        for k in range(i + 1, n):
            if seq[i] == seq[k] and p[i] > p[k]: return None
        # a moved stroke must be the only one of its type nearby, or the match is a guess (e.g. 出)
        if p[i] != i and seq[max(0, i - 2):i + 3].count(seq[i]) > 1: return None
    return [(int(j), F[i, j]) for i, j in enumerate(p)]

os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
ok = []
for c, k in t['K'].items():
    f = os.path.join(HWD, c + '.json')
    if not os.path.exists(f) or not k[3]: continue
    d = json.load(open(f))
    if len(d['strokes']) != len(k[3]): continue
    m = match(k[3], d['medians'])
    if not m: continue
    json.dump({'s': [d['strokes'][j] for j, _ in m], 'm': [d['medians'][j][-1 if o else 0] for j, o in m],
               'd': [d['medians'][j][::-1] if o else d['medians'][j] for j, o in m]},
              open(os.path.join(OUT, '%x.json' % ord(c)), 'w'), separators=(',', ':'))
    ok.append(c)
t['SO'] = ''.join(ok)
json.dump(t, open(TJ, 'w'), ensure_ascii=False, separators=(',', ':'))
print('stroke numbers for', len(ok), 'of', len(t['K']), 'characters')
