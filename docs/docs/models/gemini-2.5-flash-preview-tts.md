# Gemini 2.5 Flash 文字轉語音


!!! warning " "

      `gemini-2.5-flash-preview-tts` 將於 2027 年 1 月 30 日上午 9:00 PT 關閉，
      屆時請求將傳回錯誤。請遷移至
      [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts/)
      (`gemini-3.8-flash-lite-tts`) 或
      [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts/)
      (`gemini-3.8-flash-tts`)。請參閱[淘汰時程](/docs/deprecations/#audio-preview-models)
      與[遷移指南](/docs/speech-generation/#migration)。


我們最快的高傳真語音合成引擎，提供低延遲且具成本效益的音訊生成。Gemini 2.5 Flash TTS 最適合即時助理、大量旁白，以及需要精細控制語音風格與節奏的對話式使用案例。

[在 Google AI Studio 中試用](https://aistudio.google.com?model=gemini-2.5-flash-preview-tts)

## 文件 {#documentation}

請參閱[文字轉語音](/docs/speech-generation/)指南，查看功能與能力的完整說明。

## gemini-2.5-flash-preview-tts {#gemini-25-flash-preview-tts}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-2.5-flash-preview-tts` |
| 支援的資料類型 | **輸入**文字 **輸出**音訊 |
| token 上限[[*]](/docs/tokens/) | **輸入 token 上限** 8,192 **輸出 token 上限** 16,384 |
| 功能 | [**音訊生成**](/docs/speech-generation/) 支援 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 不支援 [**File search**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/function-calling/) 不支援 [**使用 Google 地圖接地**](/docs/maps-grounding/) 不支援 [**使用 Google 搜尋接地**](/docs/google-search/) 不支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 不支援 [**結構化輸出**](/docs/structured-output/) 不支援 [**思考**](/docs/thinking/) 不支援 [**URL 上下文**](/docs/url-context/) 不支援 |
| 使用方式 | [**Batch API**](/docs/batch-api/) 不支援 [**Flex inference**](/docs/flex-inference/) 不支援 [**Priority inference**](/docs/priority-inference/) 不支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | `gemini-2.5-flash-preview-tts` |
| 最近更新 | 2025 年 12 月 |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-2.5-flash-preview-tts/#pricing)。 |


## 定價 {#pricing}


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.50（文字） |
    | 輸出價格 | 免費 | $10.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.25（文字） |
    | 輸出價格 | 不提供 | $5.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |
