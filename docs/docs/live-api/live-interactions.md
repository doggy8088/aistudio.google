# Live Interactions API

Live Interactions API 擴充了 [Interactions API](/docs/interactions-overview/)，透過 WebRTC 與 WebSockets 提供低延遲的雙向音訊與影片串流。你可以用它搭配 [Gemini Live 1](/docs/models/gemini-live-1/)（`gemini-live-1`）與 [Gemini Live Duplex 1](/docs/models/gemini-live-duplex-1/)（`gemini-live-duplex-1`），打造瀏覽器、行動裝置與伺服器端的語音及多模態應用程式。

*   瀏覽器與行動用戶端使用 WebRTC：透過 `/v1beta/interactions/{id}:webrtc` 協商原生 RTP 音訊與影片軌道，同時透過 `"events"` DataChannel 交換 JSON 事件。
*   伺服器後端使用 WebSockets：透過 `wss://generativelanguage.googleapis.com/v1beta/interactions/live` 串流 base64 編碼的 16 kHz PCM 音訊、1 FPS JPEG 影片與 JSON 事件。
*   以 interaction 為範圍的短期 token：在你的後端核發短效期的 `auth_tokens/...` 憑證，讓長效期的 API 金鑰不會出現在用戶端裝置上。
*   統一的工具與生命週期事件：在同一套通訊協定上處理非同步的 `function_call` 呼叫、Google 搜尋接地、即時逐字稿，以及伺服器主動發出的重新連線通知。

