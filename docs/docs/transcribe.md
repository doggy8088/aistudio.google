# 音訊轉錄

Gemini API 運用 [Gemini Transcribe 1](/docs/models/gemini-transcribe-1/)（`gemini-transcribe-1`），將音訊檔案中的語音轉換為文字。它能轉錄最長 8 小時的錄音，支援多達 93 種語言，並具備單字層級時間戳記、說話者分離（最多 8 位說話者）、自訂詞彙（最多 1,000 個詞彙），以及具備語音編輯功能的[智慧轉錄](/docs/transcribe/#transcription-modes)。

如要轉錄音訊檔案，請上傳音訊並將其傳給 `gemini-transcribe-1`：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      audio_file = client.files.upload(file="path/to/sample.mp3")

      response = client.interactions.create(
          model="gemini-transcribe-1",
          input=[
              {
                  "type": "audio",
                  "uri": audio_file.uri,
                  "mime_type": audio_file.mime_type,
              }
          ],
      )

      print(response.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const audioFile = await ai.files.upload({
        file: "path/to/sample.mp3",
        config: { mimeType: "audio/mp3" },
      });

      const response = await ai.interactions.create({
        model: "gemini-transcribe-1",
        input: [
          {
            type: "audio",
            uri: audioFile.uri,
            mime_type: audioFile.mimeType,
          },
        ],
      });

      console.log(response.output_text);
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-transcribe-1"),
                  Input: interactions.NewInteractionsInput([]interactions.Content{
                      interactions.NewContent(interactions.AudioContent{
                          URI:      genai.Ptr(audioFile.URI),
                          MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                      }),
                  }),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if text := res.Interaction.GetOutputText(); text != nil {
              fmt.Println(*text)
          }
      }
      ```

=== "REST"

      ```bash
      # First upload the file via the Files API, then pass its URI:
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-transcribe-1",
          "input": [
            {
              "type": "audio",
              "uri": "YOUR_FILE_URI",
              "mime_type": "audio/mp3"
            }
          ]
        }'
      ```


!!! note " "

      如需即時串流轉錄，請參閱使用 `gemini-transcribe-live-1` 的[即時轉錄](/docs/live-api/live-transcribe/)。


## 總覽 {#overview}

Gemini Transcribe 1 能處理預錄音訊中的多元口音、背景噪音與多語言語音：

*   **長篇音訊**：可在單一請求中轉錄最長 8 小時的錄音。
*   **自動語音辨識（ASR）**：自動偵測多達 [93 種語言](/docs/transcribe/#supported-languages)，並能處理語碼轉換。
*   **自訂詞彙**：讓辨識偏向多達 1,000 個領域術語、縮寫與專有名詞。
*   **說話者分離**：在最長 15 分鐘的錄音中，區分並標示最多 8 位說話者。
*   **單字層級時間戳記**：在最長 8 小時的錄音中，回傳每個單字的開始與結束偏移。
*   **智慧轉錄**：移除填充詞，並套用結構化格式。
*   **語音編輯**：在智慧模式下預設啟用，可透過口述指令編輯、改寫或格式化口述內容或 `source_text`。
*   **格式設定與正規化**：套用大小寫、標點符號與反文字正規化（例如將「twenty six million dollars」轉換為「$26M」）。
*   **靜音過濾**：忽略背景靜音，並忠實轉錄語音內容。

如需針對音訊內容進行一般音訊推理或問答，請使用[音訊理解](/docs/audio/)。如需文字轉語音的音訊合成，請使用[文字轉語音](/docs/speech-generation/)。

## 語言偵測與提示 {#language-detection}

模型預設會自動偵測所說的語言。當說話者進行語碼轉換時，它會動態切換語言。

如要使用自動偵測，請省略 `language_codes`，或提供空清單：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      audio_file = client.files.upload(file="path/to/sample.mp3")

      response = client.interactions.create(
          model="gemini-transcribe-1",
          input=[
              {
                  "type": "audio",
                  "uri": audio_file.uri,
                  "mime_type": audio_file.mime_type,
              }
          ],
          generation_config={
              "transcription_config": {
                  "language_codes": [],
              }
          },
      )

      print(response.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const audioFile = await ai.files.upload({
        file: "path/to/sample.mp3",
        config: { mimeType: "audio/mp3" },
      });

      const response = await ai.interactions.create({
        model: "gemini-transcribe-1",
        input: [
          {
            type: "audio",
            uri: audioFile.uri,
            mime_type: audioFile.mimeType,
          },
        ],
        generation_config: {
          transcription_config: {
            language_codes: [],
          },
        },
      });

      console.log(response.output_text);
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-transcribe-1"),
                  Input: interactions.NewInteractionsInput([]interactions.Content{
                      interactions.NewContent(interactions.AudioContent{
                          URI:      genai.Ptr(audioFile.URI),
                          MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                      }),
                  }),
                  GenerationConfig: &interactions.GenerationConfig{
                      TranscriptionConfig: &interactions.TranscriptionConfig{
                          LanguageCodes: []string{},
                      },
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if text := res.Interaction.GetOutputText(); text != nil {
              fmt.Println(*text)
          }
      }
      ```

