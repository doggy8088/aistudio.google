# Gemini 4 Live Translate

Gemini 4 Live Translate（`gemini-4-live-translate`）是 [Gemini Live API](/docs/live-api/) 上的即時語音對語音翻譯模型。它能翻譯超過 70 種語言的口語對話（4,900 多種語言組合），與 Gemini 3.5 Live Translate 相比，初始等待時間約縮短一半，不到兩秒即可開始。

預設情況下，模型會使用即時語音複製來模仿每位說話者的音調、節奏與音高。您也可以改在 `speechConfig` 中從擴充語音庫（超過 2,000 種預設語音）選擇預設語音，讓長時間工作階段的輸出語音固定不變。透過 Voices API（`POST /v1beta/voices`）建立的語音不受支援。改善後的說話者回音處理也有助於模型在喇叭與穿戴式裝置上忽略自身翻譯後的音訊。

!!! note " "

      **Live API (WebSocket) 與僅接受音訊輸入**：`gemini-4-live-translate` 僅能
      透過 [Live API](/docs/live-api/)（經由 WebSocket 的 `BidiGenerateContent` /
      `BidiGenerateContentConstrained`）使用，且**僅接受音訊輸入**。一元
      `generateContent`、`streamGenerateContent` 與 Interactions API
      **均不支援**，會回傳 `400`。


[在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-4-live-translate)

## 文件 {#documentation}

請參閱[即時翻譯](/docs/live-api/live-translate/)指南，瞭解設定、語音選擇與組態詳情。

## gemini-4-live-translate {#gemini-4-live-translate}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-4-live-translate` |
| 支援的資料類型 | **輸入** 音訊（語音） **輸出** 音訊（翻譯後的語音）與文字（轉錄稿） |
| token 與工作階段上限[[*]](/docs/tokens/) | **輸入 token 上限** 16,384 **輸出 token 上限** 32,768 **工作階段最長持續時間** 60 分鐘（在中斷連線前約 50 秒傳送 [`GoAway`](/docs/live-api/session-management/#goaway-message)） **用戶端閒置逾時** 120 秒（以 WebSocket `1008` / HTTP `409 ABORTED` 關閉，不傳送 `GoAway`；請參閱[工作階段生命週期](/docs/live-api/live-translate/#session-lifecycle)） |
| 功能 | [**語音生成**](/docs/speech-generation/) 支援 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 不支援 [**檔案搜尋**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/function-calling/) 不支援 [**`generateContent`**](/api-reference/generate-content/) 不支援 [**使用 Google Maps 接地**](/docs/maps-grounding/) 不支援 [**使用 Google 搜尋接地**](/docs/google-search/) 不支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Interactions API**](/docs/interactions-overview/) 不支援 [**Live API**](/docs/live-api/) 支援 [**即時翻譯**](/docs/live-api/live-translate/) 支援 [**結構化輸出**](/docs/structured-output/) 不支援 [**推理**](/docs/thinking/) 不支援 [**URL 上下文**](/docs/url-context/) 不支援 |
| 使用選項 | [**Batch API**](/docs/batch-api/) 不支援 [**Flex 推論**](/docs/flex-inference/) 不支援 [**優先推論**](/docs/priority-inference/) 不支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | 穩定版：`gemini-4-live-translate` |
| 最近更新 | 2026 年 12 月 |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-4-live-translate/#pricing)與[速率限制](/docs/rate-limits/#gemini-4-live-translate)。 |


## 定價 {#pricing}


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $3.50 或 $0.0053/分鐘* （音訊） |
    | 輸出價格 | 免費 | $21.00 或 $0.0315/分鐘* （音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 計費以輸入與輸出音訊 token 的總消耗量為準，以每秒音訊 25 tokens 計算，相當於每分鐘約 $0.0368 的有效價格。

## 從 Gemini 3.5 Live Translate 移轉 {#migrating}

Gemini 4 Live Translate 是 [`gemini-3.5-live-translate-preview`](/docs/models/gemini-3.5-live-translate-preview/) 的直接升級替代品。token 定價不變，Tier 2 與 Tier 3 的 TPM 上限提高。

*   **模型字串：** 將 `gemini-3.5-live-translate-preview` 換成 `gemini-4-live-translate`。無須進行其他程式碼變更。
*   **選用的擴充語音庫：** 保留即時語音複製（預設），或在 `speechConfig` 中設定擴充語音庫（`GET /v1beta/voices?type=prebuilt`）的預設語音名稱，以固定輸出語音。透過 Voices API 建立的語音不受支援。請參閱[為翻譯音訊選擇語音](/docs/live-api/live-translate/#choosing-a-voice)。
