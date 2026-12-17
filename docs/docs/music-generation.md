# 使用 Lyria 生成與編輯音樂

使用 [Lyria 4](/docs/models/lyria-4/)（`lyria-4`）可生成長達 5 分鐘的 48 kHz 立體聲歌曲、以器樂音訊參考為條件生成新曲目，或直接編曲上傳的器樂。你也可以跨輪次修整曲目：替換特定段落、延長或在開頭加上音訊、修訂歌詞，或修改個別樂器層。Lyria 4 僅供[付費級別](/docs/billing/)使用（每次請求 $0.10，包含每一輪編輯）。

| 模型 | 模型 ID | 最適合 | 輸入 | 時長 | 輸出 |
| --- | --- | --- | --- | --- | --- |
| **Lyria 4** | `lyria-4` | 完整歌曲、音訊參考、多輪與分軌編輯 | 文字、器樂音訊 | 約 45 秒至 5 分鐘 | 48 kHz MP3 或 WAV |
| **Lyria 3.5** | `lyria-3.5` | 由文字或圖片生成完整歌曲 | 文字、圖片 | 最長約 3 分鐘 | 44.1 kHz MP3 或 WAV |
| **Lyria 3 Clip** | `lyria-3-clip-preview` | 由文字或圖片生成短片段與循環 | 文字、圖片 | 30 秒 | 44.1 kHz MP3 |

這三個模型都能透過 [Interactions API](/docs/interactions-overview/) 與 [`generateContent`](/docs/music-generation/?generate-content=true) 使用。