=== "REST"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-transcribe-1",
          "input": [
            {
              "type": "audio",
              "uri": "YOUR_FILE_URI",
              "mime_type": "audio/mp3"
            }
          ],
          "generation_config": {
            "transcription_config": {
              "language_codes": []
            }
          }
        }'
      ```


若你事先知道語言，可在 `language_codes` 中指定 BCP-47 語言代碼，以提升轉錄準確度（請參閱[支援的語言](/docs/transcribe/#supported-languages)）：


=== "Python"

      ```python
      generation_config = {
          "transcription_config": {
              "language_codes": ["es-ES"],
          }
      }
      ```

=== "JavaScript"

      ```javascript
      const generationConfig = {
        transcription_config: {
          language_codes: ["es-ES"],
        },
      };
      ```

=== "Go"

      ```go
      package main

      import (
          "google.golang.org/genai/interactions/models/interactions"
      )

      func main() {
          generationConfig := &interactions.GenerationConfig{
              TranscriptionConfig: &interactions.TranscriptionConfig{
                  LanguageCodes: []string{"es-ES"},
              },
          }
          _ = generationConfig
      }
      ```

=== "REST"

      ```json
      {
        "generation_config": {
          "transcription_config": {
            "language_codes": ["es-ES"]
          }
        }
      }
      ```


## 自訂詞彙 {#custom-vocabulary}

在 `custom_vocabulary` 中傳入多達 1,000 個不常見詞彙、縮寫、品牌名稱或專有名詞，以提升辨識準確度：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      audio_file = client.files.upload(file="path/to/sample.mp3")

      response = client.interactions.create(
          model="gemini-transcribe-1",
          input=[
              {
                  "type": "audio",
                  "uri": audio_file.uri,
                  "mime_type": audio_file.mime_type,
              }
          ],
          generation_config={
              "transcription_config": {
                  "custom_vocabulary": ["Gemini", "Kubernetes", "BigQuery"],
              }
          },
      )

      print(response.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const audioFile = await ai.files.upload({
        file: "path/to/sample.mp3",
        config: { mimeType: "audio/mp3" },
      });

      const response = await ai.interactions.create({
        model: "gemini-transcribe-1",
        input: [
          {
            type: "audio",
            uri: audioFile.uri,
            mime_type: audioFile.mimeType,
          },
        ],
        generation_config: {
          transcription_config: {
            custom_vocabulary: ["Gemini", "Kubernetes", "BigQuery"],
          },
        },
      });

      console.log(response.output_text);
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-transcribe-1"),
                  Input: interactions.NewInteractionsInput([]interactions.Content{
                      interactions.NewContent(interactions.AudioContent{
                          URI:      genai.Ptr(audioFile.URI),
                          MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                      }),
                  }),
                  GenerationConfig: &interactions.GenerationConfig{
                      TranscriptionConfig: &interactions.TranscriptionConfig{
                          CustomVocabulary: []string{"Gemini", "Kubernetes", "BigQuery"},
                      },
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if text := res.Interaction.GetOutputText(); text != nil {
              fmt.Println(*text)
          }
      }
      ```

=== "REST"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-transcribe-1",
          "input": [
            {
              "type": "audio",
              "uri": "YOUR_FILE_URI",
              "mime_type": "audio/mp3"
            }
          ],
          "generation_config": {
            "transcription_config": {
              "custom_vocabulary": ["Gemini", "Kubernetes", "BigQuery"]
            }
          }
        }'
      ```


## 說話者分離 {#speaker-diarization}

說話者分離能識別不同的聲音，並為每個片段標上 `spk:0` 或 `spk:1` 之類的說話者標籤。Gemini Transcribe 1 在最長 15 分鐘的錄音中，最多支援 8 位說話者。


!!! note " "

      說話者分離支援最長 15 分鐘的錄音。如需處理更長的音訊，請停用說話者分離，或將錄音切成 15 分鐘或更短的片段。


如要啟用說話者分離，請將 `diarization_mode` 設為 `"speaker"`（位於 `mode` 內）：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      audio_file = client.files.upload(file="path/to/sample.mp3")

      response = client.interactions.create(
          model="gemini-transcribe-1",
          input=[
              {
                  "type": "audio",
                  "uri": audio_file.uri,
                  "mime_type": audio_file.mime_type,
              }
          ],
          generation_config={
              "transcription_config": {
                  "mode": {
                      "type": "verbatim",
                      "diarization_mode": "speaker",
                  }
              }
          },
      )

      print(response.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const audioFile = await ai.files.upload({
        file: "path/to/sample.mp3",
        config: { mimeType: "audio/mp3" },
      });

      const response = await ai.interactions.create({
        model: "gemini-transcribe-1",
        input: [
          {
            type: "audio",
            uri: audioFile.uri,
            mime_type: audioFile.mimeType,
          },
        ],
        generation_config: {
          transcription_config: {
            mode: {
              type: "verbatim",
              diarization_mode: "speaker",
            },
          },
        },
      });

      console.log(response.output_text);
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-transcribe-1"),
                  Input: interactions.NewInteractionsInput([]interactions.Content{
                      interactions.NewContent(interactions.AudioContent{
                          URI:      genai.Ptr(audioFile.URI),
                          MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                      }),
                  }),
                  GenerationConfig: &interactions.GenerationConfig{
                      TranscriptionConfig: &interactions.TranscriptionConfig{
                          Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.NewTranscriptionMode(interactions.VerbatimTranscriptionMode{
                              DiarizationMode: genai.Ptr("speaker"),
                          }))),
                      },
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if text := res.Interaction.GetOutputText(); text != nil {
              fmt.Println(*text)
          }
      }
      ```

