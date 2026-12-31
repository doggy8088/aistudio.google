# Gemini Live 1

Gemini Live 1（`gemini-live-1`）是 Google 用於正式環境的即時對話式音訊與影片模型，可在 [Live Interactions API](/docs/live-api/live-interactions/)（WebRTC 與 WebSocket）以及既有的 [Live API](/docs/live-api/)（`BidiGenerateContent` WebSocket）上執行。

*   快速預設模式（省略 `thinking_level` 或設定為 `minimal`）：在超過 70 種語言與 2,000 多種富有表現力的預設語音中，提供低延遲的對話式語音輪次。
*   可設定的推理（將 `thinking_level` 設定為 `low`、`medium` 或 `high`）：在說出流暢的進度旁白的同時，於背景執行推理，以處理複雜的多步驟任務與工具呼叫。
*   正式環境可靠性：與 [Gemini 4 Live](/docs/models/gemini-4-live/) 相比，在長時間工作階段中，多步驟工具的完成度與語音一致性都有所提升。
*   兩種傳輸方式：透過 Live Interactions API 上的 WebRTC，直接從瀏覽器與行動應用程式連線；或在 `BidiGenerateContent` 上保留既有的 WebSocket 與[第三方合作夥伴整合](/docs/live-api/#partner-integrations)。

[在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-live-1)


!!! note " "

    儲存：`gemini-live-1` 要求 Live Interactions 工作階段設定 `"store": false`。免費級與付費級配額請參閱[速率限制](/docs/rate-limits/#gemini-live-1)。


## 文件 {#documentation}

請參閱 [Live API 總覽](/docs/live-api/)、[Live Interactions API 指南](/docs/live-api/live-interactions/)、[Live API 功能](/docs/live-api/capabilities/) 與 [Live API 中的推理](/docs/live-api/thinking/) 指南，瞭解 WebRTC 與 WebSocket 設定、語音設定與工具使用方式。


!!! note " "

    合作夥伴架構：[第三方合作夥伴整合](/docs/live-api/#partner-integrations) 透過 `BidiGenerateContent` 連線至 `gemini-live-1`。


## gemini-live-1 {#gemini-live-1}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-live-1` |
| 支援的資料類型 | **輸入** 文字、圖片、音訊、影片 **輸出** 文字（逐字稿）與音訊 |
| token 上限[[*]](/docs/tokens/) | **輸入 token 上限** 131,072 **輸出 token 上限** 65,536 |
| 功能 | [**語音生成**](/docs/speech-generation/) 支援 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 支援（僅隱含）注意：不支援明確快取。 [**檔案搜尋**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/function-calling/) 支援 [**使用 Google Maps 接地**](/docs/maps-grounding/) 不支援 [**使用 Google 搜尋接地**](/docs/google-search/) 支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) Live Interactions 與 Bidi [**結構化輸出**](/docs/structured-output/) 不支援 [**推理**](/docs/live-api/thinking/) 支援（可設定） [**URL 上下文**](/docs/url-context/) 不支援 [**語音複製**](/docs/voice-replication/) 支援（Tier 3） |
| 使用選項 | [**Batch API**](/docs/batch-api/) 不支援 [**Flex 推論**](/docs/flex-inference/) 不支援 [**優先推論**](/docs/priority-inference/) 不支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 * 穩定版：`gemini-live-1` |
| 最近更新 | 2026 年 12 月 |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-live-1/#pricing)與[速率限制](/docs/rate-limits/#gemini-live-1)。 |


## 定價 {#pricing}


| 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
| --- | --- | --- |
| 輸入價格 | 免費 | $0.75（文字） $3.00 或 $0.005/分鐘 （音訊） $1.00 或 ~$0.015/分鐘 （1 FPS 的圖片/影片） |
| 輸出價格（含思考 token） | 免費 | $4.50（文字） $12.00 或 $0.018/分鐘 （音訊） |
| 上下文快取價格 | 免費 | $0.0375（文字） $0.15（音訊） $0.05（圖片/影片）僅隱含快取（95% 折扣；不支援明確快取）。 |
| 使用 Google 搜尋接地* | 支援 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## 限制 {#limitations}

*   **僅限內嵌媒體**：圖片、音訊與影片必須以內嵌方式傳送（base64）；不支援 File API URI。
*   **歷史記錄植入**：在 Live Interactions API 上，您可以在建立工作階段時傳入帶有 `input_mode: "silent"` 的 `input`，植入先前的上下文（不支援透過 `previous_interaction_id` 串連）。在 `BidiGenerateContent` 上，尚不支援 `setup.history_config` 與 `client_content.turns` 中的 `role: "model"` 輪次。
*   **儲存與工作階段保留**：Live Interactions 工作階段要求 `"store": false`，記憶體中的工作階段狀態在作用中時自建立起最長保留 24 小時。已中斷連線的工作階段在沒有用戶端連線滿 **1 小時**後，會從記憶體中逐出（且無法在主機任務重新啟動後保留），`BidiGenerateContent` 亦然。零資料保留指引請參閱[零資料保留](/docs/zdr/)。
*   **連線存續期與單一用戶端**：伺服器連線會定期排空；請處理 `interaction.requires_reconnection`（Live Interactions）或 `GoAway`（`BidiGenerateContent`），以便順利重新連線。Live Interactions 在同一時間僅允許每個 `interaction.id` 有一個作用中的傳輸連線。

通訊協定層級的詳情請參閱 [Live Interactions API 限制](/docs/live-api/live-interactions/#limitations)。

## 升級至 Gemini Live 1 {#migrating}

若要從 [Gemini 4 Live](/docs/models/gemini-4-live/)、[Gemini 3.8 Live](/docs/models/gemini-3.8-live/) 與 [Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking/) 升級，`gemini-live-1` 是建議用於正式環境的版本。它維持相同的付費級定價表價格，並新增快取輸入的折扣計費。

### 在 `BidiGenerateContent` 上升級 {#upgrade-bidi}

1.  將模型字串取代為 `gemini-live-1`。您既有的 WebSocket 程式碼與[第三方合作夥伴整合](/docs/live-api/#partner-integrations)仍可正常運作。
2.  選擇推理等級。省略 `thinking_level`（或設定為 `minimal`）可獲得最快的語音輪次。設定為 `low`、`medium` 或 `high` 則可進行多步驟推理與工具呼叫。啟用思考時，模型可在最終答案之前說出簡短的進度更新；輪次訊號的運作方式請參閱[推理](/docs/live-api/thinking/)。
3.  在切換正式環境流量之前，請先查看下列差異。

| 如果您的應用程式... | 在 `gemini-live-1` 上 | 該怎麼做 |
| --- | --- | --- |
| 植入對話歷史記錄（`setup.history_config` 或 `role: "model"` 輪次） | 在 `BidiGenerateContent` 上不支援（Live Interactions 支援建立時以 `input_mode: "silent"` 傳入 `input`） | 使用 Live Interactions 的靜默植入；若您需要 `BidiGenerateContent` 的歷史記錄植入，請繼續使用 `gemini-4-live` |
| 透過 File API URI 傳送媒體 | 不支援；媒體必須以內嵌方式傳送 | 以內嵌方式傳送圖片、音訊與影片（base64） |

### 移至 Live Interactions API（選用） {#upgrade-interactions}

若要透過 WebRTC 從瀏覽器與行動應用程式串流音訊與影片，請移至 [Live Interactions API](/docs/live-api/live-interactions/)。工作階段使用以互動為範圍的 `auth_tokens`，並要求 `"store": false`。

### 繼續使用 Gemini 4 Live {#stay}

`gemini-4-live` 仍可使用，且尚未宣布停用日期。

如需所有 Live 模型的並列比較，請參閱[選擇 Live 模型](/docs/live-api/#choose-a-model)與 [Live API 功能](/docs/live-api/capabilities/#model-comparison)。
