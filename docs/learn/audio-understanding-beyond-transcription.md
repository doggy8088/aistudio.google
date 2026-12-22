# 使用 Gemini 進行超越轉錄的音訊理解

試用 Gemini Neon —— 在 Google AI Studio Playground 中測試音訊提示詞，或在 Decisions Playground 中檢視問題。—— [開啟 AI Studio](/prompts/new_chat?model=gemini-4-neon)

### 模型 {#models}

* `gemini-4-neon`

* `gemini-decision-2`


相關指南

[音訊理解文件](/docs/audio/) —— 支援的格式、token 費率與剪輯偏移量

[Decisions API 文件](/docs/decisions-api/) —— 針對媒體的校準是／否、選擇與評分問題

[Gemini Neon 的新功能](/docs/whats-new-gemini-4-neon/) —— 思考等級、統一的 1M 上下文與長解碼

[開始使用 Gemini Decisions API](/learn/getting-started-with-gemini-decisions-api/) —— 多模態路由、QA 與信心門檻

大多數音訊管線都是先把聲音轉換成文字，再把波形丟棄。這會剝除往往最關鍵的訊號：笑聲、掌聲、背景警笛聲、遲疑、語調與節奏。

Gemini 模型以每秒 32 個 token（每分鐘 1,920 個 token）的速率原生處理音訊，因此你可以直接檢視聲學事件與人聲表現，無須另建轉錄管線。本指南說明如何搭配兩個 API，處理非語音的音訊工作流程：

* **[Gemini Neon（`gemini-4-neon`）](/docs/models/gemini-4-neon/)**：透過 Interactions API 擷取附時間戳記的聲學事件、產出結構化 JSON 報告，並對長錄音進行深度推理。
* **[Gemini Decision 2（`gemini-decision-2`）](/docs/models/gemini-decision-2/)**：透過 [Decisions API](/docs/decisions-api/)，以零輸出 token 對音訊進行快速、校準的是／否閘門判斷、多類別路由與評量表評分。

## 快速入門：使用 Gemini Neon 偵測非語音事件 {#quickstart}

透過 [Files API](/docs/files/) 傳入音訊檔案，並要求一份 JSON 結構描述，記錄非語音事件以及時間戳記與聲學上下文。本範例會偵測現場錄音中的觀眾反應（例如笑聲與掌聲）與背景線索。

=== "Python"

    ```python
    from google import genai

    client = genai.Client()

    uploaded_file = client.files.upload(file="comedy_set.mp3")

    event_schema = {
        "type": "object",
        "properties": {
            "acoustic_environment": {"type": "string"},
            "events": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "start_time": {"type": "string"},
                        "end_time": {"type": "string"},
                        "category": {
                            "type": "string",
                            "enum": [
                                "laughter",
                                "applause",
                                "groan_or_gasp",
                                "background_noise",
                                "silence_pause",
                            ],
                        },
                        "intensity": {
                            "type": "string",
                            "enum": ["low", "medium", "high"],
                        },
                        "trigger_context": {"type": "string"},
                    },
                    "required": ["start_time", "end_time", "category", "intensity"],
                },
            },
        },
        "required": ["acoustic_environment", "events"],
    }

    interaction = client.interactions.create(
        model="gemini-4-neon",
        input=[
            {
                "type": "audio",
                "uri": uploaded_file.uri,
                "mime_type": uploaded_file.mime_type,
            },
            {
                "type": "text",
                "text": (
                    "Log every distinct audience reaction and non-speech acoustic event "
                    "using MM:SS timestamps. Note the preceding line or sound that triggered it."
                ),
            },
        ],
        generation_config={"thinking_level": "medium"},
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": event_schema,
        },
    )

    print(interaction.output_text)
    ```

