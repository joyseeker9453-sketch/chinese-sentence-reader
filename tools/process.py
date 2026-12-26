import os
"""Turn sentences.txt + TBCL lexicon + CNS11643 properties into data.json for the page."""
import json, re, sys, unicodedata, collections
from pypinyin import pinyin as pyp, Style

LEX = json.load(open('lex.json'))
WORDS, CHARS = LEX['words'], LEX['chars']
CNS = '/home/claude/cnsdata/'

# ---- CNS11643: unicode map, readings, strokes ----------------------------
cns2u = {}
for line in open(CNS + 'MapingTables/Unicode/CNS2UNICODE_Unicode BMP.txt', encoding='utf-8'):
    a = line.rstrip('\n').split('\t')
    if len(a) == 2:
        cns2u[a[0]] = chr(int(a[1], 16))
zy2py = {}
for line in open(CNS + 'Properties/CNS_pinyin_2.txt', encoding='utf-8'):
    a = line.rstrip('\n').split('\t')
    if len(a) >= 2:
        zy2py[a[0]] = a[1]
readings = collections.defaultdict(list)
for line in open(CNS + 'Properties/CNS_phonetic.txt', encoding='utf-8'):
    a = line.rstrip('\n').split('\t')
    if len(a) == 2 and a[0] in cns2u and a[1] in zy2py:
        c = cns2u[a[0]]
        if zy2py[a[1]] not in readings[c]:
            readings[c].append(zy2py[a[1]])
strokes, seqs = {}, {}
for fn, dst in (('CNS_stroke.txt', strokes), ('CNS_strokes_sequence.txt', seqs)):
    for line in open(CNS + 'Properties/' + fn, encoding='utf-8'):
        a = line.rstrip('\n').split('\t')
        if len(a) == 2 and a[0] in cns2u:
            dst.setdefault(cns2u[a[0]], a[1])

