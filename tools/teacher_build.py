"""Build site/teacher.json for the Teacher view.

Order: the TBCL character list (chars.xlsx), level by level: 1, 1*, 2, 2*, 3, 3*, 4, 4*, 5, 6, 7.
Blocks: TBCL's own three bands, 基礎 (1-3), 進階 (4-5), 精熟 (6-7).
Lessons: 8 characters each, built inside a block. Each lesson starts from the next character in
list order, then pulls in characters that form TBCL words with it (謝+謝, 電+腦 ...), allowing a
partner at most one level later, so a lesson teaches words rather than lone characters.
Per character: main pinyin, other readings, stroke count and Taiwan-standard stroke sequence (CNS11643).
"""
import json, collections, openpyxl, os

CNS = os.environ.get('CNS_DIR', '/home/claude/cnsdata/')
LEX = json.load(open('lex.json'))
WORDS = LEX['words']
LESSON = 8

cns2u = {}
for line in open(CNS + 'MapingTables/Unicode/CNS2UNICODE_Unicode BMP.txt', encoding='utf-8'):
    a = line.rstrip('\n').split('\t')
    if len(a) == 2: cns2u[a[0]] = chr(int(a[1], 16))
zy2py = {}
for line in open(CNS + 'Properties/CNS_pinyin_2.txt', encoding='utf-8'):
    a = line.rstrip('\n').split('\t')
    if len(a) >= 2: zy2py[a[0]] = a[1]
readings = collections.defaultdict(list)
for line in open(CNS + 'Properties/CNS_phonetic.txt', encoding='utf-8'):
    a = line.rstrip('\n').split('\t')
    if len(a) == 2 and a[0] in cns2u and a[1] in zy2py:
        c = cns2u[a[0]]
        if zy2py[a[1]] not in readings[c]: readings[c].append(zy2py[a[1]])
strokes, seqs = {}, {}
for fn, dst in (('CNS_stroke.txt', strokes), ('CNS_strokes_sequence.txt', seqs)):
    for line in open(CNS + 'Properties/' + fn, encoding='utf-8'):
        a = line.rstrip('\n').split('\t')
        if len(a) == 2 and a[0] in cns2u: dst.setdefault(cns2u[a[0]], a[1])

rows = list(openpyxl.load_workbook('chars.xlsx', read_only=True).worksheets[0].iter_rows(values_only=True))[1:]
LV = ['1', '1*', '2', '2*', '3', '3*', '4', '4*', '5', '6', '7']
BLOCK = {'基礎': 0, '進階': 1, '精熟': 2}
chars = []          # (char, level label, level index, block)
VAR = {}            # TBCL lists some variant pairs as 台／臺: the first is the page, the rest are shown as variants
ALIAS = {}
for r in sorted(rows, key=lambda r: r[0]):
    lab = r[3].replace('第', '').replace('級', '')
    forms = [x for x in r[1].replace('/', '／').split('／') if x]
    chars.append((forms[0], lab, LV.index(lab), BLOCK[r[2]]))
    VAR[forms[0]] = forms[1:]
    for f in forms[1:]: ALIAS[f] = forms[0]
info = {c: (lab, li, b) for c, lab, li, b in chars}

# main reading: the reading the sentence bank uses most (toned readings first, so 謝謝 xièxie
# doesn't make 謝 neutral); else the single-character TBCL word; else the first CNS reading.
TONES = set('āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ')
use = collections.defaultdict(collections.Counter)
for snt in json.load(open('data.json'))['S']:
    for t in snt['t']:
        if len(t) > 1 and t[1]:
            sy = t[1].split(' ')
            if len(sy) == len(t[0]):
                for k, (ch, p) in enumerate(zip(t[0], sy)):
                    if k and t[0][k - 1] == ch and not (TONES & set(p)): continue   # 謝謝/媽媽: 2nd syllable's neutral tone isn't the citation reading
                    use[ch][p.lower()] += 1
import unicodedata
def bare_s(p): return ''.join(ch for ch in unicodedata.normalize('NFD', p) if not unicodedata.combining(ch)).replace('ü', 'u')
FIXED = {'一': 'yī', '不': 'bù'}          # citation tones, not the sandhi forms used in sentences
def main_py(c):
    if c in FIXED: return FIXED[c]
    u = use.get(c)
    if u:
        return u.most_common(1)[0][0]
    if c in WORDS and ' ' not in WORDS[c]['py']: return WORDS[c]['py']
    return readings[c][0] if readings.get(c) else ''

# links between characters that appear together in TBCL words
link = collections.defaultdict(float)
for w, e in WORDS.items():
    cs = [c for c in dict.fromkeys(ALIAS.get(x, x) for x in w) if c in info]
    if len(cs) < 2: continue
    wt = 1 / (1 + float(e.get('n') or 1))
    for a in cs:
        for b in cs:
            if a != b: link[a, b] += wt

# 365 lessons in total (one a day for a year). Lessons grow through the year: about 4 characters
# at the start, about 13 at the end. A lesson never mixes bands, so each band's share of the ramp
# is rescaled to fit its characters exactly.
TOTAL, FIRST, LAST = 365, 4, 13
raw = [FIRST + (LAST - FIRST) * k / (TOTAL - 1) for k in range(TOTAL)]
nb = [sum(1 for x in chars if x[3] == bi) for bi in range(3)]
def fit(sz, n):
    """Rescale a growing list of lesson sizes to sum to n, keeping it non-decreasing."""
    tot = sum(sz); acc = 0; out = []; prev = 0
    for x in sz:
        acc += x; cur = round(acc * n / tot); out.append(cur - prev); prev = cur
    return out
sizes, k = [], 0
for bi in range(3):
    if bi < 2:
        j, tot = k, 0
        while tot < nb[bi]: tot += raw[j]; j += 1
        if tot - nb[bi] > raw[j - 1] / 2: j -= 1          # stop at the closer lesson boundary
    else:
        j = TOTAL
    sizes.append(fit(raw[k:j], nb[bi])); k = j
blocks = [[], [], []]
done = set()
for bi in range(3):
    order = [c for c, lab, li, b in chars if b == bi]
    want = iter(sizes[bi])
    for anchor in order:
        if anchor in done: continue
        size = next(want)
        lesson = [anchor]; done.add(anchor)
        alv = info[anchor][1]
        while len(lesson) < size:
            best, bw = None, 0
            for c in order:
                if c in done or info[c][1] > alv + 2: continue      # +2 index = one full level (e.g. 1 -> 2)
                w = sum(link[m, c] for m in lesson)
                if w > bw: best, bw = c, w
            if best is None:
                best = next((c for c in order if c not in done), None)
                if best is None: break
            lesson.append(best); done.add(best)
        blocks[bi].append(lesson)

K = {}
for c, lab, li, b in chars:
    mp = main_py(c)
    K[c] = [mp, [r for r in readings.get(c, []) if r != mp], strokes.get(c, 0) and int(strokes[c]), seqs.get(c, ''), lab, VAR[c]]
out = {'B': [['基礎', 'Basic', blocks[0]], ['進階', 'Intermediate', blocks[1]], ['精熟', 'Advanced', blocks[2]]], 'K': K}
json.dump(out, open(os.environ.get('TEACHER_OUT', '../site/teacher.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('chars', len(K), 'lessons', [len(b) for b in blocks], 'no stroke data', [c for c in K if not K[c][3]][:20])
for bi in range(3):
    print(out['B'][bi][0], [''.join(l) for l in blocks[bi][:6]])
