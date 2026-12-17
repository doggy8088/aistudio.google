# 使用 Live API 管理工作階段

在 Live API 中，工作階段指的是一條持續性的連線，輸入與輸出會在同一條連線上不斷串流（進一步了解[其運作方式](/docs/live-api/)）。這種獨特的工作階段設計帶來了低延遲，並支援多項獨有功能，但同時也伴隨一些挑戰，例如工作階段的時間上限與提前終止。本指南說明如何克服使用 Live API 時可能遇到的工作階段管理挑戰。


!!! note " "

      下列 `contextWindowCompression`、`sessionResumption`、`GoAway` 與用戶端閒置逾時控制項，僅適用於 `BidiGenerateContent` 工作階段。Live Interactions API 工作階段（`gemini-live-1` 與 `gemini-live-duplex-1`）必須使用 `"store": false`，以 `interaction.requires_reconnection` 表示維護排空訊號，作用中時會在記憶體中保留狀態最長 24 小時（`gemini-live-1` 的分離狀態最長保留 1 小時；閒置或分離的 `gemini-live-duplex-1` 工作階段會在 60 秒 `session_idle_timeout` 後終止）；詳情請參閱[處理伺服器重新連線](/docs/live-api/live-interactions/#reconnection)與 [Gemini Live Duplex 1 的直接 WebSocket 需求](/docs/live-api/duplex/#websocket-keepalive)。


## 工作階段存續時間 {#maximum-session-duration}

在 `BidiGenerateContent` 上，未啟用壓縮時，一般僅音訊的工作階段（例如 `gemini-live-1` 與 `gemini-4-live`）上限為 15 分鐘，音訊加視訊的工作階段上限為 2 分鐘。超過這些上限，工作階段（連同連線）將被終止；不過，你可以透過[上下文視窗壓縮](/docs/live-api/session-management/#context-window-compression)，將工作階段延長至不限時間。

單一 WebSocket 連線的存續時間同樣有限：在 `gemini-live-1` 與 `gemini-4-live` 上約為 60 分鐘（`GoAway` 約在 57 分鐘時送達），在較早的對話式 Live 模型上約為 10 分鐘。連線終止時，工作階段也會隨之結束。此時，你可以透過[工作階段恢復](/docs/live-api/session-management/#session-resumption)，讓單一工作階段跨越多條連線持續運作。你也會在連線結束前收到一則 [GoAway 訊息](/docs/live-api/session-management/#goaway-message)，以便採取後續行動。


!!! note " "

      **Gemini 4 Live Translate（`gemini-4-live-translate`）**：Live Translate
      工作階段支援最長 **60 分鐘**的連續串流，伺服器端會在工作階段期間透明地
      重新整理連線，無需手動設定 `sessionResumption` 與
      `contextWindowCompression`。在達到 60 分鐘上限前（或伺服器維護期間），
      伺服器會傳送附有 `timeLeft`（通常約 50 秒）的
      [`GoAway`](/docs/live-api/session-management/#goaway-message) 訊息，讓你能
      乾淨地開啟新工作階段。請參閱
      [即時翻譯工作階段生命週期](/docs/live-api/live-translate/#session-lifecycle)。


## 用戶端閒置逾時 {#inactivity-timeout}

`BidiGenerateContent` Live API 工作階段會強制執行 **120 秒**用戶端閒置逾時。若伺服器在 120 秒內未收到設定完成後的用戶端訊息（或用戶端輸入後進行中的模型回合輸出），會自動關閉工作階段：

*   **關閉代碼與狀態**：伺服器會以關閉代碼 **`1008`**（`POLICY_VIOLATION`，原因為 `"Session closed due to client inactivity."`）終止 WebSocket，並在 API 記錄與伺服器錯誤中記為 HTTP **`409 ABORTED`**。
*   **沒有 `GoAway` 訊息**：與時長上限或維護造成的斷線不同，閒置逾時會立即關閉，不會事先傳送 `GoAway` 訊息。
*   **WebSocket Ping/Pong 不會重設計時器**：協定層級的 WebSocket Ping/Pong 控制訊框不算工作階段活動，無法讓閒置工作階段保持存活。
*   **設定完成後立即開始**：開啟工作階段後若未傳送任何設定完成後的輸入（`realtimeInput` 或 `clientContent`），會在 120 秒後逾時。不要預熱閒置連線池，也不要在使用者媒體權限（例如麥克風存取）授予前開啟工作階段。
*   **暫停與靜音指引**：傳送 `audio_stream_end=True`（`audioStreamEnd: true`）表示語音結束，但之後若讓工作階段閒置超過逾時區間，仍會觸發 `1008` 關閉。長時間暫停或靜音時，請乾淨地關閉工作階段（`session.close()`／`websocket.close(1000)`），待輸入恢復時再重新連線；若必須保持連線開啟，則串流 16kHz PCM 靜音區塊（以標準音訊輸入 token 費率計費）。
*   **用戶端斷線時關閉上游工作階段**：在伺服器代理的設定中，下游用戶端 WebSocket 一關閉，就務必立即關閉上游的 Gemini Live 工作階段，避免閒置工作階段一直留到閒置逾時。

## 上下文視窗壓縮 {#context-window-compression}

若要延長工作階段並避免連線突然終止，可以在工作階段設定中設定 [contextWindowCompression](/api-reference/live/#BidiGenerateContentSetup) 欄位，啟用上下文視窗壓縮。

在 [ContextWindowCompressionConfig](/api-reference/live/#ContextWindowCompressionConfig) 中，你可以設定[滑動視窗機制](/api-reference/live/#ContextWindowCompressionConfig)，以及觸發壓縮的[token 數量](/api-reference/live/#ContextWindowCompressionConfig)。


=== "Python"

      ```python
      from google.genai import types

      config = types.LiveConnectConfig(
          response_modalities=["AUDIO"],
          context_window_compression=(
              # Configures compression with default parameters.
              types.ContextWindowCompressionConfig(
                  sliding_window=types.SlidingWindow(),
              )
          ),
      )
      ```

=== "JavaScript"

      ```javascript
      const config = {
        responseModalities: [Modality.AUDIO],
        contextWindowCompression: { slidingWindow: {} }
      };
      ```


## 工作階段恢復 {#session-resumption}

在 `BidiGenerateContent` 上，為了避免伺服器定期重設 WebSocket 連線時工作階段被終止，請在[設定組態](/api-reference/live/#BidiGenerateContentSetup)中設定 [sessionResumption](/api-reference/live/#BidiGenerateContentSetup) 欄位。（在 `gemini-live-1` 上，`session_resumption.transparent = true` 不受支援，會遭到拒絕。）

傳入這項設定後，伺服器會傳送 [SessionResumptionUpdate](/api-reference/live/#SessionResumptionUpdate) 訊息；你可以將最後一個恢復 token 傳入後續連線的 [`SessionResumptionConfig.handle`](/api-reference/live/#SessionResumptionConfig)，藉此恢復工作階段。

在 `BidiGenerateContent` 上，`gemini-4-live` 與較早模型的恢復 handle token，在最後一個工作階段終止後 2 小時內有效。在 `gemini-live-1` 上，底層的記憶體內工作階段狀態在作用中時最長可保留 24 小時（自建立起算），但若沒有已連線的用戶端，**1 小時**後就會遭到逐出（且無法在主機工作重啟後保留），因此已斷線的 `gemini-live-1` 工作階段超過 1 小時便無法恢復。


=== "Python"

      ```python
      import asyncio
      from google import genai
      from google.genai import types

      client = genai.Client(http_options={"api_version": "v1beta"})
      model = "gemini-live-1"

      async def main():
          print(f"Connecting to the service with handle {previous_session_handle}...")
          async with client.aio.live.connect(
              model=model,
              config=types.LiveConnectConfig(
                  response_modalities=["AUDIO"],
                  session_resumption=types.SessionResumptionConfig(
                      # The handle of the session to resume is passed here,
                      # or else None to start a new session.
                      handle=previous_session_handle
                  ),
              ),
          ) as session:
              while True:
                  await session.send_client_content(
                      turns=types.Content(
                          role="user", parts=[types.Part(text="Hello world!")]
                      )
                  )
                  async for message in session.receive():
                      # Periodically, the server will send update messages that may
                      # contain a handle for the current state of the session.
                      if message.session_resumption_update:
                          update = message.session_resumption_update
                          if update.resumable and update.new_handle:
                              # The handle should be retained and linked to the session.
                              return update.new_handle

                      # For the purposes of this example, placeholder input is continually fed
                      # to the model. In non-sample code, the model inputs would come from
                      # the user.
                      if message.server_content and message.server_content.turn_complete:
                          break

      if __name__ == "__main__":
          asyncio.run(main())
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI, Modality } from '@google/genai';

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
      const model = 'gemini-live-1';

      async function live() {
        const responseQueue = [];

        async function waitMessage() {
          let done = false;
          let message = undefined;
          while (!done) {
            message = responseQueue.shift();
            if (message) {
              done = true;
            } else {
              await new Promise((resolve) => setTimeout(resolve, 100));
            }
          }
          return message;
        }

        async function handleTurn() {
          const turns = [];
          let done = false;
          while (!done) {
            const message = await waitMessage();
            turns.push(message);
            if (message.serverContent && message.serverContent.turnComplete) {
              done = true;
            }
          }
          return turns;
        }

      console.debug('Connecting to the service with handle %s...', previousSessionHandle)
      const session = await ai.live.connect({
        model: model,
        callbacks: {
          onopen: function () {
            console.debug('Opened');
          },
          onmessage: function (message) {
            responseQueue.push(message);
          },
          onerror: function (e) {
            console.debug('Error:', e.message);
          },
          onclose: function (e) {
            console.debug('Close:', e.reason);
          },
        },
        config: {
          responseModalities: [Modality.AUDIO],
          sessionResumption: { handle: previousSessionHandle }
          // The handle of the session to resume is passed here, or else null to start a new session.
        }
      });

      const inputTurns = 'Hello how are you?';
      session.sendClientContent({ turns: inputTurns });

      const turns = await handleTurn();
      for (const turn of turns) {
        if (turn.sessionResumptionUpdate) {
          if (turn.sessionResumptionUpdate.resumable && turn.sessionResumptionUpdate.newHandle) {
            let newHandle = turn.sessionResumptionUpdate.newHandle
            // ...Store newHandle and start new session with this handle here
          }
        }
      }

        session.close();
      }

      async function main() {
        await live().catch((e) => console.error('got error', e));
      }

      await main();
      ```


## 在工作階段中斷前接收訊息 {#goaway-message}

伺服器會在計畫性斷線（例如即將達到工作階段時長上限或伺服器維護）前，傳送一則 [GoAway](/api-reference/live/#GoAway) 訊息。這則訊息包含 [`timeLeft`](/api-reference/live/#GoAway)，指出剩餘時間，讓你能在連線終止前妥善收尾或開啟新工作階段。請注意，[用戶端 120 秒閒置逾時](/docs/live-api/session-management/#inactivity-timeout)會以 WebSocket `1008`（`409 ABORTED`）立即關閉，且**不會**傳送 `GoAway` 訊息。


=== "Python"

      ```python
      while True:
          async for response in session.receive():
              if response.go_away is not None:
                  # The connection will soon be terminated; reconnect before time_left expires
                  print(response.go_away.time_left)
      ```

=== "JavaScript"

      ```javascript
      const turns = await handleTurn();

      for (const turn of turns) {
        if (turn.goAway) {
          console.debug('Time left: %s\n', turn.goAway.timeLeft);
        }
      }
      ```


## 在生成完成時接收訊息 {#generation-complete-message}

伺服器會傳送一則 [generationComplete](/api-reference/live/#BidiGenerateContentServerContent) 訊息，表示模型已完成回應的生成。


=== "Python"

      ```python
      async for response in session.receive():
          if response.server_content.generation_complete is True:
              # The generation is complete
      ```

=== "JavaScript"

      ```javascript
      const turns = await handleTurn();

      for (const turn of turns) {
        if (turn.serverContent && turn.serverContent.generationComplete) {
          // The generation is complete
        }
      }
      ```


## 工作階段中更新指令與工具 {#context-updates}

使用 [`gemini-live-1`](/docs/models/gemini-live-1/) 與 [`gemini-4-live`](/docs/models/gemini-4-live/)，你可以在工作階段開啟期間更新 `system_instruction` 或更換使用中的 `tools`，無需重新連線。只有你提供的欄位會更新，而且更新會依照你其他訊息的順序依序執行。（在 Live Interactions API 上，請於以 API 金鑰驗證的 `gemini-live-1` 工作階段傳送 [`interaction.update`](/docs/live-api/live-interactions/#interaction-update)。）

*   **更新系統指令（`system_instruction`）：**覆寫工作階段設定中的初始 `system_instruction`。
*   **更換或清除工具（`tools`）：**更換使用中的工具宣告。傳入空清單（Python 為 `[]`，JavaScript 與 WebSockets 為 `{ tools: [] }`）即可清除所有工具。在 `gemini-live-1` 上，若 `thinking_level` 設為 `low`、`medium` 或 `high`，且你打算在工作階段中途新增或更換自訂工具，請在初始工作階段設定時至少宣告一個自訂函式（以零個自訂工具啟動的工作階段，在 `low`／`medium`／`high` 思考等級下會忽略之後新增的自訂函式；`minimal` 或省略思考設定時，則支援從無工具狀態新增工具）。


!!! note " "

      `system_instruction` 與 `tools` 屬於模型前言的一部分，因此請只在必要時更新。若要在不修改前言或觸發輪次的情況下附加背景上下文，請呼叫 `send_client_content` 並傳入 `turn_complete=False`。


=== "Python"

      ```python
      # Update system instructions
      await session.send_context_update(
          system_instruction="You are a concise VIP concierge."
      )

      # Replace active tools (pass tools=[] to clear all tools)
      await session.send_context_update(tools=[booking_tools])
      ```

=== "JavaScript"

      ```javascript
      // Update system instructions
      session.sendContextUpdate({
        systemInstruction: 'You are a concise VIP concierge.',
      });

      // Replace active tools (pass { tools: [] } to clear all tools)
      session.sendContextUpdate({
        tools: { tools: [bookingTools] },
      });
      ```

=== "WebSockets"

      ```json
      {
        "contextUpdate": {
          "systemInstruction": {
            "parts": [
              {
                "text": "You are a concise VIP concierge."
              }
            ]
          },
          "tools": {
            "tools": [
              {
                "functionDeclarations": [
                  {
                    "name": "confirm_booking",
                    "description": "Confirms the customer reservation time."
                  }
                ]
              }
            ]
          }
        }
      }
      ```


## 後續步驟 {#whats-next}

在完整的[功能](/docs/live-api/)指南、[工具使用](/docs/live-api/tools/)頁面或 [Live API 食譜](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_LiveAPI.ipynb)中，探索更多使用 Live API 的方式。
