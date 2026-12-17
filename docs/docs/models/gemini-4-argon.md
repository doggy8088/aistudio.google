# Gemini 4 Argon


!!! note " "

      Gemini 4 Argon（`gemini-4-argon`）已[淘汰](/docs/deprecations/#gemini-4-models)，無法再於 Google AI Studio 中選取。自 2026 年 12 月 15 日起，現有專案發往 `gemini-4-argon` 的 API 要求會自動路由至 [Gemini 4 Carbon（`gemini-4-carbon`）](/docs/models/gemini-4-carbon/)，並按 [Gemini 4 Carbon 計價](/docs/pricing/#gemini-4-carbon)收費。新專案無法呼叫 `gemini-4-argon`。

      兩個模型共用相同的 API 結構、速率限制，以及標準、批次、彈性與優先級計價。`gemini-4-carbon` 可使用更多思考 token。請將模型字串更新為 `gemini-4-carbon`，或使用 [Gemini 4 Neon（`gemini-4-neon`）](/docs/models/gemini-4-neon/)以獲得更快的回應。請參閱 [Gemini 4 Carbon 移轉指南](/docs/whats-new-gemini-4-carbon/#migrate-from-gemini-4-argon)或 [Gemini 4 Neon 移轉指南](/docs/whats-new-gemini-4-neon/#migrate-from-gemini-4)。


Gemini 4 Argon（`gemini-4-argon`）是已淘汰的 Gemini 4 前沿推理模型。現有專案的 API 要求會自動路由至 [Gemini 4 Carbon](/docs/models/gemini-4-carbon/)。新專案無法呼叫 `gemini-4-argon`。與 Carbon 相同，它支援統一的 100 萬 tokens 上下文視窗，以及最高 100 萬 tokens 的 [long decode](/docs/long-decode/)。

## 文件 {#documentation}

如需功能與 API 詳細資訊的參考說明，請參閱 [What's new in Gemini 4 Argon](/docs/whats-new-gemini-4-argon/) 頁面。如需升級選項，請參閱 [Gemini 4 Carbon 移轉指南](/docs/whats-new-gemini-4-carbon/#migrate-from-gemini-4-argon)或[選擇模型](/docs/choosing-a-model/)。

## gemini-4-argon {#gemini-4-argon}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-4-argon` |
| 支援的資料類型 | **輸入** 文字、圖片、影片、音訊與[文件](/docs/document-processing/)（PDF、Office、OpenDocument）**輸出** 文字 |
| token 上限[[*]](/docs/tokens/) | **上下文視窗（輸入與輸出 tokens 共用上限）** 1,048,576 **輸出上限** 65,536（預設同步）/ 最高 1,048,576（搭配 [long decode](/docs/long-decode/)） |
| 功能 | [**代理式影片理解**](/docs/video-understanding/#agentic-video-understanding) 支援（預設為 static） [**音訊生成**](/docs/speech-generation/) 不支援 [**程式碼執行**](/docs/code-execution/) 支援 [**電腦使用**](/docs/computer-use/) 支援 [**上下文快取**](/docs/caching/) 支援（僅限隱含） 附註：不支援顯式快取。 [**File search**](/docs/file-search/) 支援 [**函式呼叫**](/docs/function-calling/) 支援 [**使用 Google Maps 接地**](/docs/maps-grounding/) 支援 [**使用 Google 搜尋接地**](/docs/google-search/) 支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 不支援 [**結構化輸出**](/docs/structured-output/) 支援 [**推理**](/docs/thinking/) 支援（low、medium、high） [**工具擷取**](/docs/tool-retrieval/) 支援（Preview） [**URL 上下文**](/docs/url-context/) 支援 |
| 使用選項 | [**Batch API**](/docs/batch-api/) 支援 [**Flex 推論**](/docs/flex-inference/) 支援 [**Priority 推論**](/docs/priority-inference/) 支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | 已淘汰：`gemini-4-argon`（現有專案的 API 要求會自動路由至 `gemini-4-carbon`。新專案無法呼叫 `gemini-4-argon`。） |
| 最近更新 | 2026 年 10 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-4-argon/) |
