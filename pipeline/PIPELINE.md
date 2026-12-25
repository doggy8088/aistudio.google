# PIPELINE — aistudio.google.com 文件 zh-TW 翻譯管線 v1

專案：將 Google AI Studio 文件（docs＋api-reference）翻譯為台灣繁體中文，
發佈至 GitHub repo `doggy8088/aistudio.google` 與 GitHub Pages
（自訂網域 `aistudio.gh.miniasp.com`）。本文件描述 v1 管線；實際推送與
排程由後續階段執行，本階段不推送、不建排程。

## 總覽：fetch → clean → translate → build → publish

| 階段 | 輸入 | 輸出 | 工具 |
|---|---|---|---|
| fetch | aistudio.google.com sitemap＋各頁 `.md` 版 | `source/en/<path>.md`、`manifest.json`（每頁 sha256／bytes／words／status） | `fetch_en.py`（已完成） |
| clean | `source/en/**.md` | `clean/en/**.md`（標準 Markdown）、`clean-report.json` | `clean.py`（本階段完成） |
| translate | `clean/en/**.md`＋`GLOSSARY.md` | `source/zh-tw/**.md` | 分片平行翻譯＋`verify_samples.py` 類驗證 |
| build | `source/zh-tw/**.md`（＋保留英文的 terms-archive） | 靜態站（MkDocs Material／Zensical 風格） | 後續階段 |
| publish | 靜態站產物 | GitHub repo `doggy8088/aistudio.google` → GitHub Pages＋`aistudio.gh.miniasp.com` | 後續階段 |

## 1. fetch（已完成）

- 官方文件每頁都有乾淨 Markdown 版：原網址加 `.md` 即可取得。
- docs 209 頁＋api-reference 100 頁＝309 頁全數下載成功，共 900,916 英文字、約 7.5 MB。
- `manifest.json` 是每日同步的比對基線（每頁 sha256）。
- learn（44 頁）與 case-studies（42 頁）共 86 頁沒有 `.md` 版，屬第二期
  （需以瀏覽器抽取 JS 渲染頁面），不在 v1 範圍。

## 2. clean（本階段完成）

`clean.py` 將官方 Markdown 轉成可翻譯、可建置的標準 Markdown：

- 移除每檔開頭的 `> ## AI Agent Context` blockquote 區塊（309/309 檔）。
- `{% %}` shortcode 轉換（不碰 fenced code block 與 inline code，兩者先
  抽成 placeholder、轉換後還原）：
  - `callout` → `!!! note " "` 式 admonition（type 對映：note／info／warning／tip，其餘→note）
  - `tabs`／`tab` → `=== "label"` 內容分頁（pymdownx.tabbed），內文縮排 4 格
  - `button` → Markdown 連結；`card` → 粗體標題＋副標＋描述＋內文段落
  - `details`／`summary` → `<details><summary>…</summary>…</details>` HTML 直通
  - 標題後綴 `{% id="x" %}`、`{% class="hide-from-toc" id="y" %}` → `{#x}`
  - `two-column-layout`／欄位／`section`／`mark`／`sup`／`table`／`align` 等包裝標籤：去標籤留內文
  - `icon` 刪除；`hr` → `---`；`badge` → 純文字 type；`video` → 連結；`card-grid` 去包裝
  - 未知標籤：去標籤留內文並記入報告（本輪實際出現的 22 種標籤全數有定義處理，未知標籤 0）
- 連結：目的地以 `.md` 結尾者去除 `.md` 後綴；外部連結與
  apikey／prompts／api-keys 等 app 連結不動；網域改寫留待 build 階段。
- 驗證（每次執行自動做）：clean 後 `{%` 殘留 0 檔；fenced code block 以
  「去縮排正規化」逐檔比對與原文一致（admonition／分頁內的程式碼會為
  MkDocs 巢狀縮排重排，內容不變）；inline code span 序列逐檔完全一致。
  本輪結果：309 檔全數通過，詳見 `clean-report.json`。
- 實作教訓（已寫入程式註解）：inline code 擷取必須禁止跨越空白行，
  否則落單的反引號會把整段內文誤判為 code span 而吞掉 shortcode。

## 3. translate