=== "JavaScript"

    ```javascript
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({});

    const uploadedFile = await client.files.upload({
      file: "comedy_set.mp3",
      config: { mimeType: "audio/mp3" },
    });

    const eventSchema = {
      type: "object",
      properties: {
        acoustic_environment: { type: "string" },
        events: {
          type: "array",
          items: {
            type: "object",
            properties: {
              start_time: { type: "string" },
              end_time: { type: "string" },
              category: {
                type: "string",
                enum: [
                  "laughter",
                  "applause",
                  "groan_or_gasp",
                  "background_noise",
                  "silence_pause",
                ],
              },
              intensity: { type: "string", enum: ["low", "medium", "high"] },
              trigger_context: { type: "string" },
            },
            required: ["start_time", "end_time", "category", "intensity"],
          },
        },
      },
      required: ["acoustic_environment", "events"],
    };

    const interaction = await client.interactions.create({
      model: "gemini-4-neon",
      input: [
        {
          type: "audio",
          uri: uploadedFile.uri,
          mime_type: uploadedFile.mimeType,
        },
        {
          type: "text",
          text: "Log every distinct audience reaction and non-speech acoustic event using MM:SS timestamps. Note the preceding line or sound that triggered it.",
        },
      ],
      generation_config: { thinking_level: "medium" },
      response_format: {
        type: "text",
        mime_type: "application/json",
        schema: eventSchema,
      },
    });

    console.log(JSON.parse(interaction.output_text || "{}"));
    ```

=== "REST"

    ```bash
    curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "gemini-4-neon",
        "input": [
          {
            "type": "audio",
            "uri": "YOUR_FILE_URI",
            "mime_type": "audio/mp3"
          },
          {
            "type": "text",
            "text": "Log every distinct audience reaction and non-speech acoustic event using MM:SS timestamps. Note the preceding line or sound that triggered it."
          }
        ],
        "generation_config": { "thinking_level": "medium" },
        "response_format": {
          "type": "text",
          "mime_type": "application/json",
          "schema": {
            "type": "object",
            "properties": {
              "acoustic_environment": { "type": "string" },
              "events": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "start_time": { "type": "string" },
                    "end_time": { "type": "string" },
                    "category": {
                      "type": "string",
                      "enum": ["laughter", "applause", "groan_or_gasp", "background_noise", "silence_pause"]
                    },
                    "intensity": { "type": "string", "enum": ["low", "medium", "high"] },
                    "trigger_context": { "type": "string" }
                  },
                  "required": ["start_time", "end_time", "category", "intensity"]
                }
              }
            },
            "required": ["acoustic_environment", "events"]
          }
        }
      }'
    ```

## 在 Gemini Neon 與 Decisions API 之間做選擇 {#choosing-api}

兩個模型接受相同的音訊格式與內容區塊結構描述，但在音訊管線中解決的是不同的問題。


| 需求 | Gemini Neon（`gemini-4-neon`） | Decisions API（`gemini-decision-2`） |
| --- | --- | --- |
| 主要輸出 | 開放式分析、附時間戳記的事件記錄與自訂 JSON 結構描述 | 校準機率（`noul`、`choice`、`score`），輸出 token 為 0 |
| 上下文視窗 | 1,048,576 個 token（輸入、思考與輸出統一計算；在扣除文字、思考與輸出 token 前，最多約 9.1 小時音訊） | 262,144 個輸入 token（每次呼叫最多 1,000 個平行問題） |
| 最適合的音訊任務 | 附時間戳記的聲學時間軸、音景描述、多事件關聯與指導回饋 | 通話分流、人聲表現評量表、聲學異常閘門，以及將音訊片段路由到佇列 |
| 推理控制 | 可設定的 `thinking_level`（`low`、`medium`、`high`、`xhigh`） | 單次預填前向傳遞，延遲低、多問題成本固定 |


## 使用 Decisions API 對原始音訊分流與評分 {#decisions-audio}