=== "REST"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-transcribe-1",
          "input": [
            {
              "type": "audio",
              "uri": "YOUR_FILE_URI",
              "mime_type": "audio/mp3"
            }
          ],
          "generation_config": {
            "transcription_config": {
              "mode": {
                "type": "verbatim",
                "diarization_mode": "speaker"
              }
            }
          }
        }'
      ```


## 單字層級時間戳記 {#word-timestamps}

單字層級時間戳記能為最長 8 小時錄音中每個辨識出的單字，提供開始與結束偏移，可用於同步字幕、可搜尋的轉錄文字與音訊播放導覽。


如要啟用時間戳記，請將 `timestamp_granularities` 設為 `["word"]`（位於 `mode` 內）：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      audio_file = client.files.upload(file="path/to/sample.mp3")

      response = client.interactions.create(
          model="gemini-transcribe-1",
          input=[
              {
                  "type": "audio",
                  "uri": audio_file.uri,
                  "mime_type": audio_file.mime_type,
              }
          ],
          generation_config={
              "transcription_config": {
                  "mode": {
                      "type": "verbatim",
                      "timestamp_granularities": ["word"],
                  }
              }
          },
      )

      print(response.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const audioFile = await ai.files.upload({
        file: "path/to/sample.mp3",
        config: { mimeType: "audio/mp3" },
      });

      const response = await ai.interactions.create({
        model: "gemini-transcribe-1",
        input: [
          {
            type: "audio",
            uri: audioFile.uri,
            mime_type: audioFile.mimeType,
          },
        ],
        generation_config: {
          transcription_config: {
            mode: {
              type: "verbatim",
              timestamp_granularities: ["word"],
            },
          },
        },
      });

      console.log(response.output_text);
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-transcribe-1"),
                  Input: interactions.NewInteractionsInput([]interactions.Content{
                      interactions.NewContent(interactions.AudioContent{
                          URI:      genai.Ptr(audioFile.URI),
                          MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                      }),
                  }),
                  GenerationConfig: &interactions.GenerationConfig{
                      TranscriptionConfig: &interactions.TranscriptionConfig{
                          Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.NewTranscriptionMode(interactions.VerbatimTranscriptionMode{
                              TimestampGranularities: []string{"word"},
                          }))),
                      },
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if text := res.Interaction.GetOutputText(); text != nil {
              fmt.Println(*text)
          }
      }
      ```

