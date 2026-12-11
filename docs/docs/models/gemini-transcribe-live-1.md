# Gemini Transcribe Live 1

Gemini Transcribe Live 1（`gemini-transcribe-live-1`）透過 [Gemini Live API](/docs/live-api/) 提供即時串流語音轉文字功能。它以串流方式輸出 88 種語言的暫定與定稿轉錄稿，支援 8 kHz 與 16 kHz PCM 音訊，並包含自訂詞彙、智慧轉錄與多輪語音編輯。

如需處理最長 8 小時的預錄音訊、單字層級時間戳記與說話者分離，請使用 [Gemini Transcribe 1](/docs/models/gemini-transcribe-1/)（`gemini-transcribe-1`）。

[在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-transcribe-live-1)

## 文件 {#documentation}

WebSocket 設定、音訊串流、VAD 策略與設定選項請參閱[即時轉錄](/docs/live-api/live-transcribe/)指南，計費詳情請參閱[定價](/docs/models/gemini-transcribe-live-1/#pricing)。

## gemini-transcribe-live-1 {#gemini-transcribe-live-1}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-transcribe-live-1` |
| 支援的資料類型 | **輸入** 串流音訊（原始 16 位元 PCM，包含 8 kHz 與 16 kHz）**輸出** 串流文字轉錄稿（暫定與定稿） |
| token 與工作階段上限[[*]](/docs/tokens/) | **輸入 token 上限** 32,768 **輸出 token 上限** 8,192 **工作階段時長上限** 每個連續串流工作階段最長 10 分鐘 |
| 功能 | [**即時轉錄**](/docs/live-api/live-transcribe/) 支援 [**Live API**](/docs/live-api/) 支援 [**自訂詞彙**](/docs/live-api/live-transcribe/#custom-vocabulary-biasing) 支援 [**智慧轉錄**](/docs/live-api/live-transcribe/#smart-transcription) 支援 [**說話者分離**](/docs/transcribe/#speaker-diarization) 不支援 [**單字層級時間戳記**](/docs/transcribe/#word-timestamps) 不支援 [**程式碼執行**](/docs/code-execution/) 不支援 [**上下文快取**](/docs/caching/) 不支援 [**檔案搜尋**](/docs/file-search/) 不支援 [**函式呼叫**](/docs/function-calling/) 不支援 [**使用 Google 搜尋接地**](/docs/google-search/) 不支援 [**圖片生成**](/docs/image-generation/) 不支援 [**推理**](/docs/thinking/) 不支援 |
| 使用方式 | [**Batch API**](/docs/batch-api/) 不支援 [**Flex 推論**](/docs/flex-inference/) 不支援 [**Priority 推論**](/docs/priority-inference/) 不支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | 穩定版：`gemini-transcribe-live-1` |
| 最近更新 | 2026 年 12 月 |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-transcribe-live-1/#pricing)與[速率限制](/docs/rate-limits/#gemini-transcribe-live-1)。 |


## 定價 {#pricing}


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $2.50 或 $0.0038/分鐘*（音訊） |
    | 輸出價格 | 免費 | $15.00 或 $0.0026/分鐘*（文字） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 估計價格以輸入每秒 25 個音訊 token、輸出每分鐘 175 個文字 token 計算，Gemini Transcribe Live 1 的有效混合費率約為每分鐘 $0.0064（每小時 $0.38）。

## 功能支援與限制 {#feature-support-and-limitations}

| 功能 | 支援 | 備註 |
| :--- | :--- | :--- |
| 語言自動偵測 | 88 種語言 | 支援多語言音訊與語言混雜切換。 |
| 音訊輸入 | 8 kHz 與 16 kHz PCM | 可處理電信音訊、嘈雜環境、簡短回覆與英數字元代碼。 |
| 背景噪音過濾 | 支援 | 抑制背景交談聲並忽略靜音。 |
| 自訂詞彙 | 最多 1,000 個詞彙 | 使辨識偏向特定領域術語與專有名詞。 |
| 智慧轉錄與語音編輯 | 支援 | 格式化轉錄稿，並以選用的 `source_text` 追蹤多輪編輯（接受最多 64 KiB，每輪輸出的有效上限為 8,192 個 token，超過約 30 KiB 的長文件可能遭到截斷）。 |
| VAD 策略 | 自動、混合、手動 | 預設啟用自動 VAD；支援 `audio_stream_end`（混合）與 `activity_start`/`activity_end`（手動）。 |
| 說話者分離 | 不支援 | 請使用 [Gemini Transcribe 1](/docs/models/gemini-transcribe-1/)。 |
| 單字層級時間戳記 | 不支援 | 請使用 [Gemini Transcribe 1](/docs/models/gemini-transcribe-1/)。 |
| 工作階段時長 | 10 分鐘 | 如需更長的串流，請重新連線以開始新的工作階段。 |

## 從 Gemini 3.5 Transcribe Live 移轉 {#migrating}

Gemini Transcribe Live 1 是 [`gemini-3.5-transcribe-live`](/docs/models/gemini-3.5-transcribe/) 的直接升級版本，使用相同的 Live API 架構：

*   **模型字串**：將 `gemini-3.5-transcribe-live` 替換為 `gemini-transcribe-live-1`。
*   **串流與電信**：更低的輪替延遲、更佳的 8 kHz 電信與嘈雜環境準確度，以及更佳的簡短回覆與英數字元代碼辨識能力。
*   **自訂詞彙**：`custom_vocabulary` 支援最多 1,000 個詞彙。

## 支援的語言 {#supported-languages}

Gemini Transcribe Live 1 支援 88 種語言的自動語言偵測與語言混雜切換，包括下列 BCP-47 語言代碼：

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
