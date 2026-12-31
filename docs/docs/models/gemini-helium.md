# Gemini Helium

Gemini Helium（`gemini-helium`）以同級最佳的智慧結合速度與效率，適用於高流量工作負載、平行子代理與複雜的日常任務，並具備統一的 100 萬 token 上下文視窗、五種可設定的思考層級，以及預設啟用的自動影片處理。

[Try in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-helium)


!!! info " "

      使用您的程式設計代理遷移至 Gemini Helium：

      ```prompt
      Migrate this project to gemini-helium using https://aistudio.google.com/docs/models/gemini-helium.md and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
      ```


## 文件 {#documentation}

如需功能、API 預設值，以及從 Gemini Hydrogen 與 Gemini 3.8 Flash 遷移的完整說明，請參閱 [Gemini Helium 的新功能](/docs/whats-new-gemini-helium/) 頁面；如需將 Helium 與 Hydrogen、Carbon、Neon 及 Flash-Lite 比較，請參閱[選擇模型](/docs/choosing-a-model/)。

## gemini-helium {#gemini-helium}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | `gemini-helium` |
| 支援的資料類型 | **輸入** 文字、圖片、影片、音訊與[文件](/docs/document-processing/)（PDF、Office、OpenDocument）**輸出** 文字 |
| token 上限[[*]](/docs/tokens/) | **上下文視窗（輸入與輸出 token 共用上限）** 1,048,576 **輸出上限** 65,536（每次要求的預設值）/ 最高 1,048,576（在統一的 100 萬 token 上下文視窗中共用） |
| 功能 | [**代理式影片理解**](/docs/video-understanding/#agentic-video-understanding) 支援（預設為 auto） [**音訊生成**](/docs/speech-generation/) 不支援 [**程式碼執行**](/docs/code-execution/) 支援 [**電腦使用**](/docs/computer-use/) 支援 [**上下文快取**](/docs/caching/) 支援（僅限隱含） 附註：不支援明確快取。 [**File search**](/docs/file-search/) 支援 [**函式呼叫**](/docs/function-calling/) 支援 [**使用 Google Maps 接地**](/docs/maps-grounding/) 支援 [**使用 Google 搜尋接地**](/docs/google-search/) 支援 [**圖片生成**](/docs/image-generation/) 不支援 [**Live API**](/docs/live-api/) 不支援 [**結構化輸出**](/docs/structured-output/) 支援 [**推理**](/docs/thinking/) 支援（minimal、low、medium、high、xhigh） [**工具擷取**](/docs/tool-retrieval/) 支援（Preview） [**URL 上下文**](/docs/url-context/) 支援 |
| 使用選項 | [**Batch API**](/docs/batch-api/) 支援 [**Flex 推論**](/docs/flex-inference/) 支援 [**Priority 推論**](/docs/priority-inference/) 支援 |
| 版本 | 詳情請參閱[模型版本模式](/docs/models/#model-versions)。* 穩定版：`gemini-helium` |
| 最近更新 | 2026 年 12 月 |
| 模型卡 | [模型卡](https://deepmind.google/models/model-cards/gemini-helium/) |
| 定價 | 請參閱下方的[定價](/docs/models/gemini-helium/#pricing)。 |


## 定價 {#pricing}


!!! note " "

      模型處理的每一個 token 都會計算並收費，包括思考 token，以及使用接地時的內部工具系統指令與函式宣告。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.50 |
    | 輸出價格（含思考 token） | 免費 | $7.50 |
    | 上下文快取價格 | 免費 | $0.075 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google Maps 接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.75 |
    | 輸出價格（含思考 token） | 不提供 | $3.75 |
    | 上下文快取價格 | 不提供 | $0.0375 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.75 |
    | 輸出價格（含思考 token） | 不提供 | $3.75 |
    | 上下文快取價格 | 不提供 | $0.0375 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $2.70 |
    | 輸出價格（含思考 token） | 免費 | $13.50 |
    | 上下文快取價格 | 免費 | $0.135 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google Maps 接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## 效能 {#performance}

下表將 Gemini Helium 與其他模型在標準基準測試上的表現進行比較。粗體數值表示每一列的最高分。

| 類別 | 基準測試 | Gemini Helium | Gemini Hydrogen | GPT-6.1 Terra | Claude Sonnet 5.5 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 一般能力 | AA Index v5.1 | **55** | 50 | 47 | 52 |
| 代理程式設計 | SWE-sweep (mini-SWE) | **9.1%** | 5.3% | 6.2% | 6.1% |
| 代理程式設計 | SWE-sweep (Antigravity CLI) | **18.9%** | 13.5% | - | - |
| 代理程式設計 | Terminal-Bench 4.1 (cheating-adjusted, Antigravity CLI for Gemini) | 60.0% | 59.7% | 53.3% | **63.9%** |
| 知識工作 | Agents' Last Exam v1.1 (ALE Claw) | **74.3%** | 67.3% | 65.0% | 68.8% |
| 知識工作 | AutomationBench v1.5 (Pass^5) | **52.0%** | 44.0% | 24.0% | 35.0% |
| 多模態理解 | MKA (Climb WSR) | **53.8%** | 53.4% | 43.8% | 52.0% |
| 多模態理解 | Video-MME-v2 (group score) | **64.6%** | 64.1% | 56.7% | 49.0% |
| 長上下文 | GraphWalks (256k to 1M, BFS F1) | **86.8%** | 58.5% | 76.0% | 77.9% |
| 科學與推理 | Terminal-Bench-Science 0.1 (native harness) | **61.0%** | 52.9% | 58.3% | 59.9% |
| 科學與推理 | HLE-Diamond | **64.7%** | 58.8% | 47.3% | 53.3% |

詳情請參閱 [Gemini Helium 評估方法](https://deepmind.google/models/evals-methodology/gemini-helium)。