=== "REST"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-transcribe-1",
          "input": [
            {
              "type": "audio",
              "uri": "YOUR_FILE_URI",
              "mime_type": "audio/mp3"
            }
          ],
          "generation_config": {
            "transcription_config": {
              "mode": {
                "type": "verbatim",
                "timestamp_granularities": ["word"]
              }
            }
          }
        }'
      ```


對於最長 15 分鐘的錄音，你可以在單一請求中同時結合 `diarization_mode` 與 `timestamp_granularities`，一併取得說話者標籤與單字時間戳記：


=== "Python"

      ```python
      generation_config = {
          "transcription_config": {
              "mode": {
                  "type": "verbatim",
                  "diarization_mode": "speaker",
                  "timestamp_granularities": ["word"],
              },
          }
      }
      ```

=== "JavaScript"

      ```javascript
      const generationConfig = {
        transcription_config: {
          mode: {
            type: "verbatim",
            diarization_mode: "speaker",
            timestamp_granularities: ["word"],
          },
        },
      };
      ```

=== "Go"

      ```go
      package main

      import (
          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/interactions"
      )

      func main() {
          generationConfig := &interactions.GenerationConfig{
              TranscriptionConfig: &interactions.TranscriptionConfig{
                  Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.NewTranscriptionMode(interactions.VerbatimTranscriptionMode{
                      DiarizationMode:        genai.Ptr("speaker"),
                      TimestampGranularities: []string{"word"},
                  }))),
              },
          }
          _ = generationConfig
      }
      ```

=== "REST"

      ```json
      {
        "generation_config": {
          "transcription_config": {
            "mode": {
              "type": "verbatim",
              "diarization_mode": "speaker",
              "timestamp_granularities": ["word"]
            }
          }
        }
      }
      ```


## 轉錄模式 {#transcription-modes}

Gemini Transcribe 1 透過 `mode` 參數支援兩種轉錄模式：

*   **`verbatim`（預設）**：回傳口述音訊的逐字轉錄。使用時間戳記或說話者分離時必須採用此模式。
*   **`smart`（智慧轉錄）**：透過後處理，讓轉錄內容更易於閱讀：
    *   **去除不流暢語句**：移除對話中的填充詞、口吃與誤起句。
    *   **行內自我修正**：直接消解口頭修正（例如 *「Let's meet on Tuesday, actually no, Wednesday at two」* 會變成 *「Let's meet on Wednesday at 2:00 PM」*）。
    *   **自動結構化格式**：將口述想法整理成段落、編號清單、項目符號，以及格式化的日期、貨幣與數字。
    *   **文法清理**：套用自然的標點符號、句首大寫與流暢度。
    *   **語音編輯（預設啟用）**：將口述的編輯、改寫與格式設定指令，套用到口述內容或現有參考文字（`source_text`）。


| 口述音訊 | `verbatim` 輸出 | `smart`（智慧轉錄）輸出 |
| --- | --- | --- |
| "Um, so for the meeting, I think we should, uh, invite Alice and, wait no, Bob and Carol." | "Um so for the meeting I think we should uh invite Alice and wait no Bob and Carol." | "For the meeting, I think we should invite Bob and Carol." |
| "First item review budget second item finalize timeline third item send recap" | "first item review budget second item finalize timeline third item send recap" | 1. Review budget 2. Finalize timeline 3. Send recap |


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      audio_file = client.files.upload(file="path/to/sample.mp3")

      response = client.interactions.create(
          model="gemini-transcribe-1",
          input=[
              {
                  "type": "audio",
                  "uri": audio_file.uri,
                  "mime_type": audio_file.mime_type,
              }
          ],
          generation_config={
              "transcription_config": {
                  "mode": "smart",
              }
          },
      )
      print(response.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const audioFile = await ai.files.upload({
        file: "path/to/sample.mp3",
        config: { mimeType: "audio/mp3" },
      });

      const response = await ai.interactions.create({
        model: "gemini-transcribe-1",
        input: [
          {
            type: "audio",
            uri: audioFile.uri,
            mime_type: audioFile.mimeType,
          },
        ],
        generation_config: {
          transcription_config: {
            mode: "smart",
          },
        },
      });
      console.log(response.output_text);
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          audioFile, err := client.Files.UploadFromPath(ctx, "path/to/sample.mp3", nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-transcribe-1"),
                  Input: interactions.NewInteractionsInput([]interactions.Content{
                      interactions.NewContent(interactions.AudioContent{
                          URI:      genai.Ptr(audioFile.URI),
                          MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                      }),
                  }),
                  GenerationConfig: &interactions.GenerationConfig{
                      TranscriptionConfig: &interactions.TranscriptionConfig{
                          Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.TranscriptionConfigModeEnumSmart)),
                      },
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if text := res.Interaction.GetOutputText(); text != nil {
              fmt.Println(*text)
          }
      }
      ```

=== "REST"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-transcribe-1",
          "input": [
            {
              "type": "audio",
              "uri": "YOUR_FILE_URI",
              "mime_type": "audio/mp3"
            }
          ],
          "generation_config": {
            "transcription_config": {
              "mode": "smart"
            }
          }
        }'
      ```


!!! note " "

      智慧轉錄（`"smart"`）與 `timestamp_granularities` 及 `diarization_mode` 不相容。若你需要單字時間戳記或說話者分離，請使用逐字模式（預設）。


### 語音編輯 {#voice-editing}

只要智慧轉錄模式（`mode: "smart"`）處於啟用狀態，語音編輯預設就會啟用。說話者可以在同一段錄音中口述文字並同時給出口述編輯指令，或在選填的 `source_text` 欄位中傳入既有文字，再以語音指令編輯、改寫或格式化該文字。模型不會只逐字轉錄口述內容，而是會套用口述指令，並在 `response.output_text`（原始 REST 回應中為 `steps[0].content[0].text`）中回傳完整更新後的文字。

#### 啟用語音編輯 {#enable-voice-editing}

設定 `"mode": "smart"`，即可為新的口述內容預設啟用語音編輯。若要編輯或改寫既有文字，請將 `transcription_config` 中的 `mode` 設為帶有 `"type": "smart"` 的物件，並在 `"source_text"` 中提供要修改的文字（上限 64 KiB）：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      audio_file = client.files.upload(file="path/to/edit_command.mp3")

      response = client.interactions.create(
          model="gemini-transcribe-1",
          input=[
              {
                  "type": "audio",
                  "uri": audio_file.uri,
                  "mime_type": audio_file.mime_type,
              }
          ],
          generation_config={
              "transcription_config": {
                  "mode": {
                      "type": "smart",
                      "source_text": "The meeting is at 2:00 PM tomorrow in building 42.",
                  }
              }
          },
      )

      print(response.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const audioFile = await ai.files.upload({
        file: "path/to/edit_command.mp3",
        config: { mimeType: "audio/mp3" },
      });

      const response = await ai.interactions.create({
        model: "gemini-transcribe-1",
        input: [
          {
            type: "audio",
            uri: audioFile.uri,
            mime_type: audioFile.mimeType,
          },
        ],
        generation_config: {
          transcription_config: {
            mode: {
              type: "smart",
              source_text: "The meeting is at 2:00 PM tomorrow in building 42.",
            },
          },
        },
      });

      console.log(response.output_text);
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          audioFile, err := client.Files.UploadFromPath(ctx, "path/to/edit_command.mp3", nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-transcribe-1"),
                  Input: interactions.NewInteractionsInput([]interactions.Content{
                      interactions.NewContent(interactions.AudioContent{
                          URI:      genai.Ptr(audioFile.URI),
                          MimeType: interactions.AudioContentMimeType(audioFile.MIMEType).ToPointer(),
                      }),
                  }),
                  GenerationConfig: &interactions.GenerationConfig{
                      TranscriptionConfig: &interactions.TranscriptionConfig{
                          Mode: genai.Ptr(interactions.NewTranscriptionConfigMode(interactions.NewTranscriptionMode(interactions.SmartTranscriptionMode{
                              SourceText: genai.Ptr("The meeting is at 2:00 PM tomorrow in building 42."),
                          }))),
                      },
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if text := res.Interaction.GetOutputText(); text != nil {
              fmt.Println(*text)
          }
      }
      ```