[在 AI Studio 中試用 Gemini Live 1](https://aistudio.google.com/live?model=gemini-live-1) [在 AI Studio 中試用 Duplex 1](https://aistudio.google.com/live?model=gemini-live-duplex-1) [從 GitHub 複製範例](https://github.com/google-gemini/gemini-live-api-examples)


!!! note " "

    `gemini-live-1`（Stable / GA）與 `gemini-live-duplex-1`（於 `v1beta` 發佈）皆可在 Free 與 Paid 方案中使用。Live Interactions API 端點與 SDK 輔助工具（`google-genai >= 3.11.0`、`@google/genai >= 3.11.0`，提供公開的型別化 Live Interactions 結構描述與匯出）位於 `v1beta`，日後可能變更。工作階段必須設定 `"store": false`；詳情請參閱[限制](/docs/live-api/live-interactions/#limitations)。


## 支援的模型 {#supported-models}

兩個模型使用相同的 Live Interactions 端點與工作階段生命週期，但對話機制不同。


| 能力 | Gemini Live 1（`gemini-live-1`） | Gemini Live Duplex 1（`gemini-live-duplex-1`） |
| --- | --- | --- |
| 發佈狀態 | Stable（GA）；Free 與 Paid 方案 | 於 `v1beta` 發佈；Free 與 Paid 方案；不適用於常時運作的應用程式 |
| 對話模式 | 輪流對話，可插話打斷 | 全雙工、音訊與影像重疊的串流 |
| 支援的傳輸方式 | Live Interactions（WebRTC、WebSocket）與 `BidiGenerateContent`（WebSocket） | 僅 Live Interactions（WebRTC、WebSocket） |
| 輸入模態 | 16 kHz PCM 音訊、1 FPS JPEG 影片、獨立的文字回合（`input`）、建立時靜默植入歷史（`input` + `input_mode: "silent"`） | 16 kHz PCM 音訊與 1 FPS JPEG 影片，加上建立時靜默植入歷史（`input` + `input_mode: "silent"`；工作階段中途不支援獨立的文字回合） |
| 回合完成與打斷訊號 | 發出 `output.audio.stop`、`interaction.status_update`（`idle`）與 `output.interrupted` | 連續的 24 kHz 音訊串流，不發出 `output.interrupted` |
| 手動 VAD（`vad_mode: "manual"`） | 僅 WebSocket 支援（WebRTC 會拒絕） | 不支援（僅全雙工自動輪替） |
| 工作階段中途的 `interaction.update` | API 金鑰工作階段支援（`auth_tokens/...` 工作階段會拒絕） | API 金鑰工作階段僅支援自訂函式 `tools` 更新（`system_instruction` 與 `google_search` 更新會被拒絕） |
| `generation_config.thinking_level` | `"minimal"`（省略時的預設值）、`"low"`、`"medium"`、`"high"` | `"low"`、`"medium"`（預設值）、`"high"`（`"minimal"` 會被拒絕） |


如何選擇模型，請參閱[選擇 Live 模型](/docs/live-api/#choose-a-model)。若要了解全雙工設計模式、即時字幕與目前的限制，請閱讀[全雙工指南](/docs/live-api/duplex/)。

## 選擇傳輸方式 {#transport}

挑選適合你的用戶端執行環境的傳輸方式。


| 面向 | WebRTC（`:webrtc` + DataChannel） | WebSocket（`/v1beta/interactions/live`） |
| --- | --- | --- |
| 建議用於 | 瀏覽器與行動應用程式、互動式音訊影像介面，以及所有 `gemini-live-duplex-1` 用戶端應用程式 | 伺服器對伺服器的後端、Node.js 與 Python 服務、重播測試工具，以及手動 VAD 工作流程 |
| 音訊路徑 | 原生 RTP Opus 軌道（`MediaStream`），內建抖動緩衝、回音處理與連續靜音幀 | 輸入 base64 編碼的 16 kHz 16 位元單聲道 PCM（`input.audio.append`），輸出 base64 編碼的 24 kHz PCM（`output.audio.append`） |
| 影片路徑 | 原生 WebRTC 影片軌道，或透過 `"events"` DataChannel 傳送 1 FPS JPEG 幀 | 1 FPS 的 base64 JPEG 幀（`input.video.append`） |
| VAD 模式 | 僅自動 VAD（`vad_mode: "manual"` 會回傳 HTTP `400`） | 自動 VAD（預設）與手動 VAD（僅 `gemini-live-1`） |
| 驗證方式 | 由你的後端核發、以 interaction 為範圍的 `auth_tokens/...`（建議），或 API 金鑰 | `x-goog-api-key` 標頭（伺服器）或 `?auth_token=...` 查詢參數（瀏覽器） |


安裝適用於你的執行環境的最新版 Google GenAI SDK：

=== "Python"

      ```bash
      pip install -U google-genai
      ```

=== "JavaScript"

      ```bash
      npm install @google/genai
      ```


## 快速入門：透過 WebRTC 連線 {#webrtc}

每個 WebRTC 工作階段在 `v1beta` 上都遵循三個步驟：

1.  你的後端以 `"store": false` 建立 interaction（`POST /v1beta/interactions`），並核發一個以該 interaction 為範圍的 `auth_token`。
2.  你的用戶端使用該 `auth_token` 將 SDP offer 送到 `POST /v1beta/interactions/{id}:webrtc`，並套用回傳的 SDP answer。
3.  音訊與影片透過 RTP 軌道流動，逐字稿、工具呼叫與狀態事件則透過 `"events"` `RTCDataChannel` 流動。

首先，在你的後端建立 live interaction，並核發一個以該 interaction 為範圍的 `auth_token`。視需要將 `model` 在 `"gemini-live-1"` 與 `"gemini-live-duplex-1"` 之間切換：

=== "Python"

      ```python
      from google import genai

      server_client = genai.Client(http_options={"api_version": "v1beta"})


      def create_live_session() -> dict[str, str]:
        interaction = server_client.interactions.create(
            model="gemini-live-1",  # Or "gemini-live-duplex-1"
            store=False,
            system_instruction="You are a helpful, concise voice assistant.",
            generation_config={
                "thinking_level": "low",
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

      export async function createLiveSession() {
        const interaction = await serverAi.interactions.create({
          model: "gemini-live-1", // Or "gemini-live-duplex-1"
          store: false,
          system_instruction: "You are a helpful, concise voice assistant.",
          generation_config: {
            thinking_level: "low",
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

=== "REST"

      ```bash
      # 1. Create the live interaction on your backend (set store: false; omit input, or pass input with input_mode: "silent" to seed context).
      INTERACTION_ID=$(curl -sS -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-live-1",
          "store": false,
          "system_instruction": "You are a helpful, concise voice assistant.",
          "generation_config": {
            "thinking_level": "low",
            "speech_config": [
              { "voice": "Fola", "language": "en-US" }
            ]
          }
        }' | jq -r '.id')

      # 2. Mint an interaction-scoped ephemeral token.
      AUTH_TOKEN=$(curl -sS -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions/${INTERACTION_ID}/auth_tokens" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{}' | jq -r '.auth_token')
      ```


接著，從瀏覽器連線。`@google/genai` SDK 會透過 `InteractionWebRTCTransport` 處理 SDP 協商、軌道綁定與 DataChannel 幀格式：

=== "JavaScript"

      ```javascript
      import { GoogleGenAI, InteractionWebRTCTransport } from "@google/genai";

      export async function connectLiveWebRtc(interactionId, authToken, audioElement) {
        const mediaStream = await navigator.mediaDevices.getUserMedia({
          audio: {
            echoCancellation: true,
            noiseSuppression: true,
            autoGainControl: true,
          },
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

        // Read JSON server events from the "events" DataChannel.
        const transcripts = new Map();
        (async () => {
          try {
            for await (const event of session.receive()) {
              if (event.event_type === "output.transcript.start") {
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
              } else if (event.event_type === "interaction.status_update") {
                console.log("Status:", event.status);
              } else if (event.event_type === "error") {
                console.error("Server error:", event.error);
              }
            }
          } catch (err) {
            console.error("WebRTC receive loop ended with error:", err);
          }
        })();

        return {
          session,
          // Soft-mute the microphone without renegotiating WebRTC.
          setMuted: (muted) => session.transport.setAudioEnabled(!muted),
          // Send a discrete text turn (supported on gemini-live-1 only).
          sendText: (text) => session.send(text),
          // End the session cleanly and release the microphone.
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

=== "REST"

      ```bash
      # Exchange your local SDP offer (with an "events" DataChannel) for an answer.
      curl -sS -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions/${INTERACTION_ID}:webrtc?auth_token=${AUTH_TOKEN}" \
        -H "Content-Type: application/json" \
        -d '{"offer_sdp": "<LOCAL_SDP_OFFER>"}'
      ```



!!! note " "

    WebRTC DataChannel 規則：音訊透過 RTP 媒體軌道傳輸，不走 DataChannel。伺服器會拒絕透過 DataChannel 傳送的 `input.audio.append`、`input.audio.activity_start`、`input.audio.activity_end` 與 `input.audio.stop`。若要靜音，請改用 `session.transport.setAudioEnabled(false)`（或 `micTrack.enabled = false`）。透過 DataChannel 傳送的則是 `input`（僅 `gemini-live-1`）、`input.video.append`、`function_result`、`interaction.update`（僅 `gemini-live-1` 的 API 金鑰工作階段；`auth_tokens/...` 工作階段會被拒絕）、`interaction.complete`、`interaction.cancel` 與 `interaction.disconnect`。


## 快速入門：透過 WebSocket 連線 {#websocket}

當你需要串流原始的 16 kHz 16 位元有號小端序單聲道 PCM 音訊、建立重播管線，或需要在 `gemini-live-1` 上使用手動 VAD 時，請從 Python 或 Node.js 伺服器使用 WebSocket 連線。

音訊串流的設定是在建立 interaction 時，於 `generation_config.audio_config.input_stream` 中完成（省略時預設為 `"audio/pcm;rate=16000"`）。連線後，使用 `input.audio.append` 串流 base64 編碼的 PCM 區塊。

=== "Python"

      ```python
      import asyncio
      import base64
      import contextlib
      import wave
      from google import genai

      CHUNK_BYTES = 3200  # 100 ms of 16 kHz, 16-bit mono PCM


      async def main() -> None:
        client = genai.Client(http_options={"api_version": "v1beta"})

        # Load a 16 kHz, 16-bit mono PCM clip and append 2 s of silence for auto VAD.
        with open("input_16k.pcm", "rb") as f:
          pcm_bytes = f.read() + bytes(16000 * 2 * 2)

        interaction = await client.aio.interactions.create(
            model="gemini-live-1",
            store=False,
            system_instruction="You are a helpful, concise voice assistant.",
            generation_config={
                "thinking_level": "low",
                "speech_config": [{"voice": "Fola", "language": "en-US"}],
                "audio_config": {
                    "input_stream": "audio/pcm;rate=16000",
                    "vad_mode": "auto",
                },
            },
            api_version="v1beta",
        )

        output_pcm = bytearray()

        async with client.aio.interactions.connect(
            interaction.id, api_version="v1beta"
        ) as session:
          stop_sending = asyncio.Event()

          async def send_audio() -> None:
            # Stream 100 ms PCM audio chunks at real-time pace.
            for offset in range(0, len(pcm_bytes), CHUNK_BYTES):
              if stop_sending.is_set():
                break
              chunk = pcm_bytes[offset : offset + CHUNK_BYTES]
              await session.send(
                  {
                      "event_type": "input.audio.append",
                      "data": base64.b64encode(chunk).decode("ascii"),
                  }
              )
              await asyncio.sleep(0.1)

          async def recv_events() -> None:
            transcripts: dict[str, tuple[str, list[str]]] = {}
            received_audio = False
            complete_sent = False

            try:
              async for event in session.receive():
                etype = event.event_type
                if etype == "output.audio.append" and event.data:
                  received_audio = True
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
                elif (
                    etype == "interaction.status_update"
                    and event.status == "idle"
                    and received_audio
                    and not complete_sent
                ):
                  # Wait for idle (not the first output.audio.stop) when thinking is on.
                  stop_sending.set()
                  complete_sent = True
                  await session.complete()
                elif etype == "interaction.completed":
                  break
                elif etype == "error":
                  print("Server error:", event)
                  break
            finally:
              stop_sending.set()

          sender = asyncio.create_task(send_audio())
          receiver = asyncio.create_task(recv_events())
          try:
            done, _ = await asyncio.wait(
                {sender, receiver}, return_when=asyncio.FIRST_COMPLETED
            )
            for task in done:
              task.result()
            if not receiver.done():
              await receiver
          finally:
            stop_sending.set()
            for task in (sender, receiver):
              if not task.done():
                task.cancel()
                with contextlib.suppress(asyncio.CancelledError):
                  await task

        with wave.open("output_24k.wav", "wb") as wav:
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

      async function main() {
        const ai = new GoogleGenAI({ apiVersion: "v1beta" });

        // Load a 16 kHz, 16-bit mono PCM clip and append 2 s of silence for auto VAD.
        const pcmBytes = Buffer.concat([
          readFileSync("input_16k.pcm"),
          Buffer.alloc(16000 * 2 * 2),
        ]);

        const interaction = await ai.interactions.create({
          model: "gemini-live-1",
          store: false,
          system_instruction: "You are a helpful, concise voice assistant.",
          generation_config: {
            thinking_level: "low",
            speech_config: [{ voice: "Fola", language: "en-US" }],
            audio_config: {
              input_stream: "audio/pcm;rate=16000",
              vad_mode: "auto",
            },
          },
          api_version: "v1beta",
        });

        const session = await ai.interactions.connect(interaction.id, {
          transport: "websocket",
          api_version: "v1beta",
        });

        const outputChunks = [];
        const transcripts = new Map();
        let receivedAudio = false;
        let completeSent = false;
        let stopSending = false;

        const receiveLoop = (async () => {
          try {
            for await (const event of session.receive()) {
              if (event.event_type === "output.audio.append" && event.data) {
                receivedAudio = true;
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
              } else if (
                event.event_type === "interaction.status_update" &&
                event.status === "idle" &&
                receivedAudio &&
                !completeSent
              ) {
                // Wait for idle (not the first output.audio.stop) when thinking is on.
                stopSending = true;
                completeSent = true;
                await session.complete();
              } else if (event.event_type === "interaction.completed") {
                break;
              } else if (event.event_type === "error") {
                console.error("Server error:", event.error);
                break;
              }
            }
          } finally {
            stopSending = true;
          }
        })();

        const sendLoop = (async () => {
          for (let offset = 0; offset < pcmBytes.length; offset += CHUNK_BYTES) {
            if (stopSending) break;
            const chunk = pcmBytes.subarray(offset, offset + CHUNK_BYTES);
            await session.send({
              event_type: "input.audio.append",
              data: chunk.toString("base64"),
            });
            await new Promise((resolve) => setTimeout(resolve, 100));
          }
        })();

        await Promise.all([sendLoop, receiveLoop]);
        writeFileSync("output_24k.pcm", Buffer.concat(outputChunks));
      }

      await main();
      ```


離開 Python 的 `async with` 區塊或呼叫 `session.detach()`，會送出 `interaction.disconnect` 並關閉本機傳輸，但不會結束伺服器端的 interaction（在 `gemini-live-1` 上，分離後的記憶體內狀態最多保留 1 小時；在 `gemini-live-duplex-1` 上，閒置或分離的工作階段會在 60 秒的 `session_idle_timeout` 後終止）。若要正常結束，請呼叫 `await session.complete()` 並持續讀取直到收到 `interaction.completed`；若要立即中止，則呼叫 `await session.cancel()`。

透過 WebSocket 連線 `gemini-live-duplex-1` 時，即使在停頓與工具呼叫期間，你也必須持續串流全零 PCM 靜音區塊，並讓播放緩衝保持淺層，因為不會發出 `output.interrupted`。請參閱 [Duplex 1 的直接 WebSocket 需求](/docs/live-api/duplex/#websocket-keepalive)。

## 短期驗證 token {#auth-tokens}

切勿將長效期的 `GEMINI_API_KEY` 嵌入瀏覽器或行動應用程式的程式碼中。請改在你的後端以 `POST /v1beta/interactions/{id}/auth_tokens` 核發一個以該 interaction 為範圍的短期 token，並將該 token（`auth_tokens/<64-hex>`）傳給用戶端。

*   在同一個 interaction 內可重複使用：一個 token 可用於初始連線，也可用於重新連線至同一個 `interaction.id`，直到它到期或被撤銷為止。
*   存續時間：預設 TTL 為 30 分鐘，最長 20 小時（`expire_time`）。請設定能涵蓋你的工作階段的最短 `expire_time`。token 管控的是連線與重新連線的交握；已連線的工作階段會持續運作，直到中斷連線或完成為止。
*   瀏覽器 WebSocket 傳輸：瀏覽器無法為 `WebSocket` 升級要求附加自訂標頭。當你在瀏覽器中以 `apiKey: authToken` 初始化 `@google/genai` 時，SDK 會自動在 WebSocket URL 上帶上 `?auth_token=...`。
*   受限的操作：在 WebRTC 與 WebSocket 上，`auth_tokens/...` 工作階段的 `interaction.update` 都會被拒絕（`PERMISSION_DENIED`）。設定更新請從後端的 API 金鑰工作階段執行。
*   撤銷：呼叫 `DELETE /v1beta/interactions/{id}/auth_tokens/{token}`（在 SDK 呼叫中傳入十六進位後綴或完整的 `auth_tokens/...` 字串），即可提前使 token 失效。

=== "Python"

      ```python
      from datetime import datetime, timedelta, timezone
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      # Create a token valid for 1 hour.
      token = client.interactions.auth_tokens.create(
          interaction.id,
          expire_time=datetime.now(timezone.utc) + timedelta(hours=1),
          api_version="v1beta",
      )
      print("Token:", token.auth_token, "Expires:", token.expires_at)

      # Revoke the token when no longer needed.
      client.interactions.auth_tokens.delete(
          interaction.id,
          token.auth_token,
          api_version="v1beta",
      )
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ apiVersion: "v1beta" });

      const expireTime = new Date(Date.now() + 60 * 60 * 1000).toISOString();
      const token = await ai.interactions.authTokens.create(interaction.id, {
        expire_time: expireTime,
        api_version: "v1beta",
      });
      console.log("Token:", token.auth_token, "Expires:", token.expires_at);

      // Revoke the token when no longer needed.
      await ai.interactions.authTokens.delete(interaction.id, token.auth_token, {
        api_version: "v1beta",
      });
      ```

=== "REST"

      ```bash
      # Mint an interaction-scoped token with a custom expire_time (RFC 3339).
      curl -sS -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions/${INTERACTION_ID}/auth_tokens" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{"expire_time": "<RFC3339_TIMESTAMP>"}'

      # Revoke a token (use the 64-char hex suffix without the auth_tokens/ prefix).
      curl -sS -X DELETE \
        "https://generativelanguage.googleapis.com/v1beta/interactions/${INTERACTION_ID}/auth_tokens/${TOKEN_HEX}" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```


`BidiGenerateContent` 的短期 token（`/v1beta/auth_tokens`）請參閱[短期 token](/docs/live-api/ephemeral-tokens/)。

## 設定語音、思考、影片與工具 {#configuration}

在建立 interaction 時設定語音、推理深度、工具與音訊設定。

### 語音與語言（`speech_config`） {#speech-config}

將 `generation_config.speech_config` 傳入為扁平的 `{ "voice": "...", "language": "..." }` 物件，或是包含該物件的單元素陣列。

```json
{
  "generation_config": {
    "speech_config": [
      { "voice": "Fola", "language": "en-US" }
    ]
  }
}
```


你可以在[語音選項](/docs/speech-generation/#voices)瀏覽預設語音名稱，或透過 `GET /v1beta/voices?type=prebuilt` 列出可用的預設語音。Gemini Live Duplex 1 針對英文與預設語音最佳化（例如 `"en-US"`，或省略 `speech_config` 以使用預設語音 `Fola`）。其他語言的效能、一致性與語音品質可能會有所不同。

### 推理深度（`thinking_level`） {#thinking-level}

以 `generation_config.thinking_level` 控制每個工作階段的背景推理深度：

*   `"minimal"`：`gemini-live-1` 支援（省略時的預設值）。直接語音回合的延遲最低。在 `gemini-live-duplex-1` 上會以 `INVALID_ARGUMENT` 拒絕。
*   `"low"`：啟用背景推理，用於工具呼叫、搜尋接地與日常的多步驟工作。
*   `"medium"`：平衡的背景推理深度。`gemini-live-duplex-1` 的預設值。
*   `"high"`：最深的背景推理預算，適用於多步驟規劃、教學輔導與複雜的工具鏈。

### 即時影片幀（`input.video.append`） {#live-video}

使用 `input.video.append`，透過 WebSocket 或 WebRTC `"events"` DataChannel，以最高 1 FPS 串流相機或螢幕幀（每個 `stream_id` 超過 1 FPS 送出的幀會被靜默捨棄，不會發出錯誤事件）。相機畫面請使用 640x360，螢幕分享則可使用最長邊最高 1280 px（720p、JPEG 品質 0.8），讓小字保持可讀。透過 WebRTC 分享螢幕時，建議將原生影片軌道直接附加到 `InteractionWebRTCTransport`：DataChannel 會拒絕超過 `pc.sctp.maxMessageSize` 的單一 JSON 酬載（後備值為 64 KiB；計入約 33% 的 base64 額外負擔後，原始 JPEG 請保持在約 48 KiB 以下）。

在 WebRTC 工作階段中途切換影片時：

*   **以純音訊開始：** 不帶本機影片軌道連線，會建立一個 `recvonly` 影片收發器，且沒有重新協商的 API。若要在通話中途啟用影片而不重新連線，請透過 `"events"` DataChannel 以 `input.video.append` 串流 JPEG 幀。
*   **停止影片：** 請停止或移除 WebRTC 影片軌道，不要呼叫 `setVideoEnabled(false)` 或設定 `track.enabled = false`（靜音會持續送出 1 FPS 的黑幀，妨礙影片關閉的偵測，並讓依時長計費的工作階段維持在音訊 + 影片的費率）。由於目前還沒有明確的 `input.video.stop` 事件，幀停止抵達後，依時長計費會在 1 秒後降回純音訊，而模型可能需要約 8 秒的使用者語音／音訊才能辨識影片已關閉。

=== "Python"

      ```python
      import base64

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
      import { readFileSync } from "node:fs";

      const jpegBase64 = readFileSync("frame.jpg").toString("base64");

      await session.send({
        event_type: "input.video.append",
        mime_type: "image/jpeg",
        data: jpegBase64,
      });
      ```


### 非同步函式呼叫與 Google 搜尋 {#tools}

在建立 interaction 時，於 `tools` 中宣告自訂函式或 `{"type": "google_search"}`。在 `gemini-live-1` 上，將 `thinking_level` 設為 `"low"`、`"medium"` 或 `"high"`，以便在多步驟工具呼叫期間有背景旁白。當伺服器發出 `function_call` 事件時，非同步執行該函式，並回傳一個 `call_id` 與 `name` 相符的 `function_result` 事件。在 `gemini-live-duplex-1` 上，請讓用戶端工具呼叫保持短暫：工具若需要超過約 20 秒才回傳 `function_result`，可能會在真正的回應抵達前，造成重複的填充語音或捏造的結果。

=== "Python"

      ```python
      WEATHER_TOOL = {
          "type": "function",
          "name": "get_weather",
          "description": "Get the current weather for a city.",
          "parameters": {
              "type": "object",
              "properties": {
                  "location": {"type": "string", "description": "City name"},
              },
              "required": ["location"],
          },
      }

      interaction = await client.aio.interactions.create(
          model="gemini-live-1",
          store=False,
          system_instruction="Call get_weather when asked about weather.",
          tools=[WEATHER_TOOL, {"type": "google_search"}],
          generation_config={"thinking_level": "low"},
          api_version="v1beta",
      )

      # Inside your receive loop:
      if event.event_type == "function_call":
        await session.send(
            {
                "event_type": "function_result",
                "call_id": event.call_id,
                "name": event.name,
                "is_error": False,
                "result": {
                    "location": (getattr(event, "arguments", None) or {}).get(
                        "location", "San Francisco"
                    ),
                    "temperature": "66F",
                    "condition": "Sunny",
                },
            }
        )
      ```

=== "JavaScript"

      ```javascript
      const weatherTool = {
        type: "function",
        name: "get_weather",
        description: "Get the current weather for a city.",
        parameters: {
          type: "object",
          properties: {
            location: { type: "string", description: "City name" },
          },
          required: ["location"],
        },
      };

      const interaction = await ai.interactions.create({
        model: "gemini-live-1",
        store: false,
        system_instruction: "Call get_weather when asked about weather.",
        tools: [weatherTool, { type: "google_search" }],
        generation_config: { thinking_level: "low" },
        api_version: "v1beta",
      });

      // Inside your receive loop:
      if (event.event_type === "function_call") {
        await session.send({
          event_type: "function_result",
          call_id: event.call_id,
          name: event.name,
          is_error: false,
          result: {
            location: event.arguments?.location ?? "San Francisco",
            temperature: "66F",
            condition: "Sunny",
          },
        });
      }
      ```


### 工作階段中途更新（`interaction.update`） {#interaction-update}

在以 API 金鑰驗證的 `gemini-live-1` 工作階段上，你可以在不重新連線的情況下，於工作階段中途覆寫 `system_instruction` 或 `tools`。當 `thinking_level` 為 `"low"`、`"medium"` 或 `"high"` 時，若你打算在工作階段中途新增或取代自訂工具，請在初始建立工作階段時至少宣告一個自訂函式（以零個自訂函式啟動的工作階段，在 `"low"`／`"medium"`／`"high"` 思考模式下會忽略之後新增的工具；`"minimal"` 或省略思考設定時，則支援從無工具的狀態新增工具）。`interaction.update` 在短期 `auth_tokens/...` 工作階段上會被拒絕。在 `gemini-live-duplex-1` 的 API 金鑰工作階段上，`system_instruction` 與 `google_search` 更新會被拒絕，但僅更新自訂函式 `tools` 則會被接受。

=== "Python"

      ```python
      await session.send(
          {
              "event_type": "interaction.update",
              "system_instruction": "Answer in one brief sentence.",
          }
      )
      ```

=== "JavaScript"

      ```javascript
      await session.send({
        event_type: "interaction.update",
        system_instruction: "Answer in one brief sentence.",
      });
      ```


### 手動語音活動偵測（僅 WebSocket） {#manual-vad}

預設情況下，自動 VAD（`vad_mode: "auto"`）會偵測使用者何時開始與停止說話。在 `gemini-live-1` 上，你可以透過 `generation_config.audio_config` 欄位調整自動 VAD：`start_of_speech_sensitivity`（`"low"` 或 `"high"`）、`end_of_speech_sensitivity`（`"low"` 或 `"high"`）、`prefix_padding_ms`、`silence_duration_ms` 與 `activity_handling`（`"start_of_activity_interrupts"` 或 `"no_interruption"`）。

若要在 `gemini-live-1` WebSocket 工作階段上使用按住說話或自訂的用戶端 VAD，請將 `generation_config.audio_config.vad_mode` 設為 `"manual"`。透過 `input.audio.append` 連續串流音訊（或為按住說話的用戶端在本機緩衝至少 300 ms 的前置音訊），並以 `input.audio.activity_start` 與 `input.audio.activity_end` 明確框定使用者的語音。在回合之間，當你將麥克風靜音時，可以送出 `input.audio.stop`，暫停閒置音訊的接收，直到下一個 `input.audio.append` 為止，且不會觸發回覆。

=== "Python"

      ```python
      interaction = await client.aio.interactions.create(
          model="gemini-live-1",
          store=False,
          generation_config={
              "audio_config": {
                  "input_stream": "audio/pcm;rate=16000",
                  "vad_mode": "manual",
              },
          },
          api_version="v1beta",
      )

      async with client.aio.interactions.connect(
          interaction.id, api_version="v1beta"
      ) as session:
        await session.send({"event_type": "input.audio.activity_start"})
        # Stream PCM chunks with input.audio.append while the user holds talk...
        await session.send(
            {
                "event_type": "input.audio.append",
                "data": pcm_chunk_b64,
            }
        )
        await session.send({"event_type": "input.audio.activity_end"})
      ```

=== "JavaScript"

      ```javascript
      const interaction = await ai.interactions.create({
        model: "gemini-live-1",
        store: false,
        generation_config: {
          audio_config: {
            input_stream: "audio/pcm;rate=16000",
            vad_mode: "manual",
          },
        },
        api_version: "v1beta",
      });

      const session = await ai.interactions.connect(interaction.id, {
        transport: "websocket",
        api_version: "v1beta",
      });

      await session.send({ event_type: "input.audio.activity_start" });
      // Stream PCM chunks with input.audio.append while the user holds talk...
      await session.send({
        event_type: "input.audio.append",
        data: pcmChunkBase64,
      });
      await session.send({ event_type: "input.audio.activity_end" });
      ```



!!! warning " "

    手動 VAD 僅支援 `gemini-live-1` WebSocket 工作階段。`POST /v1beta/interactions` 在 `gemini-live-1` 上接受 `vad_mode: "manual"`，但呼叫 `POST /v1beta/interactions/{id}:webrtc` 會回傳 HTTP `400`（`INVALID_ARGUMENT`）。將自動 VAD 調整欄位（`start_of_speech_sensitivity`、`end_of_speech_sensitivity`、`prefix_padding_ms`、`silence_duration_ms`）與 `vad_mode: "manual"` 一併設定會回傳 `INVALID_ARGUMENT`，且 `gemini-live-duplex-1` 不支援手動 VAD 或自訂 VAD 參數。


## 處理伺服器重新連線 {#reconnection}

長時間運作的伺服器工作會定期重新啟動以進行維護。在正常關閉連線之前（WebSocket 代碼 `1000`，或 WebRTC 上的 DataChannel 關閉），伺服器會送出 `interaction.requires_reconnection` 事件。

重新連線是由**用戶端驅動**的（SDK 不會自動重新連線）。Live Interactions 直接以 `interaction.id` 恢復（不像 `BidiGenerateContent` 有獨立的 `sessionResumption` 控制代碼）。當你的接收迴圈看到 `interaction.requires_reconnection` 時，請等待目前的連線正常關閉，或呼叫 `session.detach()`，然後以 `interactions.connect` 對同一個 `interaction.id` 開啟一條新連線。

*   **WebSocket：** 呼叫 `interactions.connect` 會開啟一條新的 WebSocket，並自動送出 `interaction.connect`。在串流中途重新連線至一個溫熱的工作階段時，不會重新發出 `output.audio.start`；輸出音訊會直接以預設的 `audio/pcm;rate=24000` 格式，作為 `output.audio.append` 區塊恢復。
*   **WebRTC：** 保持你的本機 `MediaStream` 軌道存活（重新連線期間不要停止它們），呼叫 `session.detach()`，然後再次呼叫 `ai.interactions.connect(interactionId, { transport, api_version: "v1beta" })`。重複使用同一個 `InteractionWebRTCTransport` 執行個體（或傳入一個綁定到同一個 `MediaStream` 與 `<audio>` 元素的新執行個體），會拆除先前的 `RTCPeerConnection`，並執行一次全新的 `:webrtc` SDP offer／answer 交握。由於 `auth_tokens/...` 在到期前可重複使用，瀏覽器用戶端若 token 尚未到期，可以用同一個 token 重新連線（或視需要從你的後端核發一個新 token）。
*   **工作階段總時長：** Live Interactions 在伺服器端自動管理上下文壓縮，沒有 15 分鐘音訊或 2 分鐘音訊加影片的工作階段上限。個別連線會定期排空（每段串流最長 60 分鐘，伺服器維護期間通常更短）。由於 Live Interactions 要求 `"store": false`，單一 `interaction.id` 的記憶體內工作階段狀態在保持活躍時，最長可從建立起持續 **24 小時**，且無法在主機工作重新啟動後存續。沒有已連線的用戶端時，`gemini-live-1` 會將分離後的記憶體內狀態保留最長 **1 小時**（自動暫停閒置的串流），而閒置或分離的 `gemini-live-duplex-1` 工作階段則會在 **60 秒**的 `session_idle_timeout` 後終止。

=== "JavaScript (WebRTC)"

      ```javascript
      import { GoogleGenAI, InteractionWebRTCTransport } from "@google/genai";

      async function runWebRtcWithReconnect(authToken, interactionId, audioEl) {
        const ai = new GoogleGenAI({ apiKey: authToken, apiVersion: "v1beta" });
        const mediaStream = await navigator.mediaDevices.getUserMedia({
          audio: {
            echoCancellation: true,
            noiseSuppression: true,
            autoGainControl: true,
          },
        });
        const transport = new InteractionWebRTCTransport({
          mediaStream,
          audioElement: audioEl,
        });

        try {
          while (true) {
            let reconnect = false;
            // Each call performs a fresh :webrtc SDP offer/answer exchange.
            const session = await ai.interactions.connect(interactionId, {
              transport,
              api_version: "v1beta",
            });
            for await (const event of session.receive()) {
              if (event.event_type === "interaction.requires_reconnection") {
                reconnect = true;
                session.detach();
                break;
              }
              if (event.event_type === "interaction.completed") {
                return;
              }
              if (event.event_type === "error") {
                console.error("Server error:", event.error);
                return;
              }
            }
            if (!reconnect) return;
          }
        } finally {
          // Stop local tracks only when the session ends, not during reconnects.
          for (const track of mediaStream.getTracks()) track.stop();
        }
      }
      ```

=== "Python (WebSocket)"

      ```python
      async def run_with_reconnect(client, interaction_id: str) -> None:
        while True:
          reconnect = False
          async with client.aio.interactions.connect(
              interaction_id, api_version="v1beta"
          ) as session:
            async for event in session.receive():
              if event.event_type == "interaction.requires_reconnection":
                reconnect = True
                break
              if event.event_type == "interaction.completed":
                return
          if not reconnect:
            return
      ```

=== "JavaScript (WebSocket)"

      ```javascript
      async function runWithReconnect(ai, interactionId) {
        while (true) {
          let reconnect = false;
          const session = await ai.interactions.connect(interactionId, {
            transport: "websocket",
            api_version: "v1beta",
          });
          for await (const event of session.receive()) {
            if (event.event_type === "interaction.requires_reconnection") {
              reconnect = true;
              session.detach();
              break;
            }
            if (event.event_type === "interaction.completed") {
              return;
            }
          }
          if (!reconnect) return;
        }
      }
      ```


## REST 端點參考 {#rest-endpoints}

所有 Live Interactions HTTP 與 WebSocket 端點都在 `https://generativelanguage.googleapis.com/v1beta` 之下運作（WebSocket 使用 `wss://`）。


| 方法與路徑 | 驗證 | 用途 |
| --- | --- | --- |
| `POST /v1beta/interactions` | API 金鑰 | 省略 `input` 時建立一個 live interaction；傳入 `input` 並設定 `input_mode: "silent"` 時，則在 `gemini-live-1` 與 `gemini-live-duplex-1` 上靜默植入初始上下文。設定 `model`、`"store": false`，以及選用的 `system_instruction`、`tools` 與 `generation_config`。回傳 `{ "id": "..." }`。 |
| `POST /v1beta/interactions/{id}/auth_tokens` | API 金鑰 | 核發一個以 `{id}` 為範圍、可重複使用的短期 token。選用的本文為 `{ "expire_time": "<RFC3339>" }`（預設 30 分鐘，最長 20 小時）。回傳 `{ "auth_token": "auth_tokens/...", "expires_at": "..." }`。 |
| `DELETE /v1beta/interactions/{id}/auth_tokens/{token}` | API 金鑰 | 撤銷 `{id}` 的一個有效短期 token。在 `{token}` 中傳入 64 個字元的十六進位後綴。 |
| `POST /v1beta/interactions/{id}:webrtc` | `auth_token` 或 API 金鑰 | 以用戶端 SDP offer（`{ "offer_sdp": "..." }`）交換伺服器 SDP answer（`{ "answer_sdp": "..." }`），以建立 RTP 媒體軌道與 `"events"` DataChannel。 |
| `WSS /v1beta/interactions/live` | `x-goog-api-key` 標頭或 `?auth_token=...` | 用於原始 JSON 用戶端與伺服器事件的雙向 WebSocket 串流。以 `interaction.connect` 連線至預先建立的工作階段，或以 `interaction.create` 直接建立。 |


## 傳輸事件參考 {#wire-events}

### 用戶端傳送至伺服器的事件 {#client-events}


| 事件類型 | 傳輸方式 | 關鍵欄位與用途 |
| --- | --- | --- |
| `interaction.create` | WebSocket | 直接透過 WebSocket 建立一個 live 工作階段（`model`、`"store": false`、`system_instruction`、`tools`、`generation_config`）。若已透過 REST 預先建立並呼叫 `interactions.connect`，則不需要此事件。 |
| `interaction.connect` | WebSocket | 將一個 WebSocket 用戶端附加到預先建立的 interaction（`id`）。由 `interactions.connect` 自動送出。 |
| `interaction.update` | WebSocket、WebRTC（僅 API 金鑰） | 在 `gemini-live-1` 上，於工作階段中途覆寫 `system_instruction` 或 `tools`（在 `"low"`／`"medium"`／`"high"` 思考模式下，須在設定時至少宣告一個自訂函式，才能在工作階段中途更新工具）。在 `gemini-live-duplex-1` 上，會拒絕 `system_instruction` 與 `google_search` 更新，但僅更新自訂函式 `tools` 則會被接受。在 `auth_tokens/...` 工作階段上會被拒絕。 |
| `interaction.complete` | WebSocket、WebRTC | 要求在伺服器上正常完成該 interaction。關閉前請等待 `interaction.completed`。 |
| `interaction.cancel` | WebSocket、WebRTC | 中止進行中的推論，並立即結束該 interaction。 |
| `interaction.disconnect` | WebSocket、WebRTC | 分離本機用戶端連線，但不立即結束伺服器端的 interaction（`gemini-live-1` 將分離後的狀態保留最長 1 小時；`gemini-live-duplex-1` 會在 60 秒的 `session_idle_timeout` 後終止）。 |
| `input` | WebSocket、WebRTC | 送出一個獨立的文字或內嵌多模態回合（`content`）。僅 `gemini-live-1` 支援。 |
| `input.audio.append` | 僅 WebSocket | 串流一個 base64 編碼的 16 kHz 16 位元單聲道 PCM 區塊（`data`）。格式透過 `generation_config.audio_config.input_stream` 設定。 |
| `input.audio.activity_start` | 僅 WebSocket | 在 `gemini-live-1` 的 `vad_mode: "manual"` 下，標記使用者語音的開始。 |
| `input.audio.activity_end` | 僅 WebSocket | 在 `gemini-live-1` 的 `vad_mode: "manual"` 下，標記使用者語音的結束並觸發回覆。 |
| `input.audio.stop` | 僅 WebSocket | 在 `gemini-live-1` 上表示選用的麥克風暫停或靜音，且不觸發手動 VAD 回合。請避免在 `gemini-live-duplex-1` 上使用。 |
| `input.video.append` | WebSocket、WebRTC | 以最高 1 FPS 串流一個 base64 JPEG 影片或螢幕幀（`mime_type: "image/jpeg"`、`data`、選用的 `stream_id`）。 |
| `function_result` | WebSocket、WebRTC | 回傳一個用戶端工具呼叫的結果（`call_id`、`name`、`is_error`、`result`）。 |


### 伺服器傳送至用戶端的事件 {#server-events}


| 事件類型 | 關鍵欄位與用途 |
| --- | --- |
| `interaction.created` | 確認已透過 WebSocket 建立 live 工作階段（`interaction_id`）。 |
| `interaction.connected` | 確認用戶端已附加到一個既有的 live interaction，透過 WebSocket 或 WebRTC `"events"` DataChannel（省略 `interaction_id`）。 |
| `interaction.status_update` | 回報生命週期狀態轉換（`status`：`"in_progress"`、`"requires_action"`、`"idle"`、`"completed"`、`"failed"`、`"cancelled"`）。在依時長計費的模型（`gemini-live-duplex-1`）上，也會帶有累計用量統計。 |
| `interaction.requires_reconnection` | 警告目前的伺服器工作正在排空。在目前的連線正常關閉（代碼 `1000`）或分離後，以同一個 `interaction.id` 用 `interaction.connect` 重新連線。 |
| `interaction.completed` / `interaction.cancelled` | 終端生命週期確認，確認該 interaction 已在伺服器上結束（在依時長計費的模型上，也帶有最終的累計用量）。 |
| `output.audio.start` / `.append` / `.stop` | 透過 WebSocket 串流 24 kHz 16 位元單聲道 PCM 音訊（`mime_type`、`stream_id`、base64 `data`）。`output.audio.stop` 結束的是個別的輸出音訊串流，而非整個多段思考回合；當 `thinking_level` 為 `"low"`、`"medium"` 或 `"high"` 時，請等待 `status: "idle"` 的 `interaction.status_update` 來偵測回合完成。 |
| `output.transcript.start` / `.delta` / `.stop` | 串流增量逐字稿，以 `transcript_id`、`source`（`"user"` 或 `"model"`）、`transcription_type`（`"interim"` 或 `"final"`）與 `text` 為鍵。 |
| `output.interrupted` | 表示使用者語音打斷了模型輸出，讓用戶端可以清除已緩衝的音訊。在 `gemini-live-1` 上發出；在 `gemini-live-duplex-1` 上刻意省略。 |
| `function_call` | 要求非同步執行一個已宣告的用戶端工具（`call_id`、`name`、`arguments`）。 |
| `step.start` / `step.delta` / `step.stop` | 串流結構化的執行步驟更新（例如發出時的思考或文字增量）。工作階段也可以發出 `step.*` 事件，回顯用戶端的使用者輸入或影片幀（或在 WebRTC 上發出空的 `step.start` / `step.stop` 包裝）；請安全地忽略無法辨識或非模型的 `step.*` 事件。 |
| `usage_update` | 在依 token 計費的模型（`gemini-live-1`）上，回報每個回合的增量 token 用量差異。依時長計費的模型（`gemini-live-duplex-1`）不發出原始的 `usage_update` 事件，而是改在 `interaction.status_update` 與終端事件上回報累計用量。 |
| `error` | 傳遞通訊協定或執行階段錯誤（`error.code`、`error.message`）。 |


## 限制 {#limitations}

*   **儲存與工作階段保留：** Live Interactions 工作階段要求 `"store": false`，且不支援 `previous_interaction_id` 或跨工作階段的持久化（`gemini-live-1` 與 `gemini-live-duplex-1` 都支援在建立時傳入 `input` 並設定 `input_mode: "silent"`，以靜默植入歷史）。ZDR 指引請參閱[零資料保留](/docs/zdr/)。
*   **第三方語音外掛程式：** 若要使用[第三方合作夥伴整合](/docs/live-api/#partner-integrations)，請在 `BidiGenerateContent` 上使用 [Gemini Live 1](/docs/live-api/get-started-sdk/) 或 [Gemini 4 Live](/docs/models/gemini-4-live/)。
*   **內嵌多模態輸入：** 在 `gemini-live-1` 上，獨立的 `input` 回合僅支援文字與內嵌的 base64 媒體（不支援 File API URI）。`gemini-live-duplex-1` 支援串流音訊、1 FPS 影片，以及建立時靜默植入歷史（`input` + `input_mode: "silent"`），但不支援工作階段中途的獨立文字回合。
*   **連線存續時間與閒置行為：** Live Interactions 沒有 15 分鐘音訊或 2 分鐘音訊加影片的上限，但個別連線會定期排空（務必處理 `interaction.requires_reconnection`，以重新連線至同一個活躍的 `interaction.id`）。記憶體內的工作階段狀態在保持活躍時，最長可從建立起持續 24 小時，且無法在主機工作重新啟動後存續。在 `gemini-live-1` 上，閒置的連線會自動暫停底層的模型串流，並在新的用戶端輸入時恢復；分離後的記憶體內狀態在沒有已連線用戶端時，最長保留 **1 小時**。在 `gemini-live-duplex-1` 上，閒置或分離的工作階段會在 **60 秒**的 `session_idle_timeout` 後終止（直接使用 WebSocket 的用戶端必須持續串流全零 PCM 保活區塊，讓全雙工推論不會停滯或逾時）。
*   **單一活躍用戶端：** 每個 live `interaction.id` 一次只允許一個附加的傳輸。重新連線前，請等待先前的連線關閉或分離。

## 後續步驟 {#whats-next}

*   在[全雙工指南（Gemini Live Duplex 1）](/docs/live-api/duplex/)中了解全雙工對等設計模式、即時字幕與 WebSocket 靜音保活。
*   在[選擇 Live 模型](/docs/live-api/#choose-a-model)與 [Live API 功能](/docs/live-api/capabilities/#model-comparison)中並排比較模型。
*   檢視 [Gemini Live 1](/docs/models/gemini-live-1/) 與 [Gemini Live Duplex 1](/docs/models/gemini-live-duplex-1/) 的模型規格與限制。
*   瀏覽 [Gemini Live API 範例儲存庫](https://github.com/google-gemini/gemini-live-api-examples)中的 WebRTC 與 WebSocket 入門應用程式。
