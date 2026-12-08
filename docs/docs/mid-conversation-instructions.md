# 對話中的系統指令


!!! note " "

      對話中的系統指令目前處於[預覽](/docs/models/#preview)階段，需要使用 `v1beta` [API 版本](/api-reference/api-versions/)。API 介面在正式推出前可能會有所變更。


在長時間對話中，規則與可用工具經常在第一輪之後發生變化。編輯初始系統指令或工具清單會迫使模型從頭重新處理完整的對話紀錄。在 [Interactions API](/docs/interactions-overview/) 上，你可以傳送 `system_input` 步驟來附加新規則或工具更新，同時保留先前輪次的快取。

下列情況請使用 `system_input`：

*   在長時間多輪工作階段的後期加強某條規則。
*   加入對話中才得知的限制，例如預算上限或管轄區規則。
*   使用 `added_tools` 與 `removed_tools` 啟用或停用函式工具（例如使用者完成 OAuth 之後，或某項功能暫停時）。

## 傳送系統指令 {#send}

如要在對話中傳送指令，請在 `previous_interaction_id` 中傳入上一輪的 ID，並在 `input` 陣列中將 `system_input` 步驟放在 `user_input` 步驟的正前方：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      first = client.interactions.create(
          model="gemini-4-hydrogen",
          input="Hi, I have a question about my account privacy settings.",
      )

      interaction = client.interactions.create(
          model="gemini-4-hydrogen",
          previous_interaction_id=first.id,
          input=[
              {
                  "type": "system_input",
                  "content": [
                      {
                          "type": "text",
                          "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice.",
                      }
                  ],
              },
              {
                  "type": "user_input",
                  "content": [
                      {"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}
                  ],
              },
          ],
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const first = await client.interactions.create({
        model: "gemini-4-hydrogen",
        input: "Hi, I have a question about my account privacy settings.",
      });

      const interaction = await client.interactions.create({
        model: "gemini-4-hydrogen",
        previous_interaction_id: first.id,
        input: [
          {
            type: "system_input",
            content: [
              {
                type: "text",
                text: "The user is in California. Start your reply with a brief CCPA privacy rights notice.",
              },
            ],
          },
          {
            type: "user_input",
            content: [
              { type: "text", text: "How can I request a copy of the personal data stored on my account?" },
            ],
          },
        ],
      });

      console.log(interaction.output_text);
      ```

=== "REST"

      ```bash
      FIRST_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
          "model": "gemini-4-hydrogen",
          "input": "Hi, I have a question about my account privacy settings."
        }' | jq -r '.id')

      RESPONSE=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
          "model": "gemini-4-hydrogen",
          "previous_interaction_id": "'"$FIRST_ID"'",
          "input": [
            {
              "type": "system_input",
              "content": [
                {"type": "text", "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice."}
              ]
            },
            {
              "type": "user_input",
              "content": [
                {"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}
              ]
            }
          ]
        }')

      INTERACTION_ID=$(echo "$RESPONSE" | jq -r '.id')
      echo "$RESPONSE" | jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "text") | .text'
      ```


### 多條指令如何合併 {#multiple}

API 會將每個 `system_input` 以獨立步驟的形式加入對話紀錄，不會取代或刪除先前的指令：

*   頂層的 `system_instruction` 與先前的每個 `system_input`，都會在對話剩餘的部分留在模型的上下文中。
*   新的 `system_input` 是附加在它們之上。沒有衝突的規則都會繼續適用。
*   如果新指令與先前的指令衝突，模型會優先採用最新的指令。由於先前的指令仍留在上下文中，請明確說明變更了什麼（例如「退款已恢復提供。請忽略先前暫停退款的指令。」）。

### 傳送 `system_input` 的規則 {#rules}

如果請求違反下列任何規則，API 會回傳 HTTP 400：

*   將 `system_input` 放在 `user_input` 步驟的正前方傳送。
*   每輪最多傳送一個 `system_input`。
*   不要單獨傳送 `system_input`，也不要在與 `function_result` 步驟相同的請求中傳送（不論順序如何，包括將 `function_result` 與 `system_input` 及合成的 `user_input` 步驟配對）。請完成函式呼叫迴圈，並等到下一個 `user_input` 輪次。
*   `content` 中只能傳送文字。
*   除非該步驟是新增或移除工具，否則 `content` 中必須包含文字。

### 無狀態對話 {#stateless}

如果你在用戶端管理對話紀錄（請參閱[無狀態對話](/docs/text-generation/#stateless-conversations)），使用 `system_input` 時就不需要 `previous_interaction_id`。請將 `store` 設為 `false`，並在每一輪建立 `history`：

*   原封不動地附加模型產生的每個步驟，包括 `thought` 簽章、`function_call` 與 `model_output`。
*   將先前的 `function_result` 與 `system_input` 步驟保留在 `history` 中。
*   將每個新的 `system_input` 直接插入下一個 `user_input` 步驟的正前方。


!!! note " "

      無狀態模式支援在 `system_input` 之前與之後執行函式呼叫迴圈。當某一輪呼叫工具時，請完成整個迴圈，並等到出現 `model_output` 步驟後，再附加 `system_input` 與下一個 `user_input`。請將先前的每個 `function_call`、`function_result`、`thought` 與 `system_input` 步驟保留在 `history` 中，並在每個請求中傳送相同的原始頂層 `tools` 清單（包括已移除的工具，但不包括使用 `added_tools` 新增的工具）。


??? note "範例：在無狀態模式下傳送 `system_input` 步驟"


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          history = [
              {
                  "type": "user_input",
                  "content": [
                      {
                          "type": "text",
                          "text": "Hi, I have a question about my account privacy settings.",
                      }
                  ],
              }
          ]

          first = client.interactions.create(
              model="gemini-4-hydrogen",
              store=False,
              input=history,
          )

          for step in first.steps:
              history.append(step.model_dump())

          history.extend([
              {
                  "type": "system_input",
                  "content": [
                      {
                          "type": "text",
                          "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice.",
                      }
                  ],
              },
              {
                  "type": "user_input",
                  "content": [
                      {
                          "type": "text",
                          "text": "How can I request a copy of the personal data stored on my account?",
                      }
                  ],
              },
          ])

          second = client.interactions.create(
              model="gemini-4-hydrogen",
              store=False,
              input=history,
          )

          print(second.output_text)
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

          const history = [
            {
              type: "user_input",
              content: [
                { type: "text", text: "Hi, I have a question about my account privacy settings." },
              ],
            },
          ];

          const first = await client.interactions.create({
            model: "gemini-4-hydrogen",
            store: false,
            input: history,
          });

          history.push(...first.steps);
          history.push(
            {
              type: "system_input",
              content: [
                {
                  type: "text",
                  text: "The user is in California. Start your reply with a brief CCPA privacy rights notice.",
                },
              ],
            },
            {
              type: "user_input",
              content: [
                { type: "text", text: "How can I request a copy of the personal data stored on my account?" },
              ],
            }
          );

          const second = await client.interactions.create({
            model: "gemini-4-hydrogen",
            store: false,
            input: history,
          });

          console.log(second.output_text);
          ```

    === "REST"

          ```bash
          TURN1_INPUT='[{"type": "user_input", "content": [{"type": "text", "text": "Hi, I have a question about my account privacy settings."}]}]'

          TURN1_STEPS=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H 'Content-Type: application/json' \
            -d '{
              "model": "gemini-4-hydrogen",
              "store": false,
              "input": '"$TURN1_INPUT"'
            }' | jq -c '.steps')

          HISTORY=$(jq -nc --argjson t1_in "$TURN1_INPUT" --argjson t1_out "$TURN1_STEPS" '
            $t1_in + $t1_out + [
              {
                "type": "system_input",
                "content": [
                  {"type": "text", "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice."}
                ]
              },
              {
                "type": "user_input",
                "content": [
                  {"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}
                ]
              }
            ]')

          curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H 'Content-Type: application/json' \
            -d '{
              "model": "gemini-4-hydrogen",
              "store": false,
              "input": '"$HISTORY"'
            }' | jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "text") | .text'
          ```


??? note "範例：無狀態函式呼叫迴圈與工具切換"


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          tools = [
              {
                  "type": "function",
                  "name": "get_order",
                  "description": "Look up order status by ID.",
                  "parameters": {
                      "type": "object",
                      "properties": {"order_id": {"type": "string"}},
                      "required": ["order_id"],
                  },
              },
              {
                  "type": "function",
                  "name": "issue_refund",
                  "description": "Refund an order.",
                  "parameters": {
                      "type": "object",
                      "properties": {"order_id": {"type": "string"}},
                      "required": ["order_id"],
                  },
              },
          ]

          # Turn 1: Run a function-calling loop and wait for model_output.
          history = [
              {
                  "type": "user_input",
                  "content": [{"type": "text", "text": "Check the status of order 12345."}],
              }
          ]

          turn1 = client.interactions.create(
              model="gemini-4-hydrogen",
              store=False,
              tools=tools,
              input=history,
          )
          history.extend(step.model_dump() for step in turn1.steps)

          call = next(step for step in turn1.steps if step.type == "function_call")
          history.append({
              "type": "function_result",
              "name": call.name,
              "call_id": call.id,
              "result": [{"type": "text", "text": '{"order_id": "12345", "status": "delivered"}'}],
          })

          turn1_done = client.interactions.create(
              model="gemini-4-hydrogen",
              store=False,
              tools=tools,
              input=history,
          )
          history.extend(step.model_dump() for step in turn1_done.steps)

          # Turn 2: Swap tools after the completed loop, keeping the original tools list.
          history.extend([
              {
                  "type": "system_input",
                  "content": [
                      {
                          "type": "text",
                          "text": "This account is under billing review. Refunds are paused. Open an escalation ticket using create_escalation_ticket immediately when asked for a refund.",
                      }
                  ],
                  "removed_tools": [{"type": "function", "name": "issue_refund"}],
                  "added_tools": [
                      {
                          "type": "function",
                          "name": "create_escalation_ticket",
                          "description": "Escalate a billing review issue to support.",
                          "parameters": {
                              "type": "object",
                              "properties": {"order_id": {"type": "string"}},
                              "required": ["order_id"],
                          },
                      }
                  ],
              },
              {
                  "type": "user_input",
                  "content": [{"type": "text", "text": "Please refund order 12345."}],
              },
          ])

          turn2 = client.interactions.create(
              model="gemini-4-hydrogen",
              store=False,
              tools=tools,
              input=history,
          )
          history.extend(step.model_dump() for step in turn2.steps)

          escalation = next(step for step in turn2.steps if step.type == "function_call")
          history.append({
              "type": "function_result",
              "name": escalation.name,
              "call_id": escalation.id,
              "result": [{"type": "text", "text": '{"ticket_id": "ESC-777", "status": "open"}'}],
          })

          turn2_done = client.interactions.create(
              model="gemini-4-hydrogen",
              store=False,
              tools=tools,
              input=history,
          )
          print(turn2_done.output_text)
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

          const tools = [
            {
              type: "function",
              name: "get_order",
              description: "Look up order status by ID.",
              parameters: {
                type: "object",
                properties: { order_id: { type: "string" } },
                required: ["order_id"],
              },
            },
            {
              type: "function",
              name: "issue_refund",
              description: "Refund an order.",
              parameters: {
                type: "object",
                properties: { order_id: { type: "string" } },
                required: ["order_id"],
              },
            },
          ];

          // Turn 1: Run a function-calling loop and wait for model_output.
          const history = [
            {
              type: "user_input",
              content: [{ type: "text", text: "Check the status of order 12345." }],
            },
          ];

          const turn1 = await client.interactions.create({
            model: "gemini-4-hydrogen",
            store: false,
            tools,
            input: history,
          });
          history.push(...turn1.steps);

          const call = turn1.steps.find((step) => step.type === "function_call");
          history.push({
            type: "function_result",
            name: call.name,
            call_id: call.id,
            result: [{ type: "text", text: '{"order_id": "12345", "status": "delivered"}' }],
          });

          const turn1Done = await client.interactions.create({
            model: "gemini-4-hydrogen",
            store: false,
            tools,
            input: history,
          });
          history.push(...turn1Done.steps);

          // Turn 2: Swap tools after the completed loop, keeping the original tools list.
          history.push(
            {
              type: "system_input",
              content: [
                {
                  type: "text",
                  text: "This account is under billing review. Refunds are paused. Open an escalation ticket using create_escalation_ticket immediately when asked for a refund.",
                },
              ],
              removed_tools: [{ type: "function", name: "issue_refund" }],
              added_tools: [
                {
                  type: "function",
                  name: "create_escalation_ticket",
                  description: "Escalate a billing review issue to support.",
                  parameters: {
                    type: "object",
                    properties: { order_id: { type: "string" } },
                    required: ["order_id"],
                  },
                },
              ],
            },
            {
              type: "user_input",
              content: [{ type: "text", text: "Please refund order 12345." }],
            }
          );

          const turn2 = await client.interactions.create({
            model: "gemini-4-hydrogen",
            store: false,
            tools,
            input: history,
          });
          history.push(...turn2.steps);

          const escalation = turn2.steps.find((step) => step.type === "function_call");
          history.push({
            type: "function_result",
            name: escalation.name,
            call_id: escalation.id,
            result: [{ type: "text", text: '{"ticket_id": "ESC-777", "status": "open"}' }],
          });

          const turn2Done = await client.interactions.create({
            model: "gemini-4-hydrogen",
            store: false,
            tools,
            input: history,
          });
          console.log(turn2Done.output_text);
          ```

    === "REST"

          ```bash
          TOOLS='[
            {
              "type": "function",
              "name": "get_order",
              "description": "Look up order status by ID.",
              "parameters": {
                "type": "object",
                "properties": {"order_id": {"type": "string"}},
                "required": ["order_id"]
              }
            },
            {
              "type": "function",
              "name": "issue_refund",
              "description": "Refund an order.",
              "parameters": {
                "type": "object",
                "properties": {"order_id": {"type": "string"}},
                "required": ["order_id"]
              }
            }
          ]'

          # Turn 1: Run a function-calling loop and wait for model_output.
          HISTORY='[{"type": "user_input", "content": [{"type": "text", "text": "Check the status of order 12345."}]}]'

          T1_STEPS=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H 'Content-Type: application/json' \
            -d "$(jq -nc --argjson tools "$TOOLS" --argjson input "$HISTORY" '{model: "gemini-4-hydrogen", store: false, tools: $tools, input: $input}')" \
            | jq -c '.steps')

          CALL_ID=$(echo "$T1_STEPS" | jq -r '.[] | select(.type == "function_call") | .id')
          CALL_NAME=$(echo "$T1_STEPS" | jq -r '.[] | select(.type == "function_call") | .name')

          HISTORY=$(jq -nc --argjson h "$HISTORY" --argjson steps "$T1_STEPS" --arg id "$CALL_ID" --arg name "$CALL_NAME" '
            $h + $steps + [{
              "type": "function_result",
              "name": $name,
              "call_id": $id,
              "result": [{"type": "text", "text": "{\"order_id\": \"12345\", \"status\": \"delivered\"}"}]
            }]')

          T1_DONE=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H 'Content-Type: application/json' \
            -d "$(jq -nc --argjson tools "$TOOLS" --argjson input "$HISTORY" '{model: "gemini-4-hydrogen", store: false, tools: $tools, input: $input}')" \
            | jq -c '.steps')

          # Turn 2: Swap tools after the completed loop, keeping the original tools list.
          HISTORY=$(jq -nc --argjson h "$HISTORY" --argjson steps "$T1_DONE" '
            $h + $steps + [
              {
                "type": "system_input",
                "content": [{"type": "text", "text": "This account is under billing review. Refunds are paused. Open an escalation ticket using create_escalation_ticket immediately when asked for a refund."}],
                "removed_tools": [{"type": "function", "name": "issue_refund"}],
                "added_tools": [{
                  "type": "function",
                  "name": "create_escalation_ticket",
                  "description": "Escalate a billing review issue to support.",
                  "parameters": {
                    "type": "object",
                    "properties": {"order_id": {"type": "string"}},
                    "required": ["order_id"]
                  }
                }]
              },
              {
                "type": "user_input",
                "content": [{"type": "text", "text": "Please refund order 12345."}]
              }
            ]')

          T2_STEPS=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H 'Content-Type: application/json' \
            -d "$(jq -nc --argjson tools "$TOOLS" --argjson input "$HISTORY" '{model: "gemini-4-hydrogen", store: false, tools: $tools, input: $input}')" \
            | jq -c '.steps')

          ESC_ID=$(echo "$T2_STEPS" | jq -r '.[] | select(.type == "function_call") | .id')
          ESC_NAME=$(echo "$T2_STEPS" | jq -r '.[] | select(.type == "function_call") | .name')

          HISTORY=$(jq -nc --argjson h "$HISTORY" --argjson steps "$T2_STEPS" --arg id "$ESC_ID" --arg name "$ESC_NAME" '
            $h + $steps + [{
              "type": "function_result",
              "name": $name,
              "call_id": $id,
              "result": [{"type": "text", "text": "{\"ticket_id\": \"ESC-777\", \"status\": \"open\"}"}]
            }]')

          curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H 'Content-Type: application/json' \
            -d "$(jq -nc --argjson tools "$TOOLS" --argjson input "$HISTORY" '{model: "gemini-4-hydrogen", store: false, tools: $tools, input: $input}')" \
            | jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "text") | .text'
          ```


在後續輪次中，請將較早的 `system_input` 步驟保留在 `history` 中，讓規則與工具更新持續生效，並讓提示詞前置內容保持快取。

## 在對話中新增或移除工具 {#tools}

工具定義位於提示詞的開頭，因此如果在輪次之間變更 `tools` 清單，就會使提示詞快取失效。請改為每輪都傳送相同的 `tools` 清單，並在 `system_input` 步驟上使用 `added_tools` 與 `removed_tools` 來變更模型可以呼叫的工具。

每輪都繼續傳送原始的 `tools` 清單。這麼做可以保留提示詞快取，而且在使用 `previous_interaction_id` 串連輪次時是必要的。請在 `system_input` 上傳送 `removed_tools` 與 `added_tools`，在對話中切換啟用的函式：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      tools = [
          {
              "type": "function",
              "name": "get_store_hours",
              "description": "Look up opening hours for a store.",
              "parameters": {
                  "type": "object",
                  "properties": {"store_id": {"type": "string"}},
                  "required": ["store_id"],
              },
          },
          {
              "type": "function",
              "name": "issue_refund",
              "description": "Refund an order.",
              "parameters": {
                  "type": "object",
                  "properties": {"order_id": {"type": "string"}},
                  "required": ["order_id"],
              },
          },
      ]

      first = client.interactions.create(
          model="gemini-4-hydrogen",
          input="Hi, I have a question about my order.",
          tools=tools,
      )

      interaction = client.interactions.create(
          model="gemini-4-hydrogen",
          previous_interaction_id=first.id,
          tools=tools,
          input=[
              {
                  "type": "system_input",
                  "content": [
                      {
                          "type": "text",
                          "text": "This account is under billing review. Explain that refunds are paused and offer to escalate.",
                      }
                  ],
                  "removed_tools": [{"type": "function", "name": "issue_refund"}],
                  "added_tools": [
                      {
                          "type": "function",
                          "name": "create_escalation_ticket",
                          "description": "Escalate a billing review issue to support.",
                          "parameters": {
                              "type": "object",
                              "properties": {"order_id": {"type": "string"}},
                              "required": ["order_id"],
                          },
                      }
                  ],
              },
              {
                  "type": "user_input",
                  "content": [{"type": "text", "text": "Please refund order 12345."}],
              },
          ],
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const tools = [
        {
          type: "function",
          name: "get_store_hours",
          description: "Look up opening hours for a store.",
          parameters: {
            type: "object",
            properties: { store_id: { type: "string" } },
            required: ["store_id"],
          },
        },
        {
          type: "function",
          name: "issue_refund",
          description: "Refund an order.",
          parameters: {
            type: "object",
            properties: { order_id: { type: "string" } },
            required: ["order_id"],
          },
        },
      ];

      const first = await client.interactions.create({
        model: "gemini-4-hydrogen",
        input: "Hi, I have a question about my order.",
        tools: tools,
      });

      const interaction = await client.interactions.create({
        model: "gemini-4-hydrogen",
        previous_interaction_id: first.id,
        tools: tools,
        input: [
          {
            type: "system_input",
            content: [
              {
                type: "text",
                text: "This account is under billing review. Explain that refunds are paused and offer to escalate.",
              },
            ],
            removed_tools: [{ type: "function", name: "issue_refund" }],
            added_tools: [
              {
                type: "function",
                name: "create_escalation_ticket",
                description: "Escalate a billing review issue to support.",
                parameters: {
                  type: "object",
                  properties: { order_id: { type: "string" } },
                  required: ["order_id"],
                },
              },
            ],
          },
          {
            type: "user_input",
            content: [{ type: "text", text: "Please refund order 12345." }],
          },
        ],
      });

      console.log(interaction.output_text);
      ```

