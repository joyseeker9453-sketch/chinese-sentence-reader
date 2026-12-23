# 第三方資料與字型

- **全字庫正楷體 TW-Kai（`site/kai.woff2`、`site/kai.ttf` 為子集）與筆畫、筆順資料**
  來源：CNS11643 中文標準交換碼全字庫，國家發展委員會。
  授權：政府資料開放授權條款第1版（https://data.gov.tw/license），使用時須標示出處。

- **Source Sans 3（`site/sans-r.ttf`、`site/sans-b.ttf` 為子集）**
  Copyright 2010-2024 Adobe，SIL Open Font License 1.1，全文見 `SourceSans3-OFL.md`。

- **詞彙與漢字分級**
  臺灣華語文能力基準（TBCL）華語文詞表 2026 修訂版與漢字表，國家教育研究院。
  `site/data.json` 內含由詞表取出的等級與拼音。商業使用前請確認國家教育研究院的授權條件；原始 xlsx 不放入本 repo。

- **jsPDF 2.5.1**：執行時從 cdnjs 載入，MIT License。

句庫（`tools/sentences.txt`）、詞性標註與英文解釋（`tools/gloss.txt`）為本專案自編。

## Stroke-number data (For teaching view)

`site/strokes/*.json` is derived from hanzi-writer-data 2.0.1, which comes from the
Make Me a Hanzi project (https://github.com/skishore/makemeahanzi) and the Arphic PL
KaitiM / UKai fonts. Licensed under the Arphic Public License (see `ARPHICPL.TXT`).
Strokes are reordered to the Taiwan (CNS 11643) stroke order where that can be done without guessing.
Characters that cannot be matched show the CNS stroke list instead.