!!! note " "

    [Lyria RealTime](/docs/realtime-music-generation/)（`lyria-realtime-exp`）與
    [Live Music API](/api-reference/live-music/) 已於 2026 年 12 月 15 日
    [關閉](/docs/deprecations/#lyria-deprecated-models)，且不會自動轉向。
    如需非即時音樂生成，請使用 `lyria-4`、`lyria-3.5` 或
    `lyria-3-clip-preview`。

## 生成完整歌曲 {#full-song}

使用 `lyria-4`（僅限付費級別）可生成 48 kHz 立體聲歌曲（約 45 秒至 5 分鐘），歌曲具有明確段落與標記好的歌曲計畫。生成完整歌曲時，請設定寬裕的用戶端逾時（例如 300 秒）。你可以在提示詞中引導時長（例如 `"create a 2-minute song"`），或使用[時間戳記](/docs/music-generation/#timing)。

!!! note " "

    Lyria 模型需要 API 版本 `v1beta`，因為音樂端點目前在 `v1beta` 上提供服務。最新版 Google Gen AI SDK 預設使用 `v1`，因此建立用戶端時請固定使用 `v1beta`，以免發生 `404` 錯誤。請參閱 [API 版本](/docs/api-versions/#configure-api-version)。

=== "Python"

    ```python
    import base64
    from google import genai
    from google.genai import types

    client = genai.Client(
        http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
    )

    interaction = client.interactions.create(
        model="lyria-4",
        input="An epic cinematic orchestral piece about a journey home. Starts with a solo piano intro, builds through sweeping strings, and climaxes with a massive wall of sound.",
    )

    generated_audio = interaction.output_audio
    if generated_audio and generated_audio.data:
        with open("song.mp3", "wb") as f:
            f.write(base64.b64decode(generated_audio.data))

    lyrics = interaction.output_text
    if lyrics:
        print(f"Lyrics:\n{lyrics}")
    ```

=== "JavaScript"

    ```javascript
    import { writeFileSync } from "node:fs";
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({
      httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
    });

    const interaction = await client.interactions.create({
      model: "lyria-4",
      input:
        "A 90-second upbeat indie-pop song with warm acoustic guitars, crisp drums, and bright synth hooks about a midnight coastal drive.",
    });

    const generatedAudio = interaction.output_audio;
    if (generatedAudio?.data) {
      writeFileSync("song.mp3", Buffer.from(generatedAudio.data, "base64"));
    }

    const lyrics = interaction.output_text;
    if (lyrics) {
      console.log(`Lyrics:\n${lyrics}`);
    }
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
    import java.nio.file.Files;
    import java.nio.file.Paths;
    import java.util.Base64;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").timeout(300_000).build())
            .build();

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-4"))
            .input(
                InteractionsInput.of(
                    "An epic cinematic orchestral piece about a journey home. Starts with a solo piano intro, builds through sweeping strings, and climaxes with a massive wall of sound."))
            .build();

    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

    if (interaction.outputAudio().isPresent() && interaction.outputAudio().get().data().isPresent()) {
      byte[] audioBytes = Base64.getDecoder().decode(interaction.outputAudio().get().data().get());
      Files.write(Paths.get("song.mp3"), audioBytes);
    }

    interaction.outputText().ifPresent(lyrics -> System.out.println("Lyrics:\n" + lyrics));
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "encoding/base64"
        "fmt"
        "log"
        "os"
        "time"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{
                APIVersion: "v1beta",
                Timeout:    genai.Ptr(300 * time.Second),
            },
        })
        if err != nil {
            log.Fatal(err)
        }

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-4"),
                Input: genai.Ptr(interactions.NewInteractionsInput(
                    "An epic cinematic orchestral piece about a journey home. Starts with a solo piano intro, builds through sweeping strings, and climaxes with a massive wall of sound.",
                )),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }

        if res.Interaction.OutputAudio != nil && res.Interaction.OutputAudio.Data != nil {
            audioBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputAudio.Data)
            if err != nil {
                log.Fatal(err)
            }
            if err := os.WriteFile("song.mp3", audioBytes, 0644); err != nil {
                log.Fatal(err)
            }
        }

        if res.Interaction.OutputText != nil {
            fmt.Printf("Lyrics:\n%s\n", *res.Interaction.OutputText)
        }
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-4",
        Input = InteractionsInput.CreateStr(
            "An epic cinematic orchestral piece about a journey home. Starts with a solo piano intro, builds through sweeping strings, and climaxes with a massive wall of sound."),
    });

    var generatedAudio = response.Interaction?.OutputAudio;
    if (generatedAudio?.Data != null)
    {
        var audioBytes = Convert.FromBase64String(generatedAudio.Data);
        await File.WriteAllBytesAsync("song.mp3", audioBytes);
    }

    var lyrics = response.Interaction?.OutputText;
    if (lyrics != null)
    {
        Console.WriteLine($"Lyrics:\n{lyrics}");
    }
    ```


=== "REST"

    ```bash
    curl -sS -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "Content-Type: application/json" \
      -H "Api-Revision: 2026-05-20" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      --max-time 300 \
      -d '{
        "model": "lyria-4",
        "input": "A 90-second upbeat indie-pop song with warm acoustic guitars, crisp drums, and bright synth hooks."
      }' > song_response.json

    jq -r '.steps[] | select(.type=="model_output") | .content[] | select(.type=="audio") | .data' song_response.json | base64 -d > song.mp3
    ```

=== "CLI"

    ```bash
    gemini-api music "An epic cinematic orchestral piece about a journey home. Starts with a solo piano intro, builds through sweeping strings, and climaxes with a massive wall of sound." \
      -m lyria-4 \
      --out song.mp3
    ```

你可以使用 `interaction.output_audio`
屬性取得生成的音樂資料，該屬性會傳回最後生成的音訊區塊。你也可以使用
`interaction.output_text` 屬性取得歌曲的歌詞與結構。

!!! note " "

    便利屬性只會回傳最後一個音訊或文字區塊。若要讀取交錯回應中的每一個區塊，請改為迭代 `steps`。請參閱[交錯的歌詞與音樂](/docs/music-generation/#interleaved-output)。

## 生成音樂片段 {#generate-music}

`lyria-3-clip-preview` 會生成 **30 秒**的片段，並在 `steps` 中附上歌詞與歌曲結構。

=== "Python"

    ```python
    import base64
    from google import genai

    client = genai.Client(http_options={"api_version": "v1beta"})

    interaction = client.interactions.create(
        model="lyria-3-clip-preview",
        input="A short instrumental acoustic guitar piece.",
    )

    generated_audio = interaction.output_audio
    if generated_audio:
        with open("music.mp3", "wb") as f:
            f.write(base64.b64decode(generated_audio.data))

    lyrics = interaction.output_text
    if lyrics:
        print(f"Lyrics:\n{lyrics}")
    ```

=== "JavaScript"

    ```javascript
    import { GoogleGenAI } from '@google/genai';
    import * as fs from 'fs';

    const client = new GoogleGenAI({ httpOptions: { apiVersion: 'v1beta' } });

    const interaction = await client.interactions.create({
        model: 'lyria-3-clip-preview',
        input: 'A short instrumental acoustic guitar piece.',
    });

    const generatedAudio = interaction.output_audio;
    if (generatedAudio) {
      if (generatedAudio?.data) {
        fs.writeFileSync('music.mp3', Buffer.from(generatedAudio.data, 'base64'));
      }
    }

    const lyrics = interaction.output_text;
    if (lyrics) {
      console.log(`Lyrics:\n${lyrics}`);
    }
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
    import java.nio.file.Files;
    import java.nio.file.Paths;
    import java.util.Base64;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
            .build();

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-3-clip-preview"))
            .input(InteractionsInput.of("A short instrumental acoustic guitar piece."))
            .build();

    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

    if (interaction.outputAudio().isPresent() && interaction.outputAudio().get().data().isPresent()) {
      byte[] audioBytes = Base64.getDecoder().decode(interaction.outputAudio().get().data().get());
      Files.write(Paths.get("music.mp3"), audioBytes);
    }

    interaction.outputText().ifPresent(lyrics -> System.out.println("Lyrics:\n" + lyrics));
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "encoding/base64"
        "fmt"
        "log"
        "os"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
        })
        if err != nil {
            log.Fatal(err)
        }

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-3-clip-preview"),
                Input: genai.Ptr(interactions.NewInteractionsInput("A short instrumental acoustic guitar piece.")),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }

        if res.Interaction.OutputAudio != nil && res.Interaction.OutputAudio.Data != nil {
            audioBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputAudio.Data)
            if err != nil {
                log.Fatal(err)
            }
            if err := os.WriteFile("music.mp3", audioBytes, 0644); err != nil {
                log.Fatal(err)
            }
        }

        if res.Interaction.OutputText != nil {
            fmt.Printf("Lyrics:\n%s\n", *res.Interaction.OutputText)
        }
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-3-clip-preview",
        Input = InteractionsInput.CreateStr("A short instrumental acoustic guitar piece."),
    });

    var generatedAudio = response.Interaction?.OutputAudio;
    if (generatedAudio?.Data != null)
    {
        var audioBytes = Convert.FromBase64String(generatedAudio.Data);
        await File.WriteAllBytesAsync("music.mp3", audioBytes);
    }

    var lyrics = response.Interaction?.OutputText;
    if (lyrics != null)
    {
        Console.WriteLine($"Lyrics:\n{lyrics}");
    }
    ```


=== "REST"

    ```bash
    curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "Content-Type: application/json" \
    -H "Api-Revision: 2026-05-20" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -d '{
        "model": "lyria-3-clip-preview",
        "input": "A short instrumental acoustic guitar piece."
    }'
    ```

=== "CLI"

    ```bash
    gemini-api music "A short instrumental acoustic guitar piece." \
      -m lyria-3-clip-preview \
      --out music.mp3
    ```

## 選擇輸出格式 {#output-format}

預設情況下，`lyria-4` 會回傳 **48 kHz 立體聲 192 kbps CBR MP3**（`audio/mpeg`）。
若要要求未壓縮的 **48 kHz 立體聲 16-bit PCM WAV**（`audio/wav`），請將
`response_format` 設定為 `"mime_type": "audio/wav"`。

=== "Python"

    ```python
    from google import genai
    from google.genai import types

    client = genai.Client(
        http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
    )

    interaction = client.interactions.create(
        model="lyria-4",
        input="A 60-second solo acoustic piano nocturne in D minor.",
        response_format={"type": "audio", "mime_type": "audio/wav"},
    )
    ```

=== "JavaScript"

    ```javascript
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({
      httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
    });

    const interaction = await client.interactions.create({
      model: "lyria-4",
      input: "A 60-second solo acoustic piano nocturne in D minor.",
      response_format: {
        type: "audio",
        mime_type: "audio/wav",
      },
    });
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.AudioResponseFormat;
    import com.google.genai.gaos.models.interactions.AudioResponseFormatMimeType;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.interactions.ResponseFormat;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").timeout(300_000).build())
            .build();

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-4"))
            .input(InteractionsInput.of("A 60-second solo acoustic piano nocturne in D minor."))
            .responseFormat(
                CreateModelInteractionResponseFormat.of(
                    ResponseFormat.of(
                        AudioResponseFormat.builder()
                            .mimeType(AudioResponseFormatMimeType.AUDIO_WAV)
                            .build())))
            .build();

    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "log"
        "time"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{
                APIVersion: "v1beta",
                Timeout:    genai.Ptr(300 * time.Second),
            },
        })
        if err != nil {
            log.Fatal(err)
        }

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-4"),
                Input: genai.Ptr(interactions.NewInteractionsInput("A 60-second solo acoustic piano nocturne in D minor.")),
                ResponseFormat: genai.Ptr(interactions.NewCreateModelInteractionResponseFormat(
                    interactions.NewResponseFormat(interactions.AudioResponseFormat{
                        MimeType: interactions.AudioResponseFormatMimeTypeAudioWav.ToPointer(),
                    }),
                )),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }
        _ = res
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-4",
        Input = InteractionsInput.CreateStr("A 60-second solo acoustic piano nocturne in D minor."),
        ResponseFormat = new AudioResponseFormat
        {
            MimeType = AudioResponseFormatMimeType.AudioWav,
        },
    });
    ```


=== "REST"

    ```bash
    curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      -d '{
        "model": "lyria-4",
        "input": "A 60-second solo acoustic piano nocturne in D minor.",
        "response_format": {
            "type": "audio",
            "mime_type": "audio/wav"
        }
      }'
    ```

=== "CLI"

    ```bash
    gemini-api music "A 60-second solo acoustic piano nocturne in D minor." \
      -m lyria-4 \
      --body '{"response_format":{"type":"audio","mime_type":"audio/wav"}}' \
      --out output.wav
    ```

## 使用器樂音訊參考 {#audio-reference}

`lyria-4` 可透過 Files API 或內嵌 base64 `data` 接受純器樂的 WAV 或 MP3 片段。你的提示詞會選擇以下兩種模式之一：

| 模式 | 提示詞寫法 | 時間軸行為 |
| --- | --- | --- |
| **風格條件** | 要求一首受片段律動、速度或音色啟發的新歌 | 不鎖定時間軸的新結構；取樣最長約 30 秒的風格視窗 |
| **直接編曲** | 要求圍繞片段編曲、混音、翻唱、替換樂器、加上人聲、局部補繪或延長片段 | 鎖定上傳的時間軸（最長約 5 分鐘／307 秒） |

!!! warning " "

    為避免模仿真人聲音，上傳的原始音訊必須是純器樂，且不得偵測到歌唱、說話、哼唱或前景人聲（否則請求會失敗，回傳 HTTP `400` 錯誤與 `error.code == "prohibited_content"`；在背景模式執行時則為 `interaction.errors[].code == "prohibited_content"`）。每次呼叫請傳入一個 WAV 或 MP3 片段：長度至少 3 秒，上傳上限約 5 分鐘（307 秒）。若要編輯由 `lyria-4` 生成的人聲歌曲，請用 `previous_interaction_id` 串接輪次，不要重新上傳音訊。

### 以風格參考為條件生成新歌 {#audio-reference-style}

透過 Files API 上傳器樂片段（或傳入內嵌 base64 `data`），並描述要依其感覺創作的新歌：

=== "Python"

    ```python
    import base64
    from google import genai
    from google.genai import types

    client = genai.Client(
        http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
    )

    audio_ref = client.files.upload(file="reference_instrumental.wav")

    interaction = client.interactions.create(
        model="lyria-4",
        input=[
            {
                "type": "text",
                "text": (
                    "Using the tempo, warm harmonic progression, and groove of this "
                    "instrumental reference, compose a new 90-second lo-fi jazz-hop "
                    "track with brushed drums, upright bass, and Rhodes piano. "
                    "Instrumental only."
                ),
            },
            {
                "type": "audio",
                "uri": audio_ref.uri,
                "mime_type": audio_ref.mime_type,
            },
        ],
    )

    if interaction.output_audio and interaction.output_audio.data:
        with open("style_guided.mp3", "wb") as f:
            f.write(base64.b64decode(interaction.output_audio.data))
    ```

=== "JavaScript"

    ```javascript
    import { writeFileSync } from "node:fs";
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({
      httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
    });

    const audioRef = await client.files.upload({
      file: "reference_instrumental.wav",
      config: { mimeType: "audio/wav" },
    });

    const interaction = await client.interactions.create({
      model: "lyria-4",
      input: [
        {
          type: "text",
          text:
            "Using the tempo, warm harmonic progression, and groove of this " +
            "instrumental reference, compose a new 90-second lo-fi jazz-hop " +
            "track with brushed drums, upright bass, and Rhodes piano. " +
            "Instrumental only.",
        },
        {
          type: "audio",
          uri: audioRef.uri,
          mime_type: audioRef.mimeType,
        },
      ],
    });

    if (interaction.output_audio?.data) {
      writeFileSync(
        "style_guided.mp3",
        Buffer.from(interaction.output_audio.data, "base64"),
      );
    }
    ```

=== "REST"

    ```bash
    jq -n --rawfile b64 <(base64 < reference_instrumental.wav | tr -d '\n') '{
      model: "lyria-4",
      input: [
        {
          type: "text",
          text: "Using the tempo and harmonic feel of this instrumental reference, compose a new 90-second lo-fi jazz-hop track. Instrumental only."
        },
        {type: "audio", mime_type: "audio/wav", data: $b64}
      ]
    }' | curl -sS -X POST \
      "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      --data-binary @- > style_response.json
    ```

### 編曲或直接編輯上傳的器樂曲目 {#audio-reference-direct-edit}

若要讓器樂草稿或伴奏曲目鎖定其時間軸，請直接述明編輯動作。要求模型組建樂團、替換樂器或加上人聲：

=== "Python"

    ```python
    from google import genai
    from google.genai import types

    client = genai.Client(
        http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
    )

    sketch = client.files.upload(file="piano_chord_sketch.wav")

    # Turn a solo instrumental sketch into a full arrangement with vocals
    arranged = client.interactions.create(
        model="lyria-4",
        input=[
            {
                "type": "text",
                "text": (
                    "Keep this piano progression intact on its exact timeline and "
                    "build a full indie-pop arrangement around it with crisp drums, "
                    "warm bass, subtle synth pads, and soulful female vocals singing "
                    "about driving home at dawn."
                ),
            },
            {
                "type": "audio",
                "uri": sketch.uri,
                "mime_type": sketch.mime_type,
            },
        ],
    )
    ```

=== "JavaScript"

    ```javascript
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({
      httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
    });

    const sketch = await client.files.upload({
      file: "piano_chord_sketch.wav",
      config: { mimeType: "audio/wav" },
    });

    const arranged = await client.interactions.create({
      model: "lyria-4",
      input: [
        {
          type: "text",
          text:
            "Keep this piano progression intact on its exact timeline and " +
            "build a full indie-pop arrangement around it with crisp drums, " +
            "warm bass, subtle synth pads, and soulful female vocals singing " +
            "about driving home at dawn.",
        },
        {
          type: "audio",
          uri: sketch.uri,
          mime_type: sketch.mimeType,
        },
      ],
    });
    ```

=== "REST"

    ```bash
    jq -n --rawfile b64 <(base64 < piano_chord_sketch.wav | tr -d '\n') '{
      model: "lyria-4",
      input: [
        {
          type: "text",
          text: "Keep this piano progression intact on its exact timeline and build a full indie-pop arrangement around it with crisp drums, warm bass, subtle synth pads, and soulful female vocals singing about driving home at dawn."
        },
        {type: "audio", mime_type: "audio/wav", data: $b64}
      ]
    }' | curl -sS -X POST \
      "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      --data-binary @- > arranged_response.json
    ```

由於 `arranged` 是已儲存的 `lyria-4` interaction（預設 `store=True`），你可以用 `previous_interaction_id=arranged.id` 繼續編輯這首曲目及其新加入的人聲。

## 多輪歌曲編輯、局部補繪、外擴生成與分軌 {#edit-a-song}

若要迭代修整曲目，請在 `previous_interaction_id` 中傳入先前任一 `lyria-4` interaction 的 `id`（`store` 預設為 `true`）。伺服器會跨輪次保留音訊狀態與標記好的歌曲計畫，人聲歌曲亦然。

### 多輪工作流程總覽 {#multi-turn-editing}

每一輪都會回傳新的 interaction ID 與渲染好的曲目，因此你可以依序串接編輯，或從先前任一 `interaction.id` 分支出去：

=== "Python"

    ```python
    import base64
    from google import genai
    from google.genai import types

    client = genai.Client(
        http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
    )

    # Turn 1: Generate an initial 90-second song
    turn1 = client.interactions.create(
        model="lyria-4",
        input=(
            "Create a 90-second nostalgic synthwave pop track at 112 BPM in A minor "
            "with analog arpeggios, punchy 80s drums, and female vocals about neon "
            "streets after rain."
        ),
    )
    print(turn1.output_text)  # Inspect section headers and lyrics for targeted edits

    # Turn 2: Localized inpainting on a specific time window
    turn2 = client.interactions.create(
        model="lyria-4",
        previous_interaction_id=turn1.id,
        input=(
            "Between 0:40 and 0:55, replace the synth lead with a soaring electric "
            "guitar solo while keeping everything before 0:40 and after 0:55 identical."
        ),
    )

    # Turn 3: Outpaint (extend the ending) from Turn 2
    turn3 = client.interactions.create(
        model="lyria-4",
        previous_interaction_id=turn2.id,
        input=(
            "Extend the end of this song by 35 seconds with a stripped-back synth "
            "pad bridge that builds into one final anthemic chorus and a clean fade-out."
        ),
    )

    if turn3.output_audio and turn3.output_audio.data:
        with open("final_song.mp3", "wb") as f:
            f.write(base64.b64decode(turn3.output_audio.data))
    ```

=== "JavaScript"

    ```javascript
    import { writeFileSync } from "node:fs";
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({
      httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
    });

    // Turn 1: Generate an initial 90-second song
    const turn1 = await client.interactions.create({
      model: "lyria-4",
      input:
        "Create a 90-second nostalgic synthwave pop track at 112 BPM in A minor " +
        "with analog arpeggios, punchy 80s drums, and female vocals about neon " +
        "streets after rain.",
    });
    console.log(turn1.output_text);

    // Turn 2: Localized inpainting on a specific time window
    const turn2 = await client.interactions.create({
      model: "lyria-4",
      previous_interaction_id: turn1.id,
      input:
        "Between 0:40 and 0:55, replace the synth lead with a soaring electric " +
        "guitar solo while keeping everything before 0:40 and after 0:55 identical.",
    });

    // Turn 3: Outpaint (extend the ending) from Turn 2
    const turn3 = await client.interactions.create({
      model: "lyria-4",
      previous_interaction_id: turn2.id,
      input:
        "Extend the end of this song by 35 seconds with a stripped-back synth " +
        "pad bridge that builds into one final anthemic chorus and a clean fade-out.",
    });

    if (turn3.output_audio?.data) {
      writeFileSync(
        "final_song.mp3",
        Buffer.from(turn3.output_audio.data, "base64"),
      );
    }
    ```

=== "REST"

    ```bash
    # Turn 1: Generate an initial 90-second song
    curl -sS -X POST \
      "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      -d '{
        "model": "lyria-4",
        "input": "Create a 90-second nostalgic synthwave pop track at 112 BPM in A minor with analog arpeggios, punchy 80s drums, and female vocals about neon streets after rain."
      }' > turn1.json

    # Turn 2: Localized inpainting on a specific time window
    TURN1_ID=$(jq -r '.id' turn1.json)

    jq -n --arg prev "$TURN1_ID" '{
      model: "lyria-4",
      previous_interaction_id: $prev,
      input: "Between 0:40 and 0:55, replace the synth lead with a soaring electric guitar solo while keeping everything before 0:40 and after 0:55 identical."
    }' | curl -sS -X POST \
      "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      --data-binary @- > turn2.json

    # Turn 3: Outpaint (extend the ending) from Turn 2
    TURN2_ID=$(jq -r '.id' turn2.json)

    jq -n --arg prev "$TURN2_ID" '{
      model: "lyria-4",
      previous_interaction_id: $prev,
      input: "Extend the end of this song by 35 seconds with a stripped-back synth pad bridge that builds into one final anthemic chorus and a clean fade-out."
    }' | curl -sS -X POST \
      "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      --data-binary @- > turn3.json
    ```

### 局部編輯與補繪 {#inpainting}

局部編輯會保留歌曲未觸及的部分，只重新生成指定的段落。你可以用三種方式指定編輯目標：

*   **時間戳記視窗（`M:SS` 至 `M:SS`）：** 替換樂器、加入 drop，或修正確切的區間。
*   **具名段落：** 指定 `interaction.output_text` 中的標籤，例如 `"the intro"`、`"Verse 2"` 或 `"the second chorus"`。
*   **歌詞與翻譯：** 在鎖定旋律與伴奏的情況下，重寫特定歌詞行或翻譯副歌。

寫法範例請參閱[編輯與局部補繪指定區間](/docs/lyria-prompt-guide/#inpaint-prompts)。

### 延長、前置與插入段落 {#outpainting}

外擴生成會將曲目延伸到原始邊界之外（總長最長約 5 分鐘／307 秒），同時讓既有音訊在更新後的時間軸上保持完整：

*   **延長結尾：** 在曲目結束後接上指定時長，或開放式延續。
*   **前置前奏：** 在 `0:00` 之前加入新音訊，並將歌曲完整地往後推移。請使用 *"prepend"*，不要用 *"replace the intro"*（那會在原位置局部補繪）。
*   **插入段落：** 在兩個既有段落之間加入橋段、獨奏或 breakdown。

提示詞範例請參閱[延長、前置與插入段落](/docs/lyria-prompt-guide/#outpaint-prompts)。

=== "Python"

    ```python
    from google import genai
    from google.genai import types

    client = genai.Client(
        http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
    )
    turn1_id = "<PRIOR_INTERACTION_ID>"  # interaction.id from a prior lyria-4 turn

    # Left-edge outpainting: prepend a new 15-second intro before 0:00
    with_intro = client.interactions.create(
        model="lyria-4",
        previous_interaction_id=turn1_id,
        input=(
            "Prepend a 15-second atmospheric intro with soft vinyl crackle and "
            "solo Rhodes chords before the current track begins, keeping the "
            "existing song intact right after the intro."
        ),
    )

    # Right-edge outpainting: append a bridge and final chorus
    extended = client.interactions.create(
        model="lyria-4",
        previous_interaction_id=with_intro.id,
        input=(
            "Extend the end of the track by 40 seconds with an emotional breakdown "
            "bridge followed by a full-energy final chorus and gentle fade-out."
        ),
    )
    ```

=== "JavaScript"

    ```javascript
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({
      httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
    });
    const turn1Id = "<PRIOR_INTERACTION_ID>"; // interaction.id from a prior lyria-4 turn

    // Left-edge outpainting: prepend a new 15-second intro before 0:00
    const withIntro = await client.interactions.create({
      model: "lyria-4",
      previous_interaction_id: turn1Id,
      input:
        "Prepend a 15-second atmospheric intro with soft vinyl crackle and " +
        "solo Rhodes chords before the current track begins, keeping the " +
        "existing song intact right after the intro.",
    });

    // Right-edge outpainting: append a bridge and final chorus
    const extended = await client.interactions.create({
      model: "lyria-4",
      previous_interaction_id: withIntro.id,
      input:
        "Extend the end of the track by 40 seconds with an emotional breakdown " +
        "bridge followed by a full-energy final chorus and gentle fade-out.",
    });
    ```

=== "REST"

    ```bash
    # Left-edge outpainting: prepend a new 15-second intro before 0:00
    TURN1_ID=$(jq -r '.id' turn1.json)

    jq -n --arg prev "$TURN1_ID" '{
      model: "lyria-4",
      previous_interaction_id: $prev,
      input: "Prepend a 15-second atmospheric intro with soft vinyl crackle and solo Rhodes chords before the current track begins, keeping the existing song intact right after the intro."
    }' | curl -sS -X POST \
      "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      --data-binary @- > with_intro.json

    # Right-edge outpainting: append a bridge and final chorus
    INTRO_ID=$(jq -r '.id' with_intro.json)

    jq -n --arg prev "$INTRO_ID" '{
      model: "lyria-4",
      previous_interaction_id: $prev,
      input: "Extend the end of the track by 40 seconds with an emotional breakdown bridge followed by a full-energy final chorus and gentle fade-out."
    }' | curl -sS -X POST \
      "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      --data-binary @- > extended.json
    ```

### 單一分軌編輯與翻唱 {#stem-edits}

分軌（stem）是孤立的音樂層，例如鼓、貝斯、人聲或吉他。你可以提示 `lyria-4` **每次呼叫隔離、移除、加入或替換一個分軌**，或將整首曲目改編成新曲風。每次呼叫會回傳一首立體聲曲目；串接多個輪次即可套用多項分軌變更。提示詞模式請參閱[單一分軌編輯](/docs/lyria-prompt-guide/#stem-prompts)。

!!! note " "

    在 Interactions API 中串接 `previous_interaction_id` 需要 `store=True`。已儲存的 `lyria-4` interaction 遵循付費級別標準的 55 天保留期限（請參閱[資料儲存與保留](/docs/interactions-overview/#data-storage-retention)）。不過，若先前某一輪透過 Files API 傳入音訊參考，後續的 `previous_interaction_id` 呼叫會在該上傳檔案到期（48 小時）後失敗。若要讓音訊參考編輯鏈在整個 55 天期限內都可編輯，請改傳內嵌音訊 `data`。若要在不使用伺服器端儲存的情況下進行無狀態編輯，請參閱[使用 `generateContent` 編輯歌曲](/docs/music-generation/?generate-content=true#edit-a-song)。

## 解析回應 {#parse-response}

Lyria 4 與 Lyria 3.5 的回應在 `steps` 陣列中包含 `model_output` 步驟。每個步驟內，`text` 內容區塊存放歌詞或歌曲結構，`audio` 內容區塊存放 base64 編碼的音訊。

=== "Python"

    ```python
    generated_audio = interaction.output_audio
    if generated_audio and generated_audio.data:
        mime_type = generated_audio.mime_type or "audio/mpeg"
        ext = "wav" if mime_type == "audio/wav" else "mp3"
        with open(f"output.{ext}", "wb") as f:
            f.write(base64.b64decode(generated_audio.data))

    lyrics = interaction.output_text
    if lyrics:
        print(f"Lyrics:\n{lyrics}")
    ```

=== "JavaScript"

    ```javascript
    const generatedAudio = interaction.output_audio;
    if (generatedAudio?.data) {
        const ext = generatedAudio.mime_type === 'audio/wav' ? 'wav' : 'mp3';
        fs.writeFileSync(`output.${ext}`, Buffer.from(generatedAudio.data, 'base64'));
    }

    const lyrics = interaction.output_text;
    if (lyrics) {
        console.log("Lyrics:\n" + lyrics);
    }
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
    import java.nio.file.Files;
    import java.nio.file.Paths;
    import java.util.Base64;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
            .build();

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-4"))
            .input(InteractionsInput.of("A song about a starry night."))
            .build();

    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

    if (interaction.outputAudio().isPresent() && interaction.outputAudio().get().data().isPresent()) {
      byte[] audioBytes = Base64.getDecoder().decode(interaction.outputAudio().get().data().get());
      Files.write(Paths.get("output.mp3"), audioBytes);
    }

    if (interaction.outputText().isPresent()) {
      System.out.println("Lyrics:\n" + interaction.outputText().get());
    }
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "encoding/base64"
        "fmt"
        "log"
        "os"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
        })
        if err != nil {
            log.Fatal(err)
        }

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-4"),
                Input: genai.Ptr(interactions.NewInteractionsInput("A song about a starry night.")),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }

        if res.Interaction.OutputAudio != nil && res.Interaction.OutputAudio.Data != nil {
            audioBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputAudio.Data)
            if err != nil {
                log.Fatal(err)
            }
            if err := os.WriteFile("output.mp3", audioBytes, 0644); err != nil {
                log.Fatal(err)
            }
        }

        if res.Interaction.OutputText != nil {
            fmt.Printf("Lyrics:\n%s\n", *res.Interaction.OutputText)
        }
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-4",
        Input = InteractionsInput.CreateStr("A song about a starry night."),
    });

    var generatedAudio = response.Interaction?.OutputAudio;
    if (generatedAudio?.Data != null)
    {
        var audioBytes = Convert.FromBase64String(generatedAudio.Data);
        await File.WriteAllBytesAsync("output.mp3", audioBytes);
    }

    var lyrics = response.Interaction?.OutputText;
    if (lyrics != null)
    {
        Console.WriteLine($"Lyrics:\n{lyrics}");
    }
    ```


=== "REST"

    ```bash
    curl ... | jq -r '.steps[] | select(.type=="model_output") | .content[] | select(.type=="audio") | .data' | base64 -d > output.mp3
    ```

### 交錯的歌詞與音樂 {#interleaved-output}

當你需要以程式完整存取 Lyria 4 或 Lyria 3.5 的每一個步驟與內容區塊時，請迭代 `interaction.steps`：

=== "Python"

    ```python
    lyrics = []
    audio_data = None

    for step in interaction.steps:
        if step.type == "model_output":
            for content_block in step.content:
                if content_block.type == "audio":
                    audio_data = base64.b64decode(content_block.data)
                elif content_block.type == "text":
                    lyrics.append(content_block.text)

    if lyrics:
        print("Lyrics:\n" + "\n".join(lyrics))

    if audio_data:
        with open("output.mp3", "wb") as f:
            f.write(audio_data)
    ```

=== "JavaScript"

    ```javascript
    const lyrics = [];
    let audioData = null;

    for (const step of interaction.steps) {
        if (step.type === 'model_output') {
            for (const contentBlock of step.content || []) {
                if (contentBlock.type === 'audio') {
                    audioData = Buffer.from(contentBlock.data, 'base64');
                } else if (contentBlock.type === 'text') {
                    lyrics.push(contentBlock.text);
                }
            }
        }
    }

    if (lyrics.length) {
        console.log("Lyrics:\n" + lyrics.join("\n"));
    }

    if (audioData) {
        fs.writeFileSync("output.mp3", audioData);
    }
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.AudioContent;
    import com.google.genai.gaos.models.interactions.Content;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.interactions.ModelOutputStep;
    import com.google.genai.gaos.models.interactions.Step;
    import com.google.genai.gaos.models.interactions.TextContent;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
    import java.nio.file.Files;
    import java.nio.file.Paths;
    import java.util.ArrayList;
    import java.util.Base64;
    import java.util.List;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
            .build();

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-4"))
            .input(InteractionsInput.of("A song about a starry night."))
            .build();

    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

    List<String> lyrics = new ArrayList<>();
    byte[] audioData = null;

    if (interaction.steps().isPresent()) {
      for (Step step : interaction.steps().get()) {
        if (step instanceof ModelOutputStep) {
          ModelOutputStep outputStep = (ModelOutputStep) step;
          if (outputStep.content().isPresent()) {
            for (Content contentBlock : outputStep.content().get()) {
              if (contentBlock instanceof AudioContent) {
                AudioContent audioBlock = (AudioContent) contentBlock;
                if (audioBlock.data().isPresent()) {
                  audioData = Base64.getDecoder().decode(audioBlock.data().get());
                }
              } else if (contentBlock instanceof TextContent) {
                TextContent textBlock = (TextContent) contentBlock;
                textBlock.text().ifPresent(lyrics::add);
              }
            }
          }
        }
      }
    }

    if (!lyrics.isEmpty()) {
      System.out.println("Lyrics:\n" + String.join("\n", lyrics));
    }

    if (audioData != null) {
      Files.write(Paths.get("output.mp3"), audioData);
    }
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "encoding/base64"
        "fmt"
        "log"
        "os"
        "strings"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
        })
        if err != nil {
            log.Fatal(err)
        }

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-4"),
                Input: genai.Ptr(interactions.NewInteractionsInput("A song about a starry night.")),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }

        var lyrics []string
        var audioData []byte

        for _, step := range res.Interaction.Steps {
            if step.ModelOutputStep != nil {
                for _, contentBlock := range step.ModelOutputStep.Content {
                    if contentBlock.AudioContent != nil && contentBlock.AudioContent.Data != nil {
                        decoded, err := base64.StdEncoding.DecodeString(*contentBlock.AudioContent.Data)
                        if err != nil {
                            log.Fatal(err)
                        }
                        audioData = decoded
                    } else if contentBlock.TextContent != nil {
                        lyrics = append(lyrics, contentBlock.TextContent.Text)
                    }
                }
            }
        }

        if len(lyrics) > 0 {
            fmt.Printf("Lyrics:\n%s\n", strings.Join(lyrics, "\n"))
        }

        if audioData != nil {
            if err := os.WriteFile("output.mp3", audioData, 0644); err != nil {
                log.Fatal(err)
            }
        }
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-4",
        Input = InteractionsInput.CreateStr("A song about a starry night."),
    });

    var lyrics = new List<string>();
    byte[]? audioData = null;

    foreach (var step in response.Interaction?.Steps ?? [])
    {
        if (step.ModelOutputStep?.Content != null)
        {
            foreach (var contentBlock in step.ModelOutputStep.Content)
            {
                if (contentBlock.AudioContent?.Data != null)
                {
                    audioData = Convert.FromBase64String(contentBlock.AudioContent.Data);
                }
                else if (contentBlock.TextContent != null)
                {
                    lyrics.Add(contentBlock.TextContent.Text);
                }
            }
        }
    }

    if (lyrics.Count > 0)
    {
        Console.WriteLine("Lyrics:\n" + string.Join("\n", lyrics));
    }

    if (audioData != null)
    {
        await File.WriteAllBytesAsync("output.mp3", audioData);
    }
    ```


## 定價與計費 {#billing}

`lyria-4` 僅供[付費級別](/docs/billing/)使用，並以每次請求 **$0.10** 計費，不論歌曲長度（約 45 秒至 5 分鐘）。

*   **每一輪編輯都是一次請求。** 首次生成與每一個回傳歌曲的後續輪次都以 $0.10 計費。這包括局部補繪、延長或前置段落、翻唱與曲風變更、歌詞編輯與翻譯，以及分軌編輯。一個三輪編輯工作階段（生成、局部補繪、延長）會以三次請求計費。
*   **分支依輪次計費。** 每一次使用 `previous_interaction_id` 的呼叫都分別計費，包括從同一個先前輪次建立多個變化版本時。
*   **被封鎖的請求不計費。** 被安全篩選器封鎖且未回傳音訊的請求不會收費。
*   **輸出 token 數量不影響費用。** `usage.total_output_tokens` 對 `lyria-4` 回報 `0`。計費為每次請求的固定價格。

完整價格清單請參閱[定價](/docs/pricing/#lyria-4)。

## 從 Lyria 3.5 遷移 {#migrate}

Lyria 4 是新音樂專案的建議模型。`lyria-3.5` 與 `lyria-3-clip-preview` 仍可使用。

| 功能 | Lyria 3.5（`lyria-3.5`） | Lyria 4（`lyria-4`） |
| --- | --- | --- |
| 音訊 | 44.1 kHz 立體聲 MP3 或 WAV | 48 kHz 立體聲 MP3（預設）或 WAV |
| 歌曲長度 | 最長約 3 分鐘 | 約 45 秒至 5 分鐘 |
| 輸入 | 文字、最多 10 張圖片 | 文字、一個純器樂音訊片段 |
| 編輯 | 僅單輪 | 多輪：局部補繪、延長、翻唱、歌詞編輯、分軌編輯 |
| 價格 | 每首歌 $0.08 | 每次請求 $0.10，包含編輯輪次 |

遷移方式：

1.  **將模型 ID 改為** `lyria-4`。
2.  **在用戶端固定使用 API 版本 `v1beta`**。
3.  **圖片提示詞留在 Lyria 3.5。** Lyria 4 不接受圖片輸入，因此圖片生成音樂的請求請繼續路由到 `lyria-3.5`。
4.  **提高用戶端逾時**（例如提高到 300 秒），以便生成完整歌曲。
5.  **移除不支援的參數。** `system_instruction` 在 Lyria 4 上會回傳 `400 INVALID_ARGUMENT`，且不支援思考設定。
6.  **規劃最短長度。** Lyria 4 歌曲至少約 45 秒。30 秒片段請使用 `lyria-3-clip-preview`。
7.  **更新成本估算。** 每一輪編輯都以一次請求計費。請參閱[定價與計費](/docs/music-generation/#billing)。

## 從圖片生成音樂 {#image-to-music}

!!! note " "

    圖片生成音樂的輸入支援於 `lyria-3.5` 與 `lyria-3-clip-preview`。
    `lyria-4` 僅接受文字與純器樂音訊參考。

在 `input` 清單中連同文字提示詞一起提供最多 **10 張圖片**，即可用 `lyria-3.5` 創作受視覺內容啟發的音樂：

=== "Python"

    ```python
    import base64

    with open("desert_sunset.jpg", "rb") as f:
        image_bytes = f.read()
        image_b64 = base64.b64encode(image_bytes).decode("utf-8")

    response = client.interactions.create(
        model="lyria-3.5",
        input=[
            {
                "type": "text",
                "text": "An atmospheric ambient track inspired by the mood and colors in this image.",
            },
            {
                "type": "image",
                "mime_type": "image/jpeg",
                "data": image_b64,
            },
        ],
    )
    ```

=== "JavaScript"

    ```javascript
    import * as fs from "fs";

    const imageBytes = fs.readFileSync("desert_sunset.jpg").toString("base64");

    const interaction = await client.interactions.create({
        model: "lyria-3.5",
        input: [
            {
                type: "text",
                text: "An atmospheric ambient track inspired by the mood and colors in this image.",
            },
            {
                type: "image",
                mime_type: "image/jpeg",
                data: imageBytes,
            },
        ],
    });
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.Content;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.ImageContent;
    import com.google.genai.gaos.models.interactions.ImageContentMimeType;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.interactions.TextContent;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
    import java.nio.file.Files;
    import java.nio.file.Paths;
    import java.util.Arrays;
    import java.util.Base64;
    import java.util.List;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
            .build();

    byte[] imageBytes = Files.readAllBytes(Paths.get("desert_sunset.jpg"));
    String imageB64 = Base64.getEncoder().encodeToString(imageBytes);

    Content textContent =
        TextContent.builder()
            .text("An atmospheric ambient track inspired by the mood and colors in this image.")
            .build();
    Content imageContent =
        ImageContent.builder()
            .mimeType(ImageContentMimeType.IMAGE_JPEG)
            .data(imageB64)
            .build();

    List<Content> contents = Arrays.asList(textContent, imageContent);

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-3.5"))
            .input(InteractionsInput.ofContent(contents))
            .build();

    Interaction response =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "encoding/base64"
        "log"
        "os"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
        })
        if err != nil {
            log.Fatal(err)
        }

        imageBytes, err := os.ReadFile("desert_sunset.jpg")
        if err != nil {
            log.Fatal(err)
        }
        imageB64 := base64.StdEncoding.EncodeToString(imageBytes)

        contents := []interactions.Content{
            interactions.NewContent(interactions.TextContent{
                Text: "An atmospheric ambient track inspired by the mood and colors in this image.",
            }),
            interactions.NewContent(interactions.ImageContent{
                MimeType: interactions.ImageContentMimeTypeImageJpeg.ToPointer(),
                Data:     genai.Ptr(imageB64),
            }),
        }

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-3.5"),
                Input: genai.Ptr(interactions.NewInteractionsInput(contents)),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }
        _ = res
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var imageBytes = await File.ReadAllBytesAsync("desert_sunset.jpg");
    var imageB64 = Convert.ToBase64String(imageBytes);

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-3.5",
        Input = InteractionsInput.CreateArrayOfContent(new List<Content>
        {
            Content.CreateText(new TextContent
            {
                Text = "An atmospheric ambient track inspired by the mood and colors in this image.",
            }),
            Content.CreateImage(new ImageContent
            {
                MimeType = ImageContentMimeType.ImageJpeg,
                Data = imageB64,
            }),
        }),
    });
    ```


=== "REST"

    ```bash
    curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H 'Content-Type: application/json' \
      -d '{
        "model": "lyria-3.5",
        "input": [
          {"type": "text", "text": "An atmospheric ambient track inspired by the mood and colors in this image."},
          {"type": "image", "mime_type": "image/jpeg", "data": "/9j/4AAQSkZJRgABAQEASABIAAD/2wBDAP//////////////////////////////////////////////////////////////////////////////////////wgALCAABAAEBAREA/8QAFBABAAAAAAAAAAAAAAAAAAAAAP/aAAgBAQABPxA="}
        ]
      }'
    ```

## 提供自訂歌詞 {#custom-lyrics}

在提示詞中加入自己的歌詞，並使用 `[Verse]`、`[Chorus]`、`[Bridge]` 等段落標籤引導歌曲結構：

=== "Python"

    ```python
    from google import genai
    from google.genai import types

    client = genai.Client(
        http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
    )

    prompt = """
    Create a dreamy indie pop song with the following lyrics:

    [Verse 1]
    Walking through the neon glow,
    city lights reflect below,
    every shadow tells a story,
    every corner, fading glory.

    [Chorus]
    We are the echoes in the night,
    burning brighter than the light,
    hold on tight, don't let me go,
    we are the echoes down below.

    [Verse 2]
    Footsteps lost on empty streets,
    rhythms sync to heartbeats,
    whispers carried by the breeze,
    dancing through the autumn leaves.
    """

    interaction = client.interactions.create(
        model="lyria-4",
        input=prompt,
    )
    ```

=== "JavaScript"

    ```javascript
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({
      httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
    });

    const prompt = `
    Create a dreamy indie pop song with the following lyrics:

    [Verse 1]
    Walking through the neon glow,
    city lights reflect below,
    every shadow tells a story,
    every corner, fading glory.

    [Chorus]
    We are the echoes in the night,
    burning brighter than the light,
    hold on tight, don't let me go,
    we are the echoes down below.

    [Verse 2]
    Footsteps lost on empty streets,
    rhythms sync to heartbeats,
    whispers carried by the breeze,
    dancing through the autumn leaves.
    `;

    const interaction = await client.interactions.create({
      model: "lyria-4",
      input: prompt,
    });
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").timeout(300_000).build())
            .build();

    String prompt =
        "Create a dreamy indie pop song with the following lyrics:\n\n"
            + "[Verse 1]\n"
            + "Walking through the neon glow,\n"
            + "city lights reflect below,\n"
            + "every shadow tells a story,\n"
            + "every corner, fading glory.\n\n"
            + "[Chorus]\n"
            + "We are the echoes in the night,\n"
            + "burning brighter than the light,\n"
            + "hold on tight, don't let me go,\n"
            + "we are the echoes down below.\n\n"
            + "[Verse 2]\n"
            + "Footsteps lost on empty streets,\n"
            + "rhythms sync to heartbeats,\n"
            + "whispers carried by the breeze,\n"
            + "dancing through the autumn leaves.";

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-4"))
            .input(InteractionsInput.of(prompt))
            .build();

    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "log"
        "time"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{
                APIVersion: "v1beta",
                Timeout:    genai.Ptr(300 * time.Second),
            },
        })
        if err != nil {
            log.Fatal(err)
        }

        prompt := "Create a dreamy indie pop song with the following lyrics:\n\n" +
            "[Verse 1]\n" +
            "Walking through the neon glow,\n" +
            "city lights reflect below,\n" +
            "every shadow tells a story,\n" +
            "every corner, fading glory.\n\n" +
            "[Chorus]\n" +
            "We are the echoes in the night,\n" +
            "burning brighter than the light,\n" +
            "hold on tight, don't let me go,\n" +
            "we are the echoes down below.\n\n" +
            "[Verse 2]\n" +
            "Footsteps lost on empty streets,\n" +
            "rhythms sync to heartbeats,\n" +
            "whispers carried by the breeze,\n" +
            "dancing through the autumn leaves."

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-4"),
                Input: genai.Ptr(interactions.NewInteractionsInput(prompt)),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }
        _ = res
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var prompt = """
        Create a dreamy indie pop song with the following lyrics:

        [Verse 1]
        Walking through the neon glow,
        city lights reflect below,
        every shadow tells a story,
        every corner, fading glory.

        [Chorus]
        We are the echoes in the night,
        burning brighter than the light,
        hold on tight, don't let me go,
        we are the echoes down below.

        [Verse 2]
        Footsteps lost on empty streets,
        rhythms sync to heartbeats,
        whispers carried by the breeze,
        dancing through the autumn leaves.
        """;

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-4",
        Input = InteractionsInput.CreateStr(prompt),
    });
    ```


=== "REST"

    ```bash
    curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      -d '{
        "model": "lyria-4",
        "input": "Create a dreamy indie pop song with the following lyrics: ..."
      }'
    ```

=== "CLI"

    ```bash
    cat > lyrics.txt <<'EOF'
    Create a dreamy indie pop song with the following lyrics:
    [Verse 1]
    Walking through the neon glow,
    city lights reflect below,
    every shadow tells a story,
    every corner, fading glory.
    [Chorus]
    We are the echoes in the night,
    burning brighter than the light,
    hold on tight, don't let me go,
    we are the echoes down below.
    [Verse 2]
    Footsteps lost on empty streets,
    rhythms sync to heartbeats,
    whispers carried by the breeze,
    dancing through the autumn leaves.
    EOF
    gemini-api music -m lyria-4 -f lyrics.txt --out song.mp3
    ```

## 控制時間點與結構 {#timing}

使用時間戳記控制樂器何時加入、歌詞何時出現，以及歌曲如何推進：

=== "Python"

    ```python
    from google import genai
    from google.genai import types

    client = genai.Client(
        http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
    )

    prompt = """
    [0:00 - 0:10] Intro: Begin with a soft lo-fi beat and muffled
                  vinyl crackle.
    [0:10 - 0:30] Verse 1: Add a warm Fender Rhodes piano melody
                  and gentle vocals singing about a rainy morning.
    [0:30 - 0:50] Chorus: Full band with upbeat drums and soaring
                  synth leads. The lyrics are hopeful and uplifting.
    [0:50 - 1:00] Outro: Fade out with the piano melody alone.
    """

    interaction = client.interactions.create(
        model="lyria-4",
        input=prompt,
    )
    ```

=== "JavaScript"

    ```javascript
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({
      httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
    });

    const prompt = `
    [0:00 - 0:10] Intro: Begin with a soft lo-fi beat and muffled
                  vinyl crackle.
    [0:10 - 0:30] Verse 1: Add a warm Fender Rhodes piano melody
                  and gentle vocals singing about a rainy morning.
    [0:30 - 0:50] Chorus: Full band with upbeat drums and soaring
                  synth leads. The lyrics are hopeful and uplifting.
    [0:50 - 1:00] Outro: Fade out with the piano melody alone.
    `;

    const interaction = await client.interactions.create({
      model: "lyria-4",
      input: prompt,
    });
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").timeout(300_000).build())
            .build();

    String prompt =
        "[0:00 - 0:10] Intro: Begin with a soft lo-fi beat and muffled vinyl crackle.\n"
            + "[0:10 - 0:30] Verse 1: Add a warm Fender Rhodes piano melody and gentle vocals singing about a rainy morning.\n"
            + "[0:30 - 0:50] Chorus: Full band with upbeat drums and soaring synth leads. The lyrics are hopeful and uplifting.\n"
            + "[0:50 - 1:00] Outro: Fade out with the piano melody alone.";

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-4"))
            .input(InteractionsInput.of(prompt))
            .build();

    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "log"
        "time"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{
                APIVersion: "v1beta",
                Timeout:    genai.Ptr(300 * time.Second),
            },
        })
        if err != nil {
            log.Fatal(err)
        }

        prompt := "[0:00 - 0:10] Intro: Begin with a soft lo-fi beat and muffled vinyl crackle.\n" +
            "[0:10 - 0:30] Verse 1: Add a warm Fender Rhodes piano melody and gentle vocals singing about a rainy morning.\n" +
            "[0:30 - 0:50] Chorus: Full band with upbeat drums and soaring synth leads. The lyrics are hopeful and uplifting.\n" +
            "[0:50 - 1:00] Outro: Fade out with the piano melody alone."

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-4"),
                Input: genai.Ptr(interactions.NewInteractionsInput(prompt)),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }
        _ = res
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var prompt = """
        [0:00 - 0:10] Intro: Begin with a soft lo-fi beat and muffled vinyl crackle.
        [0:10 - 0:30] Verse 1: Add a warm Fender Rhodes piano melody and gentle vocals singing about a rainy morning.
        [0:30 - 0:50] Chorus: Full band with upbeat drums and soaring synth leads. The lyrics are hopeful and uplifting.
        [0:50 - 1:00] Outro: Fade out with the piano melody alone.
        """;

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-4",
        Input = InteractionsInput.CreateStr(prompt),
    });
    ```


=== "REST"

    ```bash
    curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      -d '{
        "model": "lyria-4",
        "input": "[0:00 - 0:10] Intro: ..."
      }'
    ```

## 生成器樂曲目 {#instrumental}

若是背景音樂或遊戲配樂，請在提示詞中明確要求器樂音訊：

=== "Python"

    ```python
    interaction = client.interactions.create(
        model="lyria-3-clip-preview",
        input="A bright chiptune melody in C Major, retro 8-bit video game style. Instrumental only, no vocals.",
    )
    ```

=== "JavaScript"

    ```javascript
    const interaction = await client.interactions.create({
        model: 'lyria-3-clip-preview',
        input: 'A bright chiptune melody in C Major, retro 8-bit video game style. Instrumental only, no vocals.',
    });
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
            .build();

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-3-clip-preview"))
            .input(
                InteractionsInput.of(
                    "A bright chiptune melody in C Major, retro 8-bit video game style. Instrumental only, no vocals."))
            .build();

    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "log"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
        })
        if err != nil {
            log.Fatal(err)
        }

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-3-clip-preview"),
                Input: genai.Ptr(interactions.NewInteractionsInput(
                    "A bright chiptune melody in C Major, retro 8-bit video game style. Instrumental only, no vocals.",
                )),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }
        _ = res
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-3-clip-preview",
        Input = InteractionsInput.CreateStr(
            "A bright chiptune melody in C Major, retro 8-bit video game style. Instrumental only, no vocals."),
    });
    ```


=== "REST"

    ```bash
    curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "lyria-3-clip-preview",
        "input": "A bright chiptune melody in C Major, retro 8-bit video game style. Instrumental only, no vocals."
      }'
    ```

## 以不同語言生成音樂 {#languages}

Lyria 4 與 Lyria 3.5 會以你提示詞的語言生成歌詞，並調整演唱風格與發音以配合該語言：

=== "Python"

    ```python
    from google import genai
    from google.genai import types

    client = genai.Client(
        http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
    )

    interaction = client.interactions.create(
        model="lyria-4",
        input="Crée une chanson pop romantique en français sur un coucher de soleil à Paris. Utilise du piano et de la guitare acoustique.",
    )
    ```

=== "JavaScript"

    ```javascript
    import { GoogleGenAI } from "@google/genai";

    const client = new GoogleGenAI({
      httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
    });

    const interaction = await client.interactions.create({
      model: "lyria-4",
      input:
        "Crée une chanson pop romantique en français sur un coucher de soleil à Paris. Utilise du piano et de la guitare acoustique.",
    });
    ```

=== "Java"

    ```java
    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.gaos.models.interactions.CreateModelInteraction;
    import com.google.genai.gaos.models.interactions.Interaction;
    import com.google.genai.gaos.models.interactions.InteractionsInput;
    import com.google.genai.gaos.models.interactions.Model;
    import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

    Client client =
        Client.builder()
            .httpOptions(HttpOptions.builder().apiVersion("v1beta").timeout(300_000).build())
            .build();

    CreateModelInteraction params =
        CreateModelInteraction.builder()
            .model(Model.of("lyria-4"))
            .input(
                InteractionsInput.of(
                    "Crée une chanson pop romantique en français sur un coucher de soleil à Paris. Utilise du piano et de la guitare acoustique."))
            .build();

    Interaction interaction =
        client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
    ```

=== "Go"

    ```go
    package main

    import (
        "context"
        "log"
        "time"

        "google.golang.org/genai"
        "google.golang.org/genai/interactions/models/interactions"
        "google.golang.org/genai/interactions/models/operations"
    )

    func main() {
        ctx := context.Background()
        client, err := genai.NewClient(ctx, &genai.ClientConfig{
            HTTPOptions: genai.HTTPOptions{
                APIVersion: "v1beta",
                Timeout:    genai.Ptr(300 * time.Second),
            },
        })
        if err != nil {
            log.Fatal(err)
        }

        res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
            Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                Model: interactions.Model("lyria-4"),
                Input: genai.Ptr(interactions.NewInteractionsInput(
                    "Crée une chanson pop romantique en français sur un coucher de soleil à Paris. Utilise du piano et de la guitare acoustique.",
                )),
            }),
        })
        if err != nil {
            log.Fatal(err)
        }
        _ = res
    }
    ```

=== "C#"

    ```csharp
    using Google.GenAI;
    using Google.GenAI.Interactions.Models.Interactions;

    var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions
    {
        ApiVersion = "v1beta",
        Timeout = 300_000,
    });

    var response = await client.Interactions.CreateAsync(new CreateModelInteraction
    {
        Model = "lyria-4",
        Input = InteractionsInput.CreateStr(
            "Crée une chanson pop romantique en français sur un coucher de soleil à Paris. Utilise du piano et de la guitare acoustique."),
    });
    ```


=== "REST"

    ```bash
    curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -H "Api-Revision: 2026-05-20" \
      -H "Content-Type: application/json" \
      --max-time 300 \
      -d '{
        "model": "lyria-4",
        "input": "Crée une chanson pop romantique en français sur un coucher de soleil à Paris. Utilise du piano et de la guitare acoustique."
      }'
    ```

## 模型智慧 {#intelligence}

Lyria 模型會在生成音訊前先於內部規劃音樂結構，且不會回傳可讀的思維鏈文字。不支援思考設定（`generation_config.thinking_level` 與 `generation_config.thinking_summaries`）。在 `lyria-4` 上，API 會以加密的思考簽章跨輪次追蹤歌曲狀態。Interactions API 在伺服器端以 `previous_interaction_id` 管理此狀態，`generateContent` 則回傳 `Part.thought_signature` 供無狀態傳回。`lyria-3.5` 與 `lyria-3-clip-preview` 不會回傳思考簽章。

## 安全與負責任的使用 {#safety}

Lyria 4 會以安全與受著作權保護內容篩選器檢查提示詞、音訊上傳與生成的歌曲。若要取得一致的結果並避免請求被封鎖：

*   **描述風格，而非藝人。** 要求模仿特定藝人、其聲音或既有歌曲的請求可能會被封鎖。請改為描述曲風、年代、樂器編制、速度與人聲特質（例如「breathy alto vocals over 90s trip-hop drums」）。
*   **撰寫原創歌詞。** 包含既有受著作權保護歌詞的提示詞，包括輕微改寫的版本，都可能會被封鎖。
*   **只上傳你有權使用的音訊。** 音訊參考必須是純器樂。偵測到前景歌唱、說話或哼唱的上傳會以 `"prohibited_content"` 封鎖。
*   **不要使用真人的聲音。** 不支援模仿真人（包括公眾人物與未成年人）的音訊。
*   **處理被封鎖的請求。** 被封鎖的請求不會回傳音訊，並會回報小寫的封鎖代碼（`"prohibited_content"`、`"recitation"`、`"safety"`、`"blocklist"` 或 `"content_blocked"`）。前景 `interactions.create()` 呼叫會以 HTTP `400` 錯誤失敗，其中包含 `error.code` 與 `error.message`（並引發 SDK 例外）。背景呼叫（`background=True`）與輪詢的 `GET /interactions/{id}` 回應會回傳 `status: "failed"`，並附 `interaction.errors[].code` 與 `interaction.errors[].message`。串流呼叫（`stream=True`）會在第一個區塊之前回傳附 `error.code` 的 HTTP `400` 錯誤，或在串流開始後發出附 `error.code` 的 SSE `error` 事件。請改寫提示詞或更換上傳內容，不要重試同一個請求。
*   **保持來源資訊完整。** 每一個 MP3 與 WAV 輸出都包含難以察覺的 [SynthID](https://deepmind.google/models/synthid/) 浮水印與 C2PA 中繼資料。散布歌曲時請保留 C2PA 中繼資料，並在內容為 AI 生成時告知你的使用者。

你對 Lyria 4 的使用必須遵循 [Gemini API 附加服務條款](/docs/terms/) 與[生成式 AI 禁止使用政策](https://policies.google.com/terms/generative-ai/use-policy)。

## 提示詞指南 {#prompt-guide}

曲風、樂器、結構、自訂歌詞、音訊參考與編輯模式請參閱 [Lyria 提示詞指南](/docs/lyria-prompt-guide/)。

## 最佳做法 {#best-practices}

*   **預設使用 Lyria 4：** 完整歌曲、器樂音訊參考、多輪編輯、局部補繪、外擴生成與單一分軌編輯請使用 `lyria-4`。圖片生成音樂請使用 `lyria-3.5`，快速的 30 秒草稿請使用 `lyria-3-clip-preview`。
*   **具體明確：** 寫明樂器、BPM、調性、情緒與結構。
*   **配合你的語言：** 以你希望歌詞使用的語言撰寫提示詞。
*   **使用段落標籤：** 以 `[Verse]`、`[Chorus]` 與 `[Bridge]` 標籤組織歌詞，並與音樂指示清楚區隔。

## 限制 {#limitations}

*   **安全與人聲上傳：** 在 `lyria-4` 上，上傳的原始音訊必須是純器樂。請參閱[安全與負責任的使用](/docs/music-generation/#safety)。
*   **浮水印與來源：** 所有輸出都帶有難以察覺的 [SynthID 音訊浮水印](https://deepmind.google/technologies/synthid/)。`lyria-4` 輸出也會自動嵌入 C2PA 來源中繼資料。
*   **多輪編輯：** 支援於 `lyria-4`（每次呼叫一個分軌編輯，總長最長約 5 分鐘／307 秒）。`lyria-3.5` 與 `lyria-3-clip-preview` 僅支援單輪。
*   **音訊參考（`lyria-4`）：** 每次呼叫一個器樂 WAV 或 MP3 片段（最短 3 秒、上傳上限約 5 分鐘、風格視窗約 30 秒）。
*   **不支援的功能與參數（`lyria-4`）：** 圖片輸入（僅 `lyria-3.5` 與 `lyria-3-clip-preview`）、`system_instruction` 與不支援的音訊 MIME 類型（例如 `audio/l16`）會回傳 `400 INVALID_ARGUMENT`。不支援思考設定（`generation_config.thinking_level`、`generation_config.thinking_summaries`）、Google 搜尋接地、工具、Batch API、Flex 與 Priority 推論、上下文快取，以及 Live API。
*   **串流與用量中繼資料（`lyria-4`）：** 串流（`stream=True`）會緩衝到生成完成為止，不會發出增量音訊區塊。`usage.total_output_tokens` 回報 `0` 個輸出 token；每首歌的固定計費不受影響。
*   **長度：** `lyria-3-clip-preview` 生成 30 秒片段，`lyria-3.5` 生成最長約 3 分鐘的歌曲，`lyria-4` 生成約 45 秒至 5 分鐘的歌曲。
*   **確定性：** 即使使用相同提示詞，每次呼叫的結果也會不同。

## 後續步驟 {#next-steps}

*   查看 [Lyria 4 模型頁面](/docs/models/lyria-4/)，了解規格與 token 上限。
*   閱讀 [Lyria 提示詞指南](/docs/lyria-prompt-guide/)，了解提示詞、音訊參考與編輯範例。
*   查看 Lyria 模型的[定價](/docs/pricing/#lyria-4)與[速率限制](/docs/rate-limits/#lyria-4)。
*   使用 [TTS 模型](/docs/speech-generation/)生成多位說話者的對話、生成[圖片](/docs/image-generation/)或[影片](/docs/video/)，或[理解音訊檔案](/docs/audio/)。