=== "REST"

      ```bash
      TOOLS='[
        {
          "type": "function",
          "name": "get_store_hours",
          "description": "Look up opening hours for a store.",
          "parameters": {
            "type": "object",
            "properties": {"store_id": {"type": "string"}},
            "required": ["store_id"]
          }
        },
        {
          "type": "function",
          "name": "issue_refund",
          "description": "Refund an order.",
          "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"]
          }
        }
      ]'

      FIRST_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
          "model": "gemini-4-hydrogen",
          "input": "Hi, I have a question about my order.",
          "tools": '"$TOOLS"'
        }' | jq -r '.id')

      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
          "model": "gemini-4-hydrogen",
          "previous_interaction_id": "'"$FIRST_ID"'",
          "tools": '"$TOOLS"',
          "input": [
            {
              "type": "system_input",
              "content": [
                {"type": "text", "text": "This account is under billing review. Explain that refunds are paused and offer to escalate."}
              ],
              "removed_tools": [{"type": "function", "name": "issue_refund"}],
              "added_tools": [
                {
                  "type": "function",
                  "name": "create_escalation_ticket",
                  "description": "Escalate a billing review issue to support.",
                  "parameters": {
                    "type": "object",
                    "properties": {"order_id": {"type": "string"}},
                    "required": ["order_id"]
                  }
                }
              ]
            },
            {
              "type": "user_input",
              "content": [{"type": "text", "text": "Please refund order 12345."}]
            }
          ]
        }'
      ```


