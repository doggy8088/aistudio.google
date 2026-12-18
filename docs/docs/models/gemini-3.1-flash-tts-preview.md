# Gemini 3.1 Flash TTS (text-to-speech) preview


!!! warning " "

      `gemini-3.1-flash-tts-preview` 將於 2027 年 1 月 30 日上午 9:00 PT 關閉，
      屆時請求將傳回錯誤。請遷移至
      [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts/)
      (`gemini-3.8-flash-tts`) 或
      [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts/)
      (`gemini-3.8-flash-lite-tts`)。請參閱[淘汰時程](/docs/deprecations/#gemini-3-preview-models)
      與[遷移指南](/docs/speech-generation/#migration)。


Gemini 3.1 Flash TTS Preview 模型提供強大、低延遲的語音生成，輸出自然，並支援可引導的提示詞與富表現力的音訊標籤，可精確控制旁白。

[在 Google AI Studio 中試用](https://aistudio.google.com?model=gemini-3.1-flash-tts-preview)

## 文件 {#documentation}

Gemini 3.1 Flash TTS Preview 模型導入了富表現力的 [音訊標籤](/docs/speech-generation/#controllable)
來控制旁白，並在自然度、可控性與多語言能力方面全面提升。

請參閱 [文字轉語音](/docs/speech-generation/) 指南，瞭解功能與能力的完整說明。

## gemini-3.1-flash-tts-preview {#gemini-31-flash-tts-preview}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-3.1-flash-tts-preview` |
| 支援的資料類型 | **輸入** 文字 **輸出** 音訊 |
| token 上限[[*]](/docs/tokens/) | **輸入 token 上限** 8,192 **輸出 token 上限** 16,384 |
| 功能 | [**語音生成**](/docs/speech-generation/) 支援 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 不支援 [**檔案搜尋**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/function-calling/) 不支援 [**使用 Google Maps 接地**](/docs/maps-grounding/) 不支援 [**使用 Google 搜尋接地**](/docs/google-search/) 不支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 不支援 [**結構化輸出**](/docs/structured-output/) 不支援 [**思考**](/docs/thinking/) 不支援 [**URL 上下文**](/docs/url-context/) 不支援 |
| 使用選項 | [**Batch API**](/docs/batch-api/) 支援 [**Flex 推論**](/docs/flex-inference/) 不支援 [**優先推論**](/docs/priority-inference/) 不支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | `gemini-3.1-flash-tts-preview` |
| 最近更新 | 2026 年 4 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-1-flash-audio/) |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-3.1-flash-tts-preview/#pricing)。 |


## 定價 {#pricing}


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.00（文字） |
    | 輸出價格 | 免費 | $20.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.50（文字） |
    | 輸出價格 | 不提供 | $10.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |
