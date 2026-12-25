# 翻譯術語表（zh-TW，台灣繁體中文）— Google AI Studio / Gemini API 文件

目標：將 aistudio.google.com 的 docs 與 api-reference 文件翻譯為台灣繁體中文，語氣為專業文件風格，簡潔明確。品質標準比照 `zhtw_translation_quality` 技能：信、達、雅；台灣常用詞彙；專有名詞保留原文、不加中英對照；純中文版，不做雙語並列。

## 保留原文（不翻譯）

### 品牌、產品與模型名
- Google AI Studio、Gemini、Gemini API、Interactions API、Live API、Batch API、Files API、File Search、Caching（出現在 API 名稱中時）
- Nano Banana、Veo、Lyria、Imagen、Gemini Omni、Antigravity、Google Cloud、Vertex AI、Firebase
- 模型名稱與模型 ID 一律保留原文：例如 Gemini 4 Carbon、Gemini 4 Hydrogen、`gemini-4-carbon`、`gemini-3.8-flash`
- 人名、公司名保留原文

### 技術縮寫與專名
- API、SDK、CLI、MCP、REST、WebSocket、SSE、JSON、HTTP/HTTPS、URL、HTML、CSS、OAuth、cron
- Playground、Build mode 等 AI Studio 介面名稱第一次出現時可保留原文（介面上的實際字串不翻譯，見下節）

## 絕不翻譯（逐字保留）

- 程式碼：fenced code block 與 inline code 的內容一律逐字保留，含其中註解與字串（除非該字串是明確的使用者介面文案且上下文要求本地化——預設不動）
- 指令與指令輸出：`pip install`、`npm install`、`curl ...` 等
- 檔案路徑、目錄名、檔名：`main.py`、`.env` 等
- URL 與網址參數
- 模型 ID、API 端點路徑：`/v1beta/interactions`、`generativelanguage.googleapis.com`
- 參數名、欄位名、列舉值、標頭名：`x-goog-api-key`、`GEMINI_API_KEY`、`output_text` 等
- 佔位符：`{name}`、`<your-key>`、`{model}` 等
- 版本號、數字、單位、鍵盤快速鍵
- 環境變數名稱

## 固定譯詞（本專案定案，全站一致）

| 英文 | zh-TW | 備註 |
|---|---|---|
| prompt | 提示詞 | 含 system prompt 的語境：system instructions 譯「系統指令」 |
| token | token（保留英文；複數 tokens） | 全站統一（Will 2026-11-20 定案：此字用英文對台灣讀者較好理解）；token limit → token 上限、token count → token 數量、count tokens → 計算 token 數；tokenizer／tokenization → Tokenizer；Bearer／短期／臨時等驗證 token 同樣保留英文；模型 ID 或參數名中的 token（如 `max_output_tokens`）不翻譯 |
| agent | 代理 | subagent → 子代理；coding agent → 程式設計代理 |
| function calling | 函式呼叫 | |
| grounding | 接地 | 全站統一用「接地」；grounding with Google Search → 使用 Google 搜尋接地。註：部分台灣文章寫「依據」，本專案不用，以保持一致 |
| embedding | 嵌入 | embeddings（API/產出物）→ 嵌入向量；Embeddings API 名稱保留原文 |
| fine-tuning | 微調 | |
| context window | 上下文視窗 | 全站統一。註：台灣開發者口語常直接說 context window，本專案文件一律寫「上下文視窗」，不寫「上下文窗口」 |
| streaming | 串流 | realtime streaming → 即時串流 |
| endpoint | 端點 | API endpoint → API 端點；端點路徑本身不翻譯 |
| model | 模型 | |
| API key | API 金鑰 | 介面按鈕 "Get API key" 引述時保留原文 |
| system instruction | 系統指令 | |
| structured output | 結構化輸出 | |
| code execution | 程式碼執行 | |
| safety settings | 安全設定 | |
| rate limit | 速率限制 | |
| quota | 配額 | |
| billing | 計費 | billing account → 計費帳戶（見帳號規則） |
| workspace | 工作區 | |
| sandbox | 沙箱 | |
| workflow | 工作流程 | |
| session | 工作階段 | |
| webhook | webhook | 台灣技術圈通用原文，不譯 |
| multimodal | 多模態 | |
| inference | 推論 | |
| reasoning / thinking | 推理 | 模型能力語境用「推理」；thinking budget → 思考預算（依上下文，首次出現可保留 thinking 參數名） |
| latency | 延遲 | low-latency → 低延遲 |
| client | 用戶端 | SDK client 物件與 client-side 均用「用戶端」；user 一律用「使用者」，不用「用戶」 |
| throughput | 輸送量 | |
| deprecated / deprecation | 已淘汰 / 淘汰 | 不用「棄用」 |
| get started | 開始使用 | |
| quickstart | 快速入門 | 標題可作「快速入門」；頁面名 quickstart 保留於路徑 |
| tutorial | 教學 | 不用「教程」 |
| guide | 指南 | |
| reference | 參考文件 | API reference → API 參考文件 |
| changelog | 更新日誌 | |
| sign in | 登入 | 不用「登錄」 |
| settings | 設定 | |
| default | 預設 | 不用「默認」 |
| create | 建立 | 不用「創建」 |
| upload | 上傳 | |
| download | 下載 | |
| tool retrieval | 工具擷取 | 2026-11-20 Genie 4 GA 同步新增；`tool_search` 工具／欄位名本身保留程式碼原文 |
| defer_loading / deferred loading | 延遲載入 | 欄位名 `defer_loading` 保留原文；散文中的 deferred loading／defer tools 譯「延遲載入」 |
| interactive worlds / interactive world generation | 互動世界 / 互動式世界生成 | Genie 4 功能語境 |
| Genie 4 | Genie 4（保留原文） | 模型名，見「模型名稱保留原文」 |

## 台灣用詞基線（繼承 zhtw 技能定案）

軟體、資訊、訊息、影片、網路、搜尋、設定、儲存、伺服器、快取、連結、線上、資料庫、螢幕、記憶體、介面、使用者、建立、載入、效能、呼叫、行程（process）、匯入、匯出、除錯、變數、原始碼、程式碼、資料夾、登入、帳號、社群、點選、列印、執行緒、遠端、相容、硬碟、雲端硬碟、品質、回饋。

禁用／避免的大陸慣用詞對照：

- 信息 → 資訊；視頻 → 影片；網絡 → 網路；軟件 → 軟體；創建 → 建立；默認 → 預設；登錄 → 登入；賬號 → 帳號（且絕不輸出「賬」「羣」等異體字，台灣正字為「帳」「群」）
- 通過（by way of）→ 透過；訪問（資料/API/權限）→ 存取、（造訪頁面）→ 造訪；保存（save 動作）→ 儲存
- 本地（檔案/路徑/儲存語境）→ 本機；設備 → 裝置（依上下文）；教程 → 教學；窗口 → 視窗
- 雲一律擴充為雲端：雲端服務、雲端儲存、雲端硬碟

## 介面字串處理

- 原文以粗體或引號標示的 AI Studio 介面元素（按鈕、面板、欄位名），如 **Run settings**、**System Instructions**、**Get code**、**Create API key**，保留英文原文不翻譯，因為使用者在實際介面看到的是英文字串；其前後的說明文字正常翻譯。
- 例外：若同一詞同時是一般概念（如 prompt、model），在非介面引述語境按固定譯詞翻譯。

## 標點與格式

- 散文使用全形標點（，。：；？！「」）；程式碼、數字、單位、參數名內保留半形。
- 粗體標記不得緊貼全形標點收尾（`**標題**：內文`，不要 `**標題：**內文`），避免 CommonMark 解析失敗。
- 標題錨點 `{#id}` 保留原文 id 不翻譯。
- 日期、數字格式依台灣慣例在翻譯時一併本地化。

## 法律與條款頁面

- `docs/terms-archive/*`（17 份日期版條款存檔＋index）為法律存檔，比照既有前例（license 頁保留英文）**不翻譯、保留英文原文**，僅在站台導覽中列出。
- 其他頁面中的服務條款、安全政策等法律性段落若需逐字引用，保留原文並標示，不自由改寫翻譯。
