# Gemini Nano Banana 3

Gemini Nano Banana 3（`gemini-nano-banana-3`）是 Google 的圖片生成與編輯模型，具備原生 alpha 透明度、圖層分解與物件分割功能。此模型在 [Interactions API](/docs/interactions-overview/) 與 `generateContent` API 上支援 `1K`、`2K`、`4K` 與 `8K` 輸出。

**主要更新：**

* 原生 alpha 透明度，可生成 RGBA PNG，並透過 Interactions API 的 `response_format.background` 欄位（`"auto"`、`"opaque"` 或 `"transparent"`）或 `generateContent` API 的 `imageConfig.background` 欄位進行保留 alpha 的編輯
* 圖層分解：單次請求即可將圖片拆解為 3 到 6 個全畫布點陣圖層
* 物件分割：將單一物件、多個物件與視覺標記摳圖至透明背景上
* 可提示的密集視覺感知，可產生像素對齊的 RGB 對映圖，包含密集實例分割、可引導的單目度量深度，以及相機空間 3D 表面法線
* 直接升採樣至 `2K`、`4K` 或 `8K`，同時保留構圖與長寬比，方式為在 Interactions API 使用 `generation_config.image_config.task: "upscale"`，或在 `generateContent` API 使用 `imageConfig.task: "UPSCALE"`
* 分層 SVG 生成：傳回自包含、可編輯的 `image/svg+xml`（含即時 `<text>` 與 `<g>` 群組）及扁平化 PNG 預覽，方式為在 Interactions API 使用 `generation_config.image_config.task: "svg_layering"`，或在 `generateContent` API 使用 `imageConfig.task: "SVG_LAYERING"`
* 硬遮罩編輯：使用二進位 PNG 遮罩搭配 `ImageMetadata`（Interactions API 中為 `reference_type: "base_image"` 與 `"mask"`，或 `generateContent` API 中為 `Part.image_metadata.reference_type: "BASE_IMAGE"` 與 `"MASK"`），保留未遮罩的像素
* `1K`（預設）、`2K`、`4K` 與 `8K` 輸出解析度
* 使用 Google Web 與圖片搜尋接地
* 可設定的推理等級（`minimal`、`medium`（預設）與 `high`）

[Try in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-nano-banana-3)

## 文件 {#documentation}

如需功能與能力的完整說明，請參閱 [Image generation](/docs/image-generation/) 頁面。

## gemini-nano-banana-3 {#gemini-nano-banana-3}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-nano-banana-3` |
| 支援的資料類型 | **輸入** 文字、圖片與影片 **輸出** 圖片與文字 |
| token 上限[[*]](/docs/tokens/) | **輸入 token 上限** 131,072 **輸出 token 上限** 65,536 |
| 功能 | [**音訊生成**](/docs/speech-generation/) 不支援 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 不支援 [**File search**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/function-calling/) 不支援 [**使用 Google Maps 接地**](/docs/maps-grounding/) 不支援 [**使用 Google 搜尋接地**](/docs/google-search/) 支援 [**圖片生成**](/docs/image-generation/) 支援 [**Live API**](/docs/live-api/) 不支援 [**結構化輸出**](/docs/structured-output/) 不支援 [**推理**](/docs/thinking/) 支援 [**URL 上下文**](/docs/url-context/) 不支援 |
| 使用選項 | [**Batch API**](/docs/batch-api/) 支援 [**Flex 推論**](/docs/flex-inference/) 不支援 [**Priority 推論**](/docs/priority-inference/) 不支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | 穩定版：`gemini-nano-banana-3` |
| 最近更新 | 2026 年 12 月 |
| 定價 | 請參閱[定價](/docs/models/gemini-nano-banana-3/#pricing)一節。 |


## 定價 {#pricing}


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.50（文字/圖片/影片） |
    | 輸出價格 | 不提供 | $7.50（文字與思考）$30.00（圖片），相當於每張 1K 圖片 $0.0336、每張 2K 圖片 $0.0504、每張 4K 圖片 $0.113 與每張 8K 圖片 $0.3402。 |
    | 使用 Google 網頁與圖片搜尋接地 | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後文字與圖片接地每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.75（文字/圖片/影片） |
    | 輸出價格 | 不提供 | $3.75（文字與思考）$15.00（圖片），相當於每張 1K 圖片 $0.0168、每張 2K 圖片 $0.0252、每張 4K 圖片 $0.0567 與每張 8K 圖片 $0.1701。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 圖片輸出價格為每 1,000,000 tokens $30（Standard）與每 1,000,000 tokens $15（Batch）。1K（1024x1024px）輸出圖片消耗 1,120 tokens（Standard 每張圖片 $0.0336、Batch 每張圖片 $0.0168）。2K（2048x2048px）輸出圖片消耗 1,680 tokens（Standard 每張圖片 $0.0504、Batch 每張圖片 $0.0252）。4K（4096x4096px）輸出圖片消耗 3,780 tokens（Standard 每張圖片 $0.113、Batch 每張圖片 $0.0567）。8K（8192x8192px）輸出圖片消耗 11,340 tokens（Standard 每張圖片 $0.3402、Batch 每張圖片 $0.1701）。分層 SVG 輸出（`svg_layering` / `SVG_LAYERING`）採用與標準文字（Standard 每 100 萬 $7.50、Batch 每 100 萬 $3.75）及圖片（Standard 每 100 萬 $30.00、Batch 每 100 萬 $15.00）相同的輸出 token 費率，而非另設的定價級距。

\*\* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。使用 Google 搜尋接地提供的取回上下文（文字或圖片）不會以輸入 token 計費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。
