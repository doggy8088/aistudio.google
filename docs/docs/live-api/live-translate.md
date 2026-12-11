# 使用 Gemini Live API 即時翻譯

Gemini Live API 支援以
[`gemini-4-live-translate`](/docs/models/gemini-4-live-translate/)
模型，在 70 多種語言之間進行低延遲的即時語音對語音翻譯。只要為 Live API 設定翻譯參數，你就能串流輸入一種語言的音訊，並收到另一種語言的翻譯音訊輸出，實現流暢的即時語音對語音翻譯。

[在 AI Studio 中試用](https://aistudio.google.com/live?model=gemini-4-live-translate)

[從 GitHub 複製範例應用程式](https://github.com/google-gemini/gemini-live-api-examples)

[使用程式設計代理技能](/docs/coding-agents/#gemini-live-api-dev)

## Live 代理與 Live 翻譯的差異 {#live-agent-vs-live-translation}

兩者都使用 Live API，但 Live Translation 的心智模型與對話式即時代理互動不同。

| Live 代理 | Live 翻譯 |
| :--- | :--- |
| **模型扮演助理的角色。** 它會聆聽、推理，並代替你執行動作。 | **模型扮演口譯員的角色。** 它如同即時翻譯管線般運作。 |
| **採用輪流互動。** 仰賴停頓、意圖偵測，並處理插話。 | **採用連續串流處理。** 說話者講話時即同步翻譯，不等待輪次。 |
| **支援工具與代理。** 原生支援函式呼叫、Google 搜尋與指令。 | **僅支援翻譯。** 純粹的低延遲翻譯；支援以系統指令引導翻譯，但不支援工具。 |
| **完整多模態。** 支援文字、音訊、影片與圖片輸入。 | **音訊受限。** 輸入僅限音訊，以確保嚴格的即時延遲門檻。 |
| **細緻的設定。** 使用生成、語音、工具與系統指令等設定。 | **簡化的設定。** 設定 `target_language_code`、`echo_target_language`、選用的 `speech_config`（預設語音），以及選用的 `system_instruction`。 |

## 開始使用 {#get-started}

以下範例示範如何初始化用戶端、以翻譯設定連線至 Live API、從檔案（`sample_16k.pcm`）串流 16kHz、16 位元、單聲道 PCM 音訊、接收翻譯後的音訊與轉錄文字，並乾淨地關閉工作階段。


!!! note " "

      Live API 工作階段會在**用戶端閒置 120 秒**後自動關閉（WebSocket `1008`、HTTP `409 ABORTED`）。請務必在設定完成後立即開始串流音訊，並在結束時關閉工作階段。請參閱[工作階段生命週期與閒置逾時](/docs/live-api/live-translate/#session-lifecycle)。


=== "Python"

      ```python
      import asyncio
      import contextlib
      from pathlib import Path
      from google import genai
      from google.genai import types

      client = genai.Client(http_options={"api_version": "v1beta"})

      model = "gemini-4-live-translate"
      config = types.LiveConnectConfig(
          response_modalities=["AUDIO"],
          input_audio_transcription=types.AudioTranscriptionConfig(),
          output_audio_transcription=types.AudioTranscriptionConfig(),
          translation_config=types.TranslationConfig(
              target_language_code="pl",
              echo_target_language=True,
          ),
      )

      # 16kHz, 16-bit (2 bytes/sample), mono PCM: 100ms = 3,200 bytes
      CHUNK_SIZE = 3200
      CHUNK_DURATION_SECONDS = 0.1


      async def receive_loop(session):
          # Wrap session.receive() in a loop so the task continues receiving across
          # multiple turns or pauses until cancelled or the session closes.
          while True:
              async for response in session.receive():
                  if response.go_away:
                      print(f"Server GoAway received; time left: {response.go_away.time_left}")
                  if response.server_content:
                      if (
                          response.server_content.input_transcription
                          and response.server_content.input_transcription.text
                      ):
                          print(f"Input transcript: {response.server_content.input_transcription.text}")
                      if (
                          response.server_content.output_transcription
                          and response.server_content.output_transcription.text
                      ):
                          print(f"Output transcript: {response.server_content.output_transcription.text}")
                      if response.server_content.model_turn:
                          for part in response.server_content.model_turn.parts:
                              if part.inline_data:
                                  audio_data = part.inline_data.data
                                  # Play or process the 24kHz PCM translated audio chunk
                                  print(f"Received audio chunk ({len(audio_data)} bytes)")


      async def main():
          pcm_data = Path("sample_16k.pcm").read_bytes()

          async with client.aio.live.connect(model=model, config=config) as session:
              print("Session started with translation")
              receiver = asyncio.create_task(receive_loop(session))
              try:
                  for i in range(0, len(pcm_data), CHUNK_SIZE):
                      if receiver.done():
                          break
                      chunk = pcm_data[i : i + CHUNK_SIZE]
                      await session.send_realtime_input(
                          audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
                      )
                      await asyncio.sleep(CHUNK_DURATION_SECONDS)

                  if not receiver.done():
                      # Signal end of the current audio stream and allow final output to arrive
                      await session.send_realtime_input(audio_stream_end=True)
                      await asyncio.sleep(5)
              finally:
                  receiver.cancel()
                  with contextlib.suppress(asyncio.CancelledError):
                      await receiver
              # Exiting the async context manager closes the WebSocket cleanly (1000)


      if __name__ == "__main__":
          asyncio.run(main())
      ```

=== "JavaScript"

      ```javascript
      import fs from 'node:fs';
      import { GoogleGenAI, Modality } from '@google/genai';

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: 'v1beta' } });
      const model = 'gemini-4-live-translate';
      const config = {
        responseModalities: [Modality.AUDIO],
        inputAudioTranscription: {},
        outputAudioTranscription: {},
        translationConfig: {
          targetLanguageCode: 'pl',
          echoTargetLanguage: true,
        },
      };

      // 16kHz, 16-bit (2 bytes/sample), mono PCM: 100ms = 3,200 bytes
      const CHUNK_SIZE = 3200;
      const CHUNK_DURATION_MS = 100;
      const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

      async function main() {
        const pcmData = fs.readFileSync('sample_16k.pcm');
        let closed = false;

        const session = await ai.live.connect({
          model,
          config,
          callbacks: {
            onopen: () => console.debug('Opened'),
            onmessage: (message) => {
              if (message.goAway) {
                console.warn('Server GoAway received; time left:', message.goAway.timeLeft);
              }
              const content = message.serverContent;
              if (content?.inputTranscription?.text) {
                console.log('Input transcript:', content.inputTranscription.text);
              }
              if (content?.outputTranscription?.text) {
                console.log('Output transcript:', content.outputTranscription.text);
              }
              if (content?.modelTurn?.parts) {
                for (const part of content.modelTurn.parts) {
                  if (part.inlineData) {
                    const audioBytes = Buffer.from(part.inlineData.data, 'base64');
                    // Play or process the 24kHz PCM translated audio chunk
                    console.debug(`Received audio chunk (${audioBytes.length} bytes)`);
                  }
                }
              }
            },
            onerror: (e) => console.error('Error:', e.message),
            onclose: (e) => {
              closed = true;
              console.debug(`Closed (code=${e.code}, reason=${e.reason})`);
            },
          },
        });

        console.debug('Session started with translation');
        try {
          for (let offset = 0; offset < pcmData.length; offset += CHUNK_SIZE) {
            if (closed) {
              break;
            }
            const chunk = pcmData.subarray(offset, offset + CHUNK_SIZE);
            session.sendRealtimeInput({
              audio: {
                data: chunk.toString('base64'),
                mimeType: 'audio/pcm;rate=16000',
              },
            });
            await sleep(CHUNK_DURATION_MS);
          }

          if (!closed) {
            // Signal end of the current audio stream and allow final output to arrive
            session.sendRealtimeInput({ audioStreamEnd: true });
            await sleep(5000);
          }
        } finally {
          if (!closed) {
            session.close();
          }
        }
      }

      await main();
      ```

=== "WebSockets"

      ```javascript
      import fs from 'node:fs';

      const API_KEY = process.env.GEMINI_API_KEY;
      const MODEL_NAME = 'gemini-4-live-translate';
      const WS_URL = `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=${API_KEY}`;

      // 16kHz, 16-bit (2 bytes/sample), mono PCM: 100ms = 3,200 bytes
      const CHUNK_SIZE = 3200;
      const CHUNK_DURATION_MS = 100;
      const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

      const pcmData = fs.readFileSync('sample_16k.pcm');
      const websocket = new WebSocket(WS_URL);

      async function streamAudioAndClose() {
        for (let offset = 0; offset < pcmData.length; offset += CHUNK_SIZE) {
          if (websocket.readyState !== WebSocket.OPEN) {
            return;
          }
          const chunk = pcmData.subarray(offset, offset + CHUNK_SIZE);
          websocket.send(JSON.stringify({
            realtimeInput: {
              audio: {
                data: chunk.toString('base64'),
                mimeType: 'audio/pcm;rate=16000',
              },
            },
          }));
          await sleep(CHUNK_DURATION_MS);
        }

        if (websocket.readyState === WebSocket.OPEN) {
          websocket.send(JSON.stringify({ realtimeInput: { audioStreamEnd: true } }));
          await sleep(5000);
          websocket.close(1000, 'Done');
        }
      }

      websocket.onopen = () => {
        console.log('WebSocket Connected');

        const setupMessage = {
          setup: {
            model: `models/${MODEL_NAME}`,
            inputAudioTranscription: {},
            outputAudioTranscription: {},
            generationConfig: {
              responseModalities: ['AUDIO'],
              translationConfig: {
                targetLanguageCode: 'pl',
                echoTargetLanguage: true,
              },
            },
          },
        };
        websocket.send(JSON.stringify(setupMessage));
      };

      websocket.onmessage = async (event) => {
        const raw = typeof event.data === 'string' ? event.data : await event.data.text();
        const response = JSON.parse(raw);

        if (response.setupComplete) {
          streamAudioAndClose().catch((err) => {
            console.error('Streaming error:', err);
            if (websocket.readyState === WebSocket.OPEN) {
              websocket.close(1000, 'Streaming error');
            }
          });
          return;
        }

        if (response.goAway) {
          console.warn('Server GoAway received; time left:', response.goAway.timeLeft);
        }

        if (response.serverContent) {
          const content = response.serverContent;
          if (content.inputTranscription?.text) {
            console.log('Input transcript:', content.inputTranscription.text, `(${content.inputTranscription.languageCode ?? 'unknown'})`);
          }
          if (content.outputTranscription?.text) {
            console.log('Output transcript:', content.outputTranscription.text, `(${content.outputTranscription.languageCode ?? 'unknown'})`);
          }
          if (content.modelTurn?.parts) {
            for (const part of content.modelTurn.parts) {
              if (part.inlineData) {
                const audioBytes = Buffer.from(part.inlineData.data, 'base64');
                // Play or process the 24kHz PCM translated audio chunk
                console.debug(`Received audio chunk (${audioBytes.length} bytes)`);
              }
            }
          }
        }
      };

      websocket.onerror = (event) => {
        console.error('WebSocket error:', event.message ?? event);
      };

      websocket.onclose = (event) => {
        console.log(`WebSocket closed (code=${event.code}, reason=${event.reason})`);
      };
      ```


## 傳送音訊 {#sending-audio}

若要串流語音輸入進行翻譯，請傳送原始、小端序的 16 位元 PCM 音訊。

* **輸入音訊格式**：原始 16 位元 PCM、16kHz（單聲道、小端序）。
* **輸出音訊格式**：原始 16 位元 PCM、24kHz（單聲道、小端序）。
* **區塊大小與延遲**：以 100ms 為單位傳送音訊。


!!! note " "

      翻譯僅支援音訊輸入，不支援文字輸入。


以下範例示範如何將音訊區塊傳送至工作階段。


=== "Python"

      ```python
      # Assuming 'chunk' is your raw PCM audio bytes
      await session.send_realtime_input(
          audio=types.Blob(
              data=chunk,
              mime_type="audio/pcm;rate=16000"
          )
      )
      ```

=== "JavaScript"

      ```javascript
      // Assuming 'chunk' is a Buffer of raw PCM audio
      session.sendRealtimeInput({
        audio: {
          data: chunk.toString('base64'),
          mimeType: 'audio/pcm;rate=16000'
        }
      });
      ```

=== "WebSockets"

      ```javascript
      // Assuming 'chunk' is a Buffer of raw PCM audio
      function sendAudioChunk(chunk) {
        if (websocket.readyState === WebSocket.OPEN) {
          const audioMessage = {
            realtimeInput: {
              audio: {
                data: chunk.toString('base64'),
                mimeType: 'audio/pcm;rate=16000'
              }
            }
          };
          websocket.send(JSON.stringify(audioMessage));
        }
      }
      ```


## 設定 {#configuration}

若要啟用翻譯，必須在工作階段設定期間，於 `generationConfig` 中指定 `translationConfig`。

### Setup 訊息設定 {#setup-message-configuration}

`setup` 訊息支援 [`systemInstruction`](/docs/live-api/live-translate/#system-instructions)，可在工作階段開始時提供自訂的翻譯上下文（例如詞彙表、術語與語體）。

`setup` 訊息也支援下列欄位，用來啟用轉錄：

* **`inputAudioTranscription`**：一個物件，存在時可讓模型送出輸入音訊的文字轉錄。
* **`outputAudioTranscription`**：一個物件，存在時可讓模型送出輸出（翻譯後）音訊的文字轉錄。

`translationConfig` 支援下列欄位：

* **`targetLanguageCode`**：你希望模型翻譯成的語言的 [BCP-47 語言代碼](/docs/live-api/live-translate/#supported-languages)（例如波蘭語為 `"pl"`、西班牙語為 `"es"`）。預設為 `"en"`。
* **`echoTargetLanguage`**：一個布林值，指出輸入音訊本身已是目標語言時應如何處理。設為 `true` 時，模型會回放（鸚鵡式重述）已是目標語言的輸入音訊；設為 `false` 時，當輸入語音已是目標語言，模型會保持靜默。預設為 `false`。

在 `generationConfig` 中，作為 `translationConfig` 的同層欄位，你也可以設定 `speechConfig`：

* **`speechConfig.voiceConfig.prebuiltVoiceConfig.voiceName`**（選用）：擴充語音庫（超過 2,000 種預設語音）中某個預設語音的名稱，將用於工作階段中所有的翻譯音訊。省略時，模型預設會使用即時聲音複製，還原每位說話者的語氣、節奏與音調。透過 Voices API（`POST /v1beta/voices`）建立的語音不受支援。

以下是 setup 訊息結構的範例：

```json
{
  "setup": {
    "model": "models/gemini-4-live-translate",
    "systemInstruction": {
      "parts": [
        {
          "text": "Translate for a conference audience using formal Spanish (usted/ustedes). Always translate 'deployment pipeline' as 'canalización de despliegue' and keep product names like 'Cloud Run' untranslated."
        }
      ]
    },
    "inputAudioTranscription": {},
    "outputAudioTranscription": {},
    "generationConfig": {
      "responseModalities": [
        "AUDIO"
      ],
      "translationConfig": {
        "targetLanguageCode": "es",
        "echoTargetLanguage": false
      }
    }
  }
}
```

### 為翻譯音訊選擇語音 {#choosing-a-voice}

預設情況下，Gemini 4 Live Translate 會使用即時聲音複製，還原每位說話者的語氣、節奏與音調。若要在長時間的工作階段中使用一致的語音，請在設定時於 `speech_config`（`speechConfig`）中，從擴充語音庫（超過 2,000 種預設語音）挑選一個預設語音。在 [Google AI Studio](https://aistudio.google.com/live?model=gemini-4-live-translate) 中瀏覽預設語音，或以程式列出：`client.voices.list(type_=["prebuilt"])`（`ai.voices.list({ type: ["prebuilt"] })`／`GET /v1beta/voices?type=prebuilt`）。必須以 `prebuilt` 篩選，因為未篩選的 `voices.list()` 也會回傳透過 Voices API（`POST /v1beta/voices`）建立的自訂語音，而 `gemini-4-live-translate` 不支援這類語音（在工作階段設定時傳入 `voice_...` ID 或 `voicekey_...` 會以 `400 INVALID_ARGUMENT` 失敗）。

設定預設語音後，模型會在整個工作階段中對每位說話者使用該語音。串流中途無法變更語音。若需要以聲音區分多位說話者，請保留預設的即時聲音複製。轉錄、`echo_target_language` 與定價皆維持不變。


=== "Python"

      ```python
      import asyncio
      import contextlib
      from pathlib import Path
      from google import genai
      from google.genai import types

      client = genai.Client(http_options={"api_version": "v1beta"})

      model = "gemini-4-live-translate"
      config = types.LiveConnectConfig(
          response_modalities=["AUDIO"],
          input_audio_transcription=types.AudioTranscriptionConfig(),
          output_audio_transcription=types.AudioTranscriptionConfig(),
          translation_config=types.TranslationConfig(
              target_language_code="es",
              echo_target_language=False,
          ),
          speech_config=types.SpeechConfig(
              voice_config=types.VoiceConfig(
                  prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Kore")
              )
          ),
      )

      CHUNK_SIZE = 3200  # 100ms of 16kHz, 16-bit mono PCM
      CHUNK_DURATION_SECONDS = 0.1


      async def receive_loop(session):
          while True:
              async for response in session.receive():
                  if response.go_away:
                      print(f"Server GoAway received; time left: {response.go_away.time_left}")
                  if response.server_content and response.server_content.model_turn:
                      for part in response.server_content.model_turn.parts:
                          if part.inline_data:
                              audio_data = part.inline_data.data  # 24 kHz PCM in the selected voice
                              print(f"Received audio chunk ({len(audio_data)} bytes)")


      async def main():
          pcm_data = Path("sample_16k.pcm").read_bytes()

          async with client.aio.live.connect(model=model, config=config) as session:
              receiver = asyncio.create_task(receive_loop(session))
              try:
                  for i in range(0, len(pcm_data), CHUNK_SIZE):
                      if receiver.done():
                          break
                      chunk = pcm_data[i : i + CHUNK_SIZE]
                      await session.send_realtime_input(
                          audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
                      )
                      await asyncio.sleep(CHUNK_DURATION_SECONDS)

                  if not receiver.done():
                      await session.send_realtime_input(audio_stream_end=True)
                      await asyncio.sleep(5)
              finally:
                  receiver.cancel()
                  with contextlib.suppress(asyncio.CancelledError):
                      await receiver


      if __name__ == "__main__":
          asyncio.run(main())
      ```

=== "JavaScript"

      ```javascript
      import fs from 'node:fs';
      import { GoogleGenAI, Modality } from '@google/genai';

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: 'v1beta' } });
      const model = 'gemini-4-live-translate';
      const config = {
        responseModalities: [Modality.AUDIO],
        inputAudioTranscription: {},
        outputAudioTranscription: {},
        translationConfig: {
          targetLanguageCode: 'es',
          echoTargetLanguage: false,
        },
        speechConfig: {
          voiceConfig: {
            prebuiltVoiceConfig: { voiceName: 'Kore' },
          },
        },
      };

      const CHUNK_SIZE = 3200; // 100ms of 16kHz, 16-bit mono PCM
      const CHUNK_DURATION_MS = 100;
      const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

      async function main() {
        const pcmData = fs.readFileSync('sample_16k.pcm');
        let closed = false;

        const session = await ai.live.connect({
          model,
          config,
          callbacks: {
            onopen: () => console.debug('Opened'),
            onmessage: (message) => {
              if (message.goAway) {
                console.warn('Server GoAway received; time left:', message.goAway.timeLeft);
              }
              const parts = message.serverContent?.modelTurn?.parts ?? [];
              for (const part of parts) {
                if (part.inlineData) {
                  const audioBytes = Buffer.from(part.inlineData.data, 'base64');
                  // 24 kHz PCM translated audio in the selected voice
                  console.debug(`Received audio chunk (${audioBytes.length} bytes)`);
                }
              }
            },
            onerror: (e) => console.error('Error:', e.message),
            onclose: (e) => {
              closed = true;
              console.debug(`Closed (code=${e.code}, reason=${e.reason})`);
            },
          },
        });

        try {
          for (let offset = 0; offset < pcmData.length; offset += CHUNK_SIZE) {
            if (closed) {
              break;
            }
            const chunk = pcmData.subarray(offset, offset + CHUNK_SIZE);
            session.sendRealtimeInput({
              audio: {
                data: chunk.toString('base64'),
                mimeType: 'audio/pcm;rate=16000',
              },
            });
            await sleep(CHUNK_DURATION_MS);
          }

          if (!closed) {
            session.sendRealtimeInput({ audioStreamEnd: true });
            await sleep(5000);
          }
        } finally {
          if (!closed) {
            session.close();
          }
        }
      }

      await main();
      ```

=== "WebSockets"

      ```json
      {
        "setup": {
          "model": "models/gemini-4-live-translate",
          "inputAudioTranscription": {},
          "outputAudioTranscription": {},
          "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
              "voiceConfig": {
                "prebuiltVoiceConfig": {
                  "voiceName": "Kore"
                }
              }
            },
            "translationConfig": {
              "targetLanguageCode": "es",
              "echoTargetLanguage": false
            }
          }
        }
      }
      ```


### 系統指令 {#system-instructions}

你可以在工作階段設定時傳入 `system_instruction`（在 WebSockets 中為 `systemInstruction`），引導模型如何翻譯語音。使用系統指令來指定：

* **自訂術語與詞彙表**：定義特定產業術語、品牌名稱或技術行話應如何翻譯（例如將 `"deployment pipeline"` 譯為 `"canalización de despliegue"`，或讓 `"Cloud Run"` 等產品名稱保持不譯）。
* **正式程度與語體**：指定目標語氣、人稱形式或聽眾情境（例如在簡報中使用正式的單數或複數稱謂）。
* **說話者與受話者上下文**：提供情境與參與者的背景資訊，讓模型準確保留直接稱謂。


!!! note " "

      系統指令只能在初始的 `setup` 訊息中設定。不支援在工作階段中途更新系統指令（包括透過 `clientContent` 或 `realtimeInput` 文字訊息）；若要變更系統指令，請開啟新的工作階段。此外，僅支援引導翻譯行為且與 `target_language_code` 相符的指令——與 `target_language_code` 衝突、改變輸出格式，或要求模型執行非翻譯工作的指令不受支援，可能被忽略或降低翻譯輸出品質。


=== "Python"

      ```python
      config = types.LiveConnectConfig(
          response_modalities=["AUDIO"],
          system_instruction=(
              "You are translating a live conference presentation into Spanish. "
              "Use formal address (usted/ustedes), always translate "
              "'deployment pipeline' as 'canalización de despliegue', and keep "
              "product names like 'Cloud Run' untranslated."
          ),
          input_audio_transcription=types.AudioTranscriptionConfig(),
          output_audio_transcription=types.AudioTranscriptionConfig(),
          translation_config=types.TranslationConfig(
              target_language_code="es",
              echo_target_language=False,
          ),
      )
      ```

=== "JavaScript"

      ```javascript
      const config = {
        responseModalities: [Modality.AUDIO],
        systemInstruction:
          "You are translating a live conference presentation into Spanish. " +
          "Use formal address (usted/ustedes), always translate " +
          "'deployment pipeline' as 'canalización de despliegue', and keep " +
          "product names like 'Cloud Run' untranslated.",
        inputAudioTranscription: {},
        outputAudioTranscription: {},
        translationConfig: {
          targetLanguageCode: 'es',
          echoTargetLanguage: false,
        },
      };
      ```

=== "WebSockets"

      ```javascript
      const setupMessage = {
        setup: {
          model: `models/${MODEL_NAME}`,
          systemInstruction: {
            parts: [
              {
                text:
                  "You are translating a live conference presentation into Spanish. " +
                  "Use formal address (usted/ustedes), always translate " +
                  "'deployment pipeline' as 'canalización de despliegue', and keep " +
                  "product names like 'Cloud Run' untranslated.",
              },
            ],
          },
          inputAudioTranscription: {},
          outputAudioTranscription: {},
          generationConfig: {
            responseModalities: ['AUDIO'],
            translationConfig: {
              targetLanguageCode: 'es',
              echoTargetLanguage: false,
            },
          },
        },
      };
      websocket.send(JSON.stringify(setupMessage));
      ```


## 在用戶端應用程式中使用臨時 token {#ephemeral-tokens-for-client-side-applications}

對於用戶端對伺服器的應用程式，你可以使用[臨時 token](/docs/live-api/ephemeral-tokens/)（目前為 `v1beta`），避免暴露你的 API 金鑰。

將臨時 token 用於 Live Translation 時：

1. 你必須使用 `v1beta` 端點。
2. **鎖定設定**：預設情況下，你應在伺服器上的 token 建立限制中指定
   `translationConfig`（以及選用的 `systemInstruction`）。當設定了
   `live_connect_constraints` 但未設定
   `lock_additional_fields` 時，伺服器會鎖定整個 `setup` 設定，並忽略用戶端在連線時傳入的任何 `system_instruction` 或 `translationConfig` 欄位。
3. **解除鎖定設定**：若你想在用戶端設定 `translationConfig` 或
   `system_instruction`（例如讓使用者自行選擇目標語言或自訂術語），請在 token 建立要求中省略這些欄位，改為設定 `"lock_additional_fields": []`。如此只會鎖定伺服器上指定的欄位，其餘欄位則開放由用戶端設定。

### 建立受限制的臨時 token {#creating-a-constrained-ephemeral-token}

以下範例示範如何建立附帶翻譯限制的臨時 token。


=== "Python"

      ```python
      import datetime
      from google import genai

      now = datetime.datetime.now(tz=datetime.timezone.utc)

      client = genai.Client(http_options={"api_version": "v1beta"})

      token = client.auth_tokens.create(
          config={
              'uses': 1,
              'expire_time': now + datetime.timedelta(minutes=30),
              'live_connect_constraints': {
                  'model': 'gemini-4-live-translate',
                  'config': {
                      'response_modalities': ['AUDIO'],
                      'input_audio_transcription': {},
                      'output_audio_transcription': {},
                      'translation_config': {
                          'target_language_code': 'pl',
                          'echo_target_language': True,
                      },
                  },
              },
          }
      )
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
      const expireTime = new Date(Date.now() + 30 * 60 * 1000).toISOString();

      const token = await client.authTokens.create({
          config: {
              uses: 1,
              expireTime: expireTime,
              liveConnectConstraints: {
                  model: 'gemini-4-live-translate',
                  config: {
                      responseModalities: ['AUDIO'],
                      inputAudioTranscription: {},
                      outputAudioTranscription: {},
                      translationConfig: {
                          targetLanguageCode: 'pl',
                          echoTargetLanguage: true
                      }
                  }
              },
          },
      });
      ```

=== "REST"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/auth_tokens" \
        -H "x-goog-api-key: ${GEMINI_API_KEY}" \
        -H "Content-Type: application/json" \
        -d '{
          "uses": 1,
          "expireTime": "YYYY-MM-DDTHH:MM:SSZ",
          "bidiGenerateContentSetup": {
            "model": "models/gemini-4-live-translate",
            "inputAudioTranscription": {},
            "outputAudioTranscription": {},
            "generationConfig": {
              "responseModalities": ["AUDIO"],
              "translationConfig": {
                "targetLanguageCode": "pl",
                "echoTargetLanguage": true
              }
            }
          }
        }'
      ```


## 工作階段生命週期與閒置逾時 {#session-lifecycle}

Live Translation 工作階段有特定的閒置逾時與存續時間行為，在正式環境應用程式中應加以處理。

### 用戶端閒置逾時（120 秒） {#inactivity-timeout}

若伺服器在 **120 秒**內未收到設定完成後的用戶端訊息（或用戶端輸入後的作用中模型輸出），便會以 WebSocket 關閉代碼 **`1008`** 終止工作階段（`POLICY_VIOLATION`，原因為 `"Session closed due to client inactivity."`；API 日誌中為 HTTP **`409 ABORTED`**）。

*   **沒有 `GoAway` 警告**：閒置逾時會立即關閉，不會事先傳送 [`GoAway`](/api-reference/live/#GoAway) 訊息。
*   **WebSocket Ping/Pong 不會重設計時器**：通訊協定層級的 WebSocket Ping/Pong 控制訊框不算用戶端活動，無法讓閒置的工作階段保持開啟。
*   **避免預先暖機閒置連線**：請在準備好串流音訊時才開啟 Live API 工作階段（例如取得麥克風權限之後）。
*   **處理暫停與麥克風靜音**：傳送 `audio_stream_end=True`（`audioStreamEnd: true`）會清空目前的語句，但之後若讓工作階段閒置超過 120 秒，仍會觸發 `1008` 斷線。若需長時間暫停或將麥克風靜音，請乾淨地關閉工作階段（`session.close()` 或 `websocket.close(1000)`），並在恢復說話時開啟新工作階段；若必須保持連線開啟，則串流 16kHz PCM 靜音片段（以標準音訊輸入 token 費率計費）。
*   **伺服器 Proxy 清理**：若您的後端將瀏覽器或行動用戶端 Proxy 至 Live API，請務必在下游用戶端斷線時立即關閉上游的 Gemini 工作階段（例如 `clientWs.on('close', () => session.close())`）。

### 工作階段存續時間（60 分鐘）與 GoAway 處理 {#session-lifetime}

*   **60 分鐘工作階段上限**：`gemini-4-live-translate` 工作階段支援最長 **60 分鐘**的連續串流。伺服器會在工作階段期間以透明方式管理內部連線更新，因此不需要手動使用 `sessionResumption` 與 `contextWindowCompression`。
*   **處理 `GoAway` 通知**：在工作階段達到 60 分鐘上限之前（或伺服器維護期間），伺服器會傳送附有 `timeLeft` 的 [`GoAway`](/api-reference/live/#GoAway) 訊息（通常在斷線前約 50 秒）。請監聽 `go_away`（在 JavaScript/WebSockets 中為 `goAway`），並在 `timeLeft` 到期前建立新工作階段。

如需其他指引，請參閱[工作階段管理](/docs/live-api/session-management/#inactivity-timeout)與 [Live API 最佳做法](/docs/live-api/best-practices/#session-management)。

## 限制 {#limitations}

* **僅限 Live API（WebSocket）**：`gemini-4-live-translate` 僅支援 Live API（透過 WebSockets 的 `BidiGenerateContent`／`BidiGenerateContentConstrained`）。不支援一元的 `generateContent`、`streamGenerateContent` 與 Interactions API。
* **輸入型態**：翻譯僅支援音訊輸入，不支援文字
  輸入。
* **閒置逾時與工作階段存續時間**：工作階段會在用戶端閒置 **120 秒**後關閉（WebSocket `1008`／HTTP `409 ABORTED`，沒有 `GoAway`），並支援最長 **60 分鐘**的連續串流（在強制斷線前會有 `GoAway` 通知）。請參閱[工作階段生命週期與閒置逾時](/docs/live-api/live-translate/#session-lifecycle)。
* **系統指令**：系統指令只能在初始
  `setup` 訊息中設定。不支援在工作階段中途更新系統指令（包括透過
  `clientContent` 或 `realtimeInput` 文字訊息）；若要變更指令，請開啟新的工作階段。僅支援引導翻譯
  行為且與 `target_language_code` 相符的指令——與
  `target_language_code` 衝突、改變輸出格式，或要求
  非翻譯工作的指令不受支援，可能被忽略或降低
  翻譯輸出品質。
* **即時聲音複製**：即時比對說話者聲音的結果可能在長時間停頓後，或多人快速輪流說話時有所變化。若需要在整個工作階段中使用一致的語音，請在 [`speechConfig`](/docs/live-api/live-translate/#choosing-a-voice) 中設定擴充語音庫的預設語音。


!!! note " "

      提醒：開發者有責任在必要時取得所有相關方的同意。開發者不得以違反適用法律、法規或第三方權利的方式使用本 API。


* **語言偵測**：語言偵測在口音濃重、
  語言相近（例如西班牙語與葡萄牙語），或快速切換語言時表現較差。
  **注意**：這只會影響輸入轉錄。語言代碼與
  最終翻譯仍應準確。
* **背景音訊**：模型設計上會過濾噪音與音樂以
  產生乾淨的語音，但並非所有背景音訊都能被忽略。
* **回放目標語言**：當 `echoTargetLanguage: true` 時，若輸入音訊
  本身已是目標語言，背景噪音
  或音樂可能在翻譯音訊中引入雜訊。

## 支援的語言 {#supported-languages}

Live Translation 支援下列語言。

| 語言 | BCP-47 代碼 | 語言 | BCP-47 代碼 |
| :--- | :--- | :--- | :--- |
| 南非荷蘭語 | af | 哈薩克語 | kk |
| 阿坎語 | ak | 高棉語 | km |
| 阿爾巴尼亞語 | sq | 盧安達語 | rw |
| 阿姆哈拉語 | am | 韓語 | ko |
| 阿拉伯語 | ar | 寮語 | lo |
| 亞美尼亞語 | hy | 拉脫維亞語 | lv |
| 亞塞拜然語 | az | 立陶宛語 | lt |
| 巴斯克語 | eu | 馬其頓語 | mk |
| 白俄羅斯語 | be | 馬來語 | ms |
| 孟加拉語 | bn | 馬拉雅拉姆語 | ml |
| 保加利亞語 | bg | 馬拉提語 | mr |
| 緬甸語 | my | 蒙古語 | mn |
| 加泰隆尼亞語 | ca | 尼泊爾語 | ne |
| 中文（簡體） | zh-Hans | 挪威語 | no, nb |
| 中文（繁體） | zh-Hant | 波斯語 | fa |
| 克羅埃西亞語 | hr | 波蘭語 | pl |
| 捷克語 | cs | 葡萄牙語（巴西） | pt-BR |
| 丹麥語 | da | 葡萄牙語（葡萄牙） | pt-PT |
| 荷蘭語 | nl | 旁遮普語 | pa |
| 英語 | en | 羅馬尼亞語 | ro |
| 愛沙尼亞語 | et | 俄語 | ru |
| 菲律賓語 | fil | 塞爾維亞語 | sr |
| 芬蘭語 | fi | 信德語 | sd |
| 法語 | fr | 僧伽羅語 | si |
| 加利西亞語 | gl | 斯洛伐克語 | sk |
| 喬治亞語 | ka | 斯洛維尼亞語 | sl |
| 德語 | de | 西班牙語 | es |
| 希臘語 | el | 巽他語 | su |
| 古吉拉特語 | gu | 斯瓦希里語 | sw |
| 豪薩語 | ha | 瑞典語 | sv |
| 希伯來語 | he | 坦米爾語 | ta |
| 印地語 | hi | 泰盧固語 | te |
| 匈牙利語 | hu | 泰語 | th |
| 冰島語 | is | 土耳其語 | tr |
| 印尼語 | id | 烏克蘭語 | uk |
| 義大利語 | it | 烏爾都語 | ur |
| 日語 | ja | 烏茲別克語 | uz |
| 爪哇語 | jv | 越南語 | vi |
| 卡納達語 | kn | 祖魯語 | zu |

## 後續步驟 {#whats-next}

* 閱讀[工作階段管理](/docs/live-api/session-management/)指南，了解如何處理 120 秒閒置逾時、`GoAway` 訊息與重新連線。
* 閱讀 [Live API 最佳做法](/docs/live-api/best-practices/)指南，了解串流、緩衝與工作階段生命週期指引。
* 閱讀完整的 Live API [功能](/docs/live-api/capabilities/)指南。
* 閱讀[使用 SDK 開始使用](/docs/live-api/get-started-sdk/)指南。
* 閱讀[使用 WebSockets 開始使用](/docs/live-api/get-started-websocket/)
  指南。
* 閱讀[臨時 token](/docs/live-api/ephemeral-tokens/)指南，了解用戶端對伺服器應用程式的安全驗證方式。
* 查看 [API 錯誤](/docs/api-errors/)，了解錯誤與關閉代碼的疑難排解。
* 從 GitHub 複製
  [Live API 範例](https://github.com/google-gemini/gemini-live-api-examples)。