- 依據：`GLOSSARY.md`（本專案詞彙表）＋`zhtw_translation_quality` 技能。
  信達雅、台灣用詞、全形標點、專有名詞與程式碼不譯、純中文無雙語並列。
  介面字串（**Run settings**、**Get code** 等粗體標示的 UI 元素）保留英文。
- 證明樣本（本階段完成，品質審查用）：
  - `source/zh-tw/docs/ai-studio-quickstart.md`（小頁，全譯）
  - `source/zh-tw/api-reference.md`（中頁，全譯）
  - `source/zh-tw/docs/get-started.sample.md`（98 KB 長頁的前段：
    cleaned 版第 1–127 行，至 Java 分頁結束，證明長頁處理方式）
  - 三份樣本皆通過 `verify_samples.py`：程式碼區塊逐塊一致（sample 中
    含金鑰的 1 個區塊由腳本自 clean 版自動拼接，確保位元組正確）、
    inline span 一致、簡體字殘留 0、大陸慣用詞 0。

### 分片（shard）計畫

- 可翻譯範圍：291 檔、868,463 英文字（309 檔扣除 terms-archive 18 檔，見下）。
- 分片原則：以檔案為邊界、依路徑順序貪婪分組，每片約 3,500–5,000 英文字，
  供平行翻譯子任務各領一片、全體共用同一份 `GLOSSARY.md`。
- 估算結果：共 **154 片**。其中 53 個檔案本身超過 5,000 字（合計 553,133 字，
  多為 schema 型 API 參考頁），各成一片、片內再依標題段落切段翻譯、
  最後依檔案邊界組回；最大單檔 27,449 字
  （`api-reference/batch-api/update-generate-content-batch`）。
- 合併後必跑全域驗證：程式碼／inline span 完整性、簡體殘留掃描、
  詞彙對照計數（正確形 vs 錯誤形）、粗體標記與全形標點相鄰的解析檢查。

### 不翻譯：terms-archive（法律存檔，保留英文）

比照既有前例（license 等法律文本保留英文），`docs/terms-archive/` 下
18 檔（17 份日期版條款＋index，共 32,453 字）不列入翻譯分片，建置時
以英文原文上線：

- docs/terms-archive/index（227 字）
- docs/terms-archive/terms_02_05_25（2,271 字）
- docs/terms-archive/terms_02_15_24（830 字）
- docs/terms-archive/terms_03_20_24（829 字）
- docs/terms-archive/terms_04_03_25（2,245 字）
- docs/terms-archive/terms_05_02_24（1,451 字）
- docs/terms-archive/terms_05_10_23（594 字）
- docs/terms-archive/terms_05_14_24（1,476 字）
- docs/terms-archive/terms_05_20_25（2,449 字）
- docs/terms-archive/terms_08_28_23（756 字）
- docs/terms-archive/terms_09_20_23（805 字）
- docs/terms-archive/terms_09_25_25（2,633 字）
- docs/terms-archive/terms_10_07_25（2,707 字）
- docs/terms-archive/terms_10_17_25（3,313 字）
- docs/terms-archive/terms_11_20_25（3,378 字）
- docs/terms-archive/terms_12_13_23（782 字）
- docs/terms-archive/terms_12_18_25（3,435 字）
- docs/terms-archive/terms_12_20_24（2,272 字）

## 4. build（後續階段）

- 以 MkDocs Material／Zensical 風格建置：admonition、pymdownx.tabbed
  內容分頁、`{#id}` 標題錨點皆為該生態原生語法。
- 建置時做網域改寫：站內 `/docs/...`、`/api-reference/...` 連結改指
  本站路徑；app 連結（apikey、prompts、api-keys）與外部連結維持指向
  aistudio.google.com／原站。
- 頁尾與站名比照其他繁中站慣例標示翻譯來源。

## 5. publish（後續階段）

- 推送至 GitHub repo `doggy8088/aistudio.google`，啟用 GitHub Pages，
  設定自訂網域 `aistudio.gh.miniasp.com`（CNAME）。
- 上線後驗證：首頁與抽樣頁面回應 200、`<html lang>` 為 zh-TW、
  頁面無殘留 `**` 字面或 `{%` 字串。

## 6. 每日同步設計

