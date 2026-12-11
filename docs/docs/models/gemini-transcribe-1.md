# Gemini Transcribe 1

Gemini Transcribe 1（`gemini-transcribe-1`）可轉錄最長 8 小時的預錄音訊，支援最多 93 種語言。它支援單字層級時間戳記、說話者分離（最多 8 位說話者）、自訂詞彙（最多 1,000 個詞彙），以及具備語音編輯的智慧轉錄。

如需透過 WebSocket 進行即時串流，請使用
[Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1/)
（`gemini-transcribe-live-1`）。

[在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-transcribe-1)

## 文件 {#documentation}

設定方式、API 範例與設定選項請參閱[音訊轉錄](/docs/transcribe/)指南，計費詳情請參閱[定價](/docs/models/gemini-transcribe-1/#pricing)。

## gemini-transcribe-1 {#gemini-transcribe-1}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-transcribe-1` |
| 支援的資料類型 | **輸入** 音訊（最長 8 小時）**輸出** 文字、單字標註（時間戳記與說話者標籤） |
| token 與音訊上限[[*]](/docs/tokens/) | **輸入 token 上限** 1,048,576 **輸出 token 上限** 262,144 **音訊時長上限** 每個要求最長 8 小時，適用於轉錄與單字層級時間戳記。啟用說話者分離時，每個要求最長 15 分鐘。 |
| 功能 | [**音訊轉錄**](/docs/transcribe/) 支援 [**說話者分離**](/docs/transcribe/#speaker-diarization) 支援 [**單字層級時間戳記**](/docs/transcribe/#word-timestamps) 支援 [**自訂詞彙**](/docs/transcribe/#custom-vocabulary) 支援 [**智慧轉錄**](/docs/transcribe/#transcription-modes) 支援 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 不支援 [**檔案搜尋**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/function-calling/) 不支援 [**使用 Google 搜尋接地**](/docs/google-search/) 不支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 不支援 [**推理**](/docs/thinking/) 不支援 |
| 使用方式 | [**Batch API**](/docs/batch-api/) 不支援 [**Flex 推論**](/docs/flex-inference/) 不支援 [**Priority 推論**](/docs/priority-inference/) 不支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | 穩定版：`gemini-transcribe-1` |
| 最近更新 | 2026 年 12 月 |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-transcribe-1/#pricing)與[速率限制](/docs/rate-limits/#gemini-transcribe-1)。 |


## 定價 {#pricing}


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.25 或 $0.0019/分鐘*（音訊） |
    | 輸出價格 | 免費 | $7.50 或 $0.0013/分鐘*（文字） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 估計價格以輸入每秒 25 個音訊 token、輸出每分鐘 175 個文字 token 計算，Gemini Transcribe 1 的有效混合費率約為每分鐘 $0.0032（每小時 $0.19）。

## 功能支援與限制 {#feature-support-and-limitations}

| 功能 | 支援 | 備註 |
| :--- | :--- | :--- |
| 語言自動偵測 | 最多 93 種語言 | 支援多語言音訊與語言混雜切換。 |
| 音訊時長 | 最長 8 小時 | 轉錄與單字層級時間戳記的單一要求上限。 |
| 單字層級時間戳記 | 最長 8 小時 | 需要 `verbatim` 模式（`generateContent` 中為 `VERBATIM`）。 |
| 說話者分離 | 最多 8 位說話者 | 支援最長 15 分鐘的錄音。需要 `verbatim` 模式。 |
| 自訂詞彙 | 最多 1,000 個詞彙 | 使辨識偏向特定領域術語、縮寫與專有名詞。可與說話者分離及單字層級時間戳記搭配使用。 |
| 智慧轉錄與語音編輯 | 支援 | 格式化轉錄稿，並支援以選用的 `source_text`（最多 64 KiB）進行口述編輯。與說話者分離及時間戳記不相容。 |

## 從 Gemini 3.5 Transcribe 移轉 {#migrating}

Gemini Transcribe 1 是 [`gemini-3.5-transcribe`](/docs/models/gemini-3.5-transcribe/) 的直接升級版本，使用相同的要求架構：

*   **模型字串**：將 `gemini-3.5-transcribe` 替換為 `gemini-transcribe-1`。
*   **更長的音訊**：轉錄與單字層級時間戳記現在每個要求支援最長 8 小時。
*   **說話者分離**：在最長 15 分鐘的錄音中支援最多 8 位說話者。如需處理更長的音訊，請停用說話者分離，或將音訊分割為 15 分鐘或更短的片段。
*   **自訂詞彙**：`custom_vocabulary` 支援最多 1,000 個詞彙。

## 支援的語言 {#supported-languages}

Gemini Transcribe 1 支援最多 93 種語言的自動語言偵測與語言混雜切換，包括下列 BCP-47 語言代碼：

| 語言 | BCP-47 代碼 | 語言 | BCP-47 代碼 |
| :--- | :--- | :--- | :--- |
| 南非荷蘭語 | `af-ZA` | 日語 | `ja-JP` |
| 阿姆哈拉語 | `am-ET` | 爪哇語 | `jv-ID` |
| 阿拉伯語（埃及） | `ar-EG` | 卡布佛得魯語 | `kea-CV` |
| 亞美尼亞語 | `hy-AM` | 康納達語 | `kn-IN` |
| 阿薩姆語 | `as-IN` | 哈薩克語 | `kk-KZ` |
| 亞塞拜然語 | `az-AZ` | 韓語 | `ko-KR` |
| 白俄羅斯語 | `be-BY` | 吉爾吉斯語 | `ky-KG` |
| 孟加拉語（孟加拉） | `bn-BD` | 拉脫維亞語 | `lv-LV` |
| 孟加拉語（印度） | `bn-IN` | 林加拉語 | `ln-CD` |
| 波士尼亞語 | `bs-BA` | 立陶宛語 | `lt-LT` |
| 保加利亞語 | `bg-BG` | 馬其頓語 | `mk-MK` |
| 保加利亞語（阿羅馬尼亞語） | `rup-BG` | 馬來語 | `ms-MY` |
| 緬甸語 | `my-MM` | 馬拉雅拉姆語 | `ml-IN` |
| 粵語（繁體） | `yue-Hant-HK` | 馬爾他語 | `mt-MT` |
| 加泰隆尼亞語 | `ca-ES` | 華語（簡體） | `cmn-Hans-CN` |
| 宿霧語 | `ceb` | 馬拉地語 | `mr-IN` |
| 中部高棉語 | `km-KH` | 蒙古語 | `mn-MN` |
| 克羅埃西亞語 | `hr-HR` | 尼泊爾語 | `ne-NP` |
| 捷克語 | `cs-CZ` | 挪威語 | `nb-NO` |
| 丹麥語 | `da-DK` | 奧里亞語 | `or-IN` |
| 荷蘭語 | `nl-NL` | 波蘭語 | `pl-PL` |
| 英語（英國） | `en-GB` | 葡萄牙語（巴西） | `pt-BR` |
| 英語（印度） | `en-IN` | 葡萄牙語（葡萄牙） | `pt-PT` |
| 英語（美國） | `en-US` | 旁遮普語 | `pa-IN` |
| 愛沙尼亞語 | `et-EE` | 旁遮普語（古木基文字） | `pa-Guru-IN` |
| 波斯語 | `fa-IR` | 羅馬尼亞語 | `ro-RO` |
| 菲律賓語 | `fil-PH` | 俄語 | `ru-RU` |
| 芬蘭語 | `fi-FI` | 塞爾維亞語 | `sr-RS` |
| 法語 | `fr-FR` | 信德語（阿拉伯文字） | `sd-Arab-IN` |
| 加利西亞語 | `gl-ES` | 斯洛伐克語 | `sk-SK` |
| 喬治亞語 | `ka-GE` | 斯洛維尼亞語 | `sl-SI` |
| 德語 | `de-DE` | 西班牙語（拉丁美洲） | `es-419` |
| 希臘語 | `el-GR` | 西班牙語（美國） | `es-US` |
| 古吉拉特語 | `gu-IN` | 斯瓦希里語（肯亞） | `sw-KE` |
| 豪薩語 | `ha-NG` | 瑞典語 | `sv-SE` |
| 希伯來語 | `he-IL` | 塔吉克語 | `tg-TJ` |
| 印地語 | `hi-IN` | 泰盧固語 | `te-IN` |
| 匈牙利語 | `hu-HU` | 泰語 | `th-TH` |
| 冰島語 | `is-IS` | 土耳其語 | `tr-TR` |
| 印尼語 | `id-ID` | 烏克蘭語 | `uk-UA` |
| 義大利語 | `it-IT` | 烏茲別克語 | `uz-UZ` |
| 越南語 | `vi-VN` |  |  |