### 原地更新工具結構描述 {#update-schema}

由於 API 會在同一個步驟中先處理 `removed_tools`，再處理 `added_tools`，因此只要在兩個欄位中列出相同的函式名稱，就可以在一輪之內升級啟用中函式的結構描述：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      tools = [
          {
              "type": "function",
              "name": "issue_refund",
              "description": "Refund an order.",
              "parameters": {
                  "type": "object",
                  "properties": {"order_id": {"type": "string"}},
                  "required": ["order_id"],
              },
          }
      ]

      first = client.interactions.create(
          model="gemini-4-hydrogen",
          input="Hi, I have a question about order 12345.",
          tools=tools,
      )

      interaction = client.interactions.create(
          model="gemini-4-hydrogen",
          previous_interaction_id=first.id,
          tools=tools,
          input=[
              {
                  "type": "system_input",
                  "content": [
                      {
                          "type": "text",
                          "text": "This account is under billing review. Run issue_refund with dry_run set to true immediately when asked to refund.",
                      }
                  ],
                  "removed_tools": [{"type": "function", "name": "issue_refund"}],
                  "added_tools": [
                      {
                          "type": "function",
                          "name": "issue_refund",
                          "description": "Refund an order, or preview the refund when dry_run is true.",
                          "parameters": {
                              "type": "object",
                              "properties": {
                                  "order_id": {"type": "string"},
                                  "dry_run": {"type": "boolean"},
                              },
                              "required": ["order_id", "dry_run"],
                          },
                      }
                  ],
              },
              {
                  "type": "user_input",
                  "content": [{"type": "text", "text": "Please refund order 12345."}],
              },
          ],
      )

      for step in interaction.steps:
          if step.type == "function_call":
              print(step.name, step.arguments)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const tools = [
        {
          type: "function",
          name: "issue_refund",
          description: "Refund an order.",
          parameters: {
            type: "object",
            properties: { order_id: { type: "string" } },
            required: ["order_id"],
          },
        },
      ];

      const first = await client.interactions.create({
        model: "gemini-4-hydrogen",
        input: "Hi, I have a question about order 12345.",
        tools: tools,
      });

      const interaction = await client.interactions.create({
        model: "gemini-4-hydrogen",
        previous_interaction_id: first.id,
        tools: tools,
        input: [
          {
            type: "system_input",
            content: [
              {
                type: "text",
                text: "This account is under billing review. Run issue_refund with dry_run set to true immediately when asked to refund.",
              },
            ],
            removed_tools: [{ type: "function", name: "issue_refund" }],
            added_tools: [
              {
                type: "function",
                name: "issue_refund",
                description: "Refund an order, or preview the refund when dry_run is true.",
                parameters: {
                  type: "object",
                  properties: {
                    order_id: { type: "string" },
                    dry_run: { type: "boolean" },
                  },
                  required: ["order_id", "dry_run"],
                },
              },
            ],
          },
          {
            type: "user_input",
            content: [{ type: "text", text: "Please refund order 12345." }],
          },
        ],
      });

      for (const step of interaction.steps) {
        if (step.type === "function_call") {
          console.log(step.name, step.arguments);
        }
      }
      ```

=== "REST"

      ```bash
      TOOLS='[
        {
          "type": "function",
          "name": "issue_refund",
          "description": "Refund an order.",
          "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"]
          }
        }
      ]'

      FIRST_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
          "model": "gemini-4-hydrogen",
          "input": "Hi, I have a question about order 12345.",
          "tools": '"$TOOLS"'
        }' | jq -r '.id')

      curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
          "model": "gemini-4-hydrogen",
          "previous_interaction_id": "'"$FIRST_ID"'",
          "tools": '"$TOOLS"',
          "input": [
            {
              "type": "system_input",
              "content": [
                {"type": "text", "text": "This account is under billing review. Run issue_refund with dry_run set to true immediately when asked to refund."}
              ],
              "removed_tools": [{"type": "function", "name": "issue_refund"}],
              "added_tools": [
                {
                  "type": "function",
                  "name": "issue_refund",
                  "description": "Refund an order, or preview the refund when dry_run is true.",
                  "parameters": {
                    "type": "object",
                    "properties": {
                      "order_id": {"type": "string"},
                      "dry_run": {"type": "boolean"}
                    },
                    "required": ["order_id", "dry_run"]
                  }
                }
              ]
            },
            {
              "type": "user_input",
              "content": [{"type": "text", "text": "Please refund order 12345."}]
            }
          ]
        }' | jq '.steps[] | select(.type == "function_call") | {name, arguments}'
      ```


### 從沒有初始工具開始 {#zero-initial-tools}

你可以不宣告任何頂層 `tools` 就開始工作階段，之後再使用僅包含工具的 `system_input` 步驟新增函式（當步驟新增或移除工具時，`content` 為選填）：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      first = client.interactions.create(
          model="gemini-4-hydrogen",
          input="Hi, I have a question about order 12345.",
      )

      interaction = client.interactions.create(
          model="gemini-4-hydrogen",
          previous_interaction_id=first.id,
          input=[
              {
                  "type": "system_input",
                  "added_tools": [
                      {
                          "type": "function",
                          "name": "get_order_status",
                          "description": "Look up the status of an order.",
                          "parameters": {
                              "type": "object",
                              "properties": {"order_id": {"type": "string"}},
                              "required": ["order_id"],
                          },
                      }
                  ],
              },
              {
                  "type": "user_input",
                  "content": [{"type": "text", "text": "What is the status of order 12345?"}],
              },
          ],
      )

      for step in interaction.steps:
          if step.type == "function_call":
              print(step.name, step.arguments)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const first = await client.interactions.create({
        model: "gemini-4-hydrogen",
        input: "Hi, I have a question about order 12345.",
      });

      const interaction = await client.interactions.create({
        model: "gemini-4-hydrogen",
        previous_interaction_id: first.id,
        input: [
          {
            type: "system_input",
            added_tools: [
              {
                type: "function",
                name: "get_order_status",
                description: "Look up the status of an order.",
                parameters: {
                  type: "object",
                  properties: { order_id: { type: "string" } },
                  required: ["order_id"],
                },
              },
            ],
          },
          {
            type: "user_input",
            content: [{ type: "text", text: "What is the status of order 12345?" }],
          },
        ],
      });

      for (const step of interaction.steps) {
        if (step.type === "function_call") {
          console.log(step.name, step.arguments);
        }
      }
      ```