1. 重新抓取 sitemap 與全部 `.md`，逐頁計算 sha256 與 `manifest.json` 比對。
2. 無變更：安靜結束，不重建、不推送。
3. 有變更／新增頁：
   - 新增頁：下載英文版 → clean → 列入翻譯分片 → 產生 zh-TW。
   - 變更頁：只對該頁重跑 clean＋重譯（以段落為單位比對時，未變段落
     可沿用舊譯；v1 先採整頁重譯，段落級沿用列為 v2 優化）。
   - 刪除頁：自站台移除，並更新 manifest。
   - terms-archive 變更：直接以新英文版覆蓋，不翻譯。
4. 更新 `manifest.json` 為新基線，全域驗證通過後才推送並驗證線上頁面。
5. 回報格式比照其他同步專案：有變更才回報，附更新頁面清單表格
   （標題即絕對連結）；無變更安靜。

## clean.py v2 table fix（2026-11-18，bulk 翻譯前置修正）

v1 的 clean 只把 `{% table %}` 標籤剝除，留下清單式的偽表格、無法渲染成
表格；含表格的檔案有 104/309，API 參考的 schema 頁尤其仰賴表格保真，
故在 bulk 翻譯開始前先修正（本節取代第 2 節「`table` 去標籤留內文」的
舊描述）：

- 轉換規則：`{% table %}…{% /table %}` 改為真正的 Markdown pipe table。
  原格式以「僅含 `---` 的一行」分隔列、以 stripped 後以 `* ` 開頭的行
  為儲存格起點（延續至下一個儲存格起點、列分隔或區塊結尾），第一組
  儲存格為標題列；多行儲存格內容以單一空格接合。儲存格內的
  `align`／`mark`／`icon` 等 inner shortcode 先由既有 render 剝除並保留
  文字／程式碼內容，mark＋icon＋code 型式（如 HTTP 方法儲存格）收斂為
  純 code span（如 `` `POST` ``）。輸出 `| 標題 |`、`| --- |` 與各資料
  列；短列補空儲存格至標題寬度，超寬列保留多出的儲存格並記入報告；
  儲存格文字中的直立線 `|` 跳脫為 `\|`（code span 內容不動）。表格位於
  tabs／callout 巢狀結構內時，pipe 行視為一般內容行，由既有縮排邏輯
  處理。fenced code block 一律不動。
- 連帶修復：`docs/files.md` 有 2 個 fenced block 的開頭 ``` 緊跟在
  儲存格 `* ` 之後，v1 的 fence 擷取認不出來，其結尾 ``` 被誤判為新
  fence 而吞掉後續表格（v1 的殘留檢查同樣被誤導而未發現）。v2 的
  `extract_fences` 認得 `* ` 前綴的 fence 開頭並正規化之；表格儲存格
  內的 fence placeholder 無法放入 pipe 儲存格，移到表格之後輸出並
  記為異常（本輪 2 處，皆在 `docs/files.md`）。另：tabs／details 子樹
  在 v1 render 會被重複渲染，v2 改為只渲染一次（輸出不變、計數正確、
  執行時間由約 14 秒降至約 3 秒）。
- 結果（`clean-report.json` 的 `tables` 段）：轉換 360 個表格、共
  2,127 列（含標題列；資料列 1,767）、分布於 104 檔；異常 45 筆：
  extra-cell 列 43 筆（全為 `docs/models/*` 的 Versions 列，其巢狀
  `* ` 清單項依儲存格規則被拆成額外儲存格，已保留並記錄）、
  fence 移出 2 筆、空表格 0。輸出全文共 530 個 pipe table（另 170 個
  為原文既有的原生 Markdown 表格，非本次轉換）。
- 驗證：clean 後 `{%` 殘留 0（另以獨立的 fence 剝除器複核，全文僅
  3 檔在真正的 code block 內含 `{%` 範例字串）；fenced code block 與
  inline code span 逐檔與原文一致（309/309）；每個 pipe table 逐列
  驗證儲存格數（允許 `\|` 跳脫與 code span 內的直立線），失敗 0。
- 樣本影響：`source/zh-tw/api-reference.md` 已依新版 clean 重新翻譯
  （5 個 pipe table、33 列），`verify_samples.py` 全數通過（程式碼
  區塊一致、inline span 57/57 一致、簡體／大陸用詞殘留 0）；
  `clean/en/docs/ai-studio-quickstart.md` 與 `clean/en/docs/get-started.md`
  與 v1 逐字相同，兩份樣本未動。

