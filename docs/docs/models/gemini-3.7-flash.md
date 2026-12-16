# Gemini 3.7 Flash


!!! note " "

       **已淘汰：** Gemini 3.7 Flash
      （`gemini-3.7-flash`）已淘汰，並由
      [Gemini 3.8 Flash（`gemini-3.8-flash`）](/docs/latest-model/) 取代。它已無法
      在 Google AI Studio 中選取，發送至
      `gemini-3.7-flash` 的 API 要求會自動導向 `gemini-3.8-flash`。


Gemini 3.7 Flash 是 Gemini 3 系列中原生多模態推理模型的上一代版本，
現已由 [Gemini 3.8 Flash](/docs/latest-model/) 取代。

## 文件 {#documentation}

功能與能力的參考說明請參閱 [Gemini 3.7 Flash 的新功能](/docs/whats-new-gemini-3.7/) 頁面；
Gemini 3.8 Flash 請參閱[最新模型](/docs/latest-model/)頁面。

## gemini-3.7-flash {#gemini-37-flash}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-3.7-flash` |
| 支援的資料類型 | **輸入** 文字、圖片、影片、音訊與 PDF **輸出** 文字 |
| token 上限[[*]](/docs/tokens/) | **輸入 token 上限** 1,048,576 **輸出 token 上限** 65,536 |
| 功能 | [**音訊生成**](/docs/speech-generation/) 不支援 [**程式碼執行**](/docs/code-execution/) 支援 [**電腦操作**](/docs/computer-use/) 支援 [**上下文快取**](/docs/caching/) 支援 [**檔案搜尋**](/docs/file-search/) 支援 [**函式呼叫**](/docs/function-calling/) 支援 [**使用 Google 地圖接地**](/docs/maps-grounding/) 支援 [**使用 Google 搜尋接地**](/docs/google-search/) 支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 不支援 [**結構化輸出**](/docs/structured-output/) 支援 [**推理**](/docs/thinking/) 支援（low、medium、high） 注意：不支援 `minimal`，使用時會傳回錯誤。 [**網址上下文**](/docs/url-context/) 支援 |
| 使用方式 | [**Batch API**](/docs/batch-api/) 支援 [**Flex 推論**](/docs/flex-inference/) 支援 [**Priority 推論**](/docs/priority-inference/) 支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | 已淘汰：`gemini-3.7-flash`（自動導向 `gemini-3.8-flash`） |
| 最近更新 | 2026 年 8 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-7-flash/) |
