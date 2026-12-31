# Gemini Helium 的新功能

Gemini Helium（`gemini-helium`）以同級最佳的智慧結合速度與效率，適用於高流量工作負載、平行子代理與複雜的日常任務。


!!! info " "

      使用您的程式設計代理遷移至 Gemini Helium：

      ```prompt
      Migrate this project to gemini-helium using https://aistudio.google.com/docs/models/gemini-helium.md and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
      ```


Gemini Helium 在 Google AI Studio 與 Gemini API 的免費層級與付費層級皆可使用（同時支援 GenerateContent 與 Interactions API）。它以 [Gemini Hydrogen](/docs/whats-new-gemini-4-hydrogen/) 為基礎，憑藉統一的 100 萬 token 上下文視窗，提升高流量工作負載、平行子代理、電腦使用、程式設計，以及更敏銳的知識工作的速度與輸出效率。它還新增了 `minimal` [思考層級](/docs/thinking/#understanding-thinking-levels)，與 `low`、`medium`、預設的 `high` 及 `xhigh` 並列，並預設使用[自動影片處理](/docs/video-understanding/#agentic-video-understanding)。


  

**[在 AI Studio 中建構](https://aistudio.google.com/apps?model=gemini-helium)**

在 AI Studio Build 中建構全端 Web 應用程式。


  

**[從 Hydrogen 遷移](/docs/whats-new-gemini-helium/#migrate-from-gemini-4-hydrogen)**

使用遷移檢查清單升級現有的 Gemini Hydrogen 工作負載。


  

**[模型卡](/docs/models/gemini-helium/)**

查看 token 上限、支援的功能與完整規格。


本指南說明 Gemini Helium 的新功能、API 預設值、程式碼範例與遷移指引。

## 新模型 {#new-model}

| 模型 | 模型 ID | 思考層級 | 定價 |
| :--- | :--- | :--- | :--- |
| Gemini Helium | `gemini-helium` | `minimal`、`low`、`medium`、`high`（預設）、`xhigh` | 請參閱下方的[定價](/docs/whats-new-gemini-helium/#pricing)。 |

完整規格請參閱 [Gemini Helium 模型頁面](/docs/models/gemini-helium/) 與[最新 Gemini 模型](/docs/latest-model/)。

## 快速入門 {#quickstart}

使用 Interactions API 向 `gemini-helium` 傳送要求。模型預設使用 `high` 思考層級，同步輸出 token 上限為 64K。


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-helium",
          input="Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic."
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({});

      const interaction = await client.interactions.create({
        model: "gemini-helium",
        input: "Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic.",
      });

      console.log(interaction.output_text);
      ```

=== "REST"

      ```bash
      curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -X POST \
        -d '{
          "model": "gemini-helium",
          "input": "Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic."
        }'
      ```


## Gemini Helium 的新功能 {#whats-new-gemini-helium}

* **大規模的速度與效率**：相較於 [Gemini Hydrogen](/docs/whats-new-gemini-4-hydrogen/)，提升高流量工作負載、平行子代理、電腦使用、程式設計，以及更敏銳的知識工作的速度與輸出效率。
* **五種可設定的思考層級**：新增 `minimal`（近乎關閉思考），與 `low`、`medium`、`high`（預設）及 `xhigh` 並列，讓您能為簡單的輪次調低延遲，或為多步驟推理擴大規模。詳情請參閱[思考層級](/docs/whats-new-gemini-helium/#understanding-thinking-levels)一節。
* **預設自動影片處理**：未指定處理方式的影片部分預設為 `"auto"`，短片段走靜態處理、長影片走代理式處理，無需在用戶端檢查時長。請參閱[自動影片處理](/docs/whats-new-gemini-helium/#auto-video-processing)。
* **預設精簡的 PDF 處理**：僅在省略 `processing` 選項時傳送算繪的 288 DPI 頁面圖片（`page_image`），不再重複擷取的內嵌文字——Gemini 仍會從這些算繪的頁面圖片以視覺方式讀取文字。若要在頁面圖片之外一併包含擷取的 PDF 文字，請將 `content_layers` 設為 `["page_image", "page_text"]`（單獨傳入 `["page_text"]` 會省略算繪的頁面圖片，且明確要求 `page_text` 會就擷取的文字 token 收費；請參閱[文件處理](/docs/document-processing/#tokens-and-billing)）。
* **Managed Agents 的預設模型**：Gemini Managed Agents 中的 [Antigravity 代理](/docs/antigravity-agent/) 預設使用 Gemini Helium（`gemini-helium`）。請參閱[更新後的 Antigravity 代理](/docs/whats-new-gemini-helium/#managed-agents)。

## 自動影片處理 {#auto-video-processing}

在 Gemini Helium 上，使用支援的 Google GenAI SDK 版本時，影片部分若省略 `processing`，預設為 `"auto"`（包括 `background` 設為 `true` 的要求）。伺服器會將短片段以靜態方式、長影片以代理方式路由，讓您避免短片段的代理式來回，同時在長錄影上保留最高 88% 的 token 節省。

若要覆寫預設值，請在個別影片部分將 `"processing"` 設為 `"static"` 或 `"agentic"`：

=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      video_file = client.files.upload(file="path/to/clip.mp4")

      interaction = client.interactions.create(
          model="gemini-helium",
          input=[
              {
                  "type": "video",
                  "uri": video_file.uri,
                  "mime_type": video_file.mime_type,
                  "processing": "static",  # Override the "auto" default when needed
              },
              {"type": "text", "text": "Summarize every scene transition in this clip."},
          ],
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({});

      const videoFile = await client.files.upload({
        file: "path/to/clip.mp4",
        config: { mimeType: "video/mp4" },
      });

      const interaction = await client.interactions.create({
        model: "gemini-helium",
        input: [
          {
            type: "video",
            uri: videoFile.uri,
            mime_type: videoFile.mimeType,
            processing: "static", // Override the "auto" default when needed
          },
          { type: "text", text: "Summarize every scene transition in this clip." },
        ],
      });

      console.log(interaction.output_text);
      ```

=== "REST"

      ```bash
      curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -X POST \
        -d '{
          "model": "gemini-helium",
          "input": [
            {
              "type": "video",
              "uri": "'${file_uri}'",
              "mime_type": "video/mp4",
              "processing": "static"
            },
            {"type": "text", "text": "Summarize every scene transition in this clip."}
          ]
        }'
      ```

SDK 版本下限、多輪 `step_list` 重播規則與 token 計算行為，請參閱[代理式影片理解](/docs/video-understanding/#agentic-video-understanding)。

## 在 Helium、Hydrogen、Carbon、Neon 與其他模型之間做選擇 {#choosing-between-models}

Gemini Helium 接替 [Gemini Hydrogen](/docs/whats-new-gemini-4-hydrogen/)，適用於高流量工作負載、平行子代理、電腦使用、程式設計與複雜的日常任務。困難的架構、除錯、科學與安全驗證請使用 [Gemini Carbon](/docs/whats-new-gemini-4-carbon/)；前沿級智慧並快速完成複雜軟體工程與知識工作的端到端任務，請使用 [Gemini Neon](/docs/whats-new-gemini-4-neon/)。大量分類、路由與次秒級延遲目標則請繼續使用 [Gemini 3.5 Flash-Lite](/docs/whats-new-gemini-3.6/)。

您也可以在同一個工作流程中搭配使用 Gemini Neon（或用於長程深度驗證的 Gemini Carbon）與 Gemini Helium——讓 Neon 規劃系統介面或跨儲存庫除錯，再將程式碼編輯、平行子代理任務與測試執行委派給 Helium。如需並排比較、專門的模型建議與多模型程式碼範例，請參閱[選擇模型](/docs/choosing-a-model/)。

## 了解思考層級 {#understanding-thinking-levels}

[思考層級](/docs/thinking/) 是您在 Gemini Helium 中控管品質、延遲與 token 用量的主要手段。模型預設為 `high`，支援從 `minimal` 到 `xhigh` 的五種層級。

| 思考層級 | token 用量 | 適用時機 |
| :--- | :--- | :--- |
| `minimal` | 近乎關閉思考、延遲最低 | 快速聊天、擷取、分類，以及對延遲敏感的輪次。 |
| `low` | token 用量少、延遲低 | 對成本與延遲敏感的工作負載，以及仍能受益於輕度推理的高輸送量處理。 |
| `medium` | token 用量較低、回覆速度較快 | 互動式程式設計、即時 UI 原型製作、即時回應的聊天，以及對延遲敏感的工具呼叫。 |
| `high`（預設） | 在智慧與速度之間取得平衡 | 建議作為大多數任務的預設值，包括複雜程式設計、代理執行、工具呼叫與多模態知識工作。 |
| `xhigh` | token 用量最多、推理最深入 | 僅保留給 `high` 不足以應付的困難多步驟程式設計與代理問題，且您能接受以較高的延遲與 token 用量作為代價時使用。 |

大多數複雜任務請先從 `high` 開始；最佳化延遲與 token 支出時降至 `minimal`、`low` 或 `medium`；困難的多步驟問題則保留給 `xhigh`。請在各層級下執行評測，並將 `max_output_tokens` 設得夠高，避免上限截斷答案，接著挑選能達到您品質門檻的最低 `thinking_level`。詳情請參閱[思考指南](/docs/thinking/)。

=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-helium",
          input="Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
          generation_config={
              "thinking_level": "xhigh"
          }
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({});

      const interaction = await client.interactions.create({
        model: "gemini-helium",
        input: "Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
        generation_config: {
          thinking_level: "xhigh",
        },
      });

      console.log(interaction.output_text);
      ```

=== "REST"

      ```bash
      curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -X POST \
        -d '{
          "model": "gemini-helium",
          "input": "Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
          "generation_config": {
            "thinking_level": "xhigh"
          }
        }'
      ```


## 更新後的 Antigravity 代理 {#managed-agents}

Gemini Managed Agents 中的 [Antigravity 代理](/docs/antigravity-agent/) 預設使用 Gemini Helium（`gemini-helium`），為多步驟自主工作流程帶來更快的速度與更高的輸出效率。

=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      interaction = client.interactions.create(
          agent="antigravity-preview-09-2026",
          input=(
              "Audit https://web.dev for performance, Core Web Vitals, and SEO. "
              "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. "
              "Check search indexing with Google Search for site:web.dev. "
              "Format the output as a side-by-side scorecard table with prioritized fixes."
          ),
          environment="remote",
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const interaction = await client.interactions.create({
        agent: "antigravity-preview-09-2026",
        input:
          "Audit https://web.dev for performance, Core Web Vitals, and SEO. " +
          "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. " +
          "Check search indexing with Google Search for site:web.dev. " +
          "Format the output as a side-by-side scorecard table with prioritized fixes.",
        environment: "remote",
      }, { timeout: 300000 });

      console.log(interaction.output_text);
      ```

=== "REST"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
          "agent": "antigravity-preview-09-2026",
          "input": "Audit https://web.dev for performance, Core Web Vitals, and SEO. Query Google'\''s PageSpeed Insights API for both Mobile and Desktop strategies. Check search indexing with Google Search for site:web.dev. Format the output as a side-by-side scorecard table with prioritized fixes.",
          "environment": "remote"
        }'
      ```

若要使用其他模型，請在 `agent_config` 中設定底層的 Gemini 模型（請參閱[模型選擇](/docs/antigravity-agent/#model-selection)）。

## 遷移檢查清單 {#migration-checklist}


!!! note " "

      如果您使用支援技能的程式設計代理（例如 Antigravity），請安裝 [gemini-api-dev 技能](/docs/coding-agents/#gemini-api-dev) 以自動完成這次升級：

      ```none
      /gemini-api-dev migrate my app to Gemini Helium
      ```


### 從 Gemini Hydrogen 與其他 Gemini 4 模型遷移 {#migrate-from-gemini-4-hydrogen}

如果您目前執行的是 `gemini-4-hydrogen`、`gemini-4-carbon`、`gemini-4-neon` 或 `gemini-4-argon`，切換到 `gemini-helium` 使用相同的核心要求結構描述，但有三項行為更新需要檢查：

* **更新模型 ID**：在獨立要求或子代理輪次中，將 `model` 設為 `gemini-helium`。
* **檢查自動影片處理預設值**：在支援的 Google GenAI SDK 版本上，影片部分若省略 `processing`，預設為 `"auto"`（短影片以靜態方式執行，長影片以代理方式執行，包括 `background` 設為 `true` 時）。如果您的無狀態用戶端使用 `step_list`，請跨輪次保留 `processing_call` 與 `processing_result` 步驟；若需要固定的 1 FPS 取樣，則明確設定 `"processing": "static"`。請參閱[代理式影片理解](/docs/video-understanding/#agentic-video-understanding)。
* **檢查 PDF 預設擷取**：省略 `processing` 選項時，Helium 預設僅傳送算繪的 288 DPI 頁面圖片（`page_image`），不再在頁面圖片之外擷取內嵌的 PDF 文字——Gemini 仍會從這些算繪的頁面圖片以視覺方式讀取文字。如果您的工作流程需要在頁面圖片之外取得擷取的原始 PDF 文字，請將 `content_layers` 設為 `["page_image", "page_text"]`（單獨傳入 `["page_text"]` 會省略算繪的頁面圖片，且明確要求 `page_text` 會就擷取的文字 token 收費；請參閱[文件處理](/docs/document-processing/#page-options)）。
* **評估 `minimal` 思考層級**：Helium 新增 `minimal`（近乎關閉思考），與 `low`、`medium`、`high`（預設）及 `xhigh` 並列。在不需要完整推理的低延遲聊天或簡單擷取輪次中使用 `minimal`。
* **跨輪次切換模型**：在同一個多輪工作階段中，將規劃輪次導向 `gemini-4-neon`（或 `gemini-4-carbon`）、執行輪次導向 `gemini-helium`，並使用 `previous_interaction_id`（請參閱[在多步驟工作流程中搭配模型使用](/docs/choosing-a-model/#pair-models)，或保留[無狀態模式下的思考步驟](/docs/thinking/#stateless-mode)）。

### 從 Gemini 3.8 Flash 與更早版本遷移 {#migrate-from-gemini-3-8-flash}

Gemini Helium 採用與 Gemini 4 模型相同的核心 API 設計。從 `gemini-3.8-flash` 或更早的 Gemini 3 模型升級時，請檢閱下列變更：

* **更新模型 ID**：將模型字串從 `gemini-3.8-flash` 改為 `gemini-helium`。
* **留意統一的 100 萬上下文視窗**：Gemini 3.8 Flash 將 100 萬輸入與 64K 輸出的預算分開計算。Helium 讓輸入、思考與輸出 token 共用同一個 1,048,576 token 的視窗，同時在串流與非串流呼叫中都保留單次要求 65,536 的預設值與上限。請移除寫死的低 `max_output_tokens` 上限，或將其提高到 65,536。
* **設定 `thinking_level`**：Helium 的預設值為 `high` 而非 `medium`，並支援 `minimal`（近乎關閉思考）、`low`、`medium`、`high` 與 `xhigh`。請在您的評測套件上測試各層級，以在速度與成本之間取得平衡。
* **檢查自動影片處理預設值**：在支援的 Google GenAI SDK 版本上，影片部分若省略 `processing`，預設為 `"auto"`（短影片以靜態方式執行，長影片以代理方式執行，包括 `background` 設為 `true` 時）。在無狀態 `step_list` 工作階段中，請跨輪次保留 `processing_call` 與 `processing_result` 步驟；若要固定的 1 FPS 取樣，則明確設定 `"processing": "static"`。請參閱[代理式影片理解](/docs/video-understanding/#agentic-video-understanding)。
* **檢查 PDF 預設擷取**：省略 `processing` 選項時，Helium 預設僅傳送算繪的 288 DPI 頁面圖片（`page_image`）——Gemini 仍會從這些算繪的頁面圖片以視覺方式讀取文字。若要在頁面圖片之外一併包含擷取的 PDF 文字，請將 `content_layers` 設為 `["page_image", "page_text"]`（單獨傳入 `["page_text"]` 會省略算繪的頁面圖片，且明確要求 `page_text` 會就擷取的文字 token 收費；請參閱[文件處理](/docs/document-processing/#page-options)）。
* **停用明確上下文快取**：Gemini Helium 不支援明確快取（`cachedContents` 與 `caches.create`）。請從要求中移除 `cached_content` 欄位。[隱含快取](/docs/caching/) 會預設在至少 4,096 tokens 的提示詞上執行，並在快取命中時為快取的輸入 token 提供 95% 的折扣。
* **移除取樣參數**：請從要求中移除 `temperature`、`top_p` 與 `top_k`。伺服器會忽略範圍內的 `temperature` 與 `top_p` 自訂值（超出範圍的值會傳回 `400` 驗證錯誤），而 `top_k` 不受 Interactions API 支援，無論值為何都會傳回 `400` 錯誤。
* **宣告原生工具或結構化輸出結構描述**：請勿透過系統指令提示模型在未宣告任何工具的情況下，發出自訂的原始文字 JSON 工具呼叫，這可能會傳回 `MALFORMED_FUNCTION_CALL`。請一律使用[函式呼叫](/docs/function-calling/) 以原生方式宣告工具，或使用[結構化輸出](/docs/structured-output/) 限制 JSON 回覆。
* **保留對話狀態與思考步驟**：在有狀態模式中使用 `previous_interaction_id`，讓伺服器自動保留對話狀態、思考簽章與代理式影片步驟。在無狀態模式（`step_list`）中，請跨輪次原封不動地重新傳送所有傳回的 `thought`、`processing_call` 與 `processing_result` 步驟（請參閱[無狀態模式](/docs/thinking/#stateless-mode)）。
* **對超過 64K 的輸出使用背景執行**：對於長度超過 64K token 的回覆，請將 `background` 設為 `true`，並將 `max_output_tokens` 設為高於 65,536（或在最新版 SDK 中使用用戶端接續）。
* **檢閱 token 計費估算**：我們會計算並收費模型處理的每一個 token，包括思考 token，以及內部的接地系統指令與函式宣告。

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

如需了解速率限制，請參閱[速率限制頁面](/docs/rate-limits/)。

## 其他模型 {#other-models}

* [選擇模型](/docs/choosing-a-model/)
* [最新 Gemini 模型](/docs/latest-model/)
* [Gemini Hydrogen](/docs/whats-new-gemini-4-hydrogen/)
* [Gemini Carbon](/docs/whats-new-gemini-4-carbon/)
* [Gemini Neon](/docs/whats-new-gemini-4-neon/)
* [Gemini 3.8 Flash](/docs/whats-new-gemini-3.8/)
* [Gemini 3.6 Flash 與 3.5 Flash-Lite](/docs/whats-new-gemini-3.6/)
* [查看所有模型](/docs/models/)

## 後續步驟 {#whats-next}

* 閱讀[影片理解指南](/docs/video-understanding/#agentic-video-understanding)，了解 `"auto"` 處理的詳細資訊與 SDK 版本下限。
* 在[思考指南](/docs/thinking/)中了解思考層級與思考摘要的運作方式。
* 在[背景執行指南](/docs/background-execution/)中了解非同步工作。
* 在 [Antigravity 代理指南](/docs/antigravity-agent/) 中設定受管程式設計工作流程。
* 在 [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-helium) 中測試並優化提示詞。