## clean.py v3 wrapped-row fix（2026-11-20，tool-retrieval 新頁）

上游有時把長表格儲存格換行寫在下一行（Errors 表 6 列），clean
後的 pipe table 會斷成 1 格列、MkDocs 渲染破表。`clean.py` 現有
`join_wrapped_table_rows`：只在「標題＋`---` 分隔列已確認的表格」
內，把未以 `|` 結尾的列與後續行接合（單一空白連接），fenced code
與一般含 `|` 的散文不動；inline 完整性比對已將 span 內換行正規化
為空白（渲染等價）。重跑後驗證失敗 0，且僅 tool-retrieval.md
有變動。

## 檔案清單（本階段產出）

- `GLOSSARY.md` — 專案詞彙表
- `clean.py` — 清洗轉換器；`clean/en/**.md`（309 檔）＋`clean-report.json`
- `verify_samples.py` — 樣本驗證（程式碼完整性＋簡體／用詞掃描）
- `source/zh-tw/docs/ai-studio-quickstart.md`、`source/zh-tw/api-reference.md`、
  `source/zh-tw/docs/get-started.sample.md` — 證明樣本
- `PIPELINE.md` — 本文件

## 7. Sidebar tree (nav-tree.json)

The sidebar mirrors the official site's tree, not just its order.
`nav-tree.json` (generated by `make_nav_tree.py` from llms.txt's
"Parent — Child" title prefixes + the official rendered sidebar,
2026-11-18) is the spec `build_site.py` consumes: groups, nested
parents, pure categories, and 5 cross-linked pages ("also": true —
MkDocs allows a page twice in nav). Pages with children are staged
as <path>/index.md (same URL) so Material's navigation.indexes makes
the section label a link to the page itself. Pages the spec does not
know fall back to directory groups in write_nav, so upstream
additions never break the build; refresh the spec by re-running
make_nav_tree.py after a llms.txt update (it validates 1:1 coverage
against the corpus and fails loudly otherwise).

## 8. Phase 2: learn + case-studies（2026-11-19 上線）

learn（25 頁＋索引）與 case-studies（42 頁，含索引）官方無 `.md` 版，
內容為 JS 渲染的行銷式編輯頁面。抽取方式：

- `extract_phase2.py`：以本機 Playwright/Chromium（render-venv）經
  `relay.py`（本機 CONNECT relay；egress proxy 不接受 Chromium 的
  無預授權 CONNECT，relay 注入 Proxy-Authorization）渲染每頁，
  DOM→Markdown walker 將文章區（learn: `main.main-col`；
  case-studies: `.detail-container`）轉為 Markdown，存 `source/en/`。
- 抽取基線：`phase2-manifest.json`（每頁擷取 Markdown 的 sha256）。
  learn 索引頁不在 sitemap 內，為手動加入的條目（note 欄位標示）。
- 翻譯與第一期同標準（GLOSSARY.md、qa_global.py 全域 QA）；另以
  `qa_phase2.py` 檢查 en↔zh 結構對等（檔案、標題數、圖片數、連結數）。
- 導覽：`make_nav_phase2.py` 依官方索引頁卡片順序把兩區寫入
  nav-tree.json 的 `learn`／`case` 側；build_site.py 的 emit_side
  產生區段；主題 JS（v12）依路徑前綴四區互斥顯示
  （/docs/、/api-reference/、/learn/、/case-studies/）；
  頁首 pill 同步擴為四段（文件／API 參考／學習／案例研究）。
- 每日同步擴充：fetch 後另跑 `extract_phase2.py --all` 重抽全部
  Phase 2 頁，與 phase2-manifest.prev.json 比 sha256；
  新增／變更頁重譯、刪除頁移除 zh 檔，其餘流程（QA 閘門、發佈、
  驗證、回報）與第一期相同。learn 索引頁不在 sitemap，比對清單
  以 phase2-manifest.json 的 URL 為準（含手動條目）。
- 常駐 staging 修正（build_site.py，比照第一期 fix 先例）：
  `fix_case_index` 把案例索引頁被攤平的卡片行改寫為「zh 標題連結＋
  模型標籤」清單（公司名→slug 對照表 CASE_SLUGS，新公司出現時須
  補表）；`fix_volley2` 移除 volley-2 內文混入的兩段 Cartwheel
  模組文字（官方頁面相關內容模組被抽取器一併抓入）。

## 8.1 抽取器教訓（2026-11-20 實測）

- 廣告／追蹤／CSP 回報端點會讓 egress 逐一要求授權並卡住抽取：
  2026-11-20 前兩次 `--all` 分別卡在 doubleclick.net 與
  csp.withgoogle.com。`extract_phase2.py` 現為內容網域 allowlist
  （aistudio.google.com、fonts、gstatic、googleusercontent、
  storage.googleapis.com），其餘一律 abort；新端點出現時補 allowlist，
  不要改回 blocklist。
- `<p>` 內的 `<table>` 會被 walker 的 P 分支以 inline() 壓平成
  一行文字、表格盡失（multimodal-rag-file-search 的嵌入模型表、
  recap 的基準表皆中招）。WALKER_JS 開頭已加 hoist：`p table`
  移出段落後再走 blocks()。
- 抽取失敗時不要讓空結果覆寫好檔案：2026-11-20 第四次 `--all`
  在核准卡住期間有 9 頁抽成 0 字元、1 頁導覽逾時，空檔直接寫入
  source/en。事後以 recover_phase2.py 分組重抽壞頁並合併
  manifest 救回。日後若再發生：先比對 manifest 找出壞頁，分組
  重抽、合併，不要直接拿壞 manifest 當基線，也不要因此刪除
  zh 譯文（空抽取 ≠ 頁面刪除）。
- `git add -A` 會把本機 `mkdocs build` 產物 `repo/site/` 一併提交
  （2026-11-20 首個同步提交誤納 287 個 site/ 檔，另以清理提交
  移出並加入 .gitignore）。部署由 Actions 重新建置 `_site`，
  `site/` 不進版控；提交前先看 `git status`，有 site/ 就停下。
- 區段首頁別名衝突（2026-11-23 實測）：sitemap 新增 `learn/index`，
  與既有 `learn` 首頁內容逐字相同；MkDocs 把 `learn.md` 與
  `learn/index.md` 都對應到 `/learn/`，後寫入者覆蓋、`/learn/index/`
  回 404。`build_site.py` 的 copy_tree 現跳過「與 `<section>.md`
  並存的 `<section>/index.md`」（別名頁仍保留於 source/ 與
  manifest 供異動偵測、譯文與首頁同步更新），`make_nav_phase2.py`
  亦不把 `index` slug 列為導覽子項；線上以 `/learn/` 為唯一入口。
  同理：sitemap 若新增與既有頁逐字相同的頁面（如 `argon` ≡
  `gemini-4-argon-developer-guide`），直接複製既有譯文，不重譯。
- 作者行抽取修正（2026-11-25 實測）：上游把 learn 作者行改為
  names-only（頭像圖片自頁面移除）且標記改為巢狀 `<div>`（無 `<p>`），
  walker 的通用遞迴會把純行內內容（作者名連結）整個丟掉，導致 33 頁
  誤判為「頭像遺失」；修正為 WALKER_JS 的 `blocks()` 專門處理
  `MS-MARKETING-AUTHOR-BYLINE`（取 `.authors-label`＋`a.byline-name`
  連結，以 `, ` 連接），重抽後作者行恢復為
  `Authors: [Name](href), [Name](href)`。譯文對應改為 names-only：
  移除頭像圖片行，作者行譯為「作者：[Name](href)、[Name](href)」。
  注意 walker 歷來就沒抓到作者名連結（舊版只抓到頭像圖片），
  譯文舊檔的頭像行是當時 en 僅有的作者資訊。
  - v2 補充：作者名可能是無連結的純文字（`div.byline-name`，如
    Seth Odoom），須一併收錄；部分頁面的作者行內含 metadata 列
    （`.meta-item`：發布／更新日期、閱讀時間，如
    `calendar_month Published October 13, 2026`、`schedule 6 min read`），
    須拆成獨立區塊輸出，不可與作者行併成一行（claim 頁首版即因此
    併成一行）。meta 列的圖示 ligature（calendar_month／
    calendar_clock／schedule）是圖示名、非內文，譯文只譯日期與時間。
  - 已知限制：`MS-MARKETING-AUDIO-SHOWCASE` 內的互動內容
    （情緒範例、標籤清單）以 DIV／SPAN 呈現、無 P／H 包裝，
    walker 抓不到；譯文保留既有譯文、不因 en 缺漏而刪除。
    連帶影響：`qa_global.py` 的 inline-spans 比對會把這些譯文內的
    code span（標籤清單 24 個、Heist 對話的 `Aoede`/`Puck`、表格第 3 列
    的 4 個標籤——en 表格內的 `<...>` 被 HTML 解析吃掉）判為 zh 多出；
    2026-11-25 起 `qa_global.py` 內有 `SPAN_EXEMPT`（精確計數豁免，
    僅限 `learn/gemini-3-8-flash-tts-developer-guide.md`），多出其他
    span 仍會失敗，豁免內容缺失也會報錯。
  - `clean/en` 是 `qa_global.py` 的比對基準：Phase 2 的
    `clean/en/learn`、`clean/en/case-studies` 只是 `source/en` 的
    逐字副本，抽取器每次重抽後須同步回寫
    （`cp -r source/en/learn/. clean/en/learn/`），否則 qa_global 會
    拿舊 en 比對新 zh、把作者行格式變更誤判為 links differ
    （2026-11-25 實測：未同步時 32 頁誤報）。