=== "REST"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-transcribe-1",
          "input": [
            {
              "type": "audio",
              "uri": "YOUR_FILE_URI",
              "mime_type": "audio/mp3"
            }
          ],
          "generation_config": {
            "transcription_config": {
              "mode": {
                "type": "smart",
                "source_text": "The meeting is at 2:00 PM tomorrow in building 42."
              }
            }
          }
        }'
      ```


#### 語音編輯提示詞範例 {#voice-edit-prompt-examples}

語音編輯支援目標單字替換、語氣調整、結構化格式、附加新的口述文字與刪除：


| 編輯類型 | `source_text` | 口述音訊提示詞 | 輸出（`output_text`） |
| --- | --- | --- | --- |
| **目標替換** | "The meeting is at 2:00 PM tomorrow in building 42." | "Change the time to 3:30 PM and mention video conferencing is available." | "The meeting is at 3:30 PM tomorrow in building 42, with video conferencing available." |
| **語氣與風格轉換** | "The new park downtown is finally open, and I've heard it has some really cool features." | "Make it sound more formal." | "The new downtown park has officially opened and reportedly features several impressive amenities." |
| **結構化格式** | "We need to review the Q3 budget, finalize the launch timeline, and send the recap email." | "Format the action items as a numbered list." | We need to: 1. Review the Q3 budget 2. Finalize the launch timeline 3. Send the recap email |
| **附加口述內容** | "Hi Alex, thanks for sending over the design doc." | "Add a sentence asking if we can review the latency numbers tomorrow morning." | "Hi Alex, thanks for sending over the design doc. Can we review the latency numbers tomorrow morning?" |
| **刪除** | "Let's schedule the sync for Monday afternoon. We also need to invite the security team." | "Delete the second sentence." | "Let's schedule the sync for Monday afternoon." |


#### 多回合語音編輯 {#multi-turn-voice-editing}

由於每次一元 `interactions.create` 請求都是獨立的，`source_text` 不會在不同的單次 API 呼叫之間自動保留。若要在多個回合中連續套用語音編輯，請將每一回合回傳的 `output_text` 作為下一回合請求的 `source_text` 傳入：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      current_text = "The new park downtown is finally open, and I've heard it has some really cool features."

      # Turn 1: Spoken instruction "Make it more professional."
      turn1_audio = client.files.upload(file="path/to/turn1_edit.mp3")
      turn1_response = client.interactions.create(
          model="gemini-transcribe-1",
          input=[
              {
                  "type": "audio",
                  "uri": turn1_audio.uri,
                  "mime_type": turn1_audio.mime_type,
              }
          ],
          generation_config={
              "transcription_config": {
                  "mode": {
                      "type": "smart",
                      "source_text": current_text,
                  }
              }
          },
      )
      current_text = turn1_response.output_text
      print("After Turn 1:", current_text)

      # Turn 2: Pass Turn 1's output_text as source_text for the next spoken edit
      # Spoken instruction "Add a sentence inviting the team to visit on Friday."
      turn2_audio = client.files.upload(file="path/to/turn2_edit.mp3")
      turn2_response = client.interactions.create(
          model="gemini-transcribe-1",
          input=[
              {
                  "type": "audio",
                  "uri": turn2_audio.uri,
                  "mime_type": turn2_audio.mime_type,
              }
          ],
          generation_config={
              "transcription_config": {
                  "mode": {
                      "type": "smart",
                      "source_text": current_text,
                  }
              }
          },
      )
      current_text = turn2_response.output_text
      print("After Turn 2:", current_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      let currentText =
        "The new park downtown is finally open, and I've heard it has some really cool features.";

      // Turn 1: Spoken instruction "Make it more professional."
      const turn1AudioFile = await ai.files.upload({
        file: "path/to/turn1_edit.mp3",
        config: { mimeType: "audio/mp3" },
      });
      const turn1Response = await ai.interactions.create({
        model: "gemini-transcribe-1",
        input: [
          {
            type: "audio",
            uri: turn1AudioFile.uri,
            mime_type: turn1AudioFile.mimeType,
          },
        ],
        generation_config: {
          transcription_config: {
            mode: {
              type: "smart",
              source_text: currentText,
            },
          },
        },
      });
      currentText = turn1Response.output_text;
      console.log("After Turn 1:", currentText);

      // Turn 2: Pass Turn 1's output_text as source_text for the next spoken edit
      const turn2AudioFile = await ai.files.upload({
        file: "path/to/turn2_edit.mp3",
        config: { mimeType: "audio/mp3" },
      });
      const turn2Response = await ai.interactions.create({
        model: "gemini-transcribe-1",
        input: [
          {
            type: "audio",
            uri: turn2AudioFile.uri,
            mime_type: turn2AudioFile.mimeType,
          },
        ],
        generation_config: {
          transcription_config: {
            mode: {
              type: "smart",
              source_text: currentText,
            },
          },
        },
      });
      currentText = turn2Response.output_text;
      console.log("After Turn 2:", currentText);
      ```


