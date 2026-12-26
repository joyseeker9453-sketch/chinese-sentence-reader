# 每日華語 Daily Dose of Mandarin

這是一個靜態網頁工具，用主題句子教英語母語者讀寫中文。句子先依 TBCL 等級排序，同一級內再依動詞、名詞、形容詞排序。可以匯出 A4 直式 PDF 練習頁，有單字練習和抄寫句子兩種模式。

## 結構

- `site/`：網站本體，部署時只上傳這個資料夾，不需要建置。
  - `index.html`：頁面與所有程式
  - `data.json`：句庫、拼音、等級、字表（由 `tools/process.py` 產生）
  - `kai.woff2`：網頁顯示用的全字庫正楷體子集
  - `kai.ttf`、`sans-r.ttf`、`sans-b.ttf`：PDF 匯出用的字型子集
- `tools/`：用來重新產生 `data.json` 的腳本與原始資料
  - `sentences.txt`：句庫。格式是「詞/詞性 詞 … | English | id=印尼文 | vi=越南文」，後兩欄可省略。`詞{拼音}` 可以強制指定讀音
  - `gloss.txt`：每個字的英文解釋，格式「字 English | id=印尼文 | vi=越南文」，後兩欄可省略
  - 填了 id= 或 vi= 之後重跑 process.py，匯出頁的「Translation line」選單就會開放該語言，第二語言印在英文的上一行
  - `subtopics.txt`：子題名稱的印尼文、越南文，格式「子題 | 印尼文 | 越南文」。新增子題時這裡也要補，不然 process.py 會印出 MISSING SUBTOPIC TRANSLATION
- 網站語言（右上角選單：English / Bahasa Indonesia / Tiếng Việt / 中文）
  - 介面文字都在 `site/index.html` 的 `I18N` 表裡（en / id / vi / zh 四組）
  - 選印尼文或越南文時，整個網站的介面、卡片翻譯、子題名稱和 PDF 標籤都換成該語言；某句還沒有 id= / vi= 翻譯時自動顯示英文
  - 只有 PDF 匯出是雙語：該語言印在英文的上一行（有翻譯才會自動開啟）
  - PDF 上的 QR code 會帶 `?l=id` 或 `?l=vi`，第一次掃碼的人直接看到該語言
  - 目前 1094 句和 1021 個字義都已有印尼文、越南文（AI 翻譯，尚未人工校對）
- 每日激勵（Daily motivation）：不管使用者選了哪些興趣，滑卡大約 5% 會是激勵句；選了這個興趣則更多
  - `lex.py`：把 TBCL 詞表和漢字表轉成 `lex.json`
  - `process.py`：比對句庫，輸出 `data.json`

## 配圖

- 暫用配圖：`site/images/placeholders.json`，所有句子的向量圖放在同一個檔案（由 `tools/gen_images.py` 產生）。
- 正式配圖：把 `句子ID.webp`（或 .jpg / .png / .svg）放進 `site/images/`，再在 `site/images/index.json` 加上 `"句子ID": "webp"`。有正式圖的句子會自動蓋過暫用圖。

## 讀音與 QR code

- 每句都有固定的 ID（`data.json` 裡的 `id`），由句子內容產生，新增其他句子不會改變既有的 ID。
- 練習頁上的 QR code 連到 `網址/#say-ID`，打開後會念出那一句。
- 播放順序：先找 `site/audio/ID.mp3`，沒有才用瀏覽器內建的 AI 語音。
- 要加音檔（AI 生成或真人錄音）：把 `ID.mp3` 放進 `site/audio/`，再把 ID 加進 `site/audio/index.json`（JSON 陣列，例如 `["5qoi6k","mdd1bc"]`）。QR code 不用重印。
- 匯出頁可以設定 QR code 指向的網址；部署在 Cloudflare 上時預設就是網站本身的網址。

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