- 抽取時序性缺漏（2026-11-29 實測）：`--all` 全量重抽時
  `learn/gemini-3-8-flash-tts-developer-guide` 與
  `learn/introducing-the-gemini-api-cli` 兩頁的音訊展示
  （MS-MARKETING-AUDIO-SHOWCASE）內容整段缺失、sha 改變，
  看似上游刪除了範例內容；實則為抽取當下元件尚未渲染完成
  （walker 本身無問題，事後單獨重跑即抽出與昨日逐字相同的
  10,552／9,469 字元）。處置流程：①先以 live 瀏覽器核對線上
  頁面是否仍有該內容（本輪 13/13 字串皆在，皆為互動音訊
  元件）；②確認為抽取缺漏後，**不刪 zh 譯文、不採納壞
  manifest 為基線**，自 `clean/en` 還原 `source/en`、自
  `phase2-manifest.prev.json` 還原 manifest；③以
  `extract_phase2.py --all <slug>` 逐頁重抽並合併回 master
  （見 `recover_phase2.py` 模式），重抽結果與基線逐字相同才
  採納；④QA 兩閘門重跑 0 issues 後按無變更安靜結束。切勿
  把單輪抽取差異直接當成上游刪除。

## 8.2 learn 遷移官方 .md（2026-12-15）

- 根因：learn 區遷移到新文件平台，內容改由
  `alkalimakersuite-pa.clients6.google.com` 的 GetResource XHR 載入，
  不在抽取器 allowlist 內，54 頁全數抽成 `## Page Not Found` stub。
  同時 learn 每頁已提供官方 `.md`（URL + `.md`，text/markdown），
  內容比舊 DOM 抽取完整得多（sidebar、卡片描述、steps、audio
  showcase 逐字稿等舊 walker 抓不到的都在）。
- 新做法：learn 比照第一期走 `fetch_en.py`（MD_SECTIONS 含 learn），
  基線在 manifest.json；`clean.py` 新增 learn shortcode 處理
  （sidebar／related-card／steps／step／bento-grid／audio-showcase／
  prompt-card 為 paired，cta-banner／applet／audio／prompt-blank／
  stats-card／model-chip 為 standalone，屬性文字轉成一般 Markdown）。
- 第二期只剩 case-studies（42 頁）：`extract_phase2.py` 的手動條目
  只收「不在 manifest 內」的 URL（learn 條目在 manifest 為 status=ok，
  不得再抽）；allowlist 已加 `clients6.google.com` 以防 case-studies
  跟著遷移；抽到 stub（<100 字元或 Page Not Found）時保留舊檔與
  舊 manifest 條目，不覆寫基線。
- `qa_phase2.py` 只驗 case-studies；learn 由 qa_global 對 clean/en 驗。
  注意 clean/en/learn 不再是 source/en 的副本，必須跑 clean.py 產生，
  不可再 `cp -r source/en/learn/. clean/en/learn/`。
