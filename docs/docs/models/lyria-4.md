# Lyria 4

Lyria 4（`lyria-4`）是 Google 的音樂生成與編輯模型。它可建立 48 kHz 立體聲歌曲（約 45 秒至 5 分鐘），並附上標示段落的歌曲計畫與歌詞。它接受純器樂音訊參考，並在 [Interactions API](/docs/interactions-overview/) 與 `generateContent` API 上支援多輪編輯。

**主要更新**：

*   完整長度的 48 kHz 立體聲歌曲（約 45 秒至 5 分鐘），預設輸出 192 kbps MP3，並可選擇輸出 48 kHz WAV
*   純器樂音訊參考（WAV 或 MP3，最短 3 秒，上傳上限約 5 分鐘，風格視窗約 30 秒）
*   使用 `previous_interaction_id`（Interactions API）或 `Part.thought_signature`（`generateContent`）進行多輪歌曲編輯：延長、局部修補、翻唱或編輯歌詞
*   單一分軌編輯：每次呼叫可分離、新增、移除或替換一條分軌
*   無須先前輪次，直接編輯上傳的純器樂音軌
*   每個輸出皆自動加上 SynthID 音訊浮水印與 C2PA 來源中繼資料

[在 Google AI Studio 中試用](https://ai.studio/lyria4)

## 文件 {#documentation}

功能、編輯模式與能力的完整說明，請參閱[音樂生成](/docs/music-generation/)指南與 [Lyria 提示詞指南](/docs/lyria-prompt-guide/)。

!!! note " "

      **必須使用 `v1beta`**：`lyria-4` 可在 API 版本 `v1beta` 使用。近期的 Google Gen AI SDK 預設使用 `v1`，因此初始化用戶端時請固定使用 `v1beta`，避免 `404` 錯誤。請參閱[設定 API 版本](/docs/api-versions/#configure-api-version)。

## lyria-4 {#lyria-4}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `lyria-4` |
| 支援的資料類型 | **輸入** 文字與音訊（僅限純器樂上傳；不接受人聲上傳或圖片輸入）**輸出** 音訊（48 kHz 立體聲 MP3 或 WAV）、文字（歌曲計畫與歌詞） |
| token 上限[[*]](/docs/tokens/) | **輸入 token 上限** 1,048,576 **輸出 token 上限** 65,536 |
| 功能 | [**音訊生成**](/docs/music-generation/) 支援 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 不支援 [**檔案搜尋**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/function-calling/) 不支援 [**使用 Google 地圖接地**](/docs/maps-grounding/) 不支援 [**使用 Google 搜尋接地**](/docs/google-search/) 不支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 不支援 [**結構化輸出**](/docs/structured-output/) 不支援 [**思考**](/docs/thinking/) 不支援 [**URL 上下文**](/docs/url-context/) 不支援 |
| 使用選項 | [**Batch API**](/docs/batch-api/) 不支援 [**Flex 推論**](/docs/flex-inference/) 不支援 [**Priority 推論**](/docs/priority-inference/) 不支援 |
| 版本 | 如需詳細資訊，請參閱[模型版本命名模式](/docs/models/#model-versions)。* 穩定版：`lyria-4` |
| 最近更新 | 2026 年 12 月 |
| 定價 | 請參閱下方的[定價](/docs/models/lyria-4/#pricing)。 |


## 定價 {#pricing}


| 功能 | 免費級 | 付費級，每次請求（美元） |
| --- | --- | --- |
| Lyria 4（完整歌曲） | 不提供 | 每首歌曲 $0.10* |
| 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


* 依每次請求計費，包括每一輪編輯。遭到封鎖的要求不計費。請參閱[定價與計費](/docs/music-generation/#billing)。
