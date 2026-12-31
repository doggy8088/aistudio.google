# 速率限制

速率限制規範了你在一定時間範圍內可向 Gemini API 發出的要求數量。這些限制有助於維持公平使用、防範濫用，並確保所有使用者都能享有穩定的系統效能。

[在 AI Studio 中查看你目前的速率限制](https://aistudio.google.com/rate-limit?timeRange=last-28-days)

## 速率限制的運作方式 {#how-rate-limits-work}

速率限制通常從三個面向衡量：

* 每分鐘要求數（**RPM**）
* 每分鐘 token 數（輸入）（**TPM**）
* 每日要求數（**RPD**）

你的使用量會逐一與各項限制比對，超過任何一項都會觸發速率限制錯誤。舉例來說，若你的 RPM 上限為 20，在一分鐘內發出 21 次要求就會出錯，即使你尚未超過 TPM 或其他限制也一樣。

速率限制以專案為單位套用，而非以 API 金鑰為單位。每日要求數（**RPD**）配額於太平洋時間午夜重置。

限制會因所使用的模型而異，有些限制只適用於特定模型。例如每分鐘圖片數（IPM）僅針對能生成圖片的模型（Nano Banana）計算，但概念上與 TPM 類似。其他模型可能設有每日 token 上限（TPD）。內建工具也有各自的速率限制，例如 Gemini 3 與更新模型的使用 Google 搜尋接地，在 Gemini Developer API 上預設每個專案每天上限 1,500 次接地 API 請求（RPD），計費則依搜尋查詢計算（詳見[使用 Google 搜尋接地](/docs/google-search/#pricing)）。

實驗版與預覽版模型的速率限制更為嚴格。

### 以支出為基礎的速率限制 {#spend-rate-limits}

除了每分鐘要求數（RPM）與每分鐘 token 數（TPM）限制外，Gemini API 還會施行以支出為基礎的速率限制，以防範非預期的費用。此類限制是否適用於你的帳戶，取決於你的計費紀錄與[使用層級](/docs/rate-limits/#usage-tiers)。

下表列出各[使用層級](/docs/rate-limits/#usage-tiers)的支出型速率限制。這些限制以滾動式 10 分鐘視窗評估。此類限制是否適用於你的帳戶，取決於你的計費紀錄與帳戶狀態。

| 使用層級 | 支出速率限制（每 10 分鐘） |
| :--- | :--- |
| **Free** | N/A |
| **Tier 1** | $10 |
| **Tier 2** | $200 |
| **Tier 3** | $200 |

針對滾動式 10 分鐘支出限制，快取命中的輸入 token（`cached_content_token_count` 或 `total_cached_tokens`）按折扣後的快取 token 費率計入，未快取的輸入 token 與輸出 token 則按標準費率計入。相較之下，標準的每分鐘 token 數（TPM）限制會將快取輸入 token 以 1:1 的比例計入輸入 token 總數。

若你觸及支出型速率限制，API 會傳回 `429 RESOURCE_EXHAUSTED` 錯誤。解決方式如下：

* 稍候片刻後重試。
* 降低昂貴要求的發出速率，例如改用較小的上下文視窗或較短的輸出。
* 若你在正常使用下仍經常觸及此限制，可[申請提高速率限制](/docs/rate-limits/#request-rate-limit-increase)。

## 使用層級 {#usage-tiers}

速率限制與你的計費帳戶使用層級連動。只要符合資格條件，你的帳號就會自動升級至更高的層級，享有更高的速率限制。

* **Prepay**：升級至 Tier 2 與 Tier 3 是依加入你的 Prepay 餘額的點數總額而定（手動購買與自動儲值，扣除任何退單或付款撤銷）。付款結清後，點數即會計入；你無須先消費這些點數，也沒有等待期。
* **Postpay**：Tier 2 與 Tier 3 的資格，取決於與你專案連結的計費帳戶在 Google Cloud 服務（包括但不限於 Gemini API）上的累計付款總額，以及自首次成功付款起經過的時間。

| 使用層級 | [Prepay](/docs/billing/#prepay) 資格 | [Postpay](/docs/billing/#postpay) 資格 | [計費層級上限](/docs/billing/#tier-spend-caps) |
| :--- | :--- | :--- | :--- |
| **Free** | [有效專案](/docs/api-key/#google-cloud-projects)或免費試用；部分專案需要[驗證](/docs/verification/) | 與 Prepay 相同 | N/A |
| **Tier 1** | [設定計費](/docs/billing/#setup-billing)，並完成 [Prepay 最低購買金額](/docs/billing/#buy-credits)（通常為 $5） | [設定並連結有效的計費帳戶](/docs/billing/#setup-billing) | $250 |
| **Tier 2** | 為你的 Prepay 餘額累計加入 $100（無等待期） | 已付款 $100，且自首次成功付款起滿 3 天 | $2,000 |
| **Tier 3** | 為你的 Prepay 餘額累計加入 $1,000（無等待期） | 已付款 $1,000，且自首次成功付款起滿 30 天 | $20,000 - $100,000+ |

符合所列資格條件通常即足以獲准，但在極少數情況下，升級申請仍可能因審查過程中發現的其他因素而被拒絕。

這套制度有助於維護 Gemini API 平台的安全與完整，讓所有使用者受惠。

## Gemini API 速率限制 {#current-rate-limits}

速率限制取決於多種因素（例如你的使用層級），可於 Google AI Studio 中查看。隨著你的層級與帳戶狀態隨時間變動，速率限制也會自動更新。

[在 AI Studio 中查看你目前的速率限制](https://aistudio.google.com/rate-limit?timeRange=last-28-days)

所列速率限制不保證實際容量，實際容量可能有所差異。

### Gemini Transcribe 1 速率限制 {#gemini-transcribe-1}

以下標準互動式速率限制適用於 [Interactions API](/docs/transcribe/) 與
[`generateContent`](/docs/transcribe/?generate-content=true) API 上的
[`gemini-transcribe-1`](/docs/models/gemini-transcribe-1/)：


| 使用層級 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- |
| Free | 30 | 100,000 | 300 |
| Tier 1 | 150 | 1,000,000 | 1,500 |
| Tier 2 | 1,000 | 2,000,000 | Unlimited |
| Tier 3 | 4,000 | 5,000,000 | Unlimited |


Gemini Transcribe 1 不支援 [Batch API](/docs/batch-api/)、
[Flex 推論](/docs/flex-inference/) 或
[優先推論](/docs/priority-inference/)。

### Gemini Transcribe Live 1 速率限制 {#gemini-transcribe-live-1}

以下標準互動式速率限制適用於
[Gemini Live API](/docs/live-api/live-transcribe/) 上的
[`gemini-transcribe-live-1`](/docs/models/gemini-transcribe-live-1/)：


| 使用層級 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- |
| Free | Not set | 50,000 | Not set |
| Tier 1 | Not set | 200,000 | Not set |
| Tier 2 | Not set | 1,000,000 | Not set |
| Tier 3 | Not set | 2,000,000 | Not set |


### Gemini Nano Banana 3 速率限制 {#gemini-nano-banana-3}

以下標準互動式速率限制適用於
[`gemini-nano-banana-3`](/docs/models/gemini-nano-banana-3/)：


| 使用層級 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- |
| Free | Not supported | Not supported | Not supported |
| Tier 1 | 100 | 500,000 | 1,000 |
| Tier 2 | 1,000 | 1,000,000 | 15,000 |
| Tier 3 | 5,000 | 10,000,000 | Unlimited |


### Lyria 4 速率限制 {#lyria-4}

以下標準互動式速率限制適用於
[`lyria-4`](/docs/models/lyria-4/)：


| 使用層級 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- |
| Free | Not supported | Not supported | Not supported |
| Tier 1 | 150 | 4,000,000 | 500 |
| Tier 2 | 500 | 10,000,000 | Unlimited |
| Tier 3 | 5,000 | 30,000,000 | Unlimited |


Lyria 4 不支援 [Batch API](/docs/batch-api/)、[Flex 推論](/docs/flex-inference/)或[優先推論](/docs/priority-inference/)。

### Gemini Live 1 速率限制 {#gemini-live-1}

[`gemini-live-1`](/docs/models/gemini-live-1/) 在 [Live Interactions API](/docs/live-api/live-interactions/) 和 `BidiGenerateContent` 上實施下列標準互動式速率限制（同時還有共用的並行工作階段上限：Free 級別為 5，付費 Tier 1 至 Tier 3 分別為 100 / 250 / 1,000；即時的各專案限制請在 [Google AI Studio 速率限制儀表板](https://aistudio.google.com/rate-limit)查看）：


| 使用層級 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- |
| Free | 5 | 65,000 | 20 |
| Tier 1 | 150 | 250,000 | 5,000 |
| Tier 2 | 300 | 600,000 | 15,000 |
| Tier 3 | 1,000 | 5,000,000 | 50,000 |


### Gemini Live Duplex 1 速率限制 {#gemini-live-duplex-1}

[`gemini-live-duplex-1`](/docs/models/gemini-live-duplex-1/)（在 `v1beta` 上發布）在 [Live Interactions API](/docs/live-api/live-interactions/) 上實施依級別劃分的並行工作階段與速率限制。超過並行工作階段或 token 限制時，會回傳 `RESOURCE_EXHAUSTED` 錯誤（REST 與 WebRTC 交握為 HTTP `429`、WebSocket 關閉代碼為 `1011`，或代碼為 `rate_limit_exceeded`、`quota_exceeded` 或 `too_many_requests` 的 JSON `error` 事件）。請在 [Google AI Studio 速率限制儀表板](https://aistudio.google.com/rate-limit)查看你專案目前生效的各專案並行工作階段與 token 限制。


| 使用層級 | 並行進行中的工作階段 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- | --- |
| Free | 1 | 5 | 65,000 | 5 |
| Tier 1 | 10 | 10 | 200,000 | 500 |
| Tier 2 | 25 | 25 | 1,000,000 | Unlimited |
| Tier 3 | 50 | 50 | 2,000,000 | Unlimited |


### Gemini 4 Live 速率限制 {#gemini-4-live}

以下標準互動式速率限制適用於 [Gemini Live API](/docs/live-api/) 上的
[`gemini-4-live`](/docs/models/gemini-4-live/)：


| 使用層級 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- |
| Free | Not set | 65,000 | Not set |
| Tier 1 | Not set | 250,000 | Not set |
| Tier 2 | Not set | 600,000 | Not set |
| Tier 3 | Not set | 15,000,000 | Not set |


### Gemini 4 Live Translate 速率限制 {#gemini-4-live-translate}

以下標準互動式速率限制適用於 [Gemini Live API](/docs/live-api/live-translate/) 上的
[`gemini-4-live-translate`](/docs/models/gemini-4-live-translate/)：


| 使用層級 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- |
| Free | Not set | 20,000 | Not set |
| Tier 1 | Not set | 100,000 | Not set |
| Tier 2 | Not set | 1,000,000 | Not set |
| Tier 3 | Not set | 5,000,000 | Not set |


### Gemini Omni Flash 速率限制 {#gemini-omni-flash-rate-limits}

以下標準互動式速率限制適用於 [`gemini-omni-1.2-flash`](/docs/models/gemini-omni-flash/)：


| 使用層級 | 每分鐘要求數（RPM） | 每日要求數（RPD） |
| --- | --- | --- |
| Free | Not supported | Not supported |
| Tier 1 | 8 | 40 |
| Tier 2 | 16 | 200 |
| Tier 3 | 40 | 2,000 |


### Genie 4 速率限制 {#genie-4}

以下並行工作階段與每日請求限制適用於 [Interactions API](/docs/genie/) 上的
[`genie-4`](/docs/models/genie-4/)：


| 使用層級 | 並行進行中的工作階段 | 每日請求數（RPD） |
| --- | --- | --- |
| Free | Not supported | Not supported |
| Tier 1 | 2 | 50 |
| Tier 2 | 5 | 250 |
| Tier 3 | 10 | 1,000 |


工作階段內的即時控制訊息（`user_action` 與工作階段中的 `input` 事件）不會另外消耗 RPM 或 RPD 配額。Genie 4
不支援 [Batch API](/docs/batch-api/)、[Flex 推論](/docs/flex-inference/)或[優先推論](/docs/priority-inference/)。

### Gemini Decision 2 速率限制 {#gemini-decision-2}

以下標準互動式速率限制適用於 [Decisions API](/docs/decisions-api/) 上的 [Gemini Decision 2](/docs/models/gemini-decision-2/)：


| 使用層級 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- |
| Free | 200 | 50,000 | 10,000 |
| Tier 1 | 4,500 | 3,000,000 | 150,000 |
| Tier 2 | 15,000 | 12,000,000 | Unlimited |
| Tier 3 | 90,000 | 60,000,000 | Unlimited |


Gemini Decision 2 不支援 [Batch API](/docs/batch-api/)，也不支援 Flex 或優先推論。

### Gemini Decision 1 速率限制 {#gemini-decision}

以下標準互動式速率限制適用於 [Decisions API](/docs/decisions-api/) 上的 [Gemini Decision 1](/docs/models/gemini-decision-1/)：


| 使用層級 | 每分鐘要求數（RPM） | 每分鐘 token 數（TPM） | 每日要求數（RPD） |
| --- | --- | --- | --- |
| Free | 200 | 50,000 | 10,000 |
| Tier 1 | 4,500 | 3,000,000 | 150,000 |
| Tier 2 | 15,000 | 12,000,000 | Unlimited |
| Tier 3 | 90,000 | 60,000,000 | Unlimited |


Gemini Decision 1 不支援 [Batch API](/docs/batch-api/)，也不支援 Flex 或優先推論。

## 優先推論速率限制 {#priority}

[優先推論](/docs/priority-inference/)的用量有其專屬的速率限制，不過用量仍會計入整體互動流量的速率限制。**預設速率限制為：每個模型與層級[標準速率限制](https://aistudio.google.com/rate-limit)的 0.3 倍**

## Batch API 速率限制 {#batch-api}

[Batch API](/docs/batch-api/) 要求有其專屬的速率限制，與非批次 API 呼叫分開計算。

* **並行批次要求：** 100
* **輸入檔案大小上限：** 2GB
* **檔案儲存上限：** 20GB
* **每個模型排入佇列的 token 數：** **Batch enqueued tokens** 表格列出在指定模型下，你所有進行中的批次工作合計可排入批次處理佇列的 token 數上限。


=== "Tier 1"


    | 模型 | 批次排入佇列的 token 數 |
    | --- | --- |
    | Gemini Carbon | 5,000,000 |
    | Gemini Neon | 5,000,000 |
    | Gemini Helium | 3,000,000 |
    | Gemini Hydrogen | 3,000,000 |
    | Gemini 3.1 Pro Preview | 5,000,000 |
    | Gemini 3.8 Flash | 3,000,000 |
    | Gemini 3.6 Flash | 3,000,000 |
    | Gemini 3.5 Flash-Lite | 10,000,000 |
    | Gemini 3.1 Flash Lite | 10,000,000 |
    | Gemini 3.1 Flash Lite Preview | 10,000,000 |
    | Gemini 2.5 Pro TTS | 25,000 |
    | Gemini 2.5 Flash Image Preview | 3,000,000 |
    | Gemini 2.5 Flash TTS | 100,000 |
    | Gemini 2.5 Flash Lite | 10,000,000 |
    | Gemini 2.5 Flash Lite Preview | 10,000,000 |
    | Gemini 2.0 Flash | 10,000,000 |
    | Gemini 2.0 Flash Image | 3,000,000 |
    | Gemini 2.0 Flash Lite | 10,000,000 |
    | Gemini Nano Banana 3 🍌 | 2,000,000 |
    | Gemini 3.1 Flash Image Preview 🍌 | 1,000,000 |
    | Gemini 3.1 Flash Lite Image 🍌 | 2,000,000 |
    | Gemini 3 Pro Image Preview 🍌 | 2,000,000 |
    | Gemini Embedding | 500,000 |

=== "Tier 2"


    | 模型 | 批次排入佇列的 token 數 |
    | --- | --- |
    | Gemini Carbon | 500,000,000 |
    | Gemini Neon | 500,000,000 |
    | Gemini Helium | 400,000,000 |
    | Gemini Hydrogen | 400,000,000 |
    | Gemini 3.1 Pro Preview | 500,000,000 |
    | Gemini 3.5 Flash-Lite | 500,000,000 |
    | Gemini 3.1 Flash Lite | 500,000,000 |
    | Gemini 3.1 Flash Lite Preview | 500,000,000 |
    | Gemini 3.8 Flash | 400,000,000 |
    | Gemini 3.6 Flash | 400,000,000 |
    | Gemini 2.5 Pro TTS | 100,000 |
    | Gemini 2.5 Flash Image Preview | 400,000,000 |
    | Gemini 2.5 Flash TTS | 100,000 |
    | Gemini 2.5 Flash Lite | 500,000,000 |
    | Gemini 2.5 Flash Lite Preview | 500,000,000 |
    | Gemini 2.0 Flash | 1,000,000,000 |
    | Gemini 2.0 Flash Image | 400,000,000 |
    | Gemini 2.0 Flash Lite | 1,000,000,000 |
    | Gemini Nano Banana 3 🍌 | 400,000,000 |
    | Gemini 3.1 Flash Image Preview 🍌 | 250,000,000 |
    | Gemini 3.1 Flash Lite Image 🍌 | 270,000,000 |
    | Gemini 3 Pro Image Preview 🍌 | 270,000,000 |
    | Gemini Embedding | 5,000,000 |

=== "Tier 3"


    | 模型 | 批次排入佇列的 token 數 |
    | --- | --- |
    | Gemini Carbon | 1,000,000,000 |
    | Gemini Neon | 1,000,000,000 |
    | Gemini Helium | 1,000,000,000 |
    | Gemini Hydrogen | 1,000,000,000 |
    | Gemini 3.1 Pro Preview | 1,000,000,000 |
    | Gemini 3.5 Flash-Lite | 1,000,000,000 |
    | Gemini 3.1 Flash Lite | 1,000,000,000 |
    | Gemini 3.1 Flash Lite Preview | 1,000,000,000 |
    | Gemini 3.8 Flash | 1,000,000,000 |
    | Gemini 3.6 Flash | 1,000,000,000 |
    | Gemini 2.5 Pro TTS | 1,000,000 |
    | Gemini 2.5 Flash Image Preview | 1,000,000,000 |
    | Gemini 2.5 Flash TTS | 4,000,000 |
    | Gemini 2.5 Flash Lite | 1,000,000,000 |
    | Gemini 2.5 Flash Lite Preview | 1,000,000,000 |
    | Gemini 2.0 Flash | 5,000,000,000 |
    | Gemini 2.0 Flash Image | 1,000,000,000 |
    | Gemini 2.0 Flash Lite | 5,000,000,000 |
    | Gemini Nano Banana 3 🍌 | 1,000,000,000 |
    | Gemini 3.1 Flash Image Preview 🍌 | 750,000,000 |
    | Gemini 3.1 Flash Lite Image 🍌 | 1,000,000,000 |
    | Gemini 3 Pro Image Preview 🍌 | 1,000,000,000 |
    | Gemini Embedding | 10,000,000 |


## 如何升級至下一層級 {#how-to-upgrade-to-the-next-tier}

若要從 Free 層級轉換為付費層級，你必須先[在 AI Studio 中設定計費](/docs/billing/)。

當你的計費帳戶符合[所列條件](/docs/rate-limits/#usage-tiers)後，系統會自動將其升級至下一層級。在 Prepay 方案下，加入足夠的點數以達到 Tier 2（累計 $100）或 Tier 3（累計 $1,000）時，只要付款結清，即會觸發升級，沒有等待期。信用卡付款通常會立即結清，銀行轉帳則可能需要數天。從 Free 升級至 Tier 1 通常立即生效，後續的層級升級通常會在 10 分鐘內反映。前往 AI Studio 的 [Projects page](https://aistudio.google.com/projects) 或 [Billing page](https://aistudio.google.com/billing)，即可查看你的層級。

## 申請提高速率限制 {#request-rate-limit-increase}

每個模型變體都有對應的速率限制（每分鐘要求數，RPM）。如需各速率限制的詳細資訊，請參閱 [AI Studio Rate Limit](https://aistudio.google.com/rate-limit) 頁面。

如果你需要無上限的計費層級上限，或 Tier 3 以上的自訂速率限制，請使用下方表單提交申請。

[申請提高付費層級速率限制](https://forms.gle/ETzX94k8jf7iSotH9)

我們不保證能提高你的速率限制，但會盡力審查你的申請。
