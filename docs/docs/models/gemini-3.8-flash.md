# Gemini 3.8 Flash

Gemini 3.8 Flash 是我們最聰明的 Flash 模型，專為長時間的軟體工程、自主代理與複雜的企業工作流程打造，同時保有 Flash 的速度與成本效益。

[在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.8-flash)


!!! info " "

      使用您的程式設計代理遷移至 Gemini 3.8 Flash：

      ```prompt
      Migrate this project to gemini-3.8-flash using https://aistudio.google.com/docs/models/gemini-3.8-flash.md and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
      ```


## 文件 {#documentation}

功能與能力的完整說明請參閱
[Gemini 3.8 Flash 的新功能](/docs/whats-new-gemini-3.8/)
頁面。

## gemini-3.8-flash {#gemini-38-flash}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-3.8-flash` |
| 支援的資料類型 | **輸入** 文字、圖片、影片、音訊與 PDF **輸出** 文字 |
| token 上限[[*]](/docs/tokens/) | **輸入 token 上限** 1,048,576 **輸出 token 上限** 65,536 |
| 功能 | [**音訊生成**](/docs/speech-generation/) 不支援 [**程式碼執行**](/docs/code-execution/) 支援 [**電腦操作**](/docs/computer-use/) 支援 [**上下文快取**](/docs/caching/) 支援 [**檔案搜尋**](/docs/file-search/) 支援 [**函式呼叫**](/docs/function-calling/) 支援 [**使用 Google 地圖接地**](/docs/maps-grounding/) 支援 [**使用 Google 搜尋接地**](/docs/google-search/) 支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 不支援 [**結構化輸出**](/docs/structured-output/) 支援 [**推理**](/docs/thinking/) 支援（low、medium、high） [**工具擷取**](/docs/tool-retrieval/) 支援（預覽版） 注意：不支援 `minimal`，使用時會傳回錯誤。 [**網址上下文**](/docs/url-context/) 支援 |
| 使用方式 | [**Batch API**](/docs/batch-api/) 支援 [**Flex 推論**](/docs/flex-inference/) 支援 [**Priority 推論**](/docs/priority-inference/) 支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。 | 穩定版：`gemini-3.8-flash` |
| 最近更新 | 2026 年 9 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-3-8-flash/) |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-3.8-flash/#pricing)。 |


## 定價 {#pricing}


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.75 至 2026 年 12 月 31 日止。$1.50 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 免費 | $3.75 至 2026 年 12 月 31 日止。$7.50 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 免費 | $0.075 至 2026 年 12 月 31 日止。$0.15 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供** | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供** | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.375 至 2026 年 12 月 31 日止。$0.75 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 不提供 | $1.875 至 2026 年 12 月 31 日止。$3.75 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 不提供 | $0.0375 至 2026 年 12 月 31 日止。$0.075 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.375 至 2026 年 12 月 31 日止。$0.75 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 不提供 | $1.875 至 2026 年 12 月 31 日止。$3.75 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 不提供 | $0.0375 至 2026 年 12 月 31 日止。$0.075 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.35 至 2026 年 12 月 31 日止。$2.70 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 免費 | $6.75 至 2026 年 12 月 31 日止。$13.50 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 免費 | $0.135 至 2026 年 12 月 31 日止。$0.27 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

\*\* 可在 Google AI Studio 中測試。