!!! note " "

      在使用 [Live API](/docs/live-api/live-transcribe/#voice-editing) 的雙向串流工作階段中，智慧模式（`mode: "SMART"`）下的多回合語音編輯預設為啟用。你可以從空白文字框開始口述，或在工作階段設定時提供一次初始 `source_text`；伺服器會在每一回合結束後，自動將目前的來源文字更新為最新的定稿轉錄。


## 解析轉錄輸出 {#parsing-output}

完整的轉錄文字會在 `response.output_text` 中回傳。

在 `verbatim` 模式下，API 也會回傳附加在互動內容上的 `word_info` 註解。當 `timestamp_granularities` 設為 `["word"]` 時，每個 `word_info` 項目對應單一單字，並帶有 `start_offset` 與 `end_offset`。當省略 `timestamp_granularities`（純逐字模式或僅啟用說話者分離）時，每個 `word_info` 項目涵蓋完整片段（`text` 保存片段文字，並帶有 `speaker` 及／或 `language_code`，且不含時間戳記偏移）。


!!! note " "

      `word_info` 上的 `start_index` 與 `end_index` 是 `content.text` 中的 **UTF-8 位元組偏移**，而非字元或 UTF-16 程式碼單位索引。處理非 ASCII 文字時，請先將 `content.text` 編碼為 UTF-8 位元組，再依這些偏移進行切片。


以下示範如何擷取並逐一處理單字時間戳記與說話者回合：


=== "Python"

      ```python
      def extract_word_annotations(response):
          words = []
          for step in getattr(response, "steps", []) or []:
              for content in getattr(step, "content", []) or []:
                  for annotation in getattr(content, "annotations", []) or []:
                      if getattr(annotation, "type", None) == "word_info":
                          words.append(annotation)
          return words

      words = extract_word_annotations(response)

      for w in words:
          speaker = f"[{w.speaker}] " if getattr(w, "speaker", None) else ""
          start = getattr(w, "start_offset", "")
          end = getattr(w, "end_offset", "")
          timing = f"({start} -> {end}) " if start and end else ""
          print(f"{speaker}{timing}{w.text}")
      ```

=== "JavaScript"

      ```javascript
      function extractWordAnnotations(response) {
        const words = [];
        for (const step of response.steps ?? []) {
          for (const content of step.content ?? []) {
            for (const annotation of content.annotations ?? []) {
              if (annotation.type === "word_info") {
                words.push(annotation);
              }
            }
          }
        }
        return words;
      }

      const words = extractWordAnnotations(response);

      for (const w of words) {
        const speaker = w.speaker ? `[${w.speaker}] ` : "";
        const timing = (w.start_offset && w.end_offset) ? `(${w.start_offset} -> ${w.end_offset}) ` : "";
        console.log(`${speaker}${timing}${w.text}`);
      }
      ```

=== "Go"

      ```go
      package main

      import (
          "fmt"

          "google.golang.org/genai/interactions/models/interactions"
      )

      func extractWordAnnotations(interaction *interactions.Interaction) []*interactions.WordInfo {
          var words []*interactions.WordInfo
          if interaction == nil {
              return words
          }
          for _, step := range interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, content := range step.ModelOutputStep.Content {
                      if content.TextContent != nil {
                          for _, annotation := range content.TextContent.Annotations {
                              if annotation.WordInfo != nil {
                                  words = append(words, annotation.WordInfo)
                              }
                          }
                      }
                  }
              }
          }
          return words
      }

      func main() {
          var interaction *interactions.Interaction
          words := extractWordAnnotations(interaction)

          for _, w := range words {
              speaker := ""
              if w.Speaker != nil && *w.Speaker != "" {
                  speaker = fmt.Sprintf("[%s] ", *w.Speaker)
              }
              timing := ""
              if w.StartOffset != nil && w.EndOffset != nil {
                  timing = fmt.Sprintf("(%s -> %s) ", *w.StartOffset, *w.EndOffset)
              }
              fmt.Printf("%s%s%s\n", speaker, timing, w.GetText())
          }
      }
      ```

=== "REST"

      ```json
      {
        "id": "interactions/abc123xyz",
        "status": "completed",
        "steps": [
          {
            "id": "step_001",
            "type": "model_output",
            "content": [
              {
                "type": "text",
                "text": "Hello world",
                "annotations": [
                  {
                    "type": "word_info",
                    "text": "Hello",
                    "speaker": "spk:0",
                    "language_code": "en",
                    "start_offset": "0.100s",
                    "end_offset": "0.400s"
                  },
                  {
                    "type": "word_info",
                    "text": "world",
                    "speaker": "spk:0",
                    "language_code": "en",
                    "start_offset": "0.500s",
                    "end_offset": "0.800s"
                  }
                ]
              }
            ]
          }
        ]
      }
      ```


## 支援的語言 {#supported-languages}

Gemini Transcribe 1 支援多達 93 種語言的自動語言偵測與語碼轉換，包括下列 BCP-47 地區語言：

| Language | BCP-47 code | Language | BCP-47 code |
| :--- | :--- | :--- | :--- |
| Afrikaans | `af-ZA` | Japanese | `ja-JP` |
| Amharic | `am-ET` | Javanese | `jv-ID` |
| Arabic (Egypt) | `ar-EG` | Kabuverdianu | `kea-CV` |
| Armenian | `hy-AM` | Kannada | `kn-IN` |
| Assamese | `as-IN` | Kazakh | `kk-KZ` |
| Azerbaijani | `az-AZ` | Korean | `ko-KR` |
| Belarusian | `be-BY` | Kyrgyz | `ky-KG` |
| Bengali (Bangladesh) | `bn-BD` | Latvian | `lv-LV` |
| Bengali (India) | `bn-IN` | Lingala | `ln-CD` |
| Bosnian | `bs-BA` | Lithuanian | `lt-LT` |
| Bulgarian | `bg-BG` | Macedonian | `mk-MK` |
| Bulgarian (Aromanian) | `rup-BG` | Malay | `ms-MY` |
| Burmese | `my-MM` | Malayalam | `ml-IN` |
| Cantonese (Traditional) | `yue-Hant-HK` | Maltese | `mt-MT` |
| Catalan | `ca-ES` | Mandarin Chinese (Simplified) | `cmn-Hans-CN` |
| Cebuano | `ceb` | Marathi | `mr-IN` |
| Central Khmer | `km-KH` | Mongolian | `mn-MN` |
| Croatian | `hr-HR` | Nepali | `ne-NP` |
| Czech | `cs-CZ` | Norwegian | `nb-NO` |
| Danish | `da-DK` | Oriya | `or-IN` |
| Dutch | `nl-NL` | Polish | `pl-PL` |
| English (Great Britain) | `en-GB` | Portuguese (Brazil) | `pt-BR` |
| English (India) | `en-IN` | Portuguese (Portugal) | `pt-PT` |
| English (United States) | `en-US` | Punjabi | `pa-IN` |
| Estonian | `et-EE` | Punjabi (Gurmukhi script) | `pa-Guru-IN` |
| Farsi | `fa-IR` | Romanian | `ro-RO` |
| Filipino | `fil-PH` | Russian | `ru-RU` |
| Finnish | `fi-FI` | Serbian | `sr-RS` |
| French | `fr-FR` | Sindhi (Arabic script) | `sd-Arab-IN` |
| Galician | `gl-ES` | Slovak | `sk-SK` |
| Georgian | `ka-GE` | Slovenian | `sl-SI` |
| German | `de-DE` | Spanish (Latin America) | `es-419` |
| Greek | `el-GR` | Spanish (United States) | `es-US` |
| Gujarati | `gu-IN` | Swahili (Kenya) | `sw-KE` |
| Hausa | `ha-NG` | Swedish | `sv-SE` |
| Hebrew | `he-IL` | Tajik | `tg-TJ` |
| Hindi | `hi-IN` | Telugu | `te-IN` |
| Hungarian | `hu-HU` | Thai | `th-TH` |
| Icelandic | `is-IS` | Turkish | `tr-TR` |
| Indonesian | `id-ID` | Ukrainian | `uk-UA` |
| Italian | `it-IT` | Uzbek | `uz-UZ` |
| Vietnamese | `vi-VN` |  |  |

## 支援的音訊格式 {#supported-formats}

Gemini Transcribe 1 支援下列音訊格式 MIME 類型：

* WAV - `audio/wav`
* MP3 - `audio/mp3`
* AIFF - `audio/aiff`
* AAC - `audio/aac`
* OGG - `audio/ogg`
* FLAC - `audio/flac`
* MPEG - `audio/mpeg`
* M4A - `audio/m4a`
* L16（小端序 PCM）- `audio/l16;rate=<Hz>`（必須明確提供 `;rate=<Hz>` 參數，例如 `audio/l16;rate=16000`；預期為 `s16le` 樣本）
* Opus - `audio/opus`
* WebM - `audio/webm`

封裝在容器中的 G.711（WAV 或 AU 內的 A-law／μ-law）可透過其容器 MIME 類型（例如 `audio/wav`）支援；不支援原始無標頭的 `audio/alaw` 與 `audio/mulaw`。支援的 MIME 類型與參數結構定義的完整清單，請參閱 [Interactions API 參考文件](/api-reference/interactions-api/#Resource:Content)。

## 參數參考 {#parameter-reference}

在 `transcription_config` 物件（位於 `generation_config` 內）中設定欄位，即可調整轉錄行為：

| 欄位 | 類型 | 說明 |
| :--- | :--- | :--- |
| `language_codes` | 字串陣列 | BCP-47 語言代碼（例如 `["en-US"]`）。若省略或為空（`[]`），模型會自動偵測語言並處理語碼轉換。 |
| `custom_vocabulary` | 字串陣列 | 多達 1,000 個自訂詞彙、縮寫或專有名詞，用來引導語音辨識的偏向。 |
| `mode` | 物件或字串 | 轉錄模式設定。可接受 `"smart"`（預設啟用智慧轉錄與語音編輯）、智慧模式物件（`{"type": "smart", ...}`），或逐字模式物件（`{"type": "verbatim", ...}`）。預設為逐字轉錄。 |
| `mode.type` | 字串 | `mode` 為物件時的模式識別碼。設為 `"smart"` 或 `"verbatim"`。 |
| `mode.source_text` | 字串 | *（僅限智慧模式）*選填的既有參考文字（上限 64 KiB），可透過口述語音指令加以編輯、改寫或格式化。 |
| `mode.timestamp_granularities` | 字串陣列 | *（僅限逐字模式）*要回傳的時間戳記精細程度。傳入 `["word"]` 即可為最長 8 小時的音訊啟用單字的開始與結束偏移。 |
| `mode.diarization_mode` | 字串 | *（僅限逐字模式）*分離模式。傳入 `"speaker"` 即可在最長 15 分鐘的音訊中識別並標示最多 8 位不同的說話者。 |

## 最佳做法 {#best-practices}

*   **提供乾淨的音訊**：使用人聲區分清晰的錄音，並避免嚴重的削波失真。
*   **已知語言時提供語言提示**：若你事先知道音訊的語言，請指定 `language_codes` 以獲得最高的準確度。
*   **自訂詞彙要精準鎖定**：`custom_vocabulary` 中放入明確的領域術語、產品名稱或專有名詞，不要放入常見詞彙。
*   **選擇正確的檔案輸入方式**：使用 `client.files.upload` 上傳本機錄音，或略過上傳步驟，直接傳入[外部 HTTP 或已簽署的 URL](/docs/file-input-methods/#external-urls)（上限 15 MB）、[已註冊的 Google Cloud Storage URI](/docs/file-input-methods/#registration)（上限 2 GB），或[行內 base64 音訊](/docs/file-input-methods/#inline-data)。詳情請參閱[檔案輸入方式](/docs/file-input-methods/)。
*   **多小時錄音請使用背景模式**：對於長時間錄音（例如 1–8 小時），請在 `client.interactions.create(...)` 中設定 `background=True`，並輪詢 `client.interactions.get(interaction.id)` 直到 `status == "completed"`，以避免同步 HTTP 請求逾時。

## 限制 {#limitations}

*   **音訊長度**：轉錄與單字層級時間戳記支援每個請求最長 8 小時的錄音。
*   **說話者分離**：在最長 15 分鐘的錄音中，最多支援 8 位說話者。對於更長的錄音，請停用說話者分離，或將音訊切成 15 分鐘或更短的片段。
*   **自訂詞彙**：`custom_vocabulary` 最多支援 1,000 個詞彙。
*   **模式相容性**：智慧轉錄（`"smart"`）無法與 `timestamp_granularities` 或 `diarization_mode` 併用。
*   **語音編輯（`source_text`）**：在 `"smart"` 模式下，語音編輯預設為啟用。傳入既有的 `source_text` 時，須將 `mode` 設為智慧模式物件（`{"type": "smart", "source_text": "..."}`），`source_text` 大小上限為 64 KiB（65,536 位元組）。

## 後續步驟 {#whats-next}

*   查看 [Gemini Transcribe 1 模型頁面](/docs/models/gemini-transcribe-1/)，瞭解 token 上限與從 `gemini-3.5-transcribe` 遷移的指南。
*   使用 `gemini-transcribe-live-1`，透過[即時轉錄指南](/docs/live-api/live-transcribe/)串流即時音訊。
*   探索[音訊理解](/docs/audio/)，分析、摘要或查詢音訊內容。
*   瞭解如何使用[文字轉語音](/docs/speech-generation/)，將文字合成為音訊。
*   查看[定價頁面](/docs/pricing/#gemini-transcribe-1)，瞭解模型定價。
*   比較[檔案輸入方式](/docs/file-input-methods/)與 [Files API](/docs/files/) 指南，瞭解如何傳遞與管理音訊檔案。
