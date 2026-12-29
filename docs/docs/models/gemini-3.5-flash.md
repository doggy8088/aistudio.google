# Gemini 3.5 Flash


!!! note " "

    Gemini 3.5 Flash (`gemini-3.5-flash`) 已淘汰，無法在 Google AI Studio 中選用。傳送至 `gemini-3.5-flash` 的 API 要求會自動導向 [Gemini 3.6 Flash (`gemini-3.6-flash`)](/docs/models/gemini-3.6-flash/)。自動導向帶來三項破壞性 API 變更：

    *   以 `model` 回合結尾的要求（包括後接空的 `user` 回合時）會失敗，並傳回 HTTP `400` 錯誤：`Requests ending with a model turn are not supported.` 請移除預填的 `model` 回合，改用 `system_instruction` 參數或[結構化輸出](/docs/structured-output/)。
    *   Gemini 3.6 Flash 會默默忽略範圍內的 `temperature` 與 `top_p` 值，以及 GenerateContent API 中的 `top_k`。超出範圍的值與 Interactions API 的 `top_k` 要求會傳回 HTTP `400`。請移除這些參數，改在 `system_instruction` 參數中定義明確規則。
    *   在工具呼叫前要求原始結構化文字（例如 XML 或 YAML）的提示詞，可能觸發 `MALFORMED_FUNCTION_CALL` 結束原因（或 Interactions API 中的 `malformed_tool_call` 錯誤）。請改用專用的函式呼叫或 Markdown 標題。請參閱[工具呼叫前文字要求的因應做法](/docs/function-calling/#workarounds-for-pre-tool-text-requirements)。

    請將模型字串更新為 `gemini-3.6-flash`，或遷移至 [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash/)。請參閱 [API 變更與參數更新](/docs/whats-new-gemini-3.6/#api-changes-and-parameter-updates) 與 [Gemini 3.6 Flash 遷移檢查清單](/docs/whats-new-gemini-3.6/#migrate-to-gemini-3-6-flash)。


Gemini 3.5 Flash 是已淘汰的上一代 Flash 模型，提供持續的前沿級智慧，針對真實世界任務最佳化，同時具備更快的速度與更低的成本。

## 文件 {#documentation}

請參閱
[Gemini 3.5 Flash 的新功能](/docs/whats-new-gemini-3.5/)
頁面，瞭解功能與能力的完整說明。

## gemini-3.5-flash {#gemini-35-flash}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-3.5-flash` |
| 支援的資料類型 | **輸入** 文字、圖片、影片、音訊與 PDF **輸出** 文字 |
| token 上限[[*]](/docs/tokens/) | **輸入 token 上限** 1,048,576 **輸出 token 上限** 65,536 |
| 功能 | [**語音生成**](/docs/speech-generation/) 不支援 [**程式碼執行**](/docs/code-execution/) 支援 [**電腦操作**](/docs/computer-use/) 支援 [**上下文快取**](/docs/caching/) 支援 [**檔案搜尋**](/docs/file-search/) 支援 [**函式呼叫**](/docs/function-calling/) 支援 [**使用 Google Maps 接地**](/docs/maps-grounding/) 支援 [**使用 Google 搜尋接地**](/docs/google-search/) 支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 不支援 [**結構化輸出**](/docs/structured-output/) 支援 [**思考**](/docs/thinking/) 支援 [**URL 上下文**](/docs/url-context/) 支援 |
| 使用選項 | [**Batch API**](/docs/batch-api/) 支援 [**Flex 推論**](/docs/flex-inference/) 支援 [**優先推論**](/docs/priority-inference/) 支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | 已淘汰：`gemini-3.5-flash`（自動路由至 `gemini-3.6-flash`） | 預覽版：`gemini-3-flash-preview` |
| 最近更新 | 2026 年 5 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-5-flash/) |
