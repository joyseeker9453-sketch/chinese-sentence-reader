# 華語句子讀寫練習 Chinese Sentence Reader

這是一個靜態網頁工具，用主題句子教英語母語者讀寫中文。句子先依 TBCL 等級排序，同一級內再依動詞、名詞、形容詞排序。可以匯出 A4 直式 PDF 練習頁，有單字練習和抄寫句子兩種模式。

## 結構

- `site/`：網站本體，部署時只上傳這個資料夾，不需要建置。
  - `index.html`：頁面與所有程式
  - `data.json`：句庫、拼音、等級、字表（由 `tools/process.py` 產生）
  - `kai.woff2`：網頁顯示用的全字庫正楷體子集
  - `kai.ttf`、`sans-r.ttf`、`sans-b.ttf`：PDF 匯出用的字型子集
- `tools/`：用來重新產生 `data.json` 的腳本與原始資料
  - `sentences.txt`：句庫。格式是「詞/詞性 詞 … | English」，`詞{拼音}` 可以強制指定讀音
  - `gloss.txt`：每個字的英文解釋
  - `lex.py`：把 TBCL 詞表和漢字表轉成 `lex.json`
  - `process.py`：比對句庫，輸出 `data.json`

## 部署到 Cloudflare Pages

- Framework preset：None
- Build command：留空
- Build output directory：`site`

## 新增或修改句子

1. 編輯 `tools/sentences.txt`。如果出現新的字，要在 `tools/gloss.txt` 補上英文解釋。
2. 把 TBCL 的兩個 xlsx 放在 `tools/`，再把全字庫的 `Properties` 和 `MapingTables` 解壓到 `tools/cnsdata/`。這些原始檔不放進 repo。
3. 執行：
   ```
   pip install openpyxl pypinyin fonttools brotli
   cd tools
   python lex.py 詞表.xlsx 漢字表.xlsx lex.json
   python process.py
   cp data.json ../site/
   ```
4. 如果出現新的字，要重新產生字型子集（需要全字庫的 `TW-Kai.ttf`）：
   ```
   python -c "import json;d=json.load(open('data.json'));open('subset.txt','w').write(''.join(sorted(set(''.join(d['C'])+'，。？！、：；「」…（）一丨丿丶乛'))))"
   pyftsubset TW-Kai.ttf --text-file=subset.txt --flavor=woff2 --output-file=../site/kai.woff2
   pyftsubset TW-Kai.ttf --text-file=subset.txt --output-file=../site/kai.ttf
   ```
   注意：`subset.txt` 也要包含 `index.html` 介面上用到的中文字。

## 資料與字型來源

請見 `licenses/NOTICE.md`。
