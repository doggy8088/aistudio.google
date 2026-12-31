# Gemini Live Duplex 1

Gemini Live Duplex 1（`gemini-live-duplex-1`）是透過 [Live Interactions API](/docs/live-api/live-interactions/) 在 `v1beta` 上發佈的全雙工音訊與影片模型。它在單一連續的時間軸上聆聽、觀看、思考與說話，因此使用者可以發出附和回應、順暢地插話，並透過即時的 1 FPS 相機或螢幕畫面協作，無須受輪次邊界限制。


!!! warning " "

    `gemini-live-duplex-1`（在 `v1beta` 上發佈）提供免費級與付費級，並依級別設有並行工作階段上限。請勿將其用於常開型應用程式：它會持續聆聽，可能擷取旁觀者的音訊與影片，因此請通知最終使用者，並取得法律要求的任何同意。完整限制（包括並行工作階段上限、語言最佳化，以及不支援語音複製與跨工作階段續接等功能）請參閱[速率限制](/docs/rate-limits/#gemini-live-duplex-1)與[目前的限制](/docs/live-api/duplex/#limitations)。


[在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-live-duplex-1)

## 文件 {#documentation}

*   [使用 Duplex 1 的全雙工音訊與影片](/docs/live-api/duplex/)：對等夥伴與助理的心智模型、WebRTC 快速入門、Rolling Captions UI 模式、WebSocket 靜默保持連線、提示詞範例、[附和回應與打斷調校](/docs/live-api/duplex/#tuning-duplex-behavior)，以及目前的限制。
*   [Live Interactions API](/docs/live-api/live-interactions/)：WebRTC 與 WebSocket 設定、以互動為範圍的暫時性 `auth_tokens`、設定選項、REST 端點與傳輸層事件。
*   [選擇 Live 模型](/docs/live-api/#choose-a-model)：`gemini-live-duplex-1`、`gemini-live-1` 與 `gemini-4-live` 的並列比較。

## gemini-live-duplex-1 {#gemini-live-duplex-1}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-live-duplex-1` |
| 支援的資料類型 | **輸入** 串流 16 kHz PCM 音訊（或 WebRTC Opus RTP）與 1 FPS JPEG 影片（或 WebRTC 影片軌）；可選在建立時透過帶有 `input_mode: "silent"` 的 `input` 靜默植入歷史記錄。不支援工作階段中途的離散文字輪次、靜態檔案與 URI。 **輸出** 連續的 24 kHz PCM 音訊（或 WebRTC Opus RTP），以及串流的使用者與模型逐字稿（`output.transcript.*`）。生成的音訊輸出會加上 [SynthID](https://deepmind.google/models/synthid/) 浮水印。 |
| 工作階段上下文 | 工作階段上下文會透過伺服器端壓縮自動管理（在長時間工作階段中，較舊的音訊與影片畫面會被摘要）。 |
| 串流與工作階段需求 | **API 介面** 僅限 Live Interactions API（`/v1beta/interactions/{id}:webrtc` 與 `wss://generativelanguage.googleapis.com/v1beta/interactions/live`）。 **儲存與工作階段保留** 所有工作階段都必須設定 `"store": false`，這會停用跨工作階段的持久性與長期工作階段續接。記憶體中的工作階段狀態在主動連線時自建立起最長保留 24 小時，無法在主機任務重新啟動後保留；閒置或在沒有用戶端連線的情況下分離時，會在 **60 秒**的 `session_idle_timeout` 後終止；通話中途的維護重新連線至同一個作用中的 `interaction.id`，仍可透過 `interaction.requires_reconnection` 進行。 **WebSocket 保持連線** 透過直接 WebSocket 連線，每 100 毫秒至 500 毫秒串流連續的零 PCM 靜默片段，讓全雙工推論不會停滯或觸發 60 秒的 `session_idle_timeout`。使用 WebRTC 可避免手動的保持連線迴圈。 **語言** 針對英文與預設語音最佳化。其他語言的效能、一致性與語音品質可能有所不同。如需超過 70 種語言的完整涵蓋，請使用 [Gemini Live 1](/docs/models/gemini-live-1/)。 |
| 功能 | [**語音生成**](/docs/live-api/duplex/) 全雙工音訊 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 支援（僅隱含）注意：不支援明確快取。 [**檔案搜尋**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/live-api/live-interactions/#tools) 支援（非同步） [**使用 Google Maps 接地**](/docs/maps-grounding/) 不支援 [**使用 Google 搜尋接地**](/docs/live-api/live-interactions/#tools) 支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live Interactions API**](/docs/live-api/live-interactions/) WebRTC 與 WebSocket [**結構化輸出**](/docs/structured-output/) 不支援 [**推理**](/docs/live-api/duplex/#async-tools) low, medium, high [**URL 上下文**](/docs/url-context/) 不支援 [**語音複製**](/docs/voice-replication/) 不支援 |
| 使用選項 | [**Batch API**](/docs/batch-api/) 不支援 [**Flex 推論**](/docs/flex-inference/) 不支援 [**優先推論**](/docs/priority-inference/) 不支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 * 在 `v1beta` 上發佈：`gemini-live-duplex-1` |
| 最近更新 | 2026 年 12 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-live-duplex-1/) |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-live-duplex-1/#pricing)與[速率限制](/docs/rate-limits/#gemini-live-duplex-1)。 |


## 定價 {#pricing}


| 功能 | 免費級 | 付費級（美元） |
| --- | --- | --- |
| 工作階段時間：音訊 | 免費 | 每分鐘 $0.09，按秒計費* |
| 工作階段時間：音訊 + 影片（1 FPS） | 免費 | 每分鐘 $0.105，按秒計費（音訊 $0.09 + 影片 $0.015）* |
| 工作階段時間：待命 | 不提供 | 每分鐘 $0.02（請參閱[待命計費](/docs/models/gemini-live-duplex-1/#standby-billing)） |
| 思考輸入（文字） | 免費 | 每 100 萬 tokens $1.50 |
| 思考輸出（含思考內容與函式呼叫） | 免費 | 每 100 萬 tokens $7.50 |
| 上下文快取（思考輸入） | 免費 | 每 100 萬 tokens $0.075（僅隱含快取，95% 折扣） |
| 使用 Google 搜尋接地** | 支援 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* `gemini-live-duplex-1`（在 `v1beta` 上發佈）提供免費級與付費級，並非為常開型應用程式而設計。並行工作階段限制請參閱[速率限制](/docs/rate-limits/#gemini-live-duplex-1)。

\*\* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

### 計費方式 {#duplex-billing}

`gemini-live-duplex-1` 以兩種計量方式計費：即時對話的**工作階段時間**，以及背景推理與工具呼叫的**思考 tokens**。

*   **工作階段時間**：您從工作階段連線的那一刻起按秒付費（無條件捨去至整秒），直到中斷連線為止。這涵蓋模型聽到、看到與說出的一切，包括工作階段開啟期間的靜默。每個有作用中 1 FPS 影片畫面的秒數，會以音訊 + 影片費率計費，而非音訊費率。
*   **思考 tokens**：當模型在背景推理或呼叫工具時，您需為該推理支付文字輸入、快取輸入與輸出 token 的費用（包括思考內容與函式呼叫）。模型已在工作階段中處理的音訊與影片，不會再以 token 計費。
*   **使用 Google 搜尋接地**：按上述費率依每次搜尋查詢計費。

| 情況 | 您支付的費用 |
| --- | --- |
| 已連線、說話中或靜默 | 音訊（或音訊 + 影片）費率，按秒計費 |
| 已結束（`interaction.complete`）或已分離（`interaction.disconnect`） | $0 |
| WebRTC 工作階段結束且沒有對話 | 最低 15 秒，每個 `interaction.id` 收取一次 |
| WebSocket 工作階段 | 確切的整秒數（無最低秒數） |
| 設定失敗（容量、驗證或無效請求） | $0 |

**範例**：10 分鐘的純音訊通話，工作階段時間費用為 $0.90，另加其使用的思考 tokens。

**追蹤您的用量**：伺服器會在 `interaction.status_update`（約每 15 秒一次）以及最終的 `interaction.completed` 或 `interaction.cancelled` 事件上，回報累計的 `total_audio_seconds`、`total_audio_video_seconds` 與思考 token 數量。

### 待命計費 {#standby-billing}

待命會以較低的費率（每分鐘 $0.02）為閒置的工作階段計費。若要選擇啟用，請設定 `generation_config.audio_config.standby_config.idle_timeout_seconds`（5 至 60 秒）。對話安靜達該時長後，工作階段會進入待命並發出 `media.standby`。當使用者開口或您的應用程式傳送輸入時，它會自動喚醒並發出 `media.active`。待命已可供 WebRTC 工作階段使用，WebSocket 支援將隨後推出。

若未啟用待命，即使沒有人說話，開啟的工作階段仍按完整工作階段費率計費。若要控制成本，請在對話結束或使用者離開時呼叫 `interaction.complete`（`session.complete()`）（閒置或已分離的 `gemini-live-duplex-1` 工作階段也會在 60 秒的 `session_idle_timeout` 後自動終止）。