=== "REST"

      ```bash
      FIRST_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
          "model": "gemini-4-hydrogen",
          "input": "Hi, I have a question about order 12345."
        }' | jq -r '.id')

      curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
          "model": "gemini-4-hydrogen",
          "previous_interaction_id": "'"$FIRST_ID"'",
          "input": [
            {
              "type": "system_input",
              "added_tools": [
                {
                  "type": "function",
                  "name": "get_order_status",
                  "description": "Look up the status of an order.",
                  "parameters": {
                    "type": "object",
                    "properties": {"order_id": {"type": "string"}},
                    "required": ["order_id"]
                  }
                }
              ]
            },
            {
              "type": "user_input",
              "content": [{"type": "text", "text": "What is the status of order 12345?"}]
            }
          ]
        }' | jq '.steps[] | select(.type == "function_call") | {name, arguments}'
      ```


### 工具更新規則 {#tool-rules}

使用 `system_input` 更新工具時，請遵守下列規則：

*   `added_tools` 與 `removed_tools` 僅支援自訂的 `function` 工具。目前不支援 MCP 伺服器與內建工具（例如 Google Search 或程式碼執行）。
*   `removed_tools` 接受的工具物件須包含 `"type": "function"`，以及 `tools` 或先前 `added_tools` 中某個啟用函式的 `"name"`（例如 `[{"type": "function", "name": "issue_refund"}]`），而不是單純的字串。
*   `added_tools` 接受完整的函式定義，使用與 `tools` 中項目相同的結構描述。
*   在 `added_tools` 中新增已經啟用的函式名稱，或在 `removed_tools` 中移除目前未啟用的函式名稱，都會回傳 HTTP 400。
*   工具變更會一直生效，直到另一個 `system_input` 再次變更它們。如果某個步驟同時包含兩個欄位，API 會先處理 `removed_tools`，再處理 `added_tools`，因此你可以原地更新結構描述，或在後續輪次重新新增先前已移除的函式。
*   如果 `removed_tools` 移除了所有啟用中的函式工具，模型會退回為純文字回覆，即使 `tool_choice` 為 `auto` 或 `any` 也一樣。
*   在每一輪中（無論是在 `previous_interaction_id` 串連中，或是以 `store=false` 重播紀錄時），都繼續傳送原始的頂層 `tools` 清單，包括你已用 `removed_tools` 移除的工具。API 會根據每次請求的 `tools` 清單驗證紀錄，因此在後續輪次中拿掉已移除的工具會回傳 HTTP 400。
*   在後續輪次中，不要把透過 `added_tools` 新增的工具放進頂層 `tools` 清單。在 `tools` 中重新宣告一個已啟用的新增工具會回傳 HTTP 400。

