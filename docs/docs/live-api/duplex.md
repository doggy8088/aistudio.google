# 使用 Gemini Live Duplex 1 進行全雙工音訊與影片

Gemini Live Duplex 1（`gemini-live-duplex-1`）是發佈於 `v1beta` 的全雙工影音模型，能同時聆聽、觀看、思考與說話。它不必等到安靜才輪流發言，而是將持續傳入的音訊與每秒 1 格（FPS）的即時影片，放在與自身語音輸出相同的時間軸上處理。


!!! note " "

    `gemini-live-duplex-1` 透過 [Live Interactions API](/docs/live-api/live-interactions/)（`v1beta`）運作，Free 與 Paid 層級皆可使用。請勿將它用於常時開啟的應用程式：它會持續聆聽，可能擷取麥克風或攝影機附近人們的語音與影像，而不只是你的使用者。當音訊與影片正在擷取時，請告知終端使用者，並取得法律要求的任何同意。完整限制請見[目前的限制](/docs/live-api/duplex/#limitations)。


[在 AI Studio 試用 Duplex 1](https://aistudio.google.com/live?model=gemini-live-duplex-1) [複製 WebRTC 入門專案](https://github.com/google-gemini/gemini-live-api-examples)

## 全雙工運作方式：夥伴而非助理 {#how-it-works}

輪流式語音代理的運作方式就像無線電對講機：使用者說完後，自動語音活動偵測等待安靜，模型再產生一輪回覆。這種循環很適合結構化的客戶支援、預約與電話通話，但在快速腦力激盪、即時辯論或免手持視覺指導時，卻顯得不自然。

Gemini Live Duplex 1 取消了僵化的輪次邊界。它讀取持續的 200 ms 音訊影格串流與 1 FPS 攝影機或螢幕影格，同時在同一時間軸上產生持續的 24 kHz 語音音訊。背景的 Gemini 推理模型平行運作，執行工具呼叫與 Google Search，不會造成冷場。

**何時使用 Duplex 1，何時使用 Gemini Live 1**：當自然的對話流、重疊的對話與持續的即時視覺是核心體驗時（腦力激盪、即時評論、螢幕協作、免手持視覺指導或互動夥伴），請使用 `gemini-live-duplex-1`。若語音代理需要嚴格的多步驟工具確定性、腳本化的電話工作流程、70 種以上語言或第三方媒體 SDK，請使用 [Gemini Live 1](/docs/models/gemini-live-1/)。

![](https://www.gstatic.com/cloud-cms/b7ec281dd5018e919cb8da7abb63c99e.svg)

這個共享時間軸帶來五種對話行為：

*   使用者附和而不打斷：模型說明某件事時，你說「嗯」、「嗯哼」或「懂了」，它會繼續說下去，而不是中斷回覆。
*   順暢插話：直接提出真正的修正或轉向，模型會在句子中途讓步並立即調整。
*   主動聆聽與主動插話：模型可以適時給予簡短提示或標示重要事項，不必等到長時間停頓。
*   背景語音克制：旁邊的對話與環境閒聊較不容易觸發錯誤回應。
*   說話時持續視覺：攝影機與螢幕影格在整通通話中以 1 FPS 串流，讓視覺上下文在對話期間保持最新。

## 快速入門：建置全雙工 WebRTC 應用程式 {#quickstart}

WebRTC 是 `gemini-live-duplex-1` 建議使用的傳輸方式。瀏覽器透過 RTP 串流麥克風音訊與選用的攝影機或螢幕影片，具備自適應抖動緩衝、內建聲學回音消除（AEC）以實現乾淨的插話，以及自動持續靜音影格，因此你不需要撰寫手動的 WebSocket 靜音 keepalive 迴圈。

為你的後端與用戶端執行環境安裝最新版 Google GenAI SDK（公開的型別化 Live Interactions 結構描述與匯出需要 `google-genai >= 3.11.0` 或 `@google/genai >= 3.11.0`）：

=== "Python"

      ```bash
      pip install -U google-genai
      ```

=== "JavaScript"

      ```bash
      npm install @google/genai
      ```

首先，在你的後端建立即時互動，並鑄造一個互動範圍的 `auth_token`：

=== "Python"

      ```python
      from google import genai

      server_client = genai.Client(http_options={"api_version": "v1beta"})


      def create_duplex_session() -> dict[str, str]:
        interaction = server_client.interactions.create(
            model="gemini-live-duplex-1",
            store=False,
            system_instruction=(
                "You are a sharp, collaborative brainstorming partner. "
                "Keep replies short, natural, and conversational."
            ),
            tools=[{"type": "google_search"}],
            generation_config={
                "thinking_level": "medium",
                "speech_config": [{"voice": "Fola", "language": "en-US"}],
            },
            api_version="v1beta",
        )

        token = server_client.interactions.auth_tokens.create(
            interaction.id,
            api_version="v1beta",
        )

        # Return only { interactionId, authToken } to the browser.
        return {"interactionId": interaction.id, "authToken": token.auth_token}
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const serverAi = new GoogleGenAI({
        apiKey: process.env.GEMINI_API_KEY,
        apiVersion: "v1beta",
      });

      export async function createDuplexSession() {
        const interaction = await serverAi.interactions.create({
          model: "gemini-live-duplex-1",
          store: false,
          system_instruction:
            "You are a sharp, collaborative brainstorming partner. " +
            "Keep replies short, natural, and conversational.",
          tools: [{ type: "google_search" }],
          generation_config: {
            thinking_level: "medium",
            speech_config: [{ voice: "Fola", language: "en-US" }],
          },
          api_version: "v1beta",
        });

        const { auth_token } = await serverAi.interactions.authTokens.create(
          interaction.id,
          { api_version: "v1beta" },
        );

        // Return only { interactionId, authToken } to the browser.
        return { interactionId: interaction.id, authToken: auth_token };
      }
      ```

接著，擷取使用者的麥克風（與選用的攝影機），附加 `<audio autoplay>` 元素，並使用 `InteractionWebRTCTransport` 連線：

```javascript
import { GoogleGenAI, InteractionWebRTCTransport } from "@google/genai";

export async function startDuplexCall(
  interactionId,
  authToken,
  audioElement,
  { enableCamera = false } = {},
) {
  const mediaStream = await navigator.mediaDevices.getUserMedia({
    audio: {
      echoCancellation: true,
      noiseSuppression: true,
      autoGainControl: true,
    },
    video: enableCamera ? { width: 640, height: 360, frameRate: 1 } : false,
  });

  const clientAi = new GoogleGenAI({ apiKey: authToken, apiVersion: "v1beta" });
  const session = await clientAi.interactions.connect(
    interactionId,
    {
      transport: new InteractionWebRTCTransport({ mediaStream, audioElement }),
      api_version: "v1beta",
    },
    { timeout_ms: 30_000 },
  );

  // Process overlapping transcripts and server events on the "events" DataChannel.
  (async () => {
    try {
      for await (const event of session.receive()) {
        if (event.event_type === "error") {
          console.error("Duplex session error:", event.error);
        }
      }
    } catch (err) {
      console.error("Duplex WebRTC receive loop ended with error:", err);
    }
  })();

  return {
    session,
    // Soft-mute keeps RTP silence flowing cleanly without renegotiating.
    setMuted: (muted) => session.transport.setAudioEnabled(!muted),
    stop: async () => {
      try {
        await session.complete();
      } finally {
        for (const track of mediaStream.getTracks()) track.stop();
      }
    },
  };
}
```


!!! note " "

    **音訊與用戶端韌性提示**：

    *   **啟用 AEC 或使用耳機**：在開放式麥克風喇叭上若沒有聲學回音消除（AEC），模型的播放聲音可能滲入麥克風，並被轉錄為使用者語音。由於目前尚不支援可設定的 VAD 靈敏度，嚴重的環境噪音也可能觸發錯誤插話。
    *   **忽略無法辨識的 wire 事件**：工作階段可能發出資訊性的 `step.start`／`step.delta`／`step.stop` 事件，回顯用戶端影片影格或使用者輸入（或空的 WebRTC 包裝），並在 `interaction.status_update` 而非 `usage_update` 上回報累計用量。請安全地忽略無法辨識或非模型的 `step.*` 事件。
    *   **在長時間通話中處理 `interaction.requires_reconnection`**：串流區段會定期排空（最長 60 分鐘，在伺服器維護期間或長時間 WebSocket 工作階段中往往更早），並在乾淨的 `1000` 關閉之前發出 `interaction.requires_reconnection`。請依[重新連線指南](/docs/live-api/live-interactions/#reconnection)重新連線至同一個作用中的 `interaction.id`。


REST 信令、token 管理與完整的 wire 事件結構描述，請見 [Live Interactions API 指南](/docs/live-api/live-interactions/)。

## 處理重疊的逐字稿（Rolling Captions）{#rolling-captions}

傳統聊天 UI 假設嚴格交替的輪次：一個使用者泡泡，接著一個助理泡泡。在全雙工對話中，兩位說話者會重疊，使用者在句子中途附和，模型同時把話說完。若把每個逐字稿片段都渲染成新的聊天泡泡，畫面會被切割成難以閱讀的單字列。

改為以 `transcript_id` 與 `source`（`"user"` 或 `"model"`）為並行逐字稿串流建立索引，忽略 `interim` delta（或以較淺的預覽樣式渲染），並顯示 3 列的 Rolling Captions 視窗。當說話者 B 短暫插話時，說話者 A 會繼續附加到其作用中的列，除非同一說話者的靜音超過約 900 ms，或該列換行超過約 13 個字。

```javascript
const MAX_ROWS = 3;
const SILENCE_SPLIT_MS = 900;
const MAX_WORDS_PER_ROW = 13;

export function createRollingCaptions() {
  const openStreams = new Map(); // transcript_id -> { source, rowId }
  const lastUpdatedBySpeaker = new Map(); // source -> { rowId, timestamp }
  const rows = []; // [{ id, source, text }]
  let nextRowId = 1;

  function appendText(source, text, now = Date.now()) {
    const prev = lastUpdatedBySpeaker.get(source);
    const existingRow = prev && rows.find((r) => r.id === prev.rowId);
    const wordCount = existingRow
      ? existingRow.text.trim().split(/\s+/).filter(Boolean).length
      : 0;

    // Continue in place if the same speaker resumed quickly and row is short.
    if (
      existingRow &&
      now - prev.timestamp < SILENCE_SPLIT_MS &&
      wordCount < MAX_WORDS_PER_ROW
    ) {
      existingRow.text += text;
      lastUpdatedBySpeaker.set(source, { rowId: existingRow.id, timestamp: now });
      return existingRow.id;
    }

    const row = { id: nextRowId++, source, text: text.trimStart() };
    rows.push(row);
    while (rows.length > MAX_ROWS) rows.shift();
    lastUpdatedBySpeaker.set(source, { rowId: row.id, timestamp: now });
    return row.id;
  }

  return {
    handleEvent(event) {
      if (event.event_type === "output.transcript.start") {
        openStreams.set(event.transcript_id, {
          source: event.source ?? "model",
        });
      } else if (
        event.event_type === "output.transcript.delta" &&
        event.transcription_type !== "interim" &&
        event.text
      ) {
        const stream = openStreams.get(event.transcript_id);
        if (stream) appendText(stream.source, event.text);
      } else if (event.event_type === "output.transcript.stop") {
        openStreams.delete(event.transcript_id);
      }
      return rows.map((r) => ({ ...r }));
    },
  };
}
```

## 串流即時影片與非同步工具 {#video-and-tools}

### 持續的 1 FPS 影片 {#live-video}

將攝影機或螢幕影片軌附加到 `InteractionWebRTCTransport`，或使用 `input.video.append` 透過 DataChannel 或 WebSocket 以 1 FPS 傳送 JPEG 影格。攝影機畫面使用 640x360，螢幕分享則在最長邊使用最高 1280 px（720p，JPEG 品質 0.8），讓小型程式碼與 UI 文字保持可讀。螢幕分享優先使用 WebRTC 影片軌或 WebSocket：透過 WebRTC `"events"` DataChannel 時，超過 `pc.sctp.maxMessageSize` 的單一 JSON 承載（64 KiB 後備值，加上約 33% 的 base64 額外負擔，因此原始 JPEG 應保持在約 48 KiB 以下）會被拒絕。每個 `stream_id` 傳送速度快於 1 FPS 的影格會被靜默丟棄，不會產生錯誤事件。

=== "Python"

      ```python
      import base64

      # Send a single JPEG frame over WebSocket at 1 FPS.
      with open("frame.jpg", "rb") as f:
        jpeg_b64 = base64.b64encode(f.read()).decode("ascii")

      await session.send(
          {
              "event_type": "input.video.append",
              "mime_type": "image/jpeg",
              "data": jpeg_b64,
          }
      )
      ```

=== "JavaScript"

      ```javascript
      // Send a single JPEG frame over the WebRTC DataChannel or WebSocket at 1 FPS.
      await session.send({
        event_type: "input.video.append",
        mime_type: "image/jpeg",
        data: jpegBase64,
      });
      ```


!!! note " "

    影片停止與工作階段中途切換的行為：

    *   不要依賴靜默的視覺提示插話停止（例如靜默舉手來切斷語音）；請使用語音插話來打斷模型。
    *   若要透過 WebRTC 停止影片，請停止或移除影片軌，而不是呼叫 `setVideoEnabled(false)` 或設定 `track.enabled = false`。將軌靜音會繼續串流 1 FPS 的黑影格，導致影片關閉事件無法觸發，並持續以較高的音訊加影片時長費率計費。
    *   以僅音訊方式開始 WebRTC 通話（`enableCamera = false`）會建立一個 `recvonly` 影片收發器，且沒有重新協商 API。若要在不重新連線的情況下於通話中途開啟影片，請透過 `"events"` DataChannel 使用 `input.video.append` 以 1 FPS 串流 JPEG 影格。
    *   目前尚無明確的 `input.video.stop` 事件。影片影格停止傳入後，時長計費會在 1 秒後降回僅音訊，而模型可能需要約 8 秒的使用者語音／音訊才能辨識影片已關閉。


### 背景推理與非同步工具 {#async-tools}

建立互動時，宣告自訂函式或 `{"type": "google_search"}` 於 `tools` 中。內建的背景推理模型會非同步呼叫工具，同時語音模型持續說話。

使用 `generation_config.thinking_level` 設定推理深度：

*   `"low"`：工具與搜尋往返最快。
*   `"medium"`：省略時的預設值。速度與深度兼顧。
*   `"high"`：在回傳結果前進行更深入的多步驟規劃。
*   `"minimal"`：`gemini-live-duplex-1` 不支援。傳入 `"minimal"` 會回傳 `INVALID_ARGUMENT`。


!!! note " "

    **工具呼叫注意事項**：讓用戶端工具保持快速（<15-20 s），工具結構描述保持簡潔。緩慢的工具可能導致重複的填充語音，或在 `function_result` 傳入前過早宣稱結果；宣告的工具偶爾可能延遲或被跳過。請一律以實際的 `function_call` 事件核對狀態變更，而不是語音確認。當使用者插話時，作用中的工具會持續執行，且沒有伺服器端的工具取消事件（若使用者取消，請在用戶端把關過時的 `function_result` 承載）。


完整的 `function_call` 與 `function_result` 程式碼範例，請見[非同步函式呼叫與 Google Search](/docs/live-api/live-interactions/#tools)。

## 直接 WebSocket 需求 {#websocket-keepalive}

只要可能，請為 `gemini-live-duplex-1` 使用 WebRTC。若你從 Python 或 Node.js 後端直接透過 WebSocket 連線，必須遵守三條規則。

1.  持續的全零 PCM keepalive：`gemini-live-duplex-1` 在不間斷的 16 kHz 音訊串流上推進（不支援原生的 8 kHz 與 mu-law 電話音訊；若要橋接電話，請升取樣至 16 kHz PCM）。執行一個背景傳送工作，未靜音時提供麥克風音訊，在停頓、靜音與工具執行期間，每 100 ms 至 500 ms 提供全零（`0x00`）的 16 kHz、16 位元單聲道 PCM 區塊（例如每 100 ms 3,200 個零位元組）；停止 `input.audio.append` 或傳送 `input.audio.stop` 會使全雙工推論停滯，並觸發 60 秒的 `session_idle_timeout`，終止工作階段。
2.  淺的用戶端播放緩衝（約 250 ms）與回音消除：`gemini-live-duplex-1` 以快於即時的速度串流持續的 24 kHz 音訊（領先約 2-3 s），且刻意不發出 `output.interrupted` 事件。深的用戶端音訊緩衝會在插話後造成數秒的播放延遲；請將輸出佇列保持在約 250 ms 附近，不要在用戶端 VAD 上硬切播放（這會造成突兀、機械式的截斷，而非模型自然的讓步）。在免持或開放式麥克風裝置上，請啟用硬體或作業系統的聲學回音消除（AEC）或使用耳機；沒有 AEC 時，模型自身播放的聲音可能滲入麥克風，並被轉錄為使用者語音。優先使用 WebRTC（搭配 `echoCancellation: true`）以實現乾淨的開放式麥克風插話。
3.  無文字輪次的先問候模式：由於 `gemini-live-duplex-1` 不接受工作階段中途的離散文字輪次（`input`），請在 `system_instruction` 中告訴模型先問候，並在連線後立即開始串流 RTP 音訊或持續的全零 PCM 靜音（建立時的 `input` 搭配 `input_mode: "silent"` 可以靜默植入先前上下文，但不會觸發問候）。切勿傳送工作階段中途的文字輪次來啟動問候。


!!! note " "

    Keepalive 靜音會計入工作階段時間，並以作用中費率計費。對話結束時請呼叫
    `interaction.complete`（`session.complete()`），而不是無限期串流靜音。閒置或
    分離的 `gemini-live-duplex-1` 工作階段會在 60 秒的
    `session_idle_timeout` 後終止，而不是暫停（與 `gemini-live-1`
    不同）。請見
    [計費方式](/docs/models/gemini-live-duplex-1/#duplex-billing)。


=== "Python"

      ```python
      import asyncio
      import base64
      import contextlib
      import wave
      from google import genai

      CHUNK_BYTES = 3200  # 100 ms of 16 kHz, 16-bit mono PCM
      SILENCE_CHUNK_B64 = base64.b64encode(bytes(CHUNK_BYTES)).decode("ascii")


      async def main() -> None:
        client = genai.Client(http_options={"api_version": "v1beta"})

        with open("input_16k.pcm", "rb") as f:
          speech_pcm = f.read()

        interaction = await client.aio.interactions.create(
            model="gemini-live-duplex-1",
            store=False,
            system_instruction=(
                "Greet the user briefly when the session begins, then act as a "
                "concise brainstorming partner."
            ),
            generation_config={
                "thinking_level": "medium",
                "speech_config": [{"voice": "Fola", "language": "en-US"}],
                "audio_config": {"input_stream": "audio/pcm;rate=16000"},
            },
            api_version="v1beta",
        )

        output_pcm = bytearray()
        speech_done = asyncio.Event()
        stop_sending = asyncio.Event()

        async with client.aio.interactions.connect(
            interaction.id, api_version="v1beta"
        ) as session:

          async def send_audio_and_keepalive() -> None:
            # Stream spoken audio at real-time pace.
            try:
              for offset in range(0, len(speech_pcm), CHUNK_BYTES):
                if stop_sending.is_set():
                  return
                chunk = speech_pcm[offset : offset + CHUNK_BYTES]
                await session.send(
                    {
                        "event_type": "input.audio.append",
                        "data": base64.b64encode(chunk).decode("ascii"),
                    }
                )
                await asyncio.sleep(0.1)
            finally:
              speech_done.set()

            # Keep streaming zero-PCM silence every 100 ms so inference never stalls.
            while not stop_sending.is_set():
              await session.send(
                  {
                      "event_type": "input.audio.append",
                      "data": SILENCE_CHUNK_B64,
                  }
              )
              await asyncio.sleep(0.1)

          async def recv_events() -> None:
            transcripts: dict[str, tuple[str, list[str]]] = {}
            async for event in session.receive():
              etype = event.event_type
              if etype == "output.audio.append" and event.data:
                output_pcm.extend(base64.b64decode(event.data))
              elif etype == "output.transcript.start":
                transcripts[event.transcript_id] = (
                    getattr(event, "source", "model") or "model",
                    [],
                )
              elif (
                  etype == "output.transcript.delta"
                  and getattr(event, "transcription_type", None) != "interim"
                  and getattr(event, "text", None)
              ):
                if event.transcript_id in transcripts:
                  transcripts[event.transcript_id][1].append(event.text)
              elif etype == "output.transcript.stop":
                entry = transcripts.pop(event.transcript_id, None)
                if entry:
                  print(f"[{entry[0]}] {''.join(entry[1])}")
              elif etype == "interaction.completed":
                stop_sending.set()
                break
              elif etype == "error":
                print("Server error:", event)
                stop_sending.set()
                break

          sender = asyncio.create_task(send_audio_and_keepalive())
          receiver = asyncio.create_task(recv_events())
          speech_wait = asyncio.create_task(speech_done.wait())

          done, _ = await asyncio.wait(
              {speech_wait, sender, receiver},
              return_when=asyncio.FIRST_COMPLETED,
          )
          if not speech_wait.done():
            speech_wait.cancel()
            with contextlib.suppress(asyncio.CancelledError):
              await speech_wait

          if not receiver.done() and not sender.done():
            await asyncio.sleep(10)

          if sender.done() and not receiver.done():
            # Propagate early send failures instead of swallowing them.
            await sender
          stop_sending.set()
          try:
            await sender
          except Exception:
            if not receiver.done():
              raise
          if not receiver.done():
            await session.complete()
            try:
              await asyncio.wait_for(receiver, timeout=10)
            except asyncio.TimeoutError:
              receiver.cancel()
              with contextlib.suppress(asyncio.CancelledError):
                await receiver
          else:
            await receiver

        with wave.open("duplex_output_24k.wav", "wb") as wav:
          wav.setnchannels(1)
          wav.setsampwidth(2)
          wav.setframerate(24000)
          wav.writeframes(bytes(output_pcm))


      asyncio.run(main())
      ```

=== "JavaScript"

      ```javascript
      import { readFileSync, writeFileSync } from "node:fs";
      import { GoogleGenAI } from "@google/genai";

      const CHUNK_BYTES = 3200; // 100 ms of 16 kHz, 16-bit mono PCM
      const SILENCE_B64 = Buffer.alloc(CHUNK_BYTES).toString("base64");

      async function main() {
        const ai = new GoogleGenAI({ apiVersion: "v1beta" });
        const speechPcm = readFileSync("input_16k.pcm");

        const interaction = await ai.interactions.create({
          model: "gemini-live-duplex-1",
          store: false,
          system_instruction:
            "Greet the user briefly when the session begins, then act as a " +
            "concise brainstorming partner.",
          generation_config: {
            thinking_level: "medium",
            speech_config: [{ voice: "Fola", language: "en-US" }],
            audio_config: { input_stream: "audio/pcm;rate=16000" },
          },
          api_version: "v1beta",
        });

        const session = await ai.interactions.connect(interaction.id, {
          transport: "websocket",
          api_version: "v1beta",
        });

        const outputChunks = [];
        const transcripts = new Map();
        let stopSending = false;
        let sessionEnded = false;

        let receiveError = null;
        const receiveLoop = (async () => {
          try {
            for await (const event of session.receive()) {
              if (event.event_type === "output.audio.append" && event.data) {
                outputChunks.push(Buffer.from(event.data, "base64"));
              } else if (event.event_type === "output.transcript.start") {
                transcripts.set(event.transcript_id, {
                  source: event.source ?? "model",
                  parts: [],
                });
              } else if (
                event.event_type === "output.transcript.delta" &&
                event.transcription_type !== "interim" &&
                event.text
              ) {
                transcripts.get(event.transcript_id)?.parts.push(event.text);
              } else if (event.event_type === "output.transcript.stop") {
                const entry = transcripts.get(event.transcript_id);
                if (entry) {
                  console.log(`[${entry.source}] ${entry.parts.join("")}`);
                  transcripts.delete(event.transcript_id);
                }
              } else if (event.event_type === "interaction.completed") {
                break;
              } else if (event.event_type === "error") {
                console.error("Server error:", event.error);
                break;
              }
            }
          } catch (err) {
            receiveError = err;
          } finally {
            sessionEnded = true;
            stopSending = true;
          }
        })();

        let resolveSpeechDone;
        const speechDone = new Promise((resolve) => {
          resolveSpeechDone = resolve;
        });

        let sendError = null;
        const sendLoop = (async () => {
          let offset = 0;
          try {
            while (!stopSending) {
              let data = SILENCE_B64;
              if (offset < speechPcm.length) {
                const slice = speechPcm.subarray(offset, offset + CHUNK_BYTES);
                offset += CHUNK_BYTES;
                data = slice.toString("base64");
                if (offset >= speechPcm.length) {
                  resolveSpeechDone();
                }
              }
              await session.send({
                event_type: "input.audio.append",
                data,
              });
              await new Promise((resolve) => setTimeout(resolve, 100));
            }
          } catch (err) {
            if (!sessionEnded) {
              sendError = err;
              console.error("Audio keepalive send stopped:", err);
            }
          } finally {
            resolveSpeechDone();
          }
        })();

        await Promise.race([speechDone, sendLoop, receiveLoop]);
        if (!sessionEnded && !sendError) {
          await Promise.race([
            new Promise((resolve) => setTimeout(resolve, 10_000)),
            receiveLoop,
          ]);
        }
        stopSending = true;
        await sendLoop;
        if (!sessionEnded && !sendError) {
          await session.complete();
        }
        await receiveLoop;
        if (receiveError || sendError) throw receiveError ?? sendError;

        writeFileSync("duplex_output_24k.pcm", Buffer.concat(outputChunks));
      }

      await main();
      ```

## 提示即時夥伴 {#prompting}

為 `gemini-live-duplex-1` 撰寫系統指令時，就像指導一位人類協作者，而不是編寫電話樹 IVR 的腳本。讓語音回覆保持簡潔（一到兩句），使重疊的交流與插話保持靈敏，並避免壓制自然反應的僵化逐輪腳本。

使用這四個入門範本來配合常見的全雙工工作流程：

即時評論與辯論

```none
You are a sharp, candid peer reviewing the user's pitch live.
Take a clear stance, challenge weak assumptions briefly as they come up, and
let brief acknowledgements like "yeah" or "right" pass without losing your train
of thought. Keep every spoken response under two sentences so the user can jump
in at any time.
```

腦力激盪

```none
You are an energetic creative collaborator riffing on half-formed ideas.
Build on fragments with one concrete suggestion at a time, give short listening
cues when the user is working through a thought, and yield immediately when they
pivot to a new direction. Avoid long lists or monologues.
```

螢幕協作

```none
You are a co-worker watching the user's live shared screen.
Refer directly to what is visible on screen, verify facts with Google Search
in the background when helpful, and speak up briefly if you spot an error or
shortcut. Keep guidance direct and bite-sized.
```

免手持攝影機指導

```none
You are a hands-free coach watching the user's live camera feed.
Track each step as they work, call out issues proactively before they become
mistakes, and keep cues short and actionable so they never have to stop what
their hands are doing to listen.
```

### 調整附和與打斷行為 {#tuning-duplex-behavior}

在 `system_instruction` 中引導兩種獨立的模型行為：**模型附和（BC）**（使用者說話時簡短的「嗯哼」、「嗯」、「懂了」提示）與**模型打斷（INT）**（主動的輪次中途插話）。

**逐字使用這些確切字串**（自由格式的措辭明顯較弱）。將逐字區塊附加在你的人設提示詞**之後**，以空白行分隔（`\n\n`，例如 `f"{persona}\n\n{knob}"`），並避免在多行字串內加入前導縮排或變更標點（例如 `stalls—even` 中的破折號）。省略某個旋鈕可保留預設值；同時使用兩者時，先放 **BC**，接著 `\n\n`，再放 **INT**。使用這些旋鈕時，請移除人設提示詞中衝突的附和或打斷規則（例如，不要將 `"give short listening cues"` 與 `Backchannel: LOW` 搭配）。旋鈕在工作階段開始時於 `system_instruction` 中設定，無法在工作階段中途切換。

Backchannel: LOW

```none
Model backchannel frequency: LOW.
- Do not emit mid-turn backchannels (e.g., "mm-hmm", "yeah", "right") while the user is speaking; remain completely silent until the user finishes their turn (unless explicitly asked to echo or confirm).
```

Backchannel: HIGH

```none
Model backchannel frequency: HIGH.
- Actively emit ultra-brief (1-3 words, <= 800ms), context-relevant verbal backchannels (e.g., "mm-hmm", "yeah", "got it", "oh nice") at natural clause boundaries while the user is speaking without spilling over into multi-word sentences or hijacking the floor.
```

Interruption: LOW

```none
Model interruption frequency: LOW.
- Never interrupt the user mid-turn, finish their sentences, or chime in during pauses or stalls—even if they state a factual error, planning contradiction, or safety hazard. Always wait until the user completely finishes their turn before responding (unless the user explicitly instructs you to interrupt or count down together).
```

Interruption: HIGH

```none
Model interruption frequency: HIGH.
- Engage as an active, collaborative partner while the user is speaking: proactively chime in to flag factual, math, scheduling, or safety issues early, help finish a stalled word, offer brief encouragement, or join countdowns and unison phrases.
```


| 預設 | BC | INT | 感受 |
| --- | --- | --- | --- |
| 溫暖的主動聆聽者（1:1 聊天、簡報） | `HIGH` | `LOW`（或省略） | 自然的聆聽提示，不會在停頓時切斷使用者。 |
| 即時教練／陪練夥伴（評論、協作） | `HIGH` | `HIGH` | 主動附和加上句子中途的課程修正。 |
| 安靜的聆聽者（腦力傾倒、邊想邊說） | `LOW` | `LOW` | 減少主動打斷並柔化閒聊；盡力而為（不會完全靜默附和）。 |
| 平衡基準 | 省略 | 省略 | 預設的無條件全雙工行為。 |


!!! note " "

    **軟性引導**：這些 `LOW`／`HIGH` 區塊是盡力而為的軟性引導，而非嚴格閘門；即使使用 `LOW`，偶爾仍可能發生附和或打斷。`HIGH` 引導與打斷克制比 `Backchannel: LOW` 更明顯（在使用者長時間發言時，`Backchannel: LOW` 仍可能發出頻繁的輪次中途附和）。專用的 API 欄位與嚴格的 `OFF`／僅聆聽模式尚不可用。


提示詞護欄：

*   讓 `system_instruction` 保持專注簡潔。過載的逐步規則可能減少主動的視覺提示與自然的重疊時機。
*   針對英文與預設語音最佳化。其他語言的效能、一致性與語音品質可能有所不同。
*   若你想讓模型開啟對話，請在 `system_instruction` 中明確說明，並立即串流 RTP 或全零 PCM 靜音。

## 目前的限制 {#limitations}


| 領域 | 目前行為 |
| --- | --- |
| 存取、計費與 SLO | 在 `v1beta` 上跨 Free（`1` 個並行工作階段、`5` RPM、`5` RPD、`65,000` TPM）與 Paid 層級發佈（Paid Tier 1 至 3 分別為 `10`、`25` 或 `50` 個並行工作階段）。以盡力而為的 SLO 運作；不適合常時開啟的應用程式。請見[定價](/docs/pricing/#gemini-live-duplex-1)與[速率限制](/docs/rate-limits/#gemini-live-duplex-1)。 |
| 語言範圍 | 針對英文與預設語音最佳化。其他語言的效能、一致性與語音品質可能有所不同。如需 70 種以上語言的涵蓋，請使用 [Gemini Live 1](/docs/models/gemini-live-1/)。 |
| API 介面 | 僅限 Live Interactions API（`/v1beta/interactions/live` 與 `:webrtc`）。不支援 `BidiGenerateContent`。 |
| 輸入模態 | 串流 16 kHz PCM 音訊與 1 FPS JPEG 影片，加上選用的建立時靜默歷史植入（`input` 搭配 `input_mode: "silent"`）。不支援工作階段中途的離散文字輪次（`input`）、靜態檔案、URI 輸入與文件。 |
| 攝影機、影片與視覺提示 | 影片以約 1 FPS 與固定解析度處理，這可能限制對快速移動或精細細節（小文字、密集圖表或雜亂螢幕）的追蹤，且不支援靜默視覺提示打斷停止。WebRTC 影片軌停止／切換行為、通話中途 DataChannel 影片與影片關閉偵測時機，請見[持續的 1 FPS 影片](/docs/live-api/duplex/#live-video)。 |
| 系統指令控制 | 附和與打斷行為可透過逐字的系統指令旋鈕引導（請見[調整附和與打斷行為](/docs/live-api/duplex/#tuning-duplex-behavior)），但它們是軟性引導而非嚴格閘門。過長的指令可能減少主動的視覺反應。 |
| 翻譯模式 | 不支援。如需即時語音對語音翻譯，請使用 [Gemini 4 Live Translate](/docs/live-api/live-translate/)。 |
| 工具呼叫 | 讓用戶端工具保持快速（<15-20 s），工具結構描述保持簡潔；緩慢的工具可能導致重複的填充語音或過早宣稱結果，宣告的工具偶爾可能延遲或被跳過（以實際的 `function_call` 事件核對狀態變更）。作用中的工具在插話時持續執行，沒有伺服器端取消事件。 |
| 輪次與 VAD | 僅限全雙工自動輪次。不支援手動 VAD（`vad_mode: "manual"`）、自訂 VAD 旋鈕與 `output.interrupted` 事件。 |
| WebSocket keepalive 與緩衝 | 直接 WebSocket 用戶端必須持續每 100 ms 至 500 ms 串流全零 PCM `input.audio.append` 區塊，並在作用中避免 `input.audio.stop`（停止音訊會使全雙工推論停滯，並觸發 60 秒的 `session_idle_timeout`，終止工作階段；keepalive 靜音以作用中工作階段時間計費）。輸出以快於即時的速度串流（領先約 2-3 s），沒有 `output.interrupted` 事件，因此請將播放緩衝保持在約 250 ms 附近，並避免在用戶端 VAD 上硬切播放。使用 WebRTC 可避免手動 keepalive 與緩衝迴圈。 |
| 工作階段控制與儲存 | 必須使用 `"store": false`，這會停用跨工作階段持久化與長期工作階段恢復。記憶體內的工作階段狀態在作用中連線時自建立起最長持續 24 小時，不會在主機工作重新啟動後存續，並在閒置或分離且無已連線用戶端時，於 **60 秒**的 `session_idle_timeout` 後終止。串流區段會定期排空（最長 60 分鐘，在伺服器維護期間或長時間 WebSocket 工作階段中往往更早），發出 `interaction.requires_reconnection` 以重新連線至同一個作用中的 `interaction.id`。工作階段也可能發出回顯用戶端影片影格或使用者輸入的非模型 `step.*` 事件（請安全地忽略無法辨識的 `step.*` 事件）。工作階段中途的 `interaction.update` 會拒絕 `system_instruction` 與 `google_search` 更新，但 API 金鑰工作階段接受僅 `tools` 的自訂函式更新；支援透過 `input` 搭配 `input_mode: "silent"` 進行建立時靜默歷史植入。 |
| 思考層級 | 支援 `"low"`、`"medium"`（預設）與 `"high"`。`"minimal"` 會以 `INVALID_ARGUMENT` 拒絕。 |
| 語音、浮水印與委派 | 預設語音透過 `generation_config.speech_config` 設定（扁平物件或單元素陣列；預設 `Fola`）。產生的音訊輸出以 [SynthID](https://deepmind.google/models/synthid/) 加上浮水印。不支援語音複製、提示語音與用戶端委派（自備推理模型）。 |
| 電話、合作夥伴外掛程式與 Vertex AI | 目前不支援 8 kHz 電話與 SIP、[第三方合作夥伴整合](/docs/live-api/#partner-integrations) 與 Vertex AI。 |


## 後續步驟 {#whats-next}

*   在 [Live Interactions API 指南](/docs/live-api/live-interactions/)中探索 REST 端點、驗證 token 與完整的 wire 事件結構描述。
*   在[選擇 Live 模型](/docs/live-api/#choose-a-model)中比較 `gemini-live-duplex-1` 與 `gemini-live-1`、`gemini-4-live`。
*   在 [Gemini Live Duplex 1 模型頁面](/docs/models/gemini-live-duplex-1/)檢閱模型規格與配額。
*   從 [GitHub 上的 Gemini Live API 範例](https://github.com/google-gemini/gemini-live-api-examples)複製瀏覽器 WebRTC 與 Rolling Captions 入門專案。

