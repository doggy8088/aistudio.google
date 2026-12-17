# Live API 中的思考功能

Gemini Live API 讓你能與 Gemini 模型進行即時、雙向的語音對話。

標準語音模型很適合即時來回的對話：你對模型說話，模型便立即以語音回覆。但當某個要求需要規劃、複雜分析或外部工具時，直接回應便會碰到極限——模型只能在未經推理的情況下作答，或在等待工具完成時沉默停頓。

Live API 中的思考功能為即時語音工作階段加入了背景推理，適用於 [`gemini-live-1`](/docs/models/gemini-live-1/) 和 [`gemini-4-live`](/docs/models/gemini-4-live/)（以及舊版 `gemini-3.8-live-extended-thinking`）。`gemini-live-1` 會在背景推理的同時，以語音提供進度更新。在 `gemini-live-1` 和 `gemini-4-live` 上，`thinking_level` 參數可在單一統一端點上選擇模式：

-   **快速預設模式**（省略 `thinking_level` 或設為 `MINIMAL`）：即時來回對話的延遲最低。
-   **背景推理模式**（`thinking_level` 設為 `LOW`、`MEDIUM` 或 `HIGH`）：模型在背景規劃並呼叫非同步工具，同時說出自然的對話更新，讓互動持續進行。

!!! note " "

      全雙工背景推理（Duplex 1）：在 [Live Interactions API](/docs/live-api/live-interactions/) 上，[`gemini-live-duplex-1`](/docs/models/gemini-live-duplex-1/) 會在其連續的全雙工音訊串流旁，執行非同步的背景推理模型。請將 `generation_config.thinking_level` 傳入 `"low"`、`"medium"`（預設）或 `"high"`（`"minimal"` 會被拒絕）。請參閱 [Duplex 1 中的背景推理與非同步工具](/docs/live-api/duplex/#async-tools)。


背景推理以兩種關鍵方式改變了對話生命週期：

-   **對話填充語**：模型在背景執行工具的同時，會說出中途更新（例如「正在查詢航班選項」）。
-   **多段回合追蹤**：由於模型在單一要求中可能多次發言，回合完成訊號取決於 API 介面：
    -   **Live Interactions API 上的 `gemini-live-1`**：追蹤 `interaction.status_update`（`"in_progress"` 與 `"idle"`）。
    -   **`BidiGenerateContent` 上的 `gemini-live-1`、`gemini-4-live` 與 `gemini-3.8-live-extended-thinking`**：在每次 Talker 口頭發言時發出 `server_content.turn_complete: true`，並同時提供 `server_content.interaction_status`（`"IN_PROGRESS"` 與 `"IDLE"`）。請等待 `interaction_status == "IDLE"`，以確認完整的多步驟回合已完成。

下圖比較了標準 Live 語音工作階段與具備背景推理的思考功能，兩者在互動生命週期上的差異：

![](https://www.gstatic.com/cloud-cms/d358052eb48e0aed4b9d7b95d66c61c0.svg)

## 選擇合適的思考層級 {#choosing-a-model}

設定 [`gemini-live-1`](/docs/models/gemini-live-1/)（或 [`gemini-4-live`](/docs/models/gemini-4-live/)）時，請衡量三個主要因素：回應延遲、任務複雜度，以及用戶端狀態處理。

### 何時使用快速預設模式（`MINIMAL` 或省略） {#when-to-use-live}

若是低延遲的對話型語音代理，且即時輪替發言至關重要、任務又直接明確，請在 `gemini-live-1` 上省略 `thinking_level` 或設定 `thinking_level="MINIMAL"`。

-   **對話型語音助理**：客戶服務分流、語言練習、語音搜尋與互動式說故事。
-   **快速的工具執行**：外部工具能在毫秒內回傳的工作流程（例如讀取感測器數值或控制智慧裝置）。
-   **簡單的用戶端邏輯**：每個使用者回合只收到一次模型回應，且 `turnComplete: true` 能可靠表示工作階段已閒置的應用程式。

### 何時使用更深層的思考（`LOW`、`MEDIUM` 或 `HIGH`） {#when-to-use-thinking}

當你的代理必須評估複雜資料、規劃多個步驟，或處理需要數秒才能執行的工具時，請在 `gemini-live-1` 上將 `thinking_level` 設為 `LOW`、`MEDIUM` 或 `HIGH`。

-   **多步驟診斷與支援**：技術支援代理跨多份記錄、錯誤代碼與設定檢查，診斷系統問題。
-   **協調式資料檢索**：旅遊與訂票代理透過平行 API 呼叫搜尋航班、查詢飯店並比較價格。
-   **STEM 與程式教學**：教育代理在說出解說前，先驗證公式、除錯程式碼或逐步推演多步驟邏輯。
-   **遮掩工具延遲**：若長時間執行的函式會讓聆聽者陷入尷尬沉默的語音體驗。

### 主要差異摘要 {#key-differences}

下表彙整了兩種 `gemini-live-1` 模式之間的技術差異：


| 功能 | 快速預設模式（`MINIMAL` 或省略） | 更深層的思考模式（`LOW`、`MEDIUM`、`HIGH`） |
| --- | --- | --- |
| **主要使用案例** | 低延遲語音代理、直接指令、快速工具 | 多步驟問題解決、複雜規劃、多工具工作流程 |
| **模型端點** | `gemini-live-1` | `gemini-live-1` |
| **推理架構** | 省略 `thinking_level` 或設為 `MINIMAL` | 將 `thinking_level` 設為 `LOW`、`MEDIUM` 或 `HIGH`（`gemini-live-1` 會拒絕 `thinking_budget` 與 `XHIGH`；`include_thoughts` 在 `gemini-live-1` 上會被接受但忽略，在 `gemini-4-live` 上則受支援） |
| **回合邊界** | `turnComplete: true` 結束回合並回到閒置狀態 | 在 `BidiGenerateContent`（`gemini-live-1` 與 `gemini-4-live`）上：每次口頭發言都會觸發 `turn_complete: true`；請追蹤 `server_content.interaction_status`（`IN_PROGRESS` 與 `IDLE`）以確認完整回合完成。在 Live Interactions 上：請追蹤 `interaction.status_update`（`"in_progress"` 與 `"idle"`） |
| **對話填充語** | 模型直接回應，不會因背景推理而延遲 | 模型在處理期間串流中途對話填充語 |
| **工具執行** | 支援同步（`BLOCKING`）與非同步（`NON_BLOCKING`）工具，以及函式回應排程 | 要求使用非同步（`NON_BLOCKING`）工具宣告；不支援 `BLOCKING` 呼叫與函式回應排程 |


## 遷移與整合路徑 {#migration-paths}

請依照下列步驟，升級現有的語音應用程式，或在你的 `gemini-live-1` 工作階段中啟用思考功能。

### 從 Gemini 4 Live、3.8 Live 或 3.1 Flash Live 升級 {#upgrading-from-31}

對於使用 `gemini-4-live`、`gemini-3.8-live` 或 `gemini-3.1-flash-live-preview` 的現有語音應用程式，請將模型字串更新為 `gemini-live-1`，並省略 `thinking_level`（或設為 `MINIMAL`），以維持相同的快速回合生命週期：

```json
{
  "setup": {
    "model": "models/gemini-live-1"
  }
}
```

在預設的 `minimal` 模式下，`turnComplete` 的運作方式與 `gemini-4-live` 相同。切換前，請查看 [Gemini Live 1 的不同之處](/docs/models/gemini-live-1/#upgrade-bidi)。

### 採用思考功能 {#adopting-thinking}

若要在 `gemini-live-1` 上啟用背景推理（或從 `gemini-3.8-live-extended-thinking` 移轉），請更新三個整合點：

1.  **追蹤多段回合的完成狀態**：在思考工作階段中，模型會在推理的同時發出中途口頭更新。在 `BidiGenerateContent`（`gemini-live-1`、`gemini-4-live` 與 `gemini-3.8-live-extended-thinking`）上，每次口頭發言都會發出 `server_content.turn_complete: true`，並同時提供 `server_content.interaction_status`（`IN_PROGRESS` 與 `IDLE`）。請等待 `IDLE`，再將完整的多步驟回合視為完成。在 Live Interactions API 上，則請檢查 `interaction.status_update` 是否為 `"idle"`。


=== "Python"

      ```python
      if message.server_content and message.server_content.interaction_status:
          status = str(message.server_content.interaction_status)
          if status.endswith("IDLE"):
              # Full multi-step turn is complete and idle
              set_ui_state("listening")
          elif status.endswith("IN_PROGRESS"):
              # Intermediate spoken filler ended; background reasoning continues
              set_ui_state("thinking")
      ```

=== "JavaScript"

      ```javascript
      const status = message.serverContent?.interactionStatus;
      if (status === 'IDLE') {
        // Full multi-step turn is complete and idle
        setUiState('listening');
      } else if (status === 'IN_PROGRESS') {
        // Intermediate spoken filler ended; background reasoning continues
        setUiState('thinking');
      }
      ```


1. **宣告非阻斷函式**：在所有函式宣告上設定 `"behavior": "NON_BLOCKING"`。更深層的思考層級會在串流口頭更新的同時非同步執行工具；同步 `BLOCKING` 工具與函式回應排程（`SILENT`、`WHEN_IDLE`、`INTERRUPT`）會回傳錯誤。


=== "Python"

      ```python
      search_flights = types.FunctionDeclaration(
          name="search_flights",
          description="Searches for available flights.",
          behavior="NON_BLOCKING",
          parameters={
              "type": "OBJECT",
              "properties": {
                  "destination": {"type": "STRING"},
              },
              "required": ["destination"],
          },
      )
      ```

=== "JavaScript"

      ```javascript
      const searchFlights = {
        name: 'search_flights',
        description: 'Searches for available flights.',
        behavior: 'NON_BLOCKING',
        parameters: {
          type: 'OBJECT',
          properties: {
            destination: { type: 'STRING' },
          },
          required: ['destination'],
        },
      };
      ```


1. **設定推理深度**：在工作階段設定中設定 `thinking_config`，以調整推理層級（`LOW`、`MEDIUM` 或 `HIGH`）。省略 `thinking_level` 或設為 `MINIMAL`，即可維持快速預設模式。


=== "Python"

      ```python
      config = types.LiveConnectConfig(
          response_modalities=["AUDIO"],
          thinking_config=types.ThinkingConfig(
              thinking_level="low",
          ),
          tools=[types.Tool(function_declarations=[search_flights])],
      )
      ```

=== "JavaScript"

      ```javascript
      const config = {
        responseModalities: [Modality.AUDIO],
        thinkingConfig: {
          thinkingLevel: 'low',
        },
        tools: [{ functionDeclarations: [searchFlights] }],
      };
      ```


## 通訊協定並排比較 {#protocol-comparison}

本節比較 Live API 工作階段各階段所交換的 WebSocket 訊息。

### 步驟 1：工作階段設定 {#step-1-setup}

兩個模型連線至相同的 WebSocket 端點：

```text
wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=$API_KEY
```

-   **相同**：WebSocket URL、API 金鑰驗證與模型字串（`models/gemini-live-1`）。
-   **思考設定**：新增 `thinkingConfig` 並將 `thinkingLevel` 設為 `LOW`、`MEDIUM` 或 `HIGH`，即可啟用背景推理。
-   **工具行為**：更深層的思考層級要求函式宣告上帶有 `"behavior": "NON_BLOCKING"`。


=== "快速預設模式"

      ```json
      {
        "setup": {
          "model": "models/gemini-live-1",
          "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
              "voiceConfig": {
                "prebuiltVoiceConfig": {
                  "voiceName": "Puck"
                }
              }
            }
          }
        }
      }
      ```

=== "更深層的思考模式"

      ```json
      {
        "setup": {
          "model": "models/gemini-live-1",
          "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
              "voiceConfig": {
                "prebuiltVoiceConfig": {
                  "voiceName": "Puck"
                }
              }
            },
            "thinkingConfig": {
              "thinkingLevel": "LOW"
            }
          },
          "tools": [{
            "functionDeclarations": [{
              "name": "searchFlights",
              "description": "Searches for flights between cities.",
              "behavior": "NON_BLOCKING",
              "parameters": {
                "type": "OBJECT",
                "properties": {
                  "destination": { "type": "STRING" }
                },
                "required": ["destination"]
              }
            }]
          }]
        }
      }
      ```


兩個模型在連線時都會收到相同的伺服器確認：

```json
{
  "setupComplete": {}
}
```

### 步驟 2：使用者音訊輸入 {#step-2-user-input}

兩個模型的音訊串流方式相同。即時 16kHz 原始 PCM 音訊區塊會使用 `realtimeInput` 串流：

```json
{
  "realtimeInput": {
    "audio": {
      "data": "UklGRiQAAABXQVZF...",
      "mimeType": "audio/pcm;rate=16000"
    }
  }
}
```

### 步驟 3：模型回應與狀態生命週期 {#step-3-model-response}

兩個模型都會在 `serverContent.modelTurn` 中串流 24kHz PCM 音訊區塊。不過，生命週期的管理方式有所不同：

#### 快速預設模式回應流程

1.  伺服器串流該回合的音訊區塊。
2.  伺服器傳送 `turnComplete: true`，表示模型已說完，工作階段處於閒置狀態。

```json
// 1. Audio stream chunks
{
  "serverContent": {
    "modelTurn": {
      "parts": [
        {
          "inlineData": {
            "mimeType": "audio/pcm;rate=24000",
            "data": "..."
          }
        }
      ]
    }
  }
}

// 2. Turn completion -> Signals client to switch UI to Idle/Listening
{
  "serverContent": {
    "turnComplete": true
  }
}
```

#### 更深層的思考模式回應流程

在 `BidiGenerateContent`（`gemini-live-1`、`gemini-4-live` 與 `gemini-3.8-live-extended-thinking`）上，每次 Talker 口頭發言都以 `turnComplete: true` 結束，並附帶 `interactionStatus`（背景推理或工具工作持續進行時為 `"IN_PROGRESS"`，整個多步驟回合完成後為 `"IDLE"`）：

1.  **口頭填充語**：模型發出中途語音（例如 *「正在查詢飛往西雅圖的航班……」*），接著在背景推理持續進行時傳送 `turnComplete: true` 與 `interactionStatus: "IN_PROGRESS"`。
2.  **非同步工具呼叫**：伺服器發出工具呼叫，同時多步驟回合維持進行中狀態，並等待工具回應。
3.  **工具回應**：用戶端執行該函式並回傳輸出。
4.  **最終回應**：伺服器送出完整答案，接著在回合閒置時傳送 `turnComplete: true` 與 `interactionStatus: "IDLE"`。

```json
// 1. Spoken verbal filler while background reasoning proceeds
{
  "serverContent": {
    "modelTurn": {
      "parts": [
        {
          "inlineData": {
            "mimeType": "audio/pcm;rate=24000",
            "data": "..."
          }
        }
      ]
    },
    "turnComplete": true,
    "interactionStatus": "IN_PROGRESS"
  }
}

// 2. Asynchronous tool call emitted while the turn remains active
{
  "toolCall": {
    "functionCalls": [
      {
        "id": "call_123",
        "name": "searchFlights",
        "args": {
          "destination": "Seattle"
        }
      }
    ]
  }
}

// 3. Client executes function and returns result
{
  "toolResponse": {
    "functionResponses": [
      {
        "response": {
          "output": {
            "flight": "DL 145",
            "price": "$145"
          }
        },
        "id": "call_123"
      }
    ]
  }
}

// 4. Final spoken answer delivered -> interactionStatus switches to IDLE
{
  "serverContent": {
    "modelTurn": {
      "parts": [
        {
          "inlineData": {
            "mimeType": "audio/pcm;rate=24000",
            "data": "..."
          }
        }
      ]
    },
    "turnComplete": true,
    "interactionStatus": "IDLE"
  }
}
```


## SDK 實作範例 {#sdk-examples}

下列範例示範如何使用 Google GenAI SDK，在 `BidiGenerateContent` 上為 `gemini-live-1` 設定思考功能，並以 `server_content.interaction_status`（`IN_PROGRESS` 與 `IDLE`）追蹤多段回合的完成狀態。（在 [Live Interactions API](/docs/live-api/live-interactions/) 上，則請檢查 `interaction.status_update`。）


=== "Python"

      ```python
      import asyncio
      from google import genai
      from google.genai import types

      client = genai.Client(http_options={"api_version": "v1beta"})
      model = "gemini-live-1"

      # Define non-blocking function declaration
      search_flights = types.FunctionDeclaration(
          name="search_flights",
          description="Searches for available flights to a destination.",
          behavior="NON_BLOCKING",
          parameters={
              "type": "OBJECT",
              "properties": {
                  "destination": {"type": "STRING"}
              },
              "required": ["destination"]
          }
      )

      config = types.LiveConnectConfig(
          response_modalities=["AUDIO"],
          thinking_config=types.ThinkingConfig(
              thinking_level="LOW"
          ),
          tools=[types.Tool(function_declarations=[search_flights])]
      )

      async def main():
          async with client.aio.live.connect(model=model, config=config) as session:
              print("Session connected with Thinking")

              async for message in session.receive():
                  # Handle audio output parts
                  if message.server_content and message.server_content.model_turn:
                      for part in message.server_content.model_turn.parts:
                          if part.inline_data:
                              # Process 24kHz audio chunk
                              pass

                  # Handle asynchronous tool call
                  if message.tool_call:
                      for call in message.tool_call.function_calls:
                          print(f"Executing tool: {call.name}")
                          # Simulate function execution
                          response = types.FunctionResponse(
                              id=call.id,
                              name=call.name,
                              response={"result": "Flight DL 145 ($145)"}
                          )
                          await session.send_tool_response(
                              function_responses=[response]
                          )

                  # Track full multi-step turn completion via interaction_status
                  # (turn_complete fires on each spoken Talker utterance).
                  if message.server_content and message.server_content.interaction_status:
                      status = str(message.server_content.interaction_status)
                      if status.endswith("IDLE"):
                          print("Session is idle and ready for user input.")
                      elif status.endswith("IN_PROGRESS"):
                          print("Spoken segment ended; background reasoning continues.")

      if __name__ == "__main__":
          asyncio.run(main())
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI, Modality } from '@google/genai';

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
      const model = 'gemini-live-1';

      const searchFlights = {
        name: 'search_flights',
        description: 'Searches for available flights to a destination.',
        behavior: 'NON_BLOCKING',
        parameters: {
          type: 'OBJECT',
          properties: {
            destination: { type: 'STRING' }
          },
          required: ['destination']
        }
      };

      const config = {
        responseModalities: [Modality.AUDIO],
        thinkingConfig: {
          thinkingLevel: 'LOW'
        },
        tools: [{ functionDeclarations: [searchFlights] }]
      };

      async function main() {
        const session = await ai.live.connect({
          model: model,
          config: config,
          callbacks: {
            onopen: () => console.log('Session connected'),
            onmessage: (message) => {
              if (message.toolCall) {
                for (const call of message.toolCall.functionCalls) {
                  console.log(`Executing tool: ${call.name}`);
                  session.sendToolResponse({
                    functionResponses: [{
                      id: call.id,
                      name: call.name,
                      response: { result: 'Flight DL 145 ($145)' }
                    }]
                  });
                }
              }

              // Track full multi-step turn completion via interactionStatus
              // (turnComplete fires on each spoken Talker utterance).
              const status = message.serverContent?.interactionStatus;
              if (status === 'IDLE') {
                console.log('Session is idle and waiting for input.');
              } else if (status === 'IN_PROGRESS') {
                console.log('Spoken segment ended; background reasoning continues.');
              }
            }
          }
        });
      }

      main();
      ```


## 後續步驟 {#whats-next}

-   閱讀 [Gemini Live 1](/docs/models/gemini-live-1/) 與 [Gemini Live Duplex 1](/docs/models/gemini-live-duplex-1/) 模型頁面。
-   查看[模型比較](/docs/live-api/capabilities/#model-comparison)表，了解所有 Live API 模型的詳細功能比較。
-   在 [Live API 工具使用](/docs/live-api/tools/)指南中進一步了解函式呼叫。
-   檢閱[工作階段管理](/docs/live-api/session-management/)，了解如何處理工作階段恢復與上下文生命週期。