- 別名頁（內容逐字相同，譯文複製不重譯）：`learn` ≡ `learn/index`、
  `learn/gemini-4-argon` ≡ `learn/build-with-gemini-4-argon`、
  `learn/argon` ≡ `learn/gemini-4-argon-developer-guide`。
- 每日同步步驟相應調整：第一期比對含 learn；第二期抽取只剩
  case-studies。learn 新增頁走第一期流程（clean → 翻譯），
  頁面集合增減時仍跑 make_nav_phase2.py 更新導覽。

## 8.3 上游 .md 格式全面扁平化（2026-12-16）

- 昨夜官方 .md 由 `{% %}` shortcode 改為扁平 Markdown：callout →
  blockquote（`> **Note:**` 獨行標題，或 `> **Warning:** 內文`／
  `> Note: 內文`）、表格 → HTML `<table>`、標題錨點帶 class
  （`{#id .hide-from-toc}`、`{.h0}`，另有 `**Possible Types:** {.api-ref-label}`）、
  tabs → 單獨標籤行（`Python`）、卡片 → 單行
  `[標題](url) — 描述 — ![圖](url)`（learn 另加 `new` 標記）、
  影片 alt 由 `[Video]` 改描述性文字。369 頁 sha 全變、clean 差異
  360 頁，但多數只是格式。
- `clean.py` v4 正規化回譯文語料的慣用形式：blockquote callout →
  `!!! kind " "` admonition（kind 對映 note/info/warning/tip，
  其餘 note；獨行標題去除、同行標籤保留在內文）、HTML 表格 →
  pipe table、標題與行尾 `{.class}` 去除、`{#id .class}` → `{#id}`。
  扁平 tabs／卡片不重建（fence／span／link 不受影響，zh 保留真 tabs）。
  注意 fence 在 blockquote 內（`> ``` `）原本 extract_fences 抓不到，
  完整性驗證改以 callout 正規化後的原文為基準。
- 真實內容差異偵測不能再看 clean diff（格式噪音），改用詞彙層級
  正規化比對（`sync-2026-12-16/worddiff.py`：去除 tabs/admonition
  標記但保留 `??? note "標題"` 內容、去表格管線與標題屬性、卡片
  破折號），2026-12-16 實測 134 頁有真實變更（含 Lyria 4 與
  Gemini Decision 2 新增頁、music-generation 大改寫、
  visual-perception 刪除 benchmark/references）。修補譯文以
  worddiff hunks 為準、QA 閘門（fences/spans/anchors/links/
  table rows 對 clean/en）為完成標準。
- 同日 fetch 遇 429（15 頁 docs，10 執行緒併發）：該 15 頁
  source/en 保留昨日舊稿、manifest 合併回舊條目（明日重比），
  第二期 case-studies 抽取因同主機 429 跳過一輪（phase2 manifest
  不動，明日重抽）。日後 fetch 若再遇 429，比照此處置，不要把
  error 頁當刪除頁。

## 8.4 C# 範例全面加入與 QA 盲點（2026-12-17）

- 上游一次加入 C# (.NET) 範例：145 頁變更、402 個 C# 分頁。處置：
  先以 fence 序列比對（old-clean vs clean/en）機械同步程式碼區塊到
  zh（插入 `=== "C#"` 分頁、沿用錨點分頁的縮排；replace 群組逐一
  換內容，額外 csharp fence 視為新分頁），逐檔驗證 zh fence 與新
  en 完全一致後，散文差異才委派子代理平行修補。腳本範例在
  `sync-2026-12-17/fence_sync.py`，逐檔 QA 用
  `sync-2026-12-17/check_file.py`。
- QA 盲點：qa_global 只驗 fences/spans/anchors/links/table rows，
  純散文新增或改名（無 span/link 變化）不會被抓到（本輪
  aistudio-android 新增 Starter Tier note、what-is-the-gemini-api-cli
  Argon→Carbon、claim credits 卡片重構皆 QA 通過但譯文未同步）。
  每輪須另列「en 有變更但 QA 無 issue 且 repo 無異動」的頁面逐一
  看 diff，確認是格式噪音才放行。
- `make_nav_phase2.py` 已修正：learn slug 改讀 manifest.json
  （phase2-manifest 只剩 case-studies，舊版會把 learn 導覽清空）。
