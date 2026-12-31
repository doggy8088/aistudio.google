# Gemini 4 Live

Gemini 4 Live（`gemini-4-live`）是 [Gemini Live API](/docs/live-api/) 上的統一即時音訊模型。預設以快速語音對話運作，設定 `thinking_level` 後可在同一端點上加入更深入的推理。

*   **快速預設模式**（省略 `thinking_level` 或設定為 `MINIMAL`）：與 Gemini 3.8 Live 相比，首次發出音訊的時間縮短 3 倍以上。支援非同步（`NON_BLOCKING`）與同步（`BLOCKING`）函式呼叫，以及函式回應排程。
*   **更深入的思考模式**（將 `thinking_level` 設為 `LOW`、`MEDIUM` 或 `HIGH`）：在說出更新內容的同時，於背景執行多步驟任務的推理。需要 `NON_BLOCKING` 函式宣告與 `server_content.interaction_status` 追蹤。不支援 `BLOCKING` 呼叫或函式回應排程。

Gemini 4 Live 還新增了擴充語音庫（超過 2,000 種預設語音）、自訂[語音複製](/docs/voice-replication/)（適用於 [Tier 3 專案](/docs/rate-limits/#usage-tiers)）、主動式影片、工作階段中途的指令與工具更新（`send_context_update`），以及升級的電話語音活動偵測（VAD）。不支援設計語音。

[在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-4-live)


!!! note " "

    [Gemini Live 1](/docs/models/gemini-live-1/) (`gemini-live-1`) 現為建議使用的正式環境 Live 模型。如需全雙工音訊與影片，請參閱 [Gemini Live Duplex 1](/docs/models/gemini-live-duplex-1/)。`gemini-4-live` 仍可供現有的 `BidiGenerateContent` 整合使用，且未宣布停用日期。


## 文件 {#documentation}

請參閱 [Live API](/docs/live-api/)、[Live API 功能](/docs/live-api/capabilities/)與 [Live API 中的推理](/docs/live-api/thinking/) 指南，瞭解串流設定、語音選擇、主動式影片與工具使用方式。

## gemini-4-live {#gemini-4-live}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-4-live` |
| 支援的資料類型 | **輸入** 文字、圖片、音訊、影片 **輸出** 文字與音訊 |
| token 上限[[*]](/docs/tokens/) | **輸入 token 上限** 131,072 **輸出 token 上限** 65,536 |
| 功能 | [**語音生成**](/docs/speech-generation/) 支援 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 不支援 [**檔案搜尋**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/function-calling/) 支援 [**使用 Google Maps 接地**](/docs/maps-grounding/) 不支援 [**使用 Google 搜尋接地**](/docs/google-search/) 支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 支援 [**結構化輸出**](/docs/structured-output/) 不支援 [**推理**](/docs/live-api/thinking/) 支援（可設定） [**URL 上下文**](/docs/url-context/) 不支援 |
| 使用選項 | [**Batch API**](/docs/batch-api/) 不支援 [**Flex 推論**](/docs/flex-inference/) 不支援 [**優先推論**](/docs/priority-inference/) 不支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | 穩定版：`gemini-4-live` |
| 最近更新 | 2026 年 12 月 |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-4-live/#pricing)與[速率限制](/docs/rate-limits/#gemini-4-live)。 |


## 定價 {#pricing}


| 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
| --- | --- | --- |
| 輸入價格 | 免費 | $0.75（文字） $3.00 或 $0.005/分鐘 （音訊） $1.00 或 $0.002/分鐘 （圖片/影片） |
| 輸出價格（含思考 token） | 免費 | $4.50（文字） $12.00 或 $0.018/分鐘 （音訊） |
| 使用 Google 搜尋接地* | 支援 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## 從 Gemini 3.8 Live 移轉 {#migrating}

Gemini 4 Live 以單一 `gemini-4-live` 端點取代 [Gemini 3.8 Live](/docs/models/gemini-3.8-live/) 與 [Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking/)。token 定價維持不變，付費級 TPM 上限提高。

*   **從 `gemini-3.8-live` 移轉：** 將模型字串改為 `gemini-4-live`。省略 `thinking_level` 或設定為 `MINIMAL`，即可維持相同的 `turnComplete` 生命週期與函式呼叫行為。
*   **從 `gemini-3.8-live-extended-thinking` 移轉：** 將模型字串改為 `gemini-4-live`，並將 `thinking_level` 維持為 `LOW`、`MEDIUM` 或 `HIGH`。函式宣告請保留 `behavior: "NON_BLOCKING"`，並繼續檢查 `server_content.interaction_status`。請注意，不支援 `thinking_budget` 與 `XHIGH`。
*   **建議採用的新功能：**
    *   **擴充語音庫與自訂語音複製：** 在 Google AI Studio 中瀏覽超過 2,000 種預設語音，或查詢 `GET /v1beta/voices?type=prebuilt`；也可使用[語音複製](/docs/voice-replication/)（Tier 3 專案）。在 `speech_config.voice_config.prebuilt_voice_config` 中傳入預設語音名稱，或在 `speech_config.voice_config.voice` 中傳入預設名稱、複製的 `voice_...` ID 或無狀態 `voicekey_...`。不支援設計語音。
    *   **主動式影片：** 在 `proactivity` 設定中設定 `proactive_video=True`，讓模型在相機或螢幕畫面變化時主動發言。請參閱[主動式影片](/docs/live-api/capabilities/#proactive-video)。
    *   **工作階段中途的指令與工具更新：** 呼叫 `send_context_update`（`BidiGenerateContentContextUpdate`）來更新 `system_instruction` 或更換 `tools`，無須重新連線。請參閱[工作階段中途更新](/docs/live-api/session-management/#context-updates)。


如需 Live API 模型的完整比較，請參閱[模型比較](/docs/live-api/capabilities/#model-comparison)。
