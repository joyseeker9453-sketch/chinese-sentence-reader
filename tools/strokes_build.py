"""Stroke numbers on the big character in the Teacher view.

Stroke shapes come from Make Me a Hanzi (hanzi-writer-data, Arphic Public License), which follows
mainland China's character forms. A character is used only when its stroke count matches the
Taiwan standard (CNS11643) and every stroke's direction fits its Taiwan stroke type in order
(1 橫/提, 2 豎, 3 撇, 4 點/捺, 5 折). Anything else keeps the stroke list instead.
Writes site/strokes/<hex>.json = {"s": [svg paths], "m": [[x, y] start of each stroke]} and
adds the list of covered characters to site/teacher.json as "SO".
"""
import json, math, os
HWD = os.environ.get('HWD', '/tmp/hwd/package')
OUT = os.environ.get('STROKES_OUT', '../site/strokes')
TJ = os.environ.get('TEACHER_JSON', '../site/teacher.json')
t = json.load(open(TJ))

def inr(a, lo, hi):
    a %= 360; lo %= 360; hi %= 360
    return lo <= a <= hi if lo <= hi else (a >= lo or a <= hi)
def fits(tp, med):
    a, b = med[0], med[-1]
    ang = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))      # screen angle: 0 right, 90 down
    L = math.dist(a, b)
    if tp == '1': return inr(ang, -70, 25)
    if tp == '2': return inr(ang, 55, 125)
    if tp == '3': return inr(ang, 95, 230)
    if tp == '4': return L < 170 or inr(ang, 10, 85) or (L < 320 and inr(ang, -70, 25))   # dots, 捺, 氵's rising stroke
    return True

os.makedirs(OUT, exist_ok=True)
ok = []
for c, k in t['K'].items():
    f = os.path.join(HWD, c + '.json')
    if not os.path.exists(f) or not k[3]: continue
    d = json.load(open(f))
    if len(d['strokes']) != len(k[3]): continue
    if not all(fits(tp, m) for tp, m in zip(k[3], d['medians'])): continue
    json.dump({'s': d['strokes'], 'm': [m[0] for m in d['medians']]},
              open(os.path.join(OUT, '%x.json' % ord(c)), 'w'), separators=(',', ':'))
    ok.append(c)
t['SO'] = ''.join(ok)
json.dump(t, open(TJ, 'w'), ensure_ascii=False, separators=(',', ':'))
print('stroke numbers for', len(ok), 'of', len(t['K']), 'characters')