# ---- pinyin syllable splitting -------------------------------------------
def bare(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn')
    return s.replace('ü', 'v').lower()

SYL = {bare(p) for p in zy2py.values()} | {'r'}
TONE = set('āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ')

def split_py(py, n, w=None):
    """Split a word's pinyin into exactly n syllables (keeps tone marks).
    With the word given, prefer pieces that match each character's own CNS readings
    (so 蛋糕 dàngāo -> dàn gāo, not dàng āo)."""
    s = re.sub(r"[\s'’\-]", '', py)
    nf = unicodedata.normalize('NFC', s)
    L = len(nf)
    from functools import lru_cache
    @lru_cache(None)
    def go(i, k):
        if i == L:
            return [] if k == 0 else None
        if k == 0:
            return None
        js = list(range(min(L, i + 6), i, -1))
        if w and len(w) == n:
            own = {bare(r) for r in readings.get(w[n - k], [])}
            js.sort(key=lambda j: bare(nf[i:j]) not in own)   # stable: matches first, longest first
        for j in js:
            piece = nf[i:j]
            if bare(piece) in SYL and sum(ch in TONE for ch in piece) <= 1:
                rest = go(j, k - 1)
                if rest is not None:
                    return [piece] + rest
        return None
    return go(0, n)

HAN = re.compile(r'[\u3400-\u9fff]')
PUNCT = set('，。？！、：；「」……')

flags = []

def char_level(c):
    return CHARS.get(c, {'lv': '表外', 'n': 8})

def word_info(w):
    """level / per-char pinyin for one Han word."""
    if w in WORDS:
        e = WORDS[w]
        syl = split_py(e['py'], len(w), w)
        if syl is None:
            flags.append(('split', w, e['py']))
            syl = [p[0] for p in pyp(w, style=Style.TONE)]
        return {'lv': e['lv'], 'n': e['n'], 'py': syl, 'tbcl': True}
    # not in TBCL: level = hardest character; pinyin from TBCL sub-words, then CNS
    n_max, lv_max = 0, '1'
    for c in w:
        cl = char_level(c)
        if cl['n'] > n_max:
            n_max, lv_max = cl['n'], cl['lv']
    syl, i = [], 0
    while i < len(w):
        for j in range(len(w), i, -1):
            sub = w[i:j]
            if j - i > 1 and sub in WORDS:
                s2 = split_py(WORDS[sub]['py'], len(sub), sub)
                if s2:
                    syl += s2; i = j; break
        else:
            c = w[i]
            guess = pyp(w, style=Style.TONE)[i][0] if len(pyp(w, style=Style.TONE)) == len(w) else pyp(c, style=Style.TONE)[0][0]
            cands = readings.get(c, [])
            if c in WORDS and len(c) == 1:
                pick = split_py(WORDS[c]['py'], 1)[0]
            elif guess in cands or not cands:
                pick = guess
            else:
                pick = cands[0]
            if len(cands) > 1:
                flags.append(('heteronym', w, c, pick, cands))
            syl.append(pick); i += 1
    return {'lv': lv_max, 'n': n_max, 'py': syl, 'tbcl': False}

NUMPREV = set('零一二三四五六七八九十百千萬兩第期')
def tone(sy):
    for ch in sy:
        if ch in 'àèìòùǜ': return 4
        if ch in 'āēīōūǖ': return 1
        if ch in 'áéíóúǘ': return 2
        if ch in 'ǎěǐǒǔǚ': return 3
    return 0
def sandhi(toks):
    seq = [(t, k) for t in toks if 'py' in t for k in range(len(t['w']))]
    for i, (t, k) in enumerate(seq):
        c, sy = t['w'][k], t['py'][k]
        nxt = seq[i + 1] if i + 1 < len(seq) else None
        # only sandhi across tokens that are adjacent (no punctuation between)
        if nxt and nxt[0] is not t:
            ids = [id(x) for x in toks]
            a, b = ids.index(id(t)), ids.index(id(nxt[0]))
            if b != a + 1: nxt = None
        if not nxt: continue
        nt = tone(nxt[0]['py'][nxt[1]])
        if c == '不' and sy == 'bù' and nt == 4:
            t['py'][k] = 'bú'
        if c == '一' and sy == 'yī' and not t.get('ov'):
            prev = seq[i - 1] if i > 0 else None
            if prev and prev[0]['w'][prev[1]] in NUMPREV: continue
            if nxt[0]['w'][nxt[1]] in '一二三四五六七八九十': continue
            t['py'][k] = 'yí' if nt in (4, 0) else 'yì'

POSRANK = {'V': 0, 'N': 1, 'A': 2}

# A sentence can offer a choice of words: [菲律賓人/PN;印尼人/PN] in the Chinese and [Filipino;Indonesian]
# at the same place in each translation. The first option is the sentence as it is normally shown.
GRP = re.compile(r'\[([^\[\]]*;[^\[\]]*)\]')
def expand(line):
    groups = GRP.findall(line)
    if not groups: return [line], []
    n = len(groups[0].split(';'))
    assert all(len(g.split(';')) == n for g in groups), line
    zh_groups = GRP.findall(line.split('|')[0])
    labels = ['·'.join(re.sub(r'\{.*?\}|/.*$', '', g.split(';')[k]) for g in zh_groups) for k in range(n)]
    return [GRP.sub(lambda m: m.group(1).split(';')[k], line) for k in range(n)], labels

def parse(path):
    out, meta = [], None
    for raw in open(path, encoding='utf-8'):
        line = raw.strip()
        if not line or line.startswith('# '):
            continue
        if line.startswith('## '):
            meta = [x.strip() for x in line[3:].split('|')]
            continue
        lines, labels = expand(line)
        recs = [parse_one(l, meta) for l in lines]
        if labels: recs[0]['alt'] = [(labels[0], dict(recs[0]))] + list(zip(labels[1:], recs[1:]))
        out.append(recs[0])
    return out

def parse_one(line, meta):
    if True:
        parts = [x.strip() for x in line.split('|')]
        zh, en = parts[0], parts[1]
        tr = {}
        for extra in parts[2:]:            # optional "id=..." / "vi=..." translations
            k, _, v = extra.partition('=')
            if v.strip(): tr[k.strip()] = v.strip()
        toks = []
        for t in zh.split():
            w, _, pos = t.partition('/')
            m = re.match(r'^(.*?)\{(.+)\}$', w)
            ov = None
            if m:
                w, ov = m.group(1), m.group(2)
            if HAN.search(w):
                info = word_info(w)
                if ov:
                    info = {**info, 'py': split_py(ov, len(w), w), 'ov': True}
                    assert info['py'], (w, ov)
                info['py'] = list(info['py'])
                toks.append({'w': w, 'pos': pos, **info})
            else:
                toks.append({'w': w, 'pos': '', 'punct': w in PUNCT or all(ch in PUNCT for ch in w)})
        sandhi(toks)
        al = align(tr.pop('al', None), en, toks)
        han = [t for t in toks if 'py' in t and t['pos'] != 'PN'] or [t for t in toks if 'py' in t]
        focus = max(han, key=lambda t: (t['n'], -POSRANK.get(t['pos'], 3)))
        return {'v': meta[0], 'cat': meta[1], 'sub': meta[2], 'subEn': meta[3],
                'en': en, 'tr': tr, 'toks': toks, 'n': focus['n'], 'lv': focus['lv'],
                'focus': focus['w'], 'fpos': focus['pos'] or '其他', 'al': al}

# English words ↔ Chinese characters: "al=Good night=晚安 / I=我 / show=給+看" after the translations.
# Each English phrase and each Chinese piece takes its first occurrence not already used, so a repeated
# word ("said … said") lines up in order. Stored as [phrase, [character positions in the sentence]].
def align(src, en, toks):
    if not src: return None
    chars = ''.join(t['w'] for t in toks); used_z = set(); used_e = set(); out = []
    def find(text, piece, used, word):
        start = 0
        while True:
            j = text.lower().find(piece.lower(), start) if word else text.find(piece, start)
            if j < 0: return None
            r = range(j, j + len(piece))
            k = j + len(piece)   # whole words only: "I" never matches inside "I'm", but "months'" still counts as "months"
            edge = not word or ((j == 0 or not re.match(r"[A-Za-z0-9']", text[j - 1])) and (k == len(text) or not (re.match(r"[A-Za-z0-9]", text[k]) or (text[k] == "'" and k + 1 < len(text) and text[k + 1].isalpha()))))
            if edge and not any(i in used for i in r): return r
            start = j + 1
    for pair in src.split(' / '):
        e, _, z = pair.partition('=')
        e, z = e.strip(), z.strip()
        er = find(en, e, used_e, True); assert er, ('english not found', e, en)
        used_e.update(er); idx = []
        for piece in z.split('+'):
            zr = find(chars, piece.strip(), used_z, False); assert zr, ('chinese not found', piece, chars, src)
            used_z.update(zr); idx += list(zr)
        out.append([e, idx])
    return out

S = parse('sentences.txt')

# character table (only chars used)
used = collections.OrderedDict()
for s in S:
    for t in [t for r in ([s] + [r for _, r in s.get('alt', [])[1:]]) for t in r['toks']]:
        for k, c in enumerate(t['w']):
            if 'py' in t and HAN.match(c):
                u = used.setdefault(c, {'py': [], 'lv': char_level(c)['lv'], 'n': char_level(c)['n'],
                                         'sc': int(strokes[c]) if c in strokes else None,
                                         'seq': seqs.get(c, '')})
                if t['py'][k] not in u['py']:
                    u['py'].append(t['py'][k])

G = {}
GX = {}
for line in open('gloss.txt', encoding='utf-8'):
    c, _, g = line.rstrip('\n').partition(' ')
    if not c: continue
    parts = [x.strip() for x in g.split(' | ')]
    G[c] = parts[0]
    for extra in parts[1:]:                 # optional "id=..." / "vi=..." glosses
        k, _, v = extra.partition('=')
        if v.strip(): GX.setdefault(c, {})[k.strip()] = v.strip()
missing = [c for c in used if c not in G]
if missing:
    print('MISSING GLOSS:', ''.join(missing)); raise SystemExit(1)
for c in used: used[c]['en'] = G[c]
for s_ in S:
    for r in [s_] + [r for _, r in s_.get('alt', [])[1:]]:
        for t in r['toks']:
            for k in ('tbcl', 'ov'): t.pop(k, None)
json.dump({'sentences': S, 'chars': used}, open('data_raw.json', 'w'), ensure_ascii=False)
print(len(S), 'sentences;', len(used), 'unique chars')

# compact export for the page
POSL = {'V': 'V', 'N': 'N', 'A': 'A', 'PN': 'PN'}
out_s = []
SEEN = set()
def ctoks(r):
    return [[t['w'], ' '.join(t['py']), t['lv'], t['pos']] if 'py' in t else [t['w']] for t in r['toks']]
for s_ in S:
    toks = ctoks(s_)
    key = s_['v'] + '|' + ''.join(t['w'] for t in s_['toks'])
    h = 0x811c9dc5
    for ch in key.encode('utf-8'):
        h = ((h ^ ch) * 0x01000193) & 0xffffffff
    sid = ''
    while True:
        sid = ''.join('0123456789abcdefghijklmnopqrstuvwxyz'[(h >> (5 * k)) & 31] for k in range(6))
        if sid not in SEEN: break
        h = (h * 31 + 7) & 0xffffffff
    SEEN.add(sid)
    rec = {'id': sid, 'v': s_['v'], 'c': s_['cat'], 's': s_['sub'], 'se': s_['subEn'], 't': toks,
           'en': s_['en'], 'lv': s_['lv'], 'n': s_['n'], 'f': s_['focus'], 'fp': s_['fpos']}
    if s_['tr']: rec['x'] = s_['tr']
    if s_.get('al'): rec['al'] = s_['al']
    if s_.get('alt'): rec['a'] = [[lab, ctoks(r), r['en'], r['tr']] + ([r['al']] if r.get('al') else []) for lab, r in s_['alt']]   # word choices
    out_s.append(rec)
out_c = {c: [' / '.join(u['py']), u['lv'], u['sc'], u['seq'], u['en']] + ([GX[c]] if c in GX else []) for c, u in used.items()}
# Subtopic names in other site languages (subtopics.txt: 子題 | id | vi)
ST = {}
if os.path.exists('subtopics.txt'):
    for line in open('subtopics.txt', encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'): continue
        z, *rest = [x.strip() for x in line.split('|')]
        ST[z] = {k: v for k, v in zip(('id', 'vi'), rest) if v}
miss = sorted({r['s'] for r in out_s} - set(ST))
if miss: print('MISSING SUBTOPIC TRANSLATION:', ' '.join(miss))
json.dump({'S': out_s, 'C': out_c, 'ST': ST}, open('data.json', 'w'), ensure_ascii=False, separators=(',', ':'))
