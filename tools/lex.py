"""Build word / character lookup tables from the two TBCL spreadsheets."""
import json, re, sys, unicodedata
import openpyxl

def lvl_key(s):
    # '基礎 第1*級' -> ('1*', 1.5)
    m = re.search(r'第(\d)(\*?)級', s or '')
    if not m:
        return None
    n = int(m.group(1)) + (0.5 if m.group(2) else 0)
    return m.group(1) + m.group(2), n

words = {}

def add(form, py, lv):
    form = re.sub(r'\d+$', '', form.strip())
    if not form or form in words:
        return
    words[form] = {'py': py.strip(), 'lv': lv[0], 'n': lv[1]}

wb = openpyxl.load_workbook(sys.argv[1], read_only=True)
for sheet_i, ws in enumerate(wb.worksheets):
    if sheet_i == 1:          # 類詞綴 sheet: no pinyin, skip
        continue
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0 or not r[1]:
            continue
        lv = lvl_key(r[2])
        if not lv:
            continue
        forms = [f for f in re.split(r'[／/]', r[1])]
        pys = []
        for p in re.split(r'\s+/\s+', r[4] or ''):
            p = p.split('(變)')[-1] if '(變)' in p else p
            pys.append(re.sub(r'\s+', ' ', p).strip())
        for k, f in enumerate(forms):
            py = pys[k] if k < len(pys) else pys[0]
            add(f, py, lv)
        if r[5]:  # 參考詞（異形詞）: same reading
            for f in re.split(r'[、，,／/]', str(r[5])):
                if len(f.strip()) == len(forms[0]):
                    add(f, pys[0], lv)

chars = {}
wb = openpyxl.load_workbook(sys.argv[2], read_only=True)
for i, r in enumerate(wb.worksheets[0].iter_rows(values_only=True)):
    if i == 0 or not r[1]:
        continue
    lv = lvl_key(r[3])
    chars[r[1]] = {'lv': lv[0], 'n': lv[1]}

json.dump({'words': words, 'chars': chars}, open(sys.argv[3], 'w'), ensure_ascii=False)
print(len(words), 'word forms;', len(chars), 'chars')