當你的程式碼需要根據音訊訊號分支，而不是閱讀摘要時，生成並解析文字會增加延遲與輸出 token 成本。[Decisions API](/docs/decisions-api/#audio) 會在單次傳遞中，直接針對音訊波形評估是／否（`noul`）、單選（`choice`）與評量表（`score`）問題。

每個問題都針對相同的音訊輸入平行執行，彼此看不到其他問題。你只需為每個要求的音訊輸入 token 付費一次，輸出 token 用量則維持為 0。

### 即時音訊分析實作展示 {#realtime-audio-demo}

由於 Decisions API 以零輸出 token 在單次前向傳遞中回傳校準答案，你也可以在滾動的即時音訊緩衝區上執行它。下方示範以 16 kHz 單聲道擷取麥克風或瀏覽器分頁音訊，每秒將滾動的 3 秒 WAV 視窗傳送到 `ai.decisions.create()`，並在單次呼叫中評分語音存在與否、笑聲、語言、說話者特徵、語調、清晰度與聲學事件。

[使用 Gemini Decisions API 即時回答音訊問題](https://www.youtube.com/watch?v=9gmh8yl9PRk) —— 即時音訊 X 光，在單次 Decisions API 呼叫中評分語音、笑聲、語調、清晰度與聲學事件。

在 [X（@thorwebdev）](https://x.com/thorwebdev/status/2120582493917286845) 上探索即時示範討論串，或在 [gemini-decision-audio-xray GitHub 存放庫](https://github.com/thorwebdev/gemini-decision-audio-xray) 中檢視完整原始碼。

### 多問題聲學分流範例 {#multi-question-triage}

本範例同時從三個聲學與表現面向評估一段客戶支援錄音：背景噪音環境、來電者語氣升級，以及緊急警示聲。

=== "Python"

    ```python
    from google import genai

    client = genai.Client(http_options={"api_version": "v1beta"})

    uploaded_file = client.files.upload(file="support_call_clip.wav")

    result = client.decisions.create(
        model="gemini-decision-2",
        input=[
            {
                "type": "audio",
                "uri": uploaded_file.uri,
                "mime_type": uploaded_file.mime_type,
            },
        ],
        questions={
            "has_background_alarm_or_siren": {
                "type": "noul",
                "instructions": "Can you hear an alarm, siren, or urgent alert sound in the background?",
                "criteria": {
                    "true_description": "A distinct siren, fire alarm, car horn, or safety alert is audible.",
                    "false_description": "Normal room noise, speech, traffic hum, or silence only.",
                },
            },
            "environment": {
                "type": "choice",
                "instructions": "Which acoustic environment best describes where the caller is speaking from?",
                "criteria": {
                    "quiet_indoor": "Clear voice in a quiet room or office with minimal echo.",
                    "vehicle_or_road": "Engine rumble, road noise, or turn-signal clicks.",
                    "crowded_public": "Multiple background voices, cafe chatter, or announcements.",
                    "other": "Audio environment does not fit the categories above.",
                },
            },
            "vocal_frustration": {
                "type": "score",
                "instructions": "Based on vocal tone, volume, and pacing (not only words), how frustrated does the caller sound?",
                "criteria": [
                    "Calm and even tone with steady pacing.",
                    "Mild impatience, sighs, or clipped phrasing.",
                    "Raised voice, rapid pacing, or audible tension.",
                    "Shouting, interruptions, or severe distress.",
                ],
            },
        },
    )

    alarm = result.answers["has_background_alarm_or_siren"]
    env = result.answers["environment"]
    frustration = result.answers["vocal_frustration"]

    print(f"Alarm P(yes)={alarm.noul:.2f} (conf={alarm.confidence:.2f})")
    print(f"Environment={env.choice} (conf={env.confidence:.2f})")
    print(f"Vocal frustration={frustration.score:.2f} (conf={frustration.confidence:.2f})")
    ```

=== "JavaScript"

    ```javascript
    import { GoogleGenAI } from "@google/genai";

    const ai = new GoogleGenAI({ apiVersion: "v1beta" });

    const uploadedFile = await ai.files.upload({
      file: "support_call_clip.wav",
      config: { mimeType: "audio/wav" },
    });

    const result = await ai.decisions.create({
      model: "gemini-decision-2",
      input: [
        {
          type: "audio",
          uri: uploadedFile.uri,
          mime_type: uploadedFile.mimeType,
        },
      ],
      questions: {
        has_background_alarm_or_siren: {
          type: "noul",
          instructions: "Can you hear an alarm, siren, or urgent alert sound in the background?",
          criteria: {
            true_description: "A distinct siren, fire alarm, car horn, or safety alert is audible.",
            false_description: "Normal room noise, speech, traffic hum, or silence only.",
          },
        },
        environment: {
          type: "choice",
          instructions: "Which acoustic environment best describes where the caller is speaking from?",
          criteria: {
            quiet_indoor: "Clear voice in a quiet room or office with minimal echo.",
            vehicle_or_road: "Engine rumble, road noise, or turn-signal clicks.",
            crowded_public: "Multiple background voices, cafe chatter, or announcements.",
            other: "Audio environment does not fit the categories above.",
          },
        },
        vocal_frustration: {
          type: "score",
          instructions: "Based on vocal tone, volume, and pacing (not only words), how frustrated does the caller sound?",
          criteria: [
            "Calm and even tone with steady pacing.",
            "Mild impatience, sighs, or clipped phrasing.",
            "Raised voice, rapid pacing, or audible tension.",
            "Shouting, interruptions, or severe distress.",
          ],
        },
      },
    });

    console.log(result.answers);
    ```

=== "REST"

    ```bash
    curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "gemini-decision-2",
        "input": [
          {
            "type": "audio",
            "uri": "YOUR_FILE_URI",
            "mime_type": "audio/wav"
          }
        ],
        "questions": {
          "has_background_alarm_or_siren": {
            "type": "noul",
            "instructions": "Can you hear an alarm, siren, or urgent alert sound in the background?",
            "criteria": {
              "true_description": "A distinct siren, fire alarm, car horn, or safety alert is audible.",
              "false_description": "Normal room noise, speech, traffic hum, or silence only."
            }
          },
          "environment": {
            "type": "choice",
            "instructions": "Which acoustic environment best describes where the caller is speaking from?",
            "criteria": {
              "quiet_indoor": "Clear voice in a quiet room or office with minimal echo.",
              "vehicle_or_road": "Engine rumble, road noise, or turn-signal clicks.",
              "crowded_public": "Multiple background voices, cafe chatter, or announcements.",
              "other": "Audio environment does not fit the categories above."
            }
          },
          "vocal_frustration": {
            "type": "score",
            "instructions": "Based on vocal tone, volume, and pacing (not only words), how frustrated does the caller sound?",
            "criteria": [
              "Calm and even tone with steady pacing.",
              "Mild impatience, sighs, or clipped phrasing.",
              "Raised voice, rapid pacing, or audible tension.",
              "Shouting, interruptions, or severe distress."
            ]
          }
        }
      }'
    ```

## 使用音訊剪輯檢視目標片段 {#clip-intervals}

長錄音不一定需要全檔分析。在 Interactions API 上，於 `audio` 區塊傳入 `processing` 偏移量（以秒為單位的 `start_offset` 與 `end_offset`），讓 Gemini Neon 只檢視你關心的視窗，並僅就該片段收取音訊 token 費用。

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="full_podcast.mp3")

interaction = client.interactions.create(
    model="gemini-4-neon",
    input=[
        {
            "type": "audio",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type,
            "processing": {
                "type": "static",
                "start_offset": "180s",
                "end_offset": "270s",
            },
        },
        {
            "type": "text",
            "text": (
                "Analyze the speaker transitions and pacing in this 90-second clip. "
                "Identify any overlapping speech, awkward silences over 2 seconds, "
                "or audio clipping artifacts with timestamps."
            ),
        },
    ],
    generation_config={"thinking_level": "high"},
)

print(interaction.output_text)
```

## 在兩階段音訊管線中結合兩個 API {#two-stage-pipeline}

在高流量串流中，對每段音訊片段都執行前沿推理模型，會在大多數片段都屬例行情況時浪費 token。改用兩階段模式：

1. **使用 Files API 上傳一次**

   將音訊錄音儲存一次，並在 Decisions API 與 Interactions API 之間重複使用其 URI。

2. **使用 Gemini Decision 2 進行閘門判斷與評分**

   在單次前向傳遞中，以 0 個輸出 token 執行校準的 `noul`、`choice` 與 `score` 檢查。

3. **將標記的音訊升級交給 Gemini Neon**

   只把跨越你的機率或信心門檻的片段傳送到 `gemini-4-neon`，進行附時間戳記的聲學診斷與結構化報告。


```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

uploaded_file = client.files.upload(file="qa_recording.wav")
audio_block = {
    "type": "audio",
    "uri": uploaded_file.uri,
    "mime_type": uploaded_file.mime_type,
}

# Stage 1: Fast, zero-output-token acoustic triage with Gemini Decision 2.
triage = client.decisions.create(
    model="gemini-decision-2",
    input=[audio_block],
    questions={
        "audio_quality_issue": {
            "type": "noul",
            "instructions": "Does the recording contain distortion, dropouts, heavy static, or mic clipping?",
        },
        "escalation_needed": {
            "type": "score",
            "instructions": "How urgent is supervisor review based on vocal tension and background disruption?",
            "criteria": [
                "Routine call with clear audio and calm tone.",
                "Minor hesitation or mild background noise.",
                "Noticeable frustration, interruptions, or distracting noise.",
                "Severe vocal distress, shouting, or unusable audio.",
            ],
        },
    },
)

quality = triage.answers["audio_quality_issue"]
escalation = triage.answers["escalation_needed"]

# Stage 2: Deep timestamped analysis with Gemini Neon only when flagged.
needs_deep_review = (
    quality.noul >= 0.7
    or escalation.score >= 1.8
    or escalation.confidence < 0.65
)

if needs_deep_review:
    analysis = client.interactions.create(
        model="gemini-4-neon",
        input=[
            audio_block,
            {
                "type": "text",
                "text": (
                    "List each timestamp (MM:SS) where vocal tension, interruptions, "
                    "or audio quality degradation occurs. Describe the acoustic cue "
                    "and recommend a coaching or engineering follow-up."
                ),
            },
        ],
        generation_config={"thinking_level": "high"},
    )
    print(analysis.output_text)
else:
    print("Passed acoustic QA; no escalation needed.")
```

## 最佳做法 {#best-practices}

* **在你自己的音訊集上評估**：非語音音訊品質會因麥克風、壓縮編解碼器與聲學領域而異。建立一組由你的實際錄音組成的標記測試集，並在上線前於該測試集上校準 Decision 2 門檻與 Neon 的 `thinking_level`（`low`、`medium`、`high`、`xhigh`）。
* **在判準中指名聲學線索**：撰寫 Decisions API 問題時，指定具體可聽見的訊號（例如嘆氣、重疊語音、剪輯失真或警笛聲），而不是抽象標籤。
* **將語音內容與人聲表現分開**：如果你希望模型獨立於所說內容之外判斷語調、節奏或背景事件，請在提示詞或問題指示中明確說明。
* **將低信心決策搭配 Neon 或人工審查**：使用 `answer.confidence` 攔截模稜兩可的片段（例如諷刺的笑聲或悶住的背景聲），而不是只以 `noul` 或 `score` 設定門檻。
* **對長錄音使用剪輯偏移量**：使用 Gemini Neon 分析數小時的音訊時，以 `start_offset` 與 `end_offset` 切出目標片段，讓延遲與 token 用量保持在可控範圍內。

## 限制 {#limitations}

* **音訊降取樣與單聲道混音**：Gemini 會將音訊降取樣至 16 Kbps，並將多聲道音訊合併為單一聲道。依賴立體聲空間分離（左聲道與右聲道）或超音波頻率的任務不受支援。
* **Token 與長度限制**：音訊每秒消耗 32 個 token。Gemini Neon 的 1,048,576 個 token 統一上下文視窗，在扣除提示詞文字、思考與輸出 token 前，最多可容納約 9.1 小時音訊；Gemini Decision 2 則有 262,144 個 token 的輸入限制（扣除文字指示前約 2.2 小時音訊）。
* **沒有專用的純音訊解析度旗標**：與圖片、影片和 PDF 不同，音訊區塊不接受 `resolution` 參數。
* **Decisions API 範圍**：Decisions API 在 `v1beta` 上執行，僅支援 `gemini-decision-2` 與 `gemini-decision-1`。它不支援上下文快取、Batch API，也不直接支援 `gs://` URI（請使用 Files API、15 MB 以內的 HTTPS URL，或內嵌 base64）。

## 後續步驟 {#whats-next}

* 在 [Decisions Playground](https://aistudio.google.com/apps/bundled/gemini-decisions-api-playground) 中互動式地實驗音訊問題。
* 在[音訊理解文件](/docs/audio/)中查看支援的 MIME 類型與 token 計算方式。
* 在 [Gemini Neon 的新功能](/docs/whats-new-gemini-4-neon/) 中比較思考等級與長解碼行為。
* 如果你的主要目標是專用的語音轉文字轉錄，請探索 [Gemini 3.5 Transcribe](/learn/gemini-3-5-transcribe-developer-guide/)。