## 老師版（Teacher 分頁）
- 一個字一頁：大字＋田字格、拼音和發音、其他讀音、筆畫數、臺灣標準筆順（全字庫 CNS11643 的筆畫序列）
- 例句：預設 5 句，從各主題挑含這個字的句子（簡單的優先、主題分散），跟著 Standard / Super fun 切換；老師可以替換、刪除，選擇存在這台裝置的瀏覽器
- 例句數量隨課程增加：第 1–50 課每字 2 句、51–140 課 3 句、進階 4 句、精熟 5 句
- 例句長度上限（x = 10 字，標點不算）：第 1–100 課 x、101–200 課 1.5x（15 字）、201–300 課 2.25x（22 字）、301 課以後不限
- 課後清單：老師在例句按「📌 加入課後」，句子會進該課的課後清單，可直接做成練習頁 PDF；之後的課後閱讀測驗也用這份清單
- 課程：TBCL 漢字表全部 3,100 字，排成 365 課（一天一課、一年教完）；前面每課約 4 字，越後面越多（最後約 13 字）；不跨等別（基礎 1–140 課、進階 141–263、精熟 264–365）；同一課優先放能組成 TBCL 詞的字
- 產生方式：`tools/teacher_build.py`（需要 chars.xlsx、lex.json、data.json 和全字庫 Properties），輸出 `site/teacher.json`
- 字型：`site/kaiT.woff2` 收錄全部 3,100 字，只有打開老師版才會下載


### 教學用（For teaching）補充
- 筆順：大字下方的「▶ 播放筆順」會從第 1 筆一筆一筆寫到最後一筆（目前這筆是紅色，旁邊標筆序）；「下一筆」或空白鍵一次寫一筆；大字下面一排小田字格是逐筆累加的筆順表，點任一格跳到那一筆。資料來自 Make Me a Hanzi（Arphic Public License，見 licenses/），共 2,395/3,100 字照全字庫（台灣）筆順重排。台灣寫成提或橫、大陸寫成撇的筆（比、北、老、化、反），動畫照台灣的方向寫。筆畫數不同（艹、辶、者、以 等）或重排有疑義的字（例如 出）只顯示全字庫的筆順清單。重建：`cd tools && python3 strokes_build.py`。
- 例句：每句旁邊有「替換成…」下拉選單，可先選主題再挑句子；底部可以加句。句長上限在所有地方都會套用。
- 灰色字＝到這一課還沒教過的字；還沒教的字越少的句子排越前面。「只用已教過的字」開關打開後只留全部字都教過的句子。
- 「其他讀音」預設收起；點開後，有例句的讀音可以點，會列出用這個讀音的句子（最多 6 句，遵守句長上限）；沒有例句的讀音只顯示文字。
- 點句子裡任何一個字會跳出：拼音、發音、意思（依網站語言）、所在的詞、第幾課教。
- 錯誤回報：大字下方「此字有誤」（筆畫錯誤／讀音錯誤／翻譯錯誤／其他）、每個例句旁「此句有誤」（讀音錯誤／翻譯錯誤／中文句子有錯或不自然／其他）。選了類型後會帶出目前的內容，可直接改成正確答案或寫建議。回報存在瀏覽器裡，頁面下方「錯誤回報」可以全部複製（純文字）或下載 JSON，交給開發者修正。
- 例句數：「每個字顯示幾句」可以選自動（依課程：1–50 課 2 句、51–140 課 3 句、141–263 課 4 句、之後 5 句）或固定 1–10 句。已換過的句子會保留，句數調多時從推薦句補上。每句的「換句子」下拉選單可以換成任何一句（可先選主題）。
- 照主題教：教學用頁面最上方可切換「照字表教（365 課）」或「照主題教」。照主題教時直接點主題，子題可選可不選（再點一次就取消；不選子題＝整個主題），字卡列出這個子題句子用到的字（依字表順序），例句優先用這個子題的句子，句長不設限；上方可展開這個子題的全部句子。課後清單按子題分開。
- 直接找字：教學用頁面最上方輸入一個字按前往，直接跳到那個字（台／臺這類異體字也找得到）。

### 可替換詞語的句子
sentences.txt 裡用 `[選項一/詞性;選項二/詞性]` 標出可替換的詞，每個翻譯在對應位置寫 `[option 1;option 2]`，選項數要一樣，第一個選項是預設句（句子編號不變）。網站上這些句子旁邊會出現下拉選單，選擇會記住。目前有：我是__人、我要匯錢到__（台灣外籍人口前十名的國家）、我在__工作、我要一碗__、我坐__上班、我對__過敏、我想買一斤__、甜度要__、冰塊要__、我以前做過__。
- 老師自己新增例句：教學用頁面例句區下方「自己新增例句」，或按「換句子」發現沒有別句時直接新增。拼音照句庫裡的詞自動填入（可改），翻譯可不填；句子要含這個字、遵守這一課的字數上限。存在瀏覽器裡，馬上可用；勾選「同時回報給開發者」會進改版清單，之後由開發者加進正式句庫（補齊翻譯）。