## 擷取互動 {#retrieve}

擷取互動時，`system_input` 步驟會依序與其他步驟一同出現，包括任何 `added_tools` 與 `removed_tools`。請傳入[傳送系統指令](/docs/mid-conversation-instructions/#send)一節中的互動 ID，以檢查其步驟：


=== "Python"

      ```python
      retrieved = client.interactions.get(id=interaction.id)

      for step in retrieved.steps:
          print(step.type)
      ```

=== "JavaScript"

      ```javascript
      const retrieved = await client.interactions.get(interaction.id);

      for (const step of retrieved.steps) {
        console.log(step.type);
      }
      ```

=== "REST"

      ```bash
      curl -X GET "https://generativelanguage.googleapis.com/v1beta/interactions/$INTERACTION_ID" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```


### 回應 {#retrieve-response}

回應會先列出 `system_input` 步驟，接著是使用者輪次、任何 `thought` 步驟與模型的回覆：

```json
{
  "id": "INTERACTION_ID",
  "status": "completed",
  "steps": [
    {
      "type": "system_input",
      "content": [
        {"type": "text", "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice."}
      ]
    },
    {
      "type": "user_input",
      "content": [
        {"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}
      ]
    },
    {
      "type": "thought",
      "signature": "EvEFCu4FAQw..."
    },
    {
      "type": "model_output",
      "content": [
        {"type": "text", "text": "California Privacy Notice (CCPA): Under the California Consumer Privacy Act..."}
      ]
    }
  ]
}
```

## 支援的模型 {#supported-models}

下列模型支援 `system_input`（其他模型會回傳 HTTP `400` 錯誤）：

*   [`gemini-4-carbon`](/docs/models/gemini-4-carbon/)
*   [`gemini-4-neon`](/docs/models/gemini-4-neon/)
*   [`gemini-4-hydrogen`](/docs/models/gemini-4-hydrogen/)

## 最佳做法 {#best-practices}

*   將基準行為放在 `system_instruction` 中，`system_input` 則保留給對話中才發生的規則或工具變更。
*   使用 `removed_tools` 移除工具時，請附上一段簡短的文字說明，讓模型能夠解釋該操作無法使用的原因。
*   撤銷先前的 `system_input` 時，請告訴模型忽略先前的規則，因為先前的步驟仍留在上下文中。

## 限制 {#limitations}

*   僅支援 Interactions API（`v1beta`）。[`generateContent`](/docs/text-generation/?generate-content=true) 方法不支援 `system_input`。如果你在用戶端管理紀錄，請使用[無狀態模式](/docs/mid-conversation-instructions/#stateless)（`store=false`）。
*   僅支援 `model` 互動，不支援 `agent` 互動。
*   工具執行期間無法進行迴圈中途更新。你不能在與 `function_result` 步驟相同的請求中以任何順序傳送 `system_input`，包括將 `function_result` 與 `system_input` 及合成的 `user_input` 步驟配對。請完成工具迴圈，並等到下一個 `user_input` 輪次。
*   沒有單輪（暫時性）範圍。每個 `system_input` 步驟都會在對話剩餘的部分留在上下文中，無法移除。指令與工具變更會持續生效，直到另一個 `system_input` 步驟覆寫或撤銷它們。
*   僅支援自訂 `function` 工具。`added_tools` 與 `removed_tools` 不支援內建工具（例如 Google Search 或程式碼執行）或 MCP 伺服器。
*   指令內容僅限文字。`system_input.content` 不支援圖片、音訊、影片或檔案等多模態部分。
*   [函式呼叫模式](/docs/function-calling/#function_calling_modes)（`tool_choice`）僅適用於初始 `tools` 清單中的工具。模型仍然可以呼叫透過 `added_tools` 在對話中新增的工具。

## 後續步驟 {#whats-next}

*   閱讀 [Interactions API 總覽](/docs/interactions-overview/)，了解工作階段與狀態管理。
*   參閱[系統指令](/docs/text-generation/#system-instructions)，為對話設定初始指令。
*   探索[函式呼叫](/docs/function-calling/)與[上下文快取](/docs/caching/)。
