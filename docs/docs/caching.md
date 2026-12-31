# 上下文快取

AI 工作流程經常在每次要求中傳送相同的工具結構描述、指令、文件或對話記錄。隱式快取無需設定呼叫或儲存費用，即可重複使用相符的提示詞前綴。Gemini 4 模型的快取輸入 token 費用便宜 95%，Gemini 3 與 2.5 模型則便宜高達 90%。


!!! warning " "

      自 2027 年 1 月 12 日起，所有 Gemini 4 模型的快取寫入費用為你的服務層級基本輸入費率的 1.25 倍。作為交換，提示詞快取將變得更可預測：95% 讀取折扣（0.05 倍）享有預設至少 5 分鐘的 TTL。你可以事先選擇退出快取寫入。請參閱[即將推出的 Gemini 4 快取與定價變更](/docs/caching/#gemini-4-caching-pricing-changes)。


!!! note " "

      所有 Gemini 4 模型僅支援隱式快取。如需在舊模型上使用顯式快取，請參閱[顯式快取](/docs/caching/?generate-content=true#explicit-caching)。


若要確認隱式快取已啟用並為你的輸入 token 提供折扣，請檢查回應中的用量中繼資料。以下範例會針對同一份政策手冊連續傳送兩次要求、詢問不同的問題，該手冊超過 Gemini 4 的 4,096 token 下限。第一次呼叫會自動填入快取。第二次呼叫重複使用共用前綴，並讀取 `usage.total_cached_tokens` 來回報快取命中率：


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      # Build a shared prefix above the 4,096-token minimum for Gemini 4.
      shared_manual = "\n".join(
          f"Policy {i}: Standard SLA response time is 4 hours for tier {i % 3 + 1} "
          "accounts. Escalate billing disputes above $5,000 to regional finance."
          for i in range(1, 351)
      )

      system_instruction = "Answer policy questions concisely using only the manual."

      # First call populates the implicit cache.
      client.interactions.create(
          model="gemini-4-neon",
          system_instruction=system_instruction,
          input=f"{shared_manual}\n\nQuestion: What is the SLA response time?",
      )

      # Second call reuses the identical prefix.
      second = client.interactions.create(
          model="gemini-4-neon",
          system_instruction=system_instruction,
          input=f"{shared_manual}\n\nQuestion: Where do billing disputes above $5,000 go?",
      )

      cached = second.usage.total_cached_tokens or 0
      total_in = second.usage.total_input_tokens or 1
      print(f"Answer: {second.output_text}")
      print(f"Cached tokens: {cached} / {total_in} ({cached / total_in:.1%})")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({});

      // Build a shared prefix above the 4,096-token minimum for Gemini 4.
      const sharedManual = Array.from(
        { length: 350 },
        (_, idx) =>
          `Policy ${idx + 1}: Standard SLA response time is 4 hours for tier ${(idx % 3) + 1} accounts. Escalate billing disputes above $5,000 to regional finance.`
      ).join("\n");

      const systemInstruction = "Answer policy questions concisely using only the manual.";

      async function main() {
        // First call populates the implicit cache.
        await ai.interactions.create({
          model: "gemini-4-neon",
          system_instruction: systemInstruction,
          input: `${sharedManual}\n\nQuestion: What is the SLA response time?`,
        });

        // Second call reuses the identical prefix.
        const second = await ai.interactions.create({
          model: "gemini-4-neon",
          system_instruction: systemInstruction,
          input: `${sharedManual}\n\nQuestion: Where do billing disputes above $5,000 go?`,
        });

        const cached = second.usage?.total_cached_tokens ?? 0;
        const totalIn = second.usage?.total_input_tokens ?? 0;
        const hitRate = totalIn > 0 ? ((cached / totalIn) * 100).toFixed(1) : "0.0";
        console.log("Answer:", second.output_text);
        console.log(`Cached tokens: ${cached} / ${totalIn} (${hitRate}%)`);
      }

      await main();
      ```

=== "REST"

      ```bash
      # Build a shared prefix above the 4,096-token minimum for Gemini 4.
      SHARED_MANUAL=$(awk 'BEGIN {
        for (i = 1; i <= 350; i++) {
          printf "Policy %d: Standard SLA response time is 4 hours for tier %d accounts. Escalate billing disputes above $5,000 to regional finance.\n", i, (i % 3) + 1
        }
      }')
      SYSTEM_INSTRUCTION="Answer policy questions concisely using only the manual."
      INPUT_1="${SHARED_MANUAL}"$'\n\n''Question: What is the SLA response time?'
      INPUT_2="${SHARED_MANUAL}"$'\n\n''Question: Where do billing disputes above $5,000 go?'

      # First call populates the implicit cache.
      jq -n \
        --arg sys "$SYSTEM_INSTRUCTION" \
        --arg input "$INPUT_1" \
        '{model: "gemini-4-neon", system_instruction: $sys, input: $input}' \
      | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H "Content-Type: application/json" \
          -d @- > /dev/null

      # Second call reuses the identical prefix.
      RESPONSE=$(jq -n \
        --arg sys "$SYSTEM_INSTRUCTION" \
        --arg input "$INPUT_2" \
        '{model: "gemini-4-neon", system_instruction: $sys, input: $input}' \
      | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H "Content-Type: application/json" \
          -d @-)

      echo "$RESPONSE" | jq '{
        cached_tokens: (.usage.total_cached_tokens // 0),
        total_input_tokens: (.usage.total_input_tokens // 0),
        hit_rate_pct: (if (.usage.total_input_tokens // 0) > 0 then (((.usage.total_cached_tokens // 0) / .usage.total_input_tokens) * 100 | round) else 0 end)
      }'
      ```


## 隱式快取 {#implicit-caching}

所有 Gemini 2.5 及更新版本的模型都預設啟用隱式快取。當要求符合高於模型 token 下限的快取前綴時，API 會以快取輸入費率計費這些 token。你無需支付儲存費用。目前快取寫入不收取附加費。自 2027 年 1 月 12 日起，所有 Gemini 4 模型的快取寫入費用為你的服務層級基本輸入費率的 1.25 倍（請參閱[即將推出的 Gemini 4 快取與定價變更](/docs/caching/#gemini-4-caching-pricing-changes)）。

| 模型 | 最低輸入 token 數 | 快取折扣 | 儲存費用 |
| :--- | :--- | :--- | :--- |
| Gemini Neon (`gemini-4-neon`) | 4,096 | 95%（所有層級） | 無 |
| Gemini Carbon (`gemini-4-carbon`) | 4,096 | 95%（所有層級） | 無 |
| Gemini Helium (`gemini-helium`) | 4,096 | 95%（所有層級） | 無 |
| Gemini Hydrogen (`gemini-4-hydrogen`) | 4,096 | 95%（所有層級） | 無 |
| Gemini Live 1 (`gemini-live-1`) | 自動（工作階段前綴） | 95%（Standard；僅隱式） | 無 |
| Gemini Live Duplex 1 (`gemini-live-duplex-1`) | 自動（思考 token） | 95%（Standard；僅隱式） | 無 |
| Gemini 3.8 Flash (`gemini-3.8-flash`) | 4,096 | 90%（所有層級） | 無 |
| Gemini 3.6 Flash (`gemini-3.6-flash`) | 4,096 | 90%（所有層級） | 無 |
| Gemini 3.1 Pro Preview (`gemini-3.1-pro-preview`) | 4,096 | 90%（Standard、Priority）、80%（Flex、Batch） | 無 |

Gemini 4、Gemini 3.8 Flash 與 Gemini 3.6 Flash 在 Standard、Flex、Batch 與 Priority 層級都適用完整折扣。在 Gemini 3.1 Pro Preview 上，90% 折扣適用於 Standard 與 Priority 層級。在 Flex 與 Batch 層級上，Gemini 3.1 Pro Preview 會以 Standard 快取費率計費快取命中（Flex 與 Batch 輸入便宜 80%）。如需各層級的每百萬 token 費率，請參閱[定價](/docs/pricing/)。

隱式快取是機會性的，不保證保留期間或節省成本。共用相同前綴的獨立無狀態要求（例如系統指令、工具定義與參考文件，後接不同的使用者訊息）可以在 Gemini 4 上共用同一個隱式快取項目，而無需延伸完整的先前要求。

隱式快取項目僅限於你的專案使用，盡力而為的存活時間（TTL）最長為記憶體（RAM）內的 24 小時。伺服器會根據容量與要求路由淘汰項目，因此預熱或定期 keep-alive 要求並不能保證前綴持續留在快取中。請在短時間內連續傳送共用前綴的要求。

在 Gemini 3 與更早的模型上，快取前綴僅保留在記憶體（RAM）中。為提高快取命中率，Gemini 4 模型可能會將被淘汰的前綴存放在加密的持久性儲存空間（SSD）中，最長 12 小時。持久性儲存空間不收取儲存費用，來自 SSD 的快取命中可享有與記憶體命中相同的 95% [快取輸入折扣](/docs/pricing/)。

持久性快取資料使用 Google 預設加密，僅限於你的專案使用（絕不會提供給其他專案），且絕不會用於在付費服務上訓練模型。持久性儲存空間不適用於已核准零資料保留（ZDR）例外的專案，這類專案仍使用記憶體內（僅 RAM）快取。詳情請參閱[零資料保留](/docs/zdr/#customer-data-retention-and-achieving-zero-data-retention)。


!!! note " "

      在 Interactions API 上，設定 `store=False` 可選擇退出伺服器端對話儲存，同時仍使用隱式快取，包括 Gemini 4 模型上的持久性儲存空間。


## 即將推出的 Gemini 4 快取與定價變更 {#gemini-4-caching-pricing-changes}

自 2027 年 1 月 12 日起，Gemini API 上所有 Gemini 4 模型的提示詞快取行為與定價將有所更新。

### 2027 年 1 月 12 日起的變更 {#caching-changes-jan-2027}

* 更可預測的快取折扣：上下文一旦寫入快取，即可在預設至少 5 分鐘的期間（TTL）內享有 95% 讀取折扣。這能提升重複使用前綴的工作負載（例如代理迴圈）的快取命中可預測性。
* 快取寫入收費：寫入快取的 token 將以你的服務層級基本輸入費率的 1.25 倍計費。你可以在任何要求中關閉快取寫入。

### 維持不變的部分 {#caching-unchanged-jan-2027}

* 自動快取：快取維持預設啟用。即使不變更任何要求，符合資格的上下文仍會以 5 分鐘 TTL、1.25 倍的寫入費率寫入快取。
* 快取讀取定價：快取讀取維持 95% 折扣（你的服務層級基本輸入費率的 0.05 倍）。
* Gemini 3 與更早的模型：Gemini 3 或更早模型的快取行為與定價不變。
* Batch API：Batch 工作不屬於本次變更範圍，目前繼續使用免費的隱式快取，不收取快取寫入費用。Batch API 對更新後快取模型的支援將在日後的更新中推出。

### 各工作負載的計費影響 {#caching-billing-impact}

* 跨輪次重複使用前綴的工作負載（例如聊天、程式設計助理與代理迴圈），隨著快取存活期間不斷刷新，仍可享有快取讀取的 95% 折扣。
* 很少重複上下文的單輪或獨特提示詞工作負載，自 2027 年 1 月 12 日起，可快取的輸入 token 將以 1.25 倍計費，除非你關閉快取寫入。

### 選擇退出快取寫入 {#opt-out-cache-writes}

對於無法從快取受益的工作負載，可在要求中停用新的快取寫入，改以你的服務層級基本輸入費率（1.0 倍）計費，而非 1.25 倍。選擇退出會停用該輪次的新快取寫入，但仍允許查詢已在快取中的前綴以進行快取讀取。

你可以事先在要求中加入 `cache_control`。它將自 2027 年 1 月 12 日快取寫入開始收費時生效。

!!! note " "

      **注意**：請勿在 [Batch API](/docs/batch-api/) 請求中傳入 `cache_control`。Batch API 會以 HTTP `400`（`INVALID_ARGUMENT`）拒絕 `cache_control`，因為它只支援自動隱含快取（以及透過 `generateContent` 在支援的 Gemini 3 與 Gemini 2.5 模型上使用明確的 `cached_content`）。

在 Interactions API 上，`cache_control` 僅供輸入，不會儲存，也不會跨 `previous_interaction_id` 輪次繼承。每個想要停用快取寫入的輪次都必須傳入。


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      # Disable new cache writes for this turn.
      interaction = client.interactions.create(
          model="gemini-4-neon",
          input="Summarize this unique document: ...",
          cache_control={"mode": "off"},
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({});

      async function main() {
        // Disable new cache writes for this turn.
        const interaction = await ai.interactions.create({
          model: "gemini-4-neon",
          input: "Summarize this unique document: ...",
          cache_control: { mode: "off" },
        });

        console.log(interaction.output_text);
      }

      await main();
      ```

=== "REST"

      ```bash
      curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-4-neon",
          "input": "Summarize this unique document: ...",
          "cache_control": { "mode": "off" }
        }'
      ```


## Gemini 4 的提示詞前綴設計 {#prompt-prefix-engineering}

隱式快取會從第一個 token 開始比對你經過 token 化的要求。兩個要求之間第一個不同的 token 會破壞其後所有內容的快取。瞭解 Gemini 4 如何排序你的要求，就能把靜態欄位放在前面、把變動欄位放在最後。

### Gemini 4 如何排序你的提示詞 {#prompt-order}

Gemini 4 會以由上而下的固定四段順序序列化每次要求：

1. 模型設定與內建伺服器工具。你的 `thinking_level` 設定排在最前面。接著是一般結構化輸出格式指令（當 `response_format` 啟用 JSON 模式時）與內建伺服器工具（`code_execution`、`google_search`、`url_context` 與代理式影片理解）。JSON 結構描述本身會在步驟 4 才注入。
2. 工具與函式宣告，置於 `system_instruction` 之前。內建工具（`file_search`、`google_maps`、`computer_use`）排在最前面。接著是 `tool_search` 與所有延遲載入工具（`defer_loading: true`，包括延遲載入的 MCP 伺服器工具），依 `name` 字母順序排序。你的非延遲載入自訂 `function` 宣告接著依陣列順序排列。非延遲載入的 MCP 伺服器工具一律附加在所有自訂 `function` 宣告之後，依伺服器與工具順序排列，而不會穿插在其 `tools` 陣列位置。
3. 開發人員的 `system_instruction`。你的系統提示詞落在所有工具宣告之後。
4. 對話記錄與使用者 `input`。較早的輪次先出現，包括上傳的檔案、模型思考內容、工具呼叫、工具結果與文字。緊接在最新使用者輪次之前，伺服器會注入你的 `response_format` JSON 結構描述與任何接地上下文（時間與地點）。把它們放在該處，即使結構描述變更，也能讓步驟 1 至 3 與較早的輪次保持快取。

```none
Request prefix (top to bottom - first change breaks everything below it)
+--------------------------------------------------------------------------+
| 1. Model config and built-in server tools                                |
|    - thinking_level (first item, changing it busts 100% of the cache)    |
|    - Generic structured output format instructions (schema is in Step 4) |
|    - Built-in server tools (code_execution, google_search, url_context)  |
+--------------------------------------------------------------------------+
| 2. Tools and function declarations (serialized BEFORE system_instruction)|
|    - Built-in tools (file_search, google_maps, computer_use)             |
|    - tool_search + deferred tools (including MCP, sorted by name)        |
|    - Non-deferred custom function declarations (your array order)        |
|    - Non-deferred MCP server tools (appended after custom functions)     |
+--------------------------------------------------------------------------+
| 3. system_instruction                                                    |
|    - Static developer prompt (changing it busts turn history below)      |
+--------------------------------------------------------------------------+
| 4. Conversation history and user input                                   |
|    - Prior turns, oldest first (files, thoughts, tool calls/results)     |
|    - Injected response_format JSON schema (before latest user turn)      |
|    - Server-injected grounding context (before latest user turn)         |
|    - Latest user message (place volatile timestamps and IDs here)        |
+--------------------------------------------------------------------------+
```

由於 `tools` 在 `system_instruction` 之前序列化，新增、移除或重新排序非延遲載入工具會使 `system_instruction` 與整個對話記錄失效。變更 `system_instruction` 會使其下方的對話記錄失效，但工具前綴保持不變。

### 哪些因素會破壞快取 {#cache-invalidators}

大多數非預期的快取未命中都來自以下六種可避免的要求變更之一：

| 破壞快取的模式 | 失效的內容 | 修正方式 |
| :--- | :--- | :--- |
| 在工作階段中途變更 `thinking_level` | 100% 的提示詞前綴 | 每個工作階段固定使用一個 `thinking_level`，或將不同層級導向不同的工作流程。 |
| 變更或重新排序非延遲載入 `tools` | 工具、`system_instruction` 與所有輪次 | 保持非延遲載入 `tools` 陣列固定且有序，或使用[工具擷取](/docs/caching/#tool-retrieval)搭配 `defer_loading: true`。 |
| 在 `system_instruction` 中放入時間戳記、UUID 或工作階段 ID | `system_instruction` 與所有輪次 | 保持 `system_instruction` 靜態，並在最後的使用者訊息中傳遞變動中繼資料。 |
| 跨呼叫重新排序 JSON 鍵或檔案陣列 | 從第一個不同的鍵或檔案起的所有內容 | 以固定順序排序 JSON 鍵，並在查詢前保持上傳檔案的順序一致。 |
| 在 `previous_interaction_id` 後續輪次中省略 `tools`、`system_instruction` 或 `generation_config` | 提示詞前綴在每個輪次都會改變 | 在每個輪次重新傳送相同的 `tools`、`system_instruction` 與 `generation_config`。 |
| 在無狀態模式中移除 `thought` 或工具 `signature` 欄位 | 破壞輪次重播並使前綴比對失效 | 當 `store=False` 時，逐字附加 `interaction.steps` 中的每個模型步驟。 |

### 設計有利於快取的要求 {#cache-friendly-request}

在不同要求之間保持 `thinking_level`、`tools`、`system_instruction` 與共用參考文字完全相同。把時間戳記、要求 ID 與目前問題等變動欄位放在 `input` 的最後一個內容區塊中：


=== "Python"

      ```python
      from datetime import datetime, timezone
      import uuid
      from google import genai

      client = genai.Client()

      # Keep tools, system_instruction, thinking_level, and reference text static.
      tools = [
          {
              "type": "function",
              "name": "lookup_order",
              "description": "Fetch status and shipping details for a customer order.",
              "parameters": {
                  "type": "object",
                  "properties": {
                      "order_id": {"type": "string"},
                  },
                  "required": ["order_id"],
              },
          }
      ]

      system_instruction = (
          "You are a support assistant. Follow the handbook rules and call lookup_order "
          "when a customer asks about a specific order."
      )

      generation_config = {"thinking_level": "high"}

      shared_handbook = "\n".join(
          f"Section {i}: Return window is 30 days for standard orders in region {i % 5 + 1}. "
          "Damaged shipments qualify for immediate replacement after order verification."
          for i in range(1, 351)
      )


      def ask_support(user_id: str, question: str):
          # Place volatile metadata at the end of input so the prefix stays stable.
          volatile_turn = (
              f"Request ID: {uuid.uuid4()}\n"
              f"Timestamp: {datetime.now(timezone.utc).isoformat()}\n"
              f"User ID: {user_id}\n"
              f"Question: {question}"
          )
          return client.interactions.create(
              model="gemini-4-neon",
              tools=tools,
              system_instruction=system_instruction,
              generation_config=generation_config,
              input=[
                  {"type": "text", "text": shared_handbook},
                  {"type": "text", "text": volatile_turn},
              ],
          )


      ask_support("user_101", "What is the standard return window?")
      second = ask_support("user_202", "Do damaged shipments get replaced?")

      print("Second call cached tokens:", second.usage.total_cached_tokens or 0)
      print("Second call answer:", second.output_text)
      ```

=== "JavaScript"

      ```javascript
      import crypto from "node:crypto";
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({});

      // Keep tools, system_instruction, thinking_level, and reference text static.
      const tools = [
        {
          type: "function",
          name: "lookup_order",
          description: "Fetch status and shipping details for a customer order.",
          parameters: {
            type: "object",
            properties: {
              order_id: { type: "string" },
            },
            required: ["order_id"],
          },
        },
      ];

      const systemInstruction =
        "You are a support assistant. Follow the handbook rules and call lookup_order when a customer asks about a specific order.";

      const generationConfig = { thinking_level: "high" };

      const sharedHandbook = Array.from(
        { length: 350 },
        (_, idx) =>
          `Section ${idx + 1}: Return window is 30 days for standard orders in region ${(idx % 5) + 1}. Damaged shipments qualify for immediate replacement after order verification.`
      ).join("\n");

      async function askSupport(userId, question) {
        // Place volatile metadata at the end of input so the prefix stays stable.
        const volatileTurn = [
          `Request ID: ${crypto.randomUUID()}`,
          `Timestamp: ${new Date().toISOString()}`,
          `User ID: ${userId}`,
          `Question: ${question}`,
        ].join("\n");

        return ai.interactions.create({
          model: "gemini-4-neon",
          tools,
          system_instruction: systemInstruction,
          generation_config: generationConfig,
          input: [
            { type: "text", text: sharedHandbook },
            { type: "text", text: volatileTurn },
          ],
        });
      }

      async function main() {
        await askSupport("user_101", "What is the standard return window?");
        const second = await askSupport("user_202", "Do damaged shipments get replaced?");

        console.log("Second call cached tokens:", second.usage?.total_cached_tokens ?? 0);
        console.log("Second call answer:", second.output_text);
      }

      await main();
      ```

=== "REST"

      ```bash
      SHARED_HANDBOOK=$(awk 'BEGIN {
        for (i = 1; i <= 350; i++) {
          printf "Section %d: Return window is 30 days for standard orders in region %d. Damaged shipments qualify for immediate replacement after order verification.\n", i, (i % 5) + 1
        }
      }')

      send_request() {
        local user_id="$1"
        local question="$2"
        local ts
        ts=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
        local volatile_turn
        volatile_turn=$(printf "Timestamp: %s\nUser ID: %s\nQuestion: %s" "$ts" "$user_id" "$question")

        jq -n \
          --arg handbook "$SHARED_HANDBOOK" \
          --arg turn "$volatile_turn" \
          '{
            model: "gemini-4-neon",
            tools: [{
              type: "function",
              name: "lookup_order",
              description: "Fetch status and shipping details for a customer order.",
              parameters: {
                type: "object",
                properties: { order_id: { type: "string" } },
                required: ["order_id"]
              }
            }],
            system_instruction: "You are a support assistant. Follow the handbook rules and call lookup_order when a customer asks about a specific order.",
            generation_config: { thinking_level: "high" },
            input: [
              { type: "text", text: $handbook },
              { type: "text", text: $turn }
            ]
          }' \
        | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d @-
      }

      send_request "user_101" "What is the standard return window?" > /dev/null
      SECOND=$(send_request "user_202" "Do damaged shipments get replaced?")
      echo "$SECOND" | jq '{cached_tokens: (.usage.total_cached_tokens // 0), total_input_tokens: .usage.total_input_tokens}'
      ```


## 多輪對話與代理迴圈 {#multi-turn-agent-loops}

長時間對話與多步驟代理最能受益於隱式快取，因為每個輪次都會附加到先前的記錄上。多輪快取命中率取決於每個後續輪次新增的 token 數量，以及有狀態要求如何處理參數。

### Gemini 4 如何快取後續輪次 {#multi-turn-delta-rule}

在 Gemini 4 上，每次要求都會以標準輸入費率重新計算尾端 2,050 token 的視窗。只有當新輪次新增至少 2,050 個 token 時，Gemini 才會快取完整的先前要求。模型輸出、思考 token、工具呼叫、工具結果與新的使用者訊息都會計入這 2,050 token 的門檻。

當輪次新增少於 2,050 個 token 時，快取查詢會往回退。Gemini 會以標準輸入費率重新處理先前輪次的最後 2,050 個 token。大多數代理輪次透過思考與工具結果都會超過 2,050 個 token，因此完整的先前輪次會保持快取。

| 情境 | 第 1 輪總前綴 | 第 2 輪前新增的 token | 第 2 輪快取的 token | 第 2 輪以標準費率計費 |
| :--- | :--- | :--- | :--- | :--- |
| 簡短聊天後續 | 10,000 | 400（簡短回覆與使用者問題） | 7,950 | 2,450（第 1 輪的最後 2,050 個加上 400 個新的） |
| 代理工具使用輪次 | 10,000 | 3,200（思考內容、工具呼叫與工具結果） | 10,000 | 3,200（第 1 輪的全部 10,000 個皆已快取） |

### 有狀態與無狀態對話 {#stateful-vs-stateless}

隱式快取在[有狀態](/docs/text-generation/#multi-turn-conversations)（`previous_interaction_id`）與[無狀態](/docs/text-generation/#stateless-conversations)（`store=False`）模式下都能運作。當伺服器端儲存符合你的隱私要求時，請使用 `previous_interaction_id`，因為伺服器端管理的狀態可避免用戶端序列化漂移。

`previous_interaction_id` 參數只會儲存對話輪次，不會儲存 `tools`、`system_instruction` 或 `generation_config`。你必須在每個後續輪次重新傳送相同的 `tools`、`system_instruction` 與 `generation_config` 值，否則提示詞前綴會改變並破壞快取。


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      tools = [
          {
              "type": "function",
              "name": "get_account_tier",
              "description": "Return the support tier for an account ID.",
              "parameters": {
                  "type": "object",
                  "properties": {"account_id": {"type": "string"}},
                  "required": ["account_id"],
              },
          }
      ]
      system_instruction = "Answer account questions concisely using the policy handbook."
      generation_config = {"thinking_level": "high"}

      shared_handbook = "\n".join(
          f"Rule {i}: Enterprise accounts in group {i % 4 + 1} receive 24/7 phone support "
          "and quarterly architecture reviews."
          for i in range(1, 351)
      )

      # Turn 1 establishes the conversation and populates the cache.
      turn1 = client.interactions.create(
          model="gemini-4-neon",
          tools=tools,
          system_instruction=system_instruction,
          generation_config=generation_config,
          input=f"{shared_handbook}\n\nWhat support perks do enterprise accounts receive?",
      )

      # Turn 2 chains via previous_interaction_id AND resends identical config.
      turn2 = client.interactions.create(
          model="gemini-4-neon",
          previous_interaction_id=turn1.id,
          tools=tools,
          system_instruction=system_instruction,
          generation_config=generation_config,
          input="Do they also get quarterly architecture reviews?",
      )

      print("Turn 2 answer:", turn2.output_text)
      print("Turn 2 cached tokens:", turn2.usage.total_cached_tokens or 0)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({});

      const tools = [
        {
          type: "function",
          name: "get_account_tier",
          description: "Return the support tier for an account ID.",
          parameters: {
            type: "object",
            properties: { account_id: { type: "string" } },
            required: ["account_id"],
          },
        },
      ];
      const systemInstruction = "Answer account questions concisely using the policy handbook.";
      const generationConfig = { thinking_level: "high" };

      const sharedHandbook = Array.from(
        { length: 350 },
        (_, idx) =>
          `Rule ${idx + 1}: Enterprise accounts in group ${(idx % 4) + 1} receive 24/7 phone support and quarterly architecture reviews.`
      ).join("\n");

      async function main() {
        // Turn 1 establishes the conversation and populates the cache.
        const turn1 = await ai.interactions.create({
          model: "gemini-4-neon",
          tools,
          system_instruction: systemInstruction,
          generation_config: generationConfig,
          input: `${sharedHandbook}\n\nWhat support perks do enterprise accounts receive?`,
        });

        // Turn 2 chains via previous_interaction_id AND resends identical config.
        const turn2 = await ai.interactions.create({
          model: "gemini-4-neon",
          previous_interaction_id: turn1.id,
          tools,
          system_instruction: systemInstruction,
          generation_config: generationConfig,
          input: "Do they also get quarterly architecture reviews?",
        });

        console.log("Turn 2 answer:", turn2.output_text);
        console.log("Turn 2 cached tokens:", turn2.usage?.total_cached_tokens ?? 0);
      }

      await main();
      ```

=== "REST"

      ```bash
      SHARED_HANDBOOK=$(awk 'BEGIN {
        for (i = 1; i <= 350; i++) {
          printf "Rule %d: Enterprise accounts in group %d receive 24/7 phone support and quarterly architecture reviews.\n", i, (i % 4) + 1
        }
      }')

      BASE_CONFIG='{
        "model": "gemini-4-neon",
        "tools": [{
          "type": "function",
          "name": "get_account_tier",
          "description": "Return the support tier for an account ID.",
          "parameters": {
            "type": "object",
            "properties": { "account_id": { "type": "string" } },
            "required": ["account_id"]
          }
        }],
        "system_instruction": "Answer account questions concisely using the policy handbook.",
        "generation_config": { "thinking_level": "high" }
      }'

      TURN1_INPUT="${SHARED_HANDBOOK}"$'\n\n''What support perks do enterprise accounts receive?'

      # Turn 1 establishes the conversation and populates the cache.
      TURN1=$(jq -n --argjson base "$BASE_CONFIG" --arg input "$TURN1_INPUT" '$base + {input: $input}' \
      | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H "Content-Type: application/json" \
          -d @-)
      TURN1_ID=$(echo "$TURN1" | jq -r '.id')

      # Turn 2 chains via previous_interaction_id AND resends identical config.
      TURN2=$(jq -n \
        --argjson base "$BASE_CONFIG" \
        --arg prev "$TURN1_ID" \
        --arg input "Do they also get quarterly architecture reviews?" \
        '$base + {previous_interaction_id: $prev, input: $input}' \
      | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H "Content-Type: application/json" \
          -d @-)

      echo "$TURN2" | jq '{cached_tokens: (.usage.total_cached_tokens // 0), total_input_tokens: .usage.total_input_tokens}'
      ```


在無狀態模式（`store=False`）中，你要在用戶端管理輪次記錄，並在每次呼叫時透過 `input` 傳入。只要每個先前步驟都逐位元組完全相同，隱式快取仍會命中。請逐字附加 `interaction.steps` 中的每個模型產生步驟，並保留 `thought`、`tool_search_call`、`tool_search_result` 與 `function_call` 步驟上的 `signature` 欄位。請參閱[無狀態對話](/docs/text-generation/#stateless-conversations)與[無狀態工具擷取](/docs/tool-retrieval/#stateless)。

## 結合工具、檔案與長解碼的快取 {#feature-interactions}

大型代理會結合工具擷取、上傳檔案與長解碼接續。每項功能與提示詞前綴的互動方式都可預測。

### 工具擷取 {#tool-retrieval}

在 Interactions API（`v1beta`）上，[工具擷取](/docs/tool-retrieval/)可讓你加入 `{"type": "tool_search"}`，並將大型函式庫或 MCP 伺服器標記為 `defer_loading: true`。延遲載入工具在前綴中只會發出其 `name` 與 `short_description`（或 `description` 的第一句話），並依 `name` 字母順序排序。由於 API 會依字母順序排序延遲載入工具，變更要求中這些工具的陣列順序不會破壞快取。

當 Gemini 在對話中途擷取延遲載入工具時，API 會在對話步驟（`tool_search_call` 與 `tool_search_result`）中內嵌附加完整結構描述，而非編輯頂層工具宣告區塊。你先前的前綴會在各輪次間保持快取。

採用工具擷取時請留意 4,096 token 的下限。延遲載入數十個冗長的工具結構描述會縮小你的起始提示詞，可能使中型要求在後續輪次成長超過門檻之前低於 4,096 個 token。

### Files API 與多模態上下文 {#files-api}

使用 [Files API](/docs/files/) 一次上傳大型文件、影片、音訊片段或圖片。檔案可免費儲存並保留 48 小時，每個檔案上限 2 GB、每個專案上限 20 GB。每當要求超過 100 MB 或 PDF 超過 50 MB 時，請使用 Files API。

請在 `input` 中把上傳檔案的參照放在變動問題文字之前，並在不同要求之間保持多個檔案的順序一致。例如，先傳送 `{"type": "document", "uri": uploaded_file.uri, "mime_type": uploaded_file.mime_type}`，再傳送 `{"type": "text", "text": question}`，讓經過 token 化的檔案形成可重複使用的前綴。

### 長解碼接續 {#long-decode}

當[長解碼](/docs/long-decode/)（`max_output_tokens > 65,536`）將生成拆分到多個跳躍時，每個跳躍都會重新傳送提示詞加上目前為止已產生的所有內容作為輸入。隱式快取會在每次接續跳躍中，為這些重複的跳躍前綴提供 95% 折扣。

如果你以 `automatic_continuation=False` 或直接使用 REST 在自己的迴圈中管理跳躍，請在每個跳躍傳送相同的 `model`、`tools`、`system_instruction` 與 `generation_config`，以保留快取命中。

由於 `usage.total_input_tokens` 會加總每個跳躍的輸入 token，請勿用它來量測上下文大小或觸發上下文壓縮。請改將 `usage.initial_input_tokens` 加上 `total_output_tokens` 與 `total_thought_tokens`（請參閱[長解碼中的 token 計數](/docs/long-decode/#count-tokens)）。


## 從顯式快取遷移 {#migrating-from-explicit-caching}

Gemini 4 模型與 Interactions API 以 95% 輸入折扣、零儲存成本的隱式快取，取代手動快取生命週期管理。請依以下檢查清單，從 `generateContent` 上的顯式 `cachedContents` 遷移：

* 移除 `caches.create`、`caches.update`、`caches.list`、`caches.delete` 與 TTL 續約邏輯。
* 將快取的 `system_instruction`、`tools` 與上傳檔案參照移入 `interactions.create`，把靜態內容放在變動查詢之前。
* 將模型 ID 切換為 Gemini 4 模型（例如 `gemini-4-neon`），並移除 `cached_content=cache.name`。
* 在不同呼叫之間保持 `thinking_level`、`tools`、`system_instruction` 與檔案順序相同，以維持快取命中。
* 改讀取 `interaction.usage.total_cached_tokens`，而非 `response.usage_metadata.cached_content_token_count`。

### 遷移前：使用 `generateContent` 的顯式快取 {#migration-before}


=== "Python"

      ```python
      from google import genai
      from google.genai import types

      client = genai.Client(http_options={"api_version": "v1beta"})

      uploaded_file = client.files.upload(file="manual.pdf")

      cache = client.caches.create(
          model="gemini-3.8-flash",
          config=types.CreateCachedContentConfig(
              system_instruction="Answer questions concisely using the uploaded manual.",
              contents=[uploaded_file],
              ttl="300s",
          ),
      )

      response = client.models.generate_content(
          model="gemini-3.8-flash",
          contents="Summarize the refund policy.",
          config=types.GenerateContentConfig(cached_content=cache.name),
      )

      print("Answer:", response.text)
      print("Cached tokens:", response.usage_metadata.cached_content_token_count or 0)
      ```

=== "JavaScript"

      ```javascript
      import {
        GoogleGenAI,
        createPartFromUri,
        createUserContent,
      } from "@google/genai";

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      async function main() {
        const uploadedFile = await ai.files.upload({
          file: "manual.pdf",
          config: { mimeType: "application/pdf" },
        });

        const cache = await ai.caches.create({
          model: "gemini-3.8-flash",
          config: {
            systemInstruction: "Answer questions concisely using the uploaded manual.",
            contents: createUserContent(
              createPartFromUri(uploadedFile.uri, uploadedFile.mimeType)
            ),
            ttl: "300s",
          },
        });

        const response = await ai.models.generateContent({
          model: "gemini-3.8-flash",
          contents: "Summarize the refund policy.",
          config: { cachedContent: cache.name },
        });

        console.log("Answer:", response.text);
        console.log("Cached tokens:", response.usageMetadata?.cachedContentTokenCount ?? 0);
      }

      await main();
      ```

=== "REST"

      ```bash
      # Assumes manual.pdf was uploaded via the Files API and FILE_URI is set.
      CACHE_NAME=$(jq -n --arg uri "$FILE_URI" '{
        model: "models/gemini-3.8-flash",
        systemInstruction: { parts: [{ text: "Answer questions concisely using the uploaded manual." }] },
        contents: [{ role: "user", parts: [{ fileData: { mimeType: "application/pdf", fileUri: $uri } }] }],
        ttl: "300s"
      }' | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/cachedContents" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d @- | jq -r '.name')

      jq -n --arg cache "$CACHE_NAME" '{
        cachedContent: $cache,
        contents: [{ role: "user", parts: [{ text: "Summarize the refund policy." }] }]
      }' | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d @- | jq '{cached_tokens: (.usageMetadata.cachedContentTokenCount // 0)}'
      ```


### 遷移後：Gemini 4 搭配 Interactions API 的隱式快取 {#migration-after}


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      uploaded_file = client.files.upload(file="manual.pdf")
      system_instruction = "Answer questions concisely using the uploaded manual."

      # Upload once, place the file URI before the variable query, and skip caches.create.
      for question in [
          "Summarize the refund policy.",
          "List the support escalation tiers.",
      ]:
          interaction = client.interactions.create(
              model="gemini-4-neon",
              system_instruction=system_instruction,
              input=[
                  {
                      "type": "document",
                      "uri": uploaded_file.uri,
                      "mime_type": uploaded_file.mime_type,
                  },
                  {"type": "text", "text": question},
              ],
          )
          print("Answer:", interaction.output_text)
          print("Cached tokens:", interaction.usage.total_cached_tokens or 0)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({});

      async function main() {
        const uploadedFile = await ai.files.upload({
          file: "manual.pdf",
          config: { mimeType: "application/pdf" },
        });
        const systemInstruction = "Answer questions concisely using the uploaded manual.";

        // Upload once, place the file URI before the variable query, and skip caches.create.
        const questions = [
          "Summarize the refund policy.",
          "List the support escalation tiers.",
        ];

        for (const question of questions) {
          const interaction = await ai.interactions.create({
            model: "gemini-4-neon",
            system_instruction: systemInstruction,
            input: [
              {
                type: "document",
                uri: uploadedFile.uri,
                mime_type: uploadedFile.mimeType,
              },
              { type: "text", text: question },
            ],
          });
          console.log("Answer:", interaction.output_text);
          console.log("Cached tokens:", interaction.usage?.total_cached_tokens ?? 0);
        }
      }

      await main();
      ```

=== "REST"

      ```bash
      # Assumes manual.pdf was uploaded via the Files API and FILE_URI is set.
      # Place the file URI before the variable query and skip cachedContents.
      SYSTEM_INSTRUCTION="Answer questions concisely using the uploaded manual."

      for QUESTION in "Summarize the refund policy." "List the support escalation tiers."; do
        jq -n \
          --arg sys "$SYSTEM_INSTRUCTION" \
          --arg uri "$FILE_URI" \
          --arg q "$QUESTION" \
          '{
            model: "gemini-4-neon",
            system_instruction: $sys,
            input: [
              { type: "document", uri: $uri, mime_type: "application/pdf" },
              { type: "text", text: $q }
            ]
          }' \
        | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d @- \
        | jq '{cached_tokens: (.usage.total_cached_tokens // 0)}'
      done
      ```


## 量測與偵錯快取命中率 {#debugging-cache-hits}

請以 `usage.total_cached_tokens` 除以 `usage.total_input_tokens` 來追蹤各要求的快取命中率。在每個輪次記錄這兩個欄位，以便及早發現前綴退化：


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      shared_context = "\n".join(
          f"Entry {i}: Service {i % 10} runs in us-central1 with 99.95% uptime SLA."
          for i in range(1, 401)
      )


      def log_cache_metrics(label: str, interaction):
          usage = interaction.usage
          total_in = usage.total_input_tokens or 0
          cached = usage.total_cached_tokens or 0
          uncached = total_in - cached
          hit_rate = (cached / total_in * 100) if total_in else 0.0
          print(
              f"{label}: cached={cached}, uncached={uncached}, "
              f"total_in={total_in}, hit_rate={hit_rate:.1f}%"
          )


      first = client.interactions.create(
          model="gemini-4-neon",
          input=f"{shared_context}\n\nWhich region hosts Service 3?",
      )
      log_cache_metrics("Call 1", first)

      second = client.interactions.create(
          model="gemini-4-neon",
          input=f"{shared_context}\n\nWhat is the uptime SLA for Service 7?",
      )
      log_cache_metrics("Call 2", second)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({});

      const sharedContext = Array.from(
        { length: 400 },
        (_, idx) =>
          `Entry ${idx + 1}: Service ${(idx + 1) % 10} runs in us-central1 with 99.95% uptime SLA.`
      ).join("\n");

      function logCacheMetrics(label, interaction) {
        const totalIn = interaction.usage?.total_input_tokens ?? 0;
        const cached = interaction.usage?.total_cached_tokens ?? 0;
        const uncached = totalIn - cached;
        const hitRate = totalIn ? (cached / totalIn) * 100 : 0;
        console.log(
          `${label}: cached=${cached}, uncached=${uncached}, total_in=${totalIn}, hit_rate=${hitRate.toFixed(1)}%`
        );
      }

      async function main() {
        const first = await ai.interactions.create({
          model: "gemini-4-neon",
          input: `${sharedContext}\n\nWhich region hosts Service 3?`,
        });
        logCacheMetrics("Call 1", first);

        const second = await ai.interactions.create({
          model: "gemini-4-neon",
          input: `${sharedContext}\n\nWhat is the uptime SLA for Service 7?`,
        });
        logCacheMetrics("Call 2", second);
      }

      await main();
      ```

=== "REST"

      ```bash
      SHARED_CONTEXT=$(awk 'BEGIN {
        for (i = 1; i <= 400; i++) {
          printf "Entry %d: Service %d runs in us-central1 with 99.95%% uptime SLA.\n", i, i % 10
        }
      }')

      call_and_measure() {
        local label="$1"
        local question="$2"
        local input="${SHARED_CONTEXT}"$'\n\n'"${question}"

        local resp
        resp=$(jq -n --arg input "$input" '{model: "gemini-4-neon", input: $input}' \
        | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d @-)

        echo "$resp" | jq -r --arg label "$label" '
          (.usage.total_input_tokens // 0) as $in |
          (.usage.total_cached_tokens // 0) as $cached |
          "\($label): cached=\($cached), uncached=\($in - $cached), total_in=\($in), hit_rate=\((if $in > 0 then ($cached / $in * 1000 | round / 10) else 0 end))%"'
      }

      call_and_measure "Call 1" "Which region hosts Service 3?"
      call_and_measure "Call 2" "What is the uptime SLA for Service 7?"
      ```


如果 `total_cached_tokens` 為 `0` 或低於預期，請依序檢查以下五個原因：

1. 輸入低於最低 token 下限：檢查 `usage.total_input_tokens` 或呼叫 `count_tokens`。Gemini 4 需要至少 4,096 個輸入 token，隱式快取才會啟用。
2. 變更 `thinking_level` 或結構化輸出模式：變更 `thinking_level` 會使 100% 的前綴失效，因為它最先序列化。切換 `response_format` JSON 模式（或在有結構描述與無結構描述輸出之間切換）會使前綴從步驟 1 起失效。只變更 JSON 結構描述時，步驟 1 至 3 與先前輪次仍保持快取，前綴只會在最新使用者輪次之前中斷。
3. 變更工具或 `system_instruction`：新增、移除或重新排序非延遲載入 `tools` 會破壞 `system_instruction` 與對話記錄。請檢查 `system_instruction` 與 JSON 工具結構描述中是否有時間戳記、UUID 或不穩定的鍵順序。
4. `previous_interaction_id` 輪次缺少參數：確認每個有狀態後續輪次都重新傳送相同的 `tools`、`system_instruction` 與 `generation_config`。
5. 後續輪次過短或流量稀疏：當後續輪次新增少於 2,050 個 token 時，Gemini 會以標準費率重新處理尾端 2,050 個 token。稀疏的要求也可能在記憶體內快取淘汰後才送達。

## 最佳做法 {#best-practices}

* 每項要求都由靜態排到變動：固定 `thinking_level`、非延遲載入 `tools`、`system_instruction` 與共用檔案，並把時間戳記、要求 ID 與使用者查詢放在最後一則訊息中。
* 在每個輪次重新傳送相同的 `tools`、`system_instruction` 與 `generation_config`，保持 `previous_interaction_id` 輪次一致。
* 以 `{"type": "tool_search"}` 與 `defer_loading: true` 延遲載入大型工具程式庫，讓載入的結構描述內嵌附加，而不使工具前綴失效。
* 使用 [Files API](/docs/files/) 一次上傳可重複使用的文件、音訊與影片，並以一致的順序把檔案 URI 放在變動文字之前。
* 將共用前綴的要求集中在短時間內傳送，以在記憶體內淘汰前盡量提高命中率。
* 在正式環境記錄中監控 `total_cached_tokens / total_input_tokens`，以發現降低快取命中率的提示詞編輯。

## 限制 {#limitations}

* 盡力而為的保留：隱式快取在記憶體中的盡力而為 TTL 最長為 24 小時，且不保證節省成本。在 Gemini 4 模型上，從記憶體淘汰的前綴可能會保留在加密的 SSD 持久性儲存空間中，自建立起算，盡力而為的 TTL 最長為 12 小時。項目可能因容量與要求路由而從任一層提前淘汰，預熱或定期 keep-alive 要求並不能保證保留。
* 最低 token 下限：Gemini 4 與 Gemini 3 模型的要求需要至少 4,096 個輸入 token，Gemini 2.5 模型則需要 2,048 個 token。
* Gemini 4 的尾端 2,050 token 視窗：每次要求都會以標準輸入費率重新計算至少尾端 2,050 token 的視窗。當多輪後續輪次新增少於 2,050 個 token 時，Gemini 會以標準輸入費率重新處理先前輪次的最後 2,050 個 token。
* Gemini 4 或 Interactions API 不支援顯式快取：若要建立具有自訂 TTL 的顯式快取物件，請在 `generateContent` 上使用 Gemini 3 或 Gemini 2.5 模型。
* 適用標準配額：快取 token 以 1:1 計入標準每分鐘 token 數（TPM）上限與上下文視窗大小，並以折扣後的快取 token 費率計入[以支出為基準的速率限制](/docs/rate-limits/#spend-rate-limits)。

## 後續步驟 {#whats-next}

* 在[定價](/docs/pricing/)中比較各模型的快取輸入費率。
* 在 [GenerateContent API 上下文快取](/docs/caching/?generate-content=true#explicit-caching)中瞭解如何在 Gemini 3 與 Gemini 2.5 上建立顯式快取。
* 使用[工具擷取](/docs/tool-retrieval/)，在不破壞前綴的情況下縮小大型工具目錄。
* 使用[長解碼](/docs/long-decode/)，執行超過 64K token 的多跳推理。
* 使用 [Files API](/docs/files/) 一次上傳可重複使用的媒體。
* 在[零資料保留](/docs/zdr/)中檢視隱私與 `store=False` 控制項。
* 在[瞭解並計算 token 數](/docs/tokens/)中，於傳送要求前預估提示詞長度。
