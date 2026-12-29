# Nano Banana 圖像生成 {#nano-banana-image-generation}

[在 Google AI Studio 中試用](https://aistudio.google.com)

**Nano Banana** 是 Gemini 原生圖像生成功能的名稱。Gemini 能以對話方式生成與處理圖像，可搭配文字、圖像、影片或三者的組合，讓你以前所未有的掌控程度建立、編輯並反覆調整視覺內容。

## 模型選用 {#model-selection}

Nano Banana 指的是 Gemini API 中提供的下列模型：

* **Nano Banana 3**：[Gemini Nano Banana 3](/docs/models/gemini-nano-banana-3/) 模型（`gemini-nano-banana-3`）。這是最新一代的高效圖像生成與編輯模型，新增原生 alpha 透明度、圖層分解、物件分割與可提示的密集視覺感知，並支援可設定的視覺思考與 Google 搜尋接地，解析度涵蓋 1K、2K、4K 與 8K。

* **Nano Banana 2.1**：[Gemini Nano Banana 2.1](/docs/models/gemini-nano-banana-2.1/) 模型（`gemini-nano-banana-2.1`）。這是 Nano Banana 2 的更新版，適用於高效圖像生成與對話式編輯。它持續提供 Flash 等級的速度與成本效率，以及優異的視覺品質、文字算繪、多輪一致性與 Google 搜尋接地，解析度涵蓋 1K、2K 與 4K。

* **Nano Banana 2 Lite**：[Gemini 3.1 Flash Lite Image](/docs/models/gemini-3.1-flash-lite-image/) 模型（`gemini-3.1-flash-lite-image`）。這是最快、最便宜的 Gemini 圖像模型，專為速度與規模而設計，適用於速度與成本為首要考量的情境。它並未針對多張參考輸入或多輪連續編輯最佳化。

* **Nano Banana 2**：[Gemini 3.1 Flash Image](/docs/models/gemini-3.1-flash-image/) 模型（`gemini-3.1-flash-image`）。這是上一代的高效主力模型，針對速度、4K 生成與多張參考圖像的一致性最佳化。新專案請使用 Nano Banana 3。

* **Nano Banana Pro**：[Gemini 3 Pro Image](/docs/models/gemini-3-pro-image/) 模型（`gemini-3-pro-image`）。這是處理複雜視覺任務的頂級選擇，運用進階推理（「Thinking」）來遵循複雜指令、維持品牌一致性，並算繪高擬真文字。

* **Nano Banana**：[Gemini 2.5 Flash Image](/docs/models/gemini-2.5-flash-image/) 模型（`gemini-2.5-flash-image`）。這是 Nano Banana 系列的舊版模型。建議的遷移路徑是 Nano Banana 2 Lite，可獲得更高的品質、更快的速度與更低的價格。


所有生成的圖像都包含 [SynthID 浮水印](https://deepmind.google/technologies/synthid/)。

## 圖像生成（文字轉圖像）{#image-generation-text-to-image}


=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
      )

      with open("generated_image.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {

        const ai = new GoogleGenAI({});

        const prompt =
          "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme";

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: prompt,
        });
        const generatedImage = interaction.output_image;
        if (generatedImage) {
          if (generatedImage && generatedImage.data) {
          const buffer = Buffer.from(generatedImage.data, "base64");
          fs.writeFileSync("gemini-native-image.png", buffer);
        }
          console.log("Image saved as gemini-native-image.png");
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.outputImage().isPresent()
          && interaction.outputImage().get().data().isPresent()) {
        byte[] imageBytes =
            Base64.getDecoder().decode(interaction.outputImage().get().data().get());
        Files.write(Paths.get("generated_image.png"), imageBytes);
      }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput("Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
              imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
              if err != nil {
                  log.Fatal(err)
              }
              if err := os.WriteFile("generated_image.png", imageBytes, 0644); err != nil {
                  log.Fatal(err)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("generated_image.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": [
            {"type": "text", "text": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"}
          ]
        }'
      ```

=== "CLI"

      ```bash
      gemini-api image "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme" \
        --output-mime-type image/png \
        --out generated_image.png
      ```


你可以使用 `interaction.output_image` 屬性取得生成的圖像資料，該屬性會傳回最後生成的圖像區塊。


!!! note " "

      注意：對於複雜的文字與圖像交錯輸出（例如含有插圖的故事），便利屬性無法擷取所有部分。你必須改為手動逐一走訪各個步驟，範例請見[交錯的文字與圖像](/docs/image-generation/#interleaved-output)。


## 圖像編輯（文字與圖像轉圖像）{#gemini-image-editing}

**Reminder**：請確認你對上傳的任何圖像都擁有必要的權利。請勿生成侵犯他人權利的內容，包括欺騙、騷擾或傷害他人的影片或圖像。你使用這項生成式 AI 服務須遵守我們的[禁止使用政策](https://policies.google.com/terms/generative-ai/use-policy)。

提供一張圖像，並使用文字提示詞來新增、移除或修改元素、變更風格，或調整調色。

下列範例示範如何上傳以 `base64` 編碼的圖像。如需多張圖像、較大的酬載與支援的 MIME 類型，請參閱[圖像理解](/docs/image-understanding/)頁面。


=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      with open("/path/to/cat_image.png", "rb") as f:
          image_bytes = f.read()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {
                "type": "text",
                "text": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"
              },
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              }
          ],
      )

      with open("generated_image.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {

        const ai = new GoogleGenAI({});

        const imagePath = "path/to/cat_image.png";
        const imageData = fs.readFileSync(imagePath);
        const base64Image = imageData.toString("base64");

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "text", text: "Create a picture of my cat eating a nano-banana in a" +
                    "fancy restaurant under the Gemini constellation" },
            {
              type: "image",
              mime_type: "image/png",
              data: base64Image
            },
          ],
        });
        const generatedImage = interaction.output_image;
        if (generatedImage) {
          if (generatedImage && generatedImage.data) {
          const buffer = Buffer.from(generatedImage.data, "base64");
          fs.writeFileSync("gemini-native-image.png", buffer);
        }
          console.log("Image saved as gemini-native-image.png");
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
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

      Client client = new Client();

      byte[] inputBytes = Files.readAllBytes(Paths.get("/path/to/cat_image.png"));
      String base64Image = Base64.getEncoder().encodeToString(inputBytes);

      Content textContent =
          TextContent.builder()
              .text("Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme")
              .build();
      Content imageContent =
          ImageContent.builder()
              .data(base64Image)
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();

      List<Content> contents = Arrays.asList(textContent, imageContent);

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.outputImage().isPresent()
          && interaction.outputImage().get().data().isPresent()) {
        byte[] outputBytes =
            Base64.getDecoder().decode(interaction.outputImage().get().data().get());
        Files.write(Paths.get("generated_image.png"), outputBytes);
      }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          inputBytes, err := os.ReadFile("/path/to/cat_image.png")
          if err != nil {
              log.Fatal(err)
          }
          base64Image := base64.StdEncoding.EncodeToString(inputBytes)

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput([]interactions.Content{
                      interactions.NewContent(interactions.TextContent{
                          Text: "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
                      }),
                      interactions.NewContent(interactions.ImageContent{
                          Data:     genai.Ptr(base64Image),
                          MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
                      }),
                  }),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
              outputBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
              if err != nil {
                  log.Fatal(err)
              }
              if err := os.WriteFile("generated_image.png", outputBytes, 0644); err != nil {
                  log.Fatal(err)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var inputBytes = await File.ReadAllBytesAsync("/path/to/cat_image.png");
      var base64Image = Convert.ToBase64String(inputBytes);

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateText(new TextContent
              {
                  Text = "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
              }),
              Content.CreateImage(new ImageContent
              {
                  Data = base64Image,
                  MimeType = ImageContentMimeType.ImagePng,
              }),
          }),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("generated_image.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H 'Content-Type: application/json' \
          -H "Api-Revision: 2026-05-20" \
          -d "{
            \"model\": \"gemini-nano-banana-3\",
            \"input\": [
              {\"type\": \"text\", \"text\": \"Create a picture of my cat eating a nano-banana in a fancy restaurant under the Gemini constellation\"},
              {
                \"type\": \"image\",
                \"mime_type\": \"image/jpeg\",
                \"data\": \"[BASE64_IMAGE_DATA]\"
              }
            ]
          }"
      ```

=== "CLI"

      ```bash
      gemini-api image "Create a picture of my cat eating a nano-banana in a fancy restaurant under the Gemini constellation" \
        -i /path/to/cat_image.png \
        --output-mime-type image/png \
        --out generated_image.png
      ```


### 多輪圖像編輯 {#multi-turn-image-editing}

以對話方式持續生成與編輯圖像。多輪對話是反覆調整圖像的推薦方式。下列範例示範以提示詞生成一張說明光合作用的資訊圖表。


=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader.",
          tools=[{"type": "google_search"}],
      )

      with open("photosynthesis.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      const ai = new GoogleGenAI({});

      async function main() {
        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader.",
          tools: [{"type": "google_search"}],
        });

        const generatedImage = interaction.output_image;
        if (generatedImage) {
          if (generatedImage && generatedImage.data) {
          const buffer = Buffer.from(generatedImage.data, "base64");
          fs.writeFileSync("photosynthesis.png", buffer);
        }
          console.log("Image saved as photosynthesis.png");
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.GoogleSearch;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader."))
              .tools(Arrays.asList(new GoogleSearch()))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.outputImage().isPresent()
          && interaction.outputImage().get().data().isPresent()) {
        byte[] imageBytes =
            Base64.getDecoder().decode(interaction.outputImage().get().data().get());
        Files.write(Paths.get("photosynthesis.png"), imageBytes);
      }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput(`Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the "ingredients" (sunlight, water, CO2) and the "finished dish" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader.`),
                  Tools: []interactions.Tool{
                      interactions.NewTool(interactions.GoogleSearch{}),
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
              imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
              if err != nil {
                  log.Fatal(err)
              }
              if err := os.WriteFile("photosynthesis.png", imageBytes, 0644); err != nil {
                  log.Fatal(err)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader."),
          Tools = new List<Tool> { Tool.CreateGoogleSearch(new GoogleSearch()) },
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("photosynthesis.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": [
            {"type": "text", "text": "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plants favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids cookbook, suitable for a 4th grader."}
          ],
          "tools": [{"type": "google_search"}]
        }'
      ```

=== "CLI"

      ```bash
      ID=$(gemini-api image "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the \"ingredients\" (sunlight, water, CO2) and the \"finished dish\" (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader." \
        --search web \
        --output-mime-type image/png \
        --out photosynthesis.png \
        --jq '.response_id')
      ```


![AI 生成的光合作用資訊圖表](https://www.gstatic.com/cloud-cms/bb7eae3c8034fd8aded280176d387543.png)

接著你可以使用 `previous_interaction_id`，將圖表上的語言改為西班牙文。


=== "Python"

      ```python
      interaction_2 = client.interactions.create(
          model="gemini-nano-banana-3",
          input="Update this infographic to be in Spanish. Do not change any other elements of the image.",
          previous_interaction_id=interaction.id,
          response_format={
              "type": "image",
              "mime_type": "image/jpeg",
              "aspect_ratio": "16:9",
              "image_size": "2K"
          },
      )

      generated_image = interaction_2.output_image
      if generated_image:
          with open("photosynthesis_spanish.png", "wb") as f:
              f.write(base64.b64decode(generated_image.data))
      ```

=== "JavaScript"

      ```javascript
      const interaction2 = await ai.interactions.create({
        model: "gemini-nano-banana-3",
        input: "Update this infographic to be in Spanish. Do not change any other elements of the image.",
        previous_interaction_id: interaction.id,
        response_format: {
          type: "image",
          mime_type: "image/jpeg",
          aspect_ratio: "16:9",
          image_size: "2K"
        },
      });

      const generatedImage = interaction2.output_image;
      if (generatedImage) {
        if (generatedImage && generatedImage.data) {
          const buffer = Buffer.from(generatedImage.data, "base64");
          fs.writeFileSync("photosynthesis_spanish.png", buffer);
        }
      }
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.GoogleSearch;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatImageSize;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteraction turn1Params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food."))
              .tools(Arrays.asList(new GoogleSearch()))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(turn1Params)).interaction().get();

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              ResponseFormat.of(
                  ImageResponseFormat.builder()
                      .mimeType(ImageResponseFormatMimeType.IMAGE_JPEG)
                      .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                      .imageSize(ImageResponseFormatImageSize.TWO_K)
                      .build()));

      CreateModelInteraction turn2Params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "Update this infographic to be in Spanish. Do not change any other elements of the image."))
              .previousInteractionId(interaction.id().orElse(""))
              .responseFormat(format)
              .build();

      Interaction interaction2 =
          client.interactions.create(CreateInteractionRequestBody.of(turn2Params)).interaction().get();

      if (interaction2.outputImage().isPresent()
          && interaction2.outputImage().get().data().isPresent()) {
        byte[] imageBytes =
            Base64.getDecoder().decode(interaction2.outputImage().get().data().get());
        Files.write(Paths.get("photosynthesis_spanish.png"), imageBytes);
      }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res1, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput("Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food."),
                  Tools: []interactions.Tool{
                      interactions.NewTool(interactions.GoogleSearch{}),
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          format := interactions.NewCreateModelInteractionResponseFormat(
              interactions.NewResponseFormat(interactions.ImageResponseFormat{
                  MimeType:    interactions.ImageResponseFormatMimeTypeImageJpeg.ToPointer(),
                  AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
                  ImageSize:   interactions.ImageResponseFormatImageSizeTwoK.ToPointer(),
              }),
          )

          res2, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:                 interactions.Model("gemini-nano-banana-3"),
                  Input:                 interactions.NewInteractionsInput("Update this infographic to be in Spanish. Do not change any other elements of the image."),
                  PreviousInteractionID: res1.Interaction.ID,
                  ResponseFormat:        genai.Ptr(format),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res2.Interaction.OutputImage != nil && res2.Interaction.OutputImage.Data != nil {
              imageBytes, err := base64.StdEncoding.DecodeString(*res2.Interaction.OutputImage.Data)
              if err != nil {
                  log.Fatal(err)
              }
              if err := os.WriteFile("photosynthesis_spanish.png", imageBytes, 0644); err != nil {
                  log.Fatal(err)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var turn1 = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food."),
          Tools = new List<Tool> { Tool.CreateGoogleSearch(new GoogleSearch()) },
      });

      var turn2 = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "Update this infographic to be in Spanish. Do not change any other elements of the image."),
          PreviousInteractionId = turn1.Interaction?.Id,
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  MimeType = ImageResponseFormatMimeType.ImageJpeg,
                  AspectRatio = ImageResponseFormatAspectRatio.Of("16:9"),
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = turn2.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("photosynthesis_spanish.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "Update this infographic to be in Spanish. Do not change any other elements of the image.",
          "previous_interaction_id": "[PREVIOUS_INTERACTION_ID]",
          "response_format": {
            "type": "image",
            "mime_type": "image/jpeg",
            "aspect_ratio": "16:9",
            "image_size": "2K"
          }
        }'
      ```

=== "CLI"

      ```bash
      gemini-api image "Update this infographic to be in Spanish. Do not change any other elements of the image." \
        --previous-interaction-id "$ID" \
        --output-mime-type image/jpeg \
        --aspect-ratio 16:9 \
        --image-size 2K \
        --out photosynthesis_spanish.jpg
      ```


![AI 生成的西班牙文光合作用資訊圖表](https://www.gstatic.com/cloud-cms/b435b5da9f72aebf268a1d821a46bd3a.png)

## Nano Banana 的功能 {#gemini-3-capabilities}

Nano Banana 模型提供原生圖像生成與編輯功能。Gemini Nano Banana 3、Gemini Nano Banana 2.1 與 Gemini 3.1 Flash Image 針對速度與高用量情境最佳化，Gemini 3 Pro Image 則針對專業素材製作最佳化。這些模型專為多輪建立與修改任務而設計，結合視覺推理與對輸出格式及構圖的細緻控制。

- **原生 alpha 透明度**：在 Gemini Nano Banana 3 上生成真正的 RGBA PNG 素材，並在保留 alpha 通道的情況下編輯既有的透明 PNG。請參閱[原生 alpha 透明度](/docs/image-generation/#native-alpha-transparency)。

- **圖層分解**：在 Gemini Nano Banana 3 上以單一請求將圖像拆分為 3 到 6 個全畫布點陣 PNG 圖層，將局部重繪的背景與透明前景元素分離。請參閱[圖層分解](/docs/image-generation/#layer-decomposition)。

- **物件分割**：在 Gemini Nano Banana 3 上將一個或多個物件分離到透明 RGBA PNG 上，擁擠場景可選用視覺標記輔助。請參閱[物件分割](/docs/image-generation/#object-segmentation)。

- **可提示的密集視覺感知**：在 Gemini Nano Banana 3 上以自然語言引導，生成像素對齊的 RGB 圖，用於分割、單目度量深度與 3D 表面法線。請參閱[可提示的密集視覺感知](/docs/image-generation/#promptable-dense-visual-perception)。

- **直接升採樣**：在 Gemini Nano Banana 3 上將 1 到 14 張圖像（或前一輪的圖像）升採樣至 2K、4K 或 8K，同時保留構圖與長寬比。請參閱[直接升採樣](/docs/image-generation/#direct-upsampling)。

- **分層 SVG 生成**：在 Gemini Nano Banana 3 上生成自包含、可編輯的分層 SVG（`image/svg+xml`），並附上扁平化的 PNG 預覽。請參閱[分層 SVG 生成](/docs/image-generation/#svg-layering)。

- **硬遮罩編輯**：在 Gemini Nano Banana 3 上將編輯範圍限制在二值 PNG 遮罩的白色像素內，同時保留未遮罩的像素。請參閱[硬遮罩編輯](/docs/image-generation/#hard-mask-editing)。

- **高解析度輸出**：Nano Banana 模型內建 1K、2K 與 4K 視覺內容的生成能力。

  - **Gemini Nano Banana 3** 新增 8K 解析度輸出。
  - **Gemini 3.1 Flash Image** 新增較小的 512px（0.5K）解析度（Gemini Nano Banana 3 與 Gemini Nano Banana 2.1 不支援）。

- **進階文字算繪**：為資訊圖表、菜單、圖解與行銷素材生成清晰易讀、風格化的文字。

- **使用 Google 搜尋接地**：將 Google 搜尋作為工具，查核事實並根據即時資料生成圖像（例如目前的天氣圖、股價圖表或近期事件）。

  - **Gemini Nano Banana 3、Gemini Nano Banana 2.1 與 Gemini 3.1 Flash Image** 除了網路搜尋外，還新增 Google 圖片搜尋接地。

- **思考模式**：運用推理流程（「Thinking」）處理複雜的提示詞。模型會生成中間的「思考圖像」（在後端可見且不計費），在產出最終成品前先完善構圖。

- **最多 14 張參考圖像**：混合最多 14 張參考圖像來產出最終圖像。

- **新的長寬比**：Gemini Nano Banana 3、Gemini Nano Banana 2.1 與 Gemini 3.1 Flash Image 新增 1:4、4:1、1:8 與 8:1 [長寬比](/docs/image-generation/#aspect-ratios-and-image-size)。


### 原生 alpha 透明度 {#native-alpha-transparency}

此功能僅適用於使用 `v1beta` API 版本的 Gemini Nano Banana 3（`gemini-nano-banana-3`）（Python 中為 `http_options={"api_version": "v1beta"}`，JavaScript 中為 `{ httpOptions: { apiVersion: "v1beta" } }`）。使用 `response_format.background`（搭配 `"type": "image"`）即可生成帶有 alpha 通道的真正 RGBA PNG 圖像、強制使用不透明背景，或讓模型根據你的提示詞與輸入圖像自行決定。

下表說明 `response_format.background` 與 `response_format.mime_type` 的互動方式：

| `response_format.background` | 行為 | 預設 MIME 類型（未設定 `mime_type` 時） | 允許的 `response_format.mime_type` |
| :--- | :--- | :--- | :--- |
| `"auto"`（預設） | 根據提示詞與輸入的 alpha 通道選擇透明或不透明背景 | `image/png`（透明）或 `image/jpeg`（不透明） | `"image/png"`、`"image/jpeg"` 或未設定 |
| `"transparent"` | 強制使用透明 RGBA PNG 背景 | `image/png` | `"image/png"` 或未設定（`"image/jpeg"` 會傳回 `400 INVALID_ARGUMENT`） |
| `"opaque"` | 強制使用不透明背景，即使編輯的是 RGBA 輸入也一樣 | `image/jpeg` | `"image/png"`、`"image/jpeg"` 或未設定 |

#### 生成透明 RGBA 素材 {#generate-transparent-asset}

在 `response_format` 中傳入 `"type": "image"` 與 `"background": "transparent"`。將 `mime_type` 設定為 `"image/png"` 為選用；當 `background` 為 `"transparent"` 且你省略 `mime_type` 時，API 預設使用 `image/png`。


=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client(http_options={"api_version": "v1beta"})

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="A brass steampunk compass game icon with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow.",
          response_format={
              "type": "image",
              "background": "transparent",
              "mime_type": "image/png",
              "aspect_ratio": "1:1",
              "image_size": "2K",
          },
      )

      with open("compass_icon.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "A brass steampunk compass game icon with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow.",
          response_format: {
            type: "image",
            background: "transparent",
            mime_type: "image/png",
            aspect_ratio: "1:1",
            image_size: "2K",
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, "base64");
          fs.writeFileSync("compass_icon.png", buffer);
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "A brass steampunk compass game icon with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow."),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  Background = ImageBackground.Transparent,
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  AspectRatio = ImageResponseFormatAspectRatio.Of("1:1"),
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("compass_icon.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": [{
            "type": "text",
            "text": "A brass steampunk compass game icon with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow."
          }],
          "response_format": {
            "type": "image",
            "background": "transparent",
            "mime_type": "image/png",
            "aspect_ratio": "1:1",
            "image_size": "2K"
          }
        }' -o compass_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        compass_resp.json | base64 -d > compass_icon.png
      ```


#### 編輯既有的透明 PNG {#edit-transparent-png}

當你在 `input` 中傳入 RGBA PNG 時，Gemini Nano Banana 3 會在材質、色彩、光線與風格編輯過程中保留 alpha 通道。如要保持透明輸出，請設定 `"background": "transparent"`；如要將素材放到新的場景背景上，請設定 `"background": "opaque"`。

如要反覆調整先前互動產出的素材而不重新上傳圖像，請在 `previous_interaction_id` 中傳入先前的互動 ID。


=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("compass_icon.png", "rb") as f:
          image_b64 = base64.b64encode(f.read()).decode("utf-8")

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/png", "data": image_b64},
              {
                  "type": "text",
                  "text": "Turn the brass into weathered verdigris copper. Keep the original silhouette and transparency intact.",
              },
          ],
          response_format={
              "type": "image",
              "background": "transparent",
              "mime_type": "image/png",
              "image_size": "2K",
          },
      )

      with open("compass_verdigris.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))

      # For stateful follow-up edits, pass previous_interaction_id instead of re-uploading bytes:
      # followup = client.interactions.create(
      #     model="gemini-nano-banana-3",
      #     previous_interaction_id=interaction.id,
      #     input="Add subtle gold rivets around the bezel while keeping the transparent background.",
      #     response_format={"type": "image", "background": "transparent", "mime_type": "image/png", "image_size": "2K"},
      # )
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const imageB64 = fs.readFileSync("compass_icon.png", { encoding: "base64" });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/png", data: imageB64 },
            {
              type: "text",
              text: "Turn the brass into weathered verdigris copper. Keep the original silhouette and transparency intact.",
            },
          ],
          response_format: {
            type: "image",
            background: "transparent",
            mime_type: "image/png",
            image_size: "2K",
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, "base64");
          fs.writeFileSync("compass_verdigris.png", buffer);
        }

        // For stateful follow-up edits, pass previous_interaction_id instead of re-uploading bytes:
        // const followup = await ai.interactions.create({
        //   model: "gemini-nano-banana-3",
        //   previous_interaction_id: interaction.id,
        //   input: "Add subtle gold rivets around the bezel while keeping the transparent background.",
        //   response_format: { type: "image", background: "transparent", mime_type: "image/png", image_size: "2K" },
        // });
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var imageB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("compass_icon.png"));

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = imageB64,
              }),
              Content.CreateText(new TextContent
              {
                  Text = "Turn the brass into weathered verdigris copper. Keep the original silhouette and transparency intact.",
              }),
          }),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  Background = ImageBackground.Transparent,
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("compass_verdigris.png", Convert.FromBase64String(data));
      }

      // For stateful follow-up edits, pass PreviousInteractionId instead of re-uploading bytes:
      // var followup = await client.Interactions.CreateAsync(new CreateModelInteraction
      // {
      //     Model = "gemini-nano-banana-3",
      //     PreviousInteractionId = response.Interaction?.Id,
      //     Input = InteractionsInput.CreateStr(
      //         "Add subtle gold rivets around the bezel while keeping the transparent background."),
      //     ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
      //         ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
      //         {
      //             Background = ImageBackground.Transparent,
      //             MimeType = ImageResponseFormatMimeType.ImagePng,
      //             ImageSize = ImageResponseFormatImageSize.TwoK,
      //         })),
      // });
      ```


=== "REST"

      ```bash
      base64 < compass_icon.png | tr -d '\n' > compass.b64

      jq -n --rawfile img compass.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/png", data: $img},
          {type: "text", text: "Turn the brass into weathered verdigris copper. Keep the original silhouette and transparency intact."}
        ],
        response_format: {
          type: "image",
          background: "transparent",
          mime_type: "image/png",
          image_size: "2K"
        }
      }' > edit_transparent_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @edit_transparent_req.json \
        -o edit_transparent_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        edit_transparent_resp.json | base64 -d > compass_verdigris.png
      ```


![左側為在棋盤格背景上生成的透明 RGBA 蒸汽龐克指南針圖示，右側為編輯成風化銅綠銅材質、保留輪廓與 alpha 通道的版本](https://www.gstatic.com/cloud-cms/904b8b223cfa08cd127ebe4f23b1f97f.png)

#### alpha 透明度的提示詞技巧 {#transparency-prompting-tips}

即使你設定了 `"background": "transparent"`，提示詞中互相衝突的背景線索仍可能降低邊緣品質：

* **避免提及 `"checkerboard"`**：模型可能會把灰白格子畫進 RGB 像素中。
* **避免 `"white background"`、`"black background"` 或 `"solid background"`**：混合的指令可能在輪廓邊緣留下淺色或深色鑲邊，即使主體是淺色也一樣。請只描述主體本身、省略背景描述（或在設定中指定 `"background": "transparent"` 的同時寫上 `"isolated on a transparent background"`）。
* **為玻璃、煙霧與柔和陰影描述部分 alpha**：同時指定材質及其 alpha 行為（例如 `"a crystal goblet, semi-transparent in the alpha channel"`）。Alpha 儲存的是覆蓋率而非折射，因此請將半透明素材合成到光線相符的背景上。
* **以 `alpha < 16` 為門檻判定空像素**：空白區域可能含有 alpha 值介於 `1` 到 `5` 之間的微量像素。計算緊密邊界框或切割精靈圖表時，請將 `alpha < 16` 視為空白。
* **檢查 alpha 的最小值與最大值**：不透明 PNG 仍可能使用 RGBA 模式，且每個 alpha 像素都是 `255`。請檢查 alpha 的最小與最大範圍，不要只看 PNG 的色彩模式。

### 圖層分解 {#layer-decomposition}

此功能僅適用於 `v1beta` 上的 Gemini Nano Banana 3（`gemini-nano-banana-3`）。圖層分解可在單一請求中將輸入圖像拆分為 3 到 6 個全畫布點陣 PNG 圖層：

* **圖層 0（第一張傳回的圖像）**：局部重繪後的背景，前景主體已被移除並填補。
* **圖層 1 到 N**：每個前景主體、道具或圖形元素各自獨立成一張全畫布透明 RGBA PNG，位於其原始畫布位置與比例。

將圖層 0 放在最底層、圖層 1 到 N 疊在其上，即可重建場景、製作視差圖層動畫，或編輯個別元素而不影響圖像的其餘部分。


!!! note " "

      使用圖層分解時，請省略 `response_format.background` 或將其設定為 `"auto"`。設定 `"background": "transparent"` 會強制所有傳回的圖像都變成透明，包括基底背景圖層。請將 `response_format.mime_type` 設定為 `"image/png"`，讓圖層 0 也以 PNG 而非 JPEG 傳回。複雜的多圖層拆分可能需要數分鐘，因此請將用戶端逾時設定為 300 秒或以上。


#### 分解海報或圖形版面 {#decompose-poster-layers}

在 `input` 中傳入來源圖像，在 `response_format` 中對應其 `aspect_ratio`，明確命名每個圖層，並使用 `"high"` 思考以獲得緊密的空間對齊。回應會在 `model_output` 步驟中傳回多個 `"type": "image"` 區塊，因此請逐一走訪 `steps`，依 z 順序儲存 `layer_0.png` 到 `layer_3.png`。


=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("poster.png", "rb") as f:
          image_b64 = base64.b64encode(f.read()).decode("utf-8")

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/png", "data": image_b64},
              {
                  "type": "text",
                  "text": (
                      "Decompose this image into 4 separate full-canvas registered layers, "
                      "keeping every element at its EXACT original pixel coordinates and scale "
                      "(do not re-center, enlarge, or crop any layer): "
                      "(1) the clean, fully inpainted background with all foreground subjects and text removed, "
                      "(2) the vermilion torii gate isolated at its exact original position and size on a transparent background, "
                      "(3) the calico cat and stone lantern isolated at their exact original position and size on a transparent background, and "
                      "(4) the 'KYOTO' title lettering isolated at its exact original position and size on a transparent background."
                  ),
              },
          ],
          generation_config={"thinking_level": "high"},
          response_format={
              "type": "image",
              "aspect_ratio": "3:4",
              "mime_type": "image/png",
              "image_size": "2K",
          },
      )

      layer_index = 0
      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "image":
                      with open(f"layer_{layer_index}.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
                      layer_index += 1
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const imageB64 = fs.readFileSync("poster.png", { encoding: "base64" });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/png", data: imageB64 },
            {
              type: "text",
              text:
                "Decompose this image into 4 separate full-canvas registered layers, " +
                "keeping every element at its EXACT original pixel coordinates and scale " +
                "(do not re-center, enlarge, or crop any layer): " +
                "(1) the clean, fully inpainted background with all foreground subjects and text removed, " +
                "(2) the vermilion torii gate isolated at its exact original position and size on a transparent background, " +
                "(3) the calico cat and stone lantern isolated at their exact original position and size on a transparent background, and " +
                "(4) the 'KYOTO' title lettering isolated at its exact original position and size on a transparent background.",
            },
          ],
          generation_config: { thinking_level: "high" },
          response_format: {
            type: "image",
            aspect_ratio: "3:4",
            mime_type: "image/png",
            image_size: "2K",
          },
        });

        let layerIndex = 0;
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "image" && contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync(`layer_${layerIndex}.png`, buffer);
                layerIndex++;
              }
            }
          }
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var imageB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("poster.png"));

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = imageB64,
              }),
              Content.CreateText(new TextContent
              {
                  Text =
                      "Decompose this image into 4 separate full-canvas registered layers, " +
                      "keeping every element at its EXACT original pixel coordinates and scale " +
                      "(do not re-center, enlarge, or crop any layer): " +
                      "(1) the clean, fully inpainted background with all foreground subjects and text removed, " +
                      "(2) the vermilion torii gate isolated at its exact original position and size on a transparent background, " +
                      "(3) the calico cat and stone lantern isolated at their exact original position and size on a transparent background, and " +
                      "(4) the 'KYOTO' title lettering isolated at its exact original position and size on a transparent background.",
              }),
          }),
          GenerationConfig = new GenerationConfig { ThinkingLevel = ThinkingLevel.High },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  AspectRatio = ImageResponseFormatAspectRatio.Of("3:4"),
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      int layerIndex = 0;
      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          $"layer_{layerIndex}.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                      layerIndex++;
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      base64 < poster.png | tr -d '\n' > poster.b64

      jq -n --rawfile img poster.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/png", data: $img},
          {type: "text", text: "Decompose this image into 4 separate full-canvas registered layers, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer): (1) the clean, fully inpainted background with all foreground subjects and text removed, (2) the vermilion torii gate isolated at its exact original position and size on a transparent background, (3) the calico cat and stone lantern isolated at their exact original position and size on a transparent background, and (4) the '\''KYOTO'\'' title lettering isolated at its exact original position and size on a transparent background."}
        ],
        generation_config: {
          thinking_level: "high"
        },
        response_format: {
          type: "image",
          aspect_ratio: "3:4",
          mime_type: "image/png",
          image_size: "2K"
        }
      }' > decompose_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @decompose_req.json \
        -o decompose_resp.json

      # Save each layer in z-order (layer_0.png = opaque background)
      i=0
      jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "image") | .data' \
        decompose_resp.json | while read -r b64; do
        printf '%s' "$b64" | base64 -d > "layer_${i}.png"
        i=$((i + 1))
      done
      ```


![京都旅遊海報分解為 4 個全畫布 PNG 圖層：圖層 0 為局部重繪的不透明 RGB 背景、圖層 1 為透明 RGBA 鳥居中景、圖層 2 為透明 RGBA 坐姿貓咪前景、圖層 3 為透明 RGBA 標題字與邊框](https://www.gstatic.com/cloud-cms/80f33f80eeab4e7f540b0c0d1b141a59.png)

#### 分解產品或攝影棚場景 {#decompose-scene-layers}

對於產品攝影或電子商務場景，可將主打產品與道具拆分到各自的透明 RGBA 圖層上，如此便能更換背景或製作視差效果，而無需重新算繪產品。較簡單的 3 圖層攝影棚場景可使用 `"medium"` 思考搭配 `"2K"`，以加快處理速度。


=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("product_scene.png", "rb") as f:
          image_b64 = base64.b64encode(f.read()).decode("utf-8")

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/png", "data": image_b64},
              {
                  "type": "text",
                  "text": (
                      "Decompose this studio photo into 3 separate full-canvas registered layers, "
                      "keeping every element at its exact original pixel coordinates and scale "
                      "(do not re-center, enlarge, or crop any layer): "
                      "(1) the clean, fully inpainted studio tabletop and backdrop with the mug and eucalyptus removed, "
                      "(2) the ceramic coffee mug with its soft contact shadow isolated on a transparent background, and "
                      "(3) the foreground eucalyptus sprig prop isolated on a transparent background."
                  ),
              },
          ],
          generation_config={"thinking_level": "medium"},
          response_format={
              "type": "image",
              "aspect_ratio": "1:1",
              "mime_type": "image/png",
              "image_size": "2K",
          },
      )

      layer_index = 0
      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "image":
                      with open(f"layer_{layer_index}.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
                      layer_index += 1
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const imageB64 = fs.readFileSync("product_scene.png", { encoding: "base64" });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/png", data: imageB64 },
            {
              type: "text",
              text:
                "Decompose this studio photo into 3 separate full-canvas registered layers, " +
                "keeping every element at its exact original pixel coordinates and scale " +
                "(do not re-center, enlarge, or crop any layer): " +
                "(1) the clean, fully inpainted studio tabletop and backdrop with the mug and eucalyptus removed, " +
                "(2) the ceramic coffee mug with its soft contact shadow isolated on a transparent background, and " +
                "(3) the foreground eucalyptus sprig prop isolated on a transparent background.",
            },
          ],
          generation_config: { thinking_level: "medium" },
          response_format: {
            type: "image",
            aspect_ratio: "1:1",
            mime_type: "image/png",
            image_size: "2K",
          },
        });

        let layerIndex = 0;
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "image" && contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync(`layer_${layerIndex}.png`, buffer);
                layerIndex++;
              }
            }
          }
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var imageB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("product_scene.png"));

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = imageB64,
              }),
              Content.CreateText(new TextContent
              {
                  Text =
                      "Decompose this studio photo into 3 separate full-canvas registered layers, " +
                      "keeping every element at its exact original pixel coordinates and scale " +
                      "(do not re-center, enlarge, or crop any layer): " +
                      "(1) the clean, fully inpainted studio tabletop and backdrop with the mug and eucalyptus removed, " +
                      "(2) the ceramic coffee mug with its soft contact shadow isolated on a transparent background, and " +
                      "(3) the foreground eucalyptus sprig prop isolated on a transparent background.",
              }),
          }),
          GenerationConfig = new GenerationConfig { ThinkingLevel = ThinkingLevel.Medium },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  AspectRatio = ImageResponseFormatAspectRatio.Of("1:1"),
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      int layerIndex = 0;
      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          $"layer_{layerIndex}.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                      layerIndex++;
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      base64 < product_scene.png | tr -d '\n' > product_scene.b64

      jq -n --rawfile img product_scene.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/png", data: $img},
          {type: "text", text: "Decompose this studio photo into 3 separate full-canvas registered layers, keeping every element at its exact original pixel coordinates and scale (do not re-center, enlarge, or crop any layer): (1) the clean, fully inpainted studio tabletop and backdrop with the mug and eucalyptus removed, (2) the ceramic coffee mug with its soft contact shadow isolated on a transparent background, and (3) the foreground eucalyptus sprig prop isolated on a transparent background."}
        ],
        generation_config: {
          thinking_level: "medium"
        },
        response_format: {
          type: "image",
          aspect_ratio: "1:1",
          mime_type: "image/png",
          image_size: "2K"
        }
      }' > decompose_scene_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @decompose_scene_req.json \
        -o decompose_scene_resp.json

      # Save each layer in z-order (layer_0.png = opaque studio backdrop)
      i=0
      jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "image") | .data' \
        decompose_scene_resp.json | while read -r b64; do
        printf '%s' "$b64" | base64 -d > "layer_${i}.png"
        i=$((i + 1))
      done
      ```


#### 重新合成並更換單一圖層 {#recomposite-layers}

將場景分解為圖層後，只編輯 `layer_0.png`（背景），保持前景產品與道具圖層不變，然後依 z 順序將圖層以 alpha 合成回去。


=== "Python"

      ```python
      import base64
      from google import genai
      from PIL import Image

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("layer_0.png", "rb") as f:
          bg_b64 = base64.b64encode(f.read()).decode("utf-8")

      # Edit only the background layer while keeping the camera angle and horizon line
      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/png", "data": bg_b64},
              {
                  "type": "text",
                  "text": (
                      "Replace the studio tabletop and backdrop with a warm sunlit travertine "
                      "marble counter and soft morning window light. Keep the camera angle "
                      "and tabletop horizon line identical."
                  ),
              },
          ],
          response_format={
              "type": "image",
              "background": "opaque",
              "mime_type": "image/png",
              "aspect_ratio": "1:1",
              "image_size": "2K",
          },
      )

      with open("layer_0_marble.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))

      # Re-composite the untouched foreground RGBA layers over the new background in z-order
      canvas = Image.open("layer_0_marble.png").convert("RGBA")
      for layer_path in ["layer_1.png", "layer_2.png"]:
          layer = Image.open(layer_path).convert("RGBA")
          if layer.size != canvas.size:
              layer = layer.resize(canvas.size, Image.Resampling.LANCZOS)
          canvas = Image.alpha_composite(canvas, layer)

      canvas.save("recomposited_scene.png")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";
      import sharp from "sharp";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const bgB64 = fs.readFileSync("layer_0.png", { encoding: "base64" });

        // Edit only the background layer while keeping the camera angle and horizon line
        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/png", data: bgB64 },
            {
              type: "text",
              text: "Replace the studio tabletop and backdrop with a warm sunlit travertine marble counter and soft morning window light. Keep the camera angle and tabletop horizon line identical.",
            },
          ],
          response_format: {
            type: "image",
            background: "opaque",
            mime_type: "image/png",
            aspect_ratio: "1:1",
            image_size: "2K",
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const bgBuffer = Buffer.from(interaction.output_image.data, "base64");
          fs.writeFileSync("layer_0_marble.png", bgBuffer);

          // Re-composite the untouched foreground RGBA layers over the new background in z-order
          const base = sharp(bgBuffer);
          const { width, height } = await base.metadata();
          const overlays = await Promise.all(
            ["layer_1.png", "layer_2.png"].map(async (layerPath) => ({
              input: await sharp(layerPath).resize(width, height).toBuffer(),
            }))
          );

          await base.composite(overlays).png().toFile("recomposited_scene.png");
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var bgB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("layer_0.png"));

      // Edit only the background layer while keeping the camera angle and horizon line
      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = bgB64,
              }),
              Content.CreateText(new TextContent
              {
                  Text =
                      "Replace the studio tabletop and backdrop with a warm sunlit travertine " +
                      "marble counter and soft morning window light. Keep the camera angle " +
                      "and tabletop horizon line identical.",
              }),
          }),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  Background = ImageBackground.Opaque,
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  AspectRatio = ImageResponseFormatAspectRatio.Of("1:1"),
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("layer_0_marble.png", Convert.FromBase64String(data));
          // Alpha-composite layer_1.png and layer_2.png over layer_0_marble.png in z-order
          // using an imaging library such as SixLabors.ImageSharp or SkiaSharp.
      }
      ```


=== "REST"

      ```bash
      base64 < layer_0.png | tr -d '\n' > layer_0.b64

      jq -n --rawfile img layer_0.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/png", data: $img},
          {type: "text", text: "Replace the studio tabletop and backdrop with a warm sunlit travertine marble counter and soft morning window light. Keep the camera angle and tabletop horizon line identical."}
        ],
        response_format: {
          type: "image",
          background: "opaque",
          mime_type: "image/png",
          aspect_ratio: "1:1",
          image_size: "2K"
        }
      }' > edit_bg_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @edit_bg_req.json \
        -o edit_bg_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        edit_bg_resp.json | base64 -d > layer_0_marble.png

      # Composite untouched foreground RGBA layers over the edited background (requires ImageMagick)
      magick layer_0_marble.png layer_1.png -composite layer_2.png -composite recomposited_scene.png
      ```


#### 圖層合成技巧 {#layer-compositing-tips}

* **對應來源 `aspect_ratio` 以防漂移**：傳入輸入圖像確切的 `aspect_ratio`，密集版面使用 `"high"` 思考，並明確指示模型不要重新置中、放大或裁切前景圖層。
* **明確命名前景群組**：列出要分離的元素（例如背景、主角、中景道具與標題字），比要求模型 `"split into layers"` 能得到更乾淨的邊界。
* **保留未更動的背景像素**：模型會在整個畫面範圍重新生成圖層 0，因此被移除物件之外的未更動像素可能偏移。如果未更動區域必須逐位元組保持原樣，請保留原始圖像，只在前景圖層的膨脹遮罩內混合圖層 0。
* **另外算繪可編輯文字**：圖層分解輸出的是點陣 PNG 圖像，而非可編輯的向量圖形。如需可編輯的排版文字，請要求模型從前景圖層中省略文字，並在圖層之間算繪 HTML 或向量文字。
* **以 `thinking_level` 調整延遲**：先以 `"2K"` 搭配 `"minimal"` 或 `"medium"` 做原型，待密集版面或複雜遮擋需要更深入的空間規劃時，再將 `thinking_level` 提高到 `"high"`。

### 物件分割 {#object-segmentation}

此功能僅適用於 `v1beta` 上的 Gemini Nano Banana 3（`gemini-nano-banana-3`）。物件分割可將場景中的一個或多個主體擷取到乾淨的透明 RGBA PNG 上，同時保留頭髮、毛皮、枝葉與玻璃等細緻邊緣。

#### 擷取單一物件 {#segment-single-object}

將具體的目標描述與 `"background": "transparent"` 搭配，即可輸出透明 RGBA PNG 去背圖。請指定你要的是畫布對齊的放置方式（用於合成回原始圖像），還是置中的獨立去背圖（用於產品型錄、貼圖或 UI 圖示）。


=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("scene.jpg", "rb") as f:
          image_b64 = base64.b64encode(f.read()).decode("utf-8")

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/jpeg", "data": image_b64},
              {
                  "type": "text",
                  "text": (
                      "Segment and extract only the red espresso machine onto a transparent background. "
                      "Keep the object at its original canvas position, scale, lighting, and edge detail. "
                      "Remove all other objects, shadows on the counter, and background."
                  ),
              },
          ],
          response_format={
              "type": "image",
              "background": "transparent",
              "mime_type": "image/png",
              "image_size": "2K",
          },
      )

      with open("espresso_machine.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const imageB64 = fs.readFileSync("scene.jpg", { encoding: "base64" });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/jpeg", data: imageB64 },
            {
              type: "text",
              text: "Segment and extract only the red espresso machine onto a transparent background. Keep the object at its original canvas position, scale, lighting, and edge detail. Remove all other objects, shadows on the counter, and background.",
            },
          ],
          response_format: {
            type: "image",
            background: "transparent",
            mime_type: "image/png",
            image_size: "2K",
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, "base64");
          fs.writeFileSync("espresso_machine.png", buffer);
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var imageB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("scene.jpg"));

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImageJpeg,
                  Data = imageB64,
              }),
              Content.CreateText(new TextContent
              {
                  Text =
                      "Segment and extract only the red espresso machine onto a transparent background. " +
                      "Keep the object at its original canvas position, scale, lighting, and edge detail. " +
                      "Remove all other objects, shadows on the counter, and background.",
              }),
          }),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  Background = ImageBackground.Transparent,
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("espresso_machine.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      base64 < scene.jpg | tr -d '\n' > scene.b64

      jq -n --rawfile img scene.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/jpeg", data: $img},
          {type: "text", text: "Segment and extract only the red espresso machine onto a transparent background. Keep the object at its original canvas position, scale, lighting, and edge detail. Remove all other objects, shadows on the counter, and background."}
        ],
        response_format: {
          type: "image",
          background: "transparent",
          mime_type: "image/png",
          image_size: "2K"
        }
      }' > segment_single_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @segment_single_req.json \
        -o segment_single_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        segment_single_resp.json | base64 -d > espresso_machine.png
      ```


![左側為廚房檯面照片，右側為擷取出的紅色濃縮咖啡機，獨立置於原始畫布位置的透明棋盤格 RGBA PNG 上](https://www.gstatic.com/cloud-cms/5f904590ec338c0a7b97d4628a474557.png)

如要製作獨立的型錄或圖示去背圖，而非原地合成，請將放置指令改為 `"Center the isolated object on the canvas with even transparent margins and preserve all fine details."`

#### 在單次呼叫中擷取多個物件 {#segment-multiple-objects}

在單次呼叫中為每個目標物件各要求一張透明去背圖。設定 `"background": "transparent"` 會套用到該回應中傳回的每一張圖像。


=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("living_room.jpg", "rb") as f:
          image_b64 = base64.b64encode(f.read()).decode("utf-8")

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/jpeg", "data": image_b64},
              {
                  "type": "text",
                  "text": (
                      "Extract 3 separate full-canvas transparent cutouts from this image, returning "
                      "one image per object in order: (1) the mustard velvet armchair, (2) the ceramic "
                      "floor lamp on the right, and (3) the potted monstera plant. Keep each object at "
                      "its original position and scale on a transparent background."
                  ),
              },
          ],
          generation_config={"thinking_level": "high"},
          response_format={
              "type": "image",
              "background": "transparent",
              "mime_type": "image/png",
              "image_size": "2K",
          },
      )

      object_index = 0
      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "image":
                      with open(f"object_{object_index}.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
                      object_index += 1
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const imageB64 = fs.readFileSync("living_room.jpg", { encoding: "base64" });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/jpeg", data: imageB64 },
            {
              type: "text",
              text: "Extract 3 separate full-canvas transparent cutouts from this image, returning one image per object in order: (1) the mustard velvet armchair, (2) the ceramic floor lamp on the right, and (3) the potted monstera plant. Keep each object at its original position and scale on a transparent background.",
            },
          ],
          generation_config: { thinking_level: "high" },
          response_format: {
            type: "image",
            background: "transparent",
            mime_type: "image/png",
            image_size: "2K",
          },
        });

        let objectIndex = 0;
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "image" && contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync(`object_${objectIndex}.png`, buffer);
                objectIndex++;
              }
            }
          }
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var imageB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("living_room.jpg"));

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImageJpeg,
                  Data = imageB64,
              }),
              Content.CreateText(new TextContent
              {
                  Text =
                      "Extract 3 separate full-canvas transparent cutouts from this image, returning " +
                      "one image per object in order: (1) the mustard velvet armchair, (2) the ceramic " +
                      "floor lamp on the right, and (3) the potted monstera plant. Keep each object at " +
                      "its original position and scale on a transparent background.",
              }),
          }),
          GenerationConfig = new GenerationConfig { ThinkingLevel = ThinkingLevel.High },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  Background = ImageBackground.Transparent,
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      int objectIndex = 0;
      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          $"object_{objectIndex}.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                      objectIndex++;
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      base64 < living_room.jpg | tr -d '\n' > room.b64

      jq -n --rawfile img room.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/jpeg", data: $img},
          {type: "text", text: "Extract 3 separate full-canvas transparent cutouts from this image, returning one image per object in order: (1) the mustard velvet armchair, (2) the ceramic floor lamp on the right, and (3) the potted monstera plant. Keep each object at its original position and scale on a transparent background."}
        ],
        generation_config: {
          thinking_level: "high"
        },
        response_format: {
          type: "image",
          background: "transparent",
          mime_type: "image/png",
          image_size: "2K"
        }
      }' > segment_multi_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @segment_multi_req.json \
        -o segment_multi_resp.json

      i=0
      jq -r '.steps[] | select(.type == "model_output") | .content[] | select(.type == "image") | .data' \
        segment_multi_resp.json | while read -r b64; do
        printf '%s' "$b64" | base64 -d > "object_${i}.png"
        i=$((i + 1))
      done
      ```


![左側為客廳場景，右側為單次 API 呼叫傳回的 3 張全畫布透明 RGBA 去背圖：芥末色天鵝絨扶手椅、陶瓷落地燈與盆栽龜背芋](https://www.gstatic.com/cloud-cms/3e02f68c1251cb7a32708fa8c00549ec.png)

#### 以視覺標記區分擁擠場景 {#segment-visual-markup}

當場景中有相似的物件（例如一排排瓶子或一列椅子）時，僅靠文字描述可能會選錯項目。如要分離特定物件：

1. 在圖像的副本上，用粗紅框、圓圈或箭頭標出目標。
2. 同時傳送乾淨的原圖（圖像 1）與標記過的副本（圖像 2）。
3. 要求模型從圖像 1 中擷取被標記的物件，且不帶標記。


=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("shelf_clean.png", "rb") as f:
          clean_b64 = base64.b64encode(f.read()).decode("utf-8")
      with open("shelf_marked.png", "rb") as f:
          marked_b64 = base64.b64encode(f.read()).decode("utf-8")

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/png", "data": clean_b64},
              {"type": "image", "mime_type": "image/png", "data": marked_b64},
              {
                  "type": "text",
                  "text": (
                      "Image 1 is the clean original photo. Image 2 has a red box around one specific "
                      "bottle. Extract ONLY the bottle indicated by the red box from Image 1 onto a "
                      "transparent background, keeping its original canvas position, scale, and glass "
                      "highlights. Do not include the red box or any neighboring objects."
                  ),
              },
          ],
          response_format={
              "type": "image",
              "background": "transparent",
              "mime_type": "image/png",
              "image_size": "2K",
          },
      )

      with open("selected_bottle.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const cleanB64 = fs.readFileSync("shelf_clean.png", { encoding: "base64" });
        const markedB64 = fs.readFileSync("shelf_marked.png", { encoding: "base64" });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/png", data: cleanB64 },
            { type: "image", mime_type: "image/png", data: markedB64 },
            {
              type: "text",
              text: "Image 1 is the clean original photo. Image 2 has a red box around one specific bottle. Extract ONLY the bottle indicated by the red box from Image 1 onto a transparent background, keeping its original canvas position, scale, and glass highlights. Do not include the red box or any neighboring objects.",
            },
          ],
          response_format: {
            type: "image",
            background: "transparent",
            mime_type: "image/png",
            image_size: "2K",
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, "base64");
          fs.writeFileSync("selected_bottle.png", buffer);
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var cleanB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("shelf_clean.png"));
      var markedB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("shelf_marked.png"));

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = cleanB64,
              }),
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = markedB64,
              }),
              Content.CreateText(new TextContent
              {
                  Text =
                      "Image 1 is the clean original photo. Image 2 has a red box around one specific " +
                      "bottle. Extract ONLY the bottle indicated by the red box from Image 1 onto a " +
                      "transparent background, keeping its original canvas position, scale, and glass " +
                      "highlights. Do not include the red box or any neighboring objects.",
              }),
          }),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  Background = ImageBackground.Transparent,
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("selected_bottle.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      base64 < shelf_clean.png | tr -d '\n' > shelf_clean.b64
      base64 < shelf_marked.png | tr -d '\n' > shelf_marked.b64

      jq -n \
        --rawfile clean shelf_clean.b64 \
        --rawfile marked shelf_marked.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/png", data: $clean},
          {type: "image", mime_type: "image/png", data: $marked},
          {type: "text", text: "Image 1 is the clean original photo. Image 2 has a red box around one specific bottle. Extract ONLY the bottle indicated by the red box from Image 1 onto a transparent background, keeping its original canvas position, scale, and glass highlights. Do not include the red box or any neighboring objects."}
        ],
        response_format: {
          type: "image",
          background: "transparent",
          mime_type: "image/png",
          image_size: "2K"
        }
      }' > segment_markup_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @segment_markup_req.json \
        -o segment_markup_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        segment_markup_resp.json | base64 -d > selected_bottle.png
      ```


![乾淨的層架照片，架上有五個瓶子，另附一張在中央透明玻璃瓶周圍畫上紅框的副本，產出僅含所選瓶子、不帶任何紅色標記的透明 RGBA 去背圖](https://www.gstatic.com/cloud-cms/3a26a3b88d5d8ea3c2b0beb7fe5026c0.png)

將乾淨原圖作為圖像 1 傳入，可避免紅色像素滲到擷取物件的邊緣上。

### 可提示的密集視覺感知 {#promptable-dense-visual-perception}

此功能僅適用於 `v1beta` 上的 Gemini Nano Banana 3（`gemini-nano-banana-3`）。可提示的密集視覺感知可從一張輸入圖像生成像素對齊的 RGB 圖，用於密集實例分割、單目度量深度與相機空間 3D 表面法線。請要求無損 PNG 輸出（`"mime_type": "image/png"`），以避免 JPEG 壓縮產生的偽影。每項輸出都能以確定性方式解碼為二值遮罩、以公尺為單位的實際距離，或單位 3D 法線向量。與固定式視覺模型不同，自然語言提示詞可引導模型如何解讀模糊的 3D 幾何。

#### 實例分割 {#instance-segmentation}

在單次呼叫中以銳利的平塗色彩邊界分割數百個密集排列、重複出現的物件。擁擠場景請使用 `"high"` 思考。


=== "Python"

      ```python
      import base64
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("corn_kernels.png", "rb") as f:
          image_b64 = base64.b64encode(f.read()).decode("utf-8")

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/png", "data": image_b64},
              {
                  "type": "text",
                  "text": (
                      "Segment each corn kernel in a distinct solid color, the other "
                      "pixels will be solid black. No gradients, no borders, just solid colors."
                  ),
              },
          ],
          generation_config={"thinking_level": "high"},
          response_format={
              "type": "image",
              "mime_type": "image/png",
              "image_size": "2K",
          },
      )

      with open("corn_masks.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const imageB64 = fs.readFileSync("corn_kernels.png", { encoding: "base64" });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/png", data: imageB64 },
            {
              type: "text",
              text: "Segment each corn kernel in a distinct solid color, the other pixels will be solid black. No gradients, no borders, just solid colors.",
            },
          ],
          generation_config: { thinking_level: "high" },
          response_format: {
            type: "image",
            mime_type: "image/png",
            image_size: "2K",
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, "base64");
          fs.writeFileSync("corn_masks.png", buffer);
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var imageB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("corn_kernels.png"));

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = imageB64,
              }),
              Content.CreateText(new TextContent
              {
                  Text =
                      "Segment each corn kernel in a distinct solid color, the other " +
                      "pixels will be solid black. No gradients, no borders, just solid colors.",
              }),
          }),
          GenerationConfig = new GenerationConfig { ThinkingLevel = ThinkingLevel.High },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("corn_masks.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      base64 < corn_kernels.png | tr -d '\n' > corn_kernels.b64

      jq -n --rawfile img corn_kernels.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/png", data: $img},
          {type: "text", text: "Segment each corn kernel in a distinct solid color, the other pixels will be solid black. No gradients, no borders, just solid colors."}
        ],
        generation_config: {
          thinking_level: "high"
        },
        response_format: {
          type: "image",
          mime_type: "image/png",
          image_size: "2K"
        }
      }' > seg_scale_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @seg_scale_req.json \
        -o seg_scale_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        seg_scale_resp.json | base64 -d > corn_masks.png
      ```


![左側為黃色甜玉米穗的俯視照片，右側為數百顆玉米粒在黑色背景上分割成各異的平塗實色](https://www.gstatic.com/cloud-cms/bdf33d3080045c44237fc6077191c8b2.png)

#### 單目度量深度估計 {#monocular-metric-depth}

沿著從黑色（0 m）到白色（無限遠）的連續彩虹漸層，編碼以公尺為單位的實際距離。


=== "Python"

      ```python
      import base64
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("window_glass.png", "rb") as f:
          image_b64 = base64.b64encode(f.read()).decode("utf-8")

      prompt = (
          "Produce a metric depth map of this image using a continuous rainbow "
          "gradient: black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, "
          "yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at "
          "4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, "
          "magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. "
          "Blend depth smoothly without original colors, textures, or shadows. "
          "For transparent surfaces like glass, ignore them and predict the depth "
          "of the scene behind them."
      )

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/png", "data": image_b64},
              {"type": "text", "text": prompt},
          ],
          generation_config={"thinking_level": "high"},
          response_format={
              "type": "image",
              "mime_type": "image/png",
              "image_size": "2K",
          },
      )

      with open("depth_through_glass.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const imageB64 = fs.readFileSync("window_glass.png", { encoding: "base64" });

        const prompt =
          "Produce a metric depth map of this image using a continuous rainbow gradient: black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at 4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. Blend depth smoothly without original colors, textures, or shadows. For transparent surfaces like glass, ignore them and predict the depth of the scene behind them.";

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/png", data: imageB64 },
            { type: "text", text: prompt },
          ],
          generation_config: { thinking_level: "high" },
          response_format: {
            type: "image",
            mime_type: "image/png",
            image_size: "2K",
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, "base64");
          fs.writeFileSync("depth_through_glass.png", buffer);
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var imageB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("window_glass.png"));

      var prompt =
          "Produce a metric depth map of this image using a continuous rainbow " +
          "gradient: black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, " +
          "yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at " +
          "4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, " +
          "magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. " +
          "Blend depth smoothly without original colors, textures, or shadows. " +
          "For transparent surfaces like glass, ignore them and predict the depth " +
          "of the scene behind them.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = imageB64,
              }),
              Content.CreateText(new TextContent { Text = prompt }),
          }),
          GenerationConfig = new GenerationConfig { ThinkingLevel = ThinkingLevel.High },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("depth_through_glass.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      base64 < window_glass.png | tr -d '\n' > window_glass.b64

      jq -n --rawfile img window_glass.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/png", data: $img},
          {type: "text", text: "Produce a metric depth map of this image using a continuous rainbow gradient: black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at 4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. Blend depth smoothly without original colors, textures, or shadows. For transparent surfaces like glass, ignore them and predict the depth of the scene behind them."}
        ],
        generation_config: {
          thinking_level: "high"
        },
        response_format: {
          type: "image",
          mime_type: "image/png",
          image_size: "2K"
        }
      }' > depth_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @depth_req.json \
        -o depth_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        depth_resp.json | base64 -d > depth_through_glass.png
      ```


![左側為飯店房間的落地玻璃窗輸入圖像，中間為穿透玻璃、顯示戶外露台與河流的度量深度，右側為止於玻璃平面的第一表面度量深度](https://www.gstatic.com/cloud-cms/be397233dcb21ae5c73856e73cf17a67.png)

如要量測玻璃表面本身的深度，而非其後方的場景（右側所示），請將最後一句改為 `"For transparent surfaces like glass, treat the glass as opaque and predict the depth of the glass surface itself, ignoring what is behind it."`

#### 相機空間 3D 表面法線 {#surface-normals}

預測對應到 RGB 通道的像素對齊 3D 表面法線。


=== "Python"

      ```python
      import base64
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("damaged_photo.png", "rb") as f:
          image_b64 = base64.b64encode(f.read()).decode("utf-8")

      prompt = (
          "Generate a camera-space 3D surface normal map aligned 1:1 with every "
          "pixel of this image (+x right, +y up, +z toward viewer; "
          "R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): "
          "camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is "
          "pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), "
          "upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) "
          "is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), "
          "tilted left+camera is orchid pink (218, 128, 218), and tilted "
          "right+camera is medium blue (37, 128, 218), blending smoothly across "
          "curves while stripping away all lighting, shadows, and textures. "
          "Ignore the paper cracks and creases, and predict the 3D surface normals "
          "of the person depicted in the photograph."
      )

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/png", "data": image_b64},
              {"type": "text", "text": prompt},
          ],
          generation_config={"thinking_level": "high"},
          response_format={
              "type": "image",
              "mime_type": "image/png",
              "image_size": "2K",
          },
      )

      with open("normals_portrait.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const imageB64 = fs.readFileSync("damaged_photo.png", { encoding: "base64" });

        const prompt =
          "Generate a camera-space 3D surface normal map aligned 1:1 with every pixel of this image (+x right, +y up, +z toward viewer; R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), tilted left+camera is orchid pink (218, 128, 218), and tilted right+camera is medium blue (37, 128, 218), blending smoothly across curves while stripping away all lighting, shadows, and textures. Ignore the paper cracks and creases, and predict the 3D surface normals of the person depicted in the photograph.";

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/png", data: imageB64 },
            { type: "text", text: prompt },
          ],
          generation_config: { thinking_level: "high" },
          response_format: {
            type: "image",
            mime_type: "image/png",
            image_size: "2K",
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, "base64");
          fs.writeFileSync("normals_portrait.png", buffer);
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var imageB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("damaged_photo.png"));

      var prompt =
          "Generate a camera-space 3D surface normal map aligned 1:1 with every " +
          "pixel of this image (+x right, +y up, +z toward viewer; " +
          "R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): " +
          "camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is " +
          "pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), " +
          "upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) " +
          "is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), " +
          "tilted left+camera is orchid pink (218, 128, 218), and tilted " +
          "right+camera is medium blue (37, 128, 218), blending smoothly across " +
          "curves while stripping away all lighting, shadows, and textures. " +
          "Ignore the paper cracks and creases, and predict the 3D surface normals " +
          "of the person depicted in the photograph.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = imageB64,
              }),
              Content.CreateText(new TextContent { Text = prompt }),
          }),
          GenerationConfig = new GenerationConfig { ThinkingLevel = ThinkingLevel.High },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("normals_portrait.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      base64 < damaged_photo.png | tr -d '\n' > damaged_photo.b64

      jq -n --rawfile img damaged_photo.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/png", data: $img},
          {type: "text", text: "Generate a camera-space 3D surface normal map aligned 1:1 with every pixel of this image (+x right, +y up, +z toward viewer; R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), tilted left+camera is orchid pink (218, 128, 218), and tilted right+camera is medium blue (37, 128, 218), blending smoothly across curves while stripping away all lighting, shadows, and textures. Ignore the paper cracks and creases, and predict the 3D surface normals of the person depicted in the photograph."}
        ],
        generation_config: {
          thinking_level: "high"
        },
        response_format: {
          type: "image",
          mime_type: "image/png",
          image_size: "2K"
        }
      }' > normals_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @normals_req.json \
        -o normals_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        normals_resp.json | base64 -d > normals_portrait.png
      ```


![左側為揉皺破裂的復古肖像照片，中間為所描繪人物的平滑 3D 表面法線，右側為僅有皺褶紙張的平坦淺藍色法線](https://www.gstatic.com/cloud-cms/4d16745b741e160f6c48be0eee6fc8c1.png)

如要只預測實際破裂紙張表面的法線，而非所描繪的肖像（右側所示），請將最後一句改為 `"Predict only the surface normals of the crumpled blank paper sheet (flat light blue with only physical cracks and creases), completely erasing all printed portrait, face, hair, and clothing details."`

#### 後處理與延伸閱讀 {#visual-perception-resources}

* **RGB 解碼程式碼**：使用 [Gemini API Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb) 中的 Python 程式碼，將 RGB 圖解碼為二值遮罩、度量深度值與單位 3D 表面法線向量。
* **完整提示詞範本與基準測試**：閱讀 [Promptable visual perception with Nano Banana 3](/learn/visual-perception-with-nano-banana-3/)，取得更多提示詞範本、基準測試結果與可引導的範例。

### 直接升採樣 {#direct-upsampling}

此功能僅適用於 `v1beta` 上的 Gemini Nano Banana 3（`gemini-nano-banana-3`）。將 `generation_config.image_config.task` 設定為 `"upscale"`，即可在保留構圖的情況下升採樣 1 到 14 張既有圖像。使用 `response_format.image_size` 選擇目標解析度（`"2K"`、`"4K"` 或 `"8K"`）；省略 `image_size` 時，API 預設使用 `"2K"`。

在 `input` 中傳入僅含圖像的輸入，或傳入 `previous_interaction_id` 以升採樣前一輪生成的圖像。API 會依輸入順序，為每張輸入圖像傳回一張升採樣後的圖像。


=== "Python"

      ```python
      import base64
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      with open("input_1k.jpg", "rb") as f:
          image_b64 = base64.b64encode(f.read()).decode("utf-8")

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "image", "mime_type": "image/jpeg", "data": image_b64},
          ],
          generation_config={
              "image_config": {
                  "task": "upscale",
              },
          },
          response_format={
              "type": "image",
              "image_size": "4K",
              "mime_type": "image/png",
          },
      )

      with open("upscaled_4k.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
        const imageB64 = fs.readFileSync("input_1k.jpg", { encoding: "base64" });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "image", mime_type: "image/jpeg", data: imageB64 },
          ],
          generation_config: {
            image_config: {
              task: "upscale",
            },
          },
          response_format: {
            type: "image",
            image_size: "4K",
            mime_type: "image/png",
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, "base64");
          fs.writeFileSync("upscaled_4k.png", buffer);
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      var imageB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("input_1k.jpg"));

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImageJpeg,
                  Data = imageB64,
              }),
          }),
          GenerationConfig = new GenerationConfig
          {
              ImageConfig = new ImageConfig { Task = ImageConfigTask.Upscale },
          },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  ImageSize = ImageResponseFormatImageSize.FourK,
                  MimeType = ImageResponseFormatMimeType.ImagePng,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("upscaled_4k.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      base64 < input_1k.jpg | tr -d '\n' > input_1k.b64

      jq -n --rawfile img input_1k.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {type: "image", mime_type: "image/jpeg", data: $img}
        ],
        generation_config: {
          image_config: {
            task: "upscale"
          }
        },
        response_format: {
          type: "image",
          image_size: "4K",
          mime_type: "image/png"
        }
      }' > upscale_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @upscale_req.json \
        -o upscale_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        upscale_resp.json | base64 -d > upscaled_4k.png
      ```


#### 直接升採樣的規則與計費 {#direct-upsampling-rules}

* **僅含圖像的輸入（1 到 14 張圖像，不含文字提示詞）**：在 `input` 中傳入 1 到 14 張圖像且不附文字提示詞，或傳入 `previous_interaction_id` 以升採樣前一輪的圖像。加入使用者文字會傳回 `400 INVALID_ARGUMENT` 錯誤。升採樣器會自行撰寫細節強化提示詞，或在多輪工作階段中重用前一輪的生成提示詞。
* **省略 `aspect_ratio`**：直接升採樣會保留每張輸入圖像的長寬比。在 `response_format` 或 `image_config` 中設定 `aspect_ratio` 會傳回 `400 INVALID_ARGUMENT` 錯誤。
* **輸入尺寸限制**：每一邊必須介於 16 px 到 16,384 px 之間，總像素至多為 `8192x8192`（約 67.1 MP），且長寬比必須介於 `1:8` 與 `8:1` 之間。
* **`8K` 的最小輸入大小**：`8K` 直接升採樣至少需要 `2K` 等級的輸入（超過 2,048 個 32x32 px 的圖塊，或長邊至少 4,096 px）。標準的方形 `2K` 輸入為 `2048x2048`（約 4 MP）。較小的輸入（例如 `1K`）會傳回 `400 INVALID_ARGUMENT` 錯誤，因為不存在 `1K` 到 `8K` 的升採樣器。如要從較小的圖像達到 `8K`，請先升採樣到 `2K`，再將 `2K` 輸出升採樣到 `8K`。
* **`2K` 與 `4K` 對小於 1K 輸入的直通與縮放**：`2K` 與 `4K` 接受小至 16 px、未滿 `1K` 的輸入，無需預先放大。要求 `"4K"` 時，至多 2,048 個 32x32 px 圖塊的輸入會套用 4 倍縮放（例如 `512x512` 輸出 `2048x2048`），超過 2,048 個圖塊的輸入則套用 2 倍縮放（例如 `2048x2048` 輸出 `4096x4096`）。
* **Token 計費**：每張升採樣的輸入圖像消耗 `1,120` 個輸入圖像 token。輸出計費依實際解碼的輸出解析度等級計算，上限為所要求的等級（`1K`：`1,120` 個 token、`2K`：`1,680` 個 token、`4K`：`3,780` 個 token、`8K`：`11,340` 個 token）。例如，以 `"4K"` 升採樣 `512x512` 圖像會產出 `2048x2048` 圖像，並以 `2K` 輸出等級計費（`1,680` 個 token），而非 `4K`。
* **工具、思考與逾時**：直接升採樣期間不支援工具（例如 Google 搜尋接地），且 `thinking_level` 不起作用。`4K` 與 `8K` 升採樣請將用戶端逾時設定為 300 秒或以上。

### 分層 SVG 生成 {#svg-layering}

此功能僅適用於 `v1beta` 上的 Gemini Nano Banana 3（`gemini-nano-banana-3`）。將 `generation_config.image_config.task` 設定為 `"svg_layering"`，即可生成自包含的分層 SVG（`image/svg+xml`），其中包含可編輯的 `<text>` 元素與 `<g>` 群組，並在 `steps[]` 中附上扁平化的 PNG 預覽。


=== "Python"

      ```python
      import base64
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=(
              "A minimalist mid-century modern poster for a jazz festival in Paris, "
              "bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, "
              "clean title 'PARIS JAZZ 2026'."
          ),
          response_modalities=["text", "image"],
          generation_config={
              "image_config": {"task": "svg_layering"},
              "thinking_level": "medium",
          },
          response_format={
              "type": "image",
              "aspect_ratio": "3:4",
              "image_size": "2K",
          },
      )

      for step in interaction.steps or []:
          if step.type != "model_output":
              continue
          for item in step.content or []:
              if item.type == "image" and item.data:
                  out = (
                      "layered_poster.svg"
                      if "svg" in str(item.mime_type or "")
                      else "layered_poster_preview.png"
                  )
                  with open(out, "wb") as f:
                      f.write(base64.b64decode(item.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta", timeout: 300_000 } });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input:
            "A minimalist mid-century modern poster for a jazz festival in Paris, " +
            "bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, " +
            "clean title 'PARIS JAZZ 2026'.",
          response_modalities: ["text", "image"],
          generation_config: {
            image_config: { task: "svg_layering" },
            thinking_level: "medium",
          },
          response_format: {
            type: "image",
            aspect_ratio: "3:4",
            image_size: "2K",
          },
        });

        for (const step of interaction.steps ?? []) {
          if (step.type !== "model_output") {
            continue;
          }
          for (const item of step.content ?? []) {
            if (item.type !== "image" || !item.data) {
              continue;
            }
            const out = String(item.mime_type ?? "").includes("svg")
              ? "layered_poster.svg"
              : "layered_poster_preview.png";
            fs.writeFileSync(out, Buffer.from(item.data, "base64"));
          }
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions
      {
          ApiVersion = "v1beta",
          Timeout = 300_000,
      });

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "A minimalist mid-century modern poster for a jazz festival in Paris, " +
              "bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, " +
              "clean title 'PARIS JAZZ 2026'."),
          ResponseModalities = new List<ResponseModality>
          {
              ResponseModality.Text,
              ResponseModality.Image,
          },
          GenerationConfig = new GenerationConfig
          {
              ImageConfig = new ImageConfig { Task = ImageConfigTask.SvgLayering },
              ThinkingLevel = ThinkingLevel.Medium,
          },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  AspectRatio = ImageResponseFormatAspectRatio.Of("3:4"),
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (!step.Type.Equals(StepType.ModelOutput) || step.ModelOutputStep?.Content == null)
          {
              continue;
          }
          foreach (var item in step.ModelOutputStep.Content)
          {
              if (item.ImageContent?.Data != null)
              {
                  var outputPath = (item.ImageContent.MimeType?.Value ?? "").Contains("svg")
                      ? "layered_poster.svg"
                      : "layered_poster_preview.png";
                  await File.WriteAllBytesAsync(outputPath, Convert.FromBase64String(item.ImageContent.Data));
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "A minimalist mid-century modern poster for a jazz festival in Paris, bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, clean title '\''PARIS JAZZ 2026'\''.",
          "response_modalities": ["text", "image"],
          "generation_config": {
            "image_config": {"task": "svg_layering"},
            "thinking_level": "medium"
          },
          "response_format": {
            "type": "image",
            "aspect_ratio": "3:4",
            "image_size": "2K"
          }
        }' -o svg_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image" and ((.mime_type // "") | contains("svg")))][0].data' \
        svg_resp.json | base64 -d > layered_poster.svg

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image" and ((.mime_type // "") | contains("svg") | not))][0].data' \
        svg_resp.json | base64 -d > layered_poster_preview.png
      ```


![以 svg_layering 任務生成的分層 SVG 海報，呈現陶土色、深藍色與奶油色的中世紀現代幾何薩克斯風，並帶有可編輯的 PARIS JAZZ 2026 向量排版文字](https://www.gstatic.com/cloud-cms/864a5b92ba8d9bfcde718c708473e423.png)

**分層 SVG 的規則與計費：**

* **僅限單輪**：當 `image_config.task` 為 `"svg_layering"` 時，不支援多輪串接（`previous_interaction_id`）。
* **工具與逾時**：SVG 分層期間不支援工具（例如 Google 搜尋、圖片搜尋與程式碼執行）。請將用戶端逾時設定為 300 秒或以上。
* **Token 計費**：分層 SVG 輸出在 `gemini-nano-banana-3` 上共用標準的文字與圖像輸出 token 費率，而非另設價格等級。

### 硬遮罩編輯 {#hard-mask-editing}

此功能僅適用於 `v1beta` 上的 Gemini Nano Banana 3（`gemini-nano-banana-3`）。硬遮罩編輯將編輯範圍限制在二值 PNG 遮罩的白色區域內，同時保留未遮罩的黑色像素。請以 `annotations: [{"type": "image_metadata", "reference_type": "base_image"}]` 標記一張輸入圖像，並以 `reference_type: "mask"` 標記一張同尺寸的二值 PNG。


=== "Python"

      ```python
      import base64
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})

      with open("base_photo.png", "rb") as f:
          base_b64 = base64.b64encode(f.read()).decode("utf-8")
      with open("binary_mask.png", "rb") as f:
          mask_b64 = base64.b64encode(f.read()).decode("utf-8")

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {
                  "type": "image",
                  "mime_type": "image/png",
                  "data": base_b64,
                  "annotations": [
                      {"type": "image_metadata", "reference_type": "base_image"}
                  ],
              },
              {
                  "type": "image",
                  "mime_type": "image/png",
                  "data": mask_b64,
                  "annotations": [
                      {"type": "image_metadata", "reference_type": "mask"}
                  ],
              },
              {
                  "type": "text",
                  "text": (
                      "Replace the cracked blue mug inside the masked area with a matte "
                      "terracotta ceramic mug with a carved leaf pattern, matching the "
                      "soft workshop lighting."
                  ),
              },
          ],
          response_modalities=["text", "image"],
          response_format={"type": "image", "mime_type": "image/png", "image_size": "2K"},
          generation_config={"thinking_level": "medium"},
      )

      if interaction.output_image and interaction.output_image.data:
          with open("edited_mug.png", "wb") as f:
              f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta", timeout: 300_000 } });
        const baseB64 = fs.readFileSync("base_photo.png", { encoding: "base64" });
        const maskB64 = fs.readFileSync("binary_mask.png", { encoding: "base64" });

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            {
              type: "image",
              mime_type: "image/png",
              data: baseB64,
              annotations: [{ type: "image_metadata", reference_type: "base_image" }],
            },
            {
              type: "image",
              mime_type: "image/png",
              data: maskB64,
              annotations: [{ type: "image_metadata", reference_type: "mask" }],
            },
            {
              type: "text",
              text: "Replace the cracked blue mug inside the masked area with a matte terracotta ceramic mug with a carved leaf pattern, matching the soft workshop lighting.",
            },
          ],
          response_modalities: ["text", "image"],
          generation_config: { thinking_level: "medium" },
          response_format: { type: "image", mime_type: "image/png", image_size: "2K" },
        });

        if (interaction.output_image && interaction.output_image.data) {
          fs.writeFileSync(
            "edited_mug.png",
            Buffer.from(interaction.output_image.data, "base64")
          );
        }
      }

      await main();
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;
      using HttpOptions = Google.GenAI.Types.HttpOptions;

      var client = new Client(httpOptions: new HttpOptions
      {
          ApiVersion = "v1beta",
          Timeout = 300_000,
      });
      var baseB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("base_photo.png"));
      var maskB64 = Convert.ToBase64String(await File.ReadAllBytesAsync("binary_mask.png"));

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = baseB64,
                  Annotations = new List<ImageAnnotation>
                  {
                      ImageAnnotation.CreateImageMetadata(new ImageMetadata
                      {
                          ReferenceType = ImageReferenceType.BaseImage,
                      }),
                  },
              }),
              Content.CreateImage(new ImageContent
              {
                  MimeType = ImageContentMimeType.ImagePng,
                  Data = maskB64,
                  Annotations = new List<ImageAnnotation>
                  {
                      ImageAnnotation.CreateImageMetadata(new ImageMetadata
                      {
                          ReferenceType = ImageReferenceType.Mask,
                      }),
                  },
              }),
              Content.CreateText(new TextContent
              {
                  Text =
                      "Replace the cracked blue mug inside the masked area with a matte " +
                      "terracotta ceramic mug with a carved leaf pattern, matching the " +
                      "soft workshop lighting.",
              }),
          }),
          ResponseModalities = new List<ResponseModality>
          {
              ResponseModality.Text,
              ResponseModality.Image,
          },
          GenerationConfig = new GenerationConfig { ThinkingLevel = ThinkingLevel.Medium },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  MimeType = ImageResponseFormatMimeType.ImagePng,
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("edited_mug.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      base64 < base_photo.png | tr -d '\n' > base.b64
      base64 < binary_mask.png | tr -d '\n' > mask.b64

      jq -n --rawfile base base.b64 --rawfile mask mask.b64 '{
        model: "gemini-nano-banana-3",
        input: [
          {
            type: "image",
            mime_type: "image/png",
            data: $base,
            annotations: [{type: "image_metadata", reference_type: "base_image"}]
          },
          {
            type: "image",
            mime_type: "image/png",
            data: $mask,
            annotations: [{type: "image_metadata", reference_type: "mask"}]
          },
          {
            type: "text",
            text: "Replace the cracked blue mug inside the masked area with a matte terracotta ceramic mug with a carved leaf pattern, matching the soft workshop lighting."
          }
        ],
        response_modalities: ["text", "image"],
        generation_config: {thinking_level: "medium"},
        response_format: {type: "image", mime_type: "image/png", image_size: "2K"}
      }' > hard_mask_req.json

      curl -sS --max-time 300 -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d @hard_mask_req.json \
        -o hard_mask_resp.json

      jq -r '[.steps[] | select(.type == "model_output") | .content[] | select(.type == "image")][0].data' \
        hard_mask_resp.json | base64 -d > edited_mug.png
      ```


![硬遮罩編輯範例：左側為原始的破裂藍色馬克杯，中間為黑底白色的二值 PNG 遮罩，右側為編輯後的霧面陶土色陶瓷馬克杯，未遮罩的像素均保留原樣](https://www.gstatic.com/cloud-cms/72c9611eef878942b98e8dd901462bd0.png)

**硬遮罩需求：**

* **尺寸精確的無損 PNG 遮罩**：`mask` 圖像必須是 `image/png`（`image/jpeg` 會傳回 `400 INVALID_ARGUMENT` 錯誤），且須與 `base_image` 經 EXIF 校正方向後的像素寬高相符。如果基底圖像是相機 JPEG，請在生成遮罩前先套用 EXIF 轉置。
* **遮罩極性**：白色像素（`> 127`）可編輯；黑色像素（`<= 127`）保持原樣。至少需要一個白色像素。
* **基底圖像解析度限制**：`base_image` 必須介於 `512x512` 與 `2K` 圖塊預算之間，且長寬比至多為 `8:1`。


### 最多使用 14 張參考圖像 {#use-14-images}

Nano Banana 模型可讓你混合最多 14 張參考圖像。這 14 張圖像可包括下列內容：

| Gemini Nano Banana 3、Gemini Nano Banana 2.1 與 Gemini 3.1 Flash Image | Gemini 3 Pro Image |
| :--- | :--- |
| 最多 10 張高擬真物件圖像，納入最終圖像 | 最多 6 張高擬真物件圖像，納入最終圖像 |
| 最多 4 張角色圖像，以維持角色一致性 | 最多 5 張角色圖像，以維持角色一致性 |
| 不適用 | 最多 3 張圖像，作為風格參考 |


=== "Python"

      ```python
      from google import genai
      from google.genai import types
      from PIL import Image
      import base64

      prompt = "An office group photo of these people, they are making funny faces."

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {
                  "type": "text",
                  "text": prompt,
              },
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              },
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              },
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              },
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              },
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              },
          ],
          response_format={
              "type": "image",
              "aspect_ratio": "5:4",
              "image_size": "2K"
          },
      )

      with open("office.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
      const ai = new GoogleGenAI({});

      const interaction = await ai.interactions.create({
        model: "gemini-nano-banana-3",
        input: [
          {
            type: "text",
            text: "An office group photo of these people, they are making funny faces.",
          },
          { type: "image", mime_type: "image/jpeg", data: base64ImageFile1 },
          { type: "image", mime_type: "image/jpeg", data: base64ImageFile2 },
          { type: "image", mime_type: "image/jpeg", data: base64ImageFile3 },
          { type: "image", mime_type: "image/jpeg", data: base64ImageFile4 },
          { type: "image", mime_type: "image/jpeg", data: base64ImageFile5 },
        ],
        response_format: {
          type: "image",
          aspect_ratio: "5:4",
          image_size: "2K",
        },
      });

      if (interaction.output_image && interaction.output_image.data) {
        const buffer = Buffer.from(interaction.output_image.data, 'base64');
        fs.writeFileSync('office.png', buffer);
      }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageContentMimeType;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatImageSize;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      String prompt = "An office group photo of these people, they are making funny faces.";

      byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/person.png"));
      String base64Image = Base64.getEncoder().encodeToString(imageBytes);

      Content textContent = TextContent.builder().text(prompt).build();
      Content imageContent =
          ImageContent.builder()
              .data(base64Image)
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();

      List<Content> contents =
          Arrays.asList(
              textContent,
              imageContent,
              imageContent,
              imageContent,
              imageContent,
              imageContent);

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              ResponseFormat.of(
                  ImageResponseFormat.builder()
                      .aspectRatio(ImageResponseFormatAspectRatio.of("5:4"))
                      .imageSize(ImageResponseFormatImageSize.TWO_K)
                      .build()));

      Client client = new Client();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .responseFormat(format)
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.outputImage().isPresent()
          && interaction.outputImage().get().data().isPresent()) {
        byte[] outBytes =
            Base64.getDecoder().decode(interaction.outputImage().get().data().get());
        Files.write(Paths.get("office.png"), outBytes);
      }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          prompt := "An office group photo of these people, they are making funny faces."

          imageBytes, err := os.ReadFile("/path/to/person.png")
          if err != nil {
              log.Fatal(err)
          }
          base64Image := base64.StdEncoding.EncodeToString(imageBytes)

          textContent := interactions.NewContent(interactions.TextContent{
              Text: prompt,
          })
          imageContent := interactions.NewContent(interactions.ImageContent{
              Data:     genai.Ptr(base64Image),
              MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
          })

          contents := []interactions.Content{
              textContent,
              imageContent,
              imageContent,
              imageContent,
              imageContent,
              imageContent,
          }

          format := interactions.NewCreateModelInteractionResponseFormat(
              interactions.NewResponseFormat(interactions.ImageResponseFormat{
                  AspectRatio: interactions.ImageResponseFormatAspectRatio("5:4").ToPointer(),
                  ImageSize:   interactions.ImageResponseFormatImageSizeTwoK.ToPointer(),
              }),
          )

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:          interactions.Model("gemini-nano-banana-3"),
                  Input:          interactions.NewInteractionsInput(contents),
                  ResponseFormat: genai.Ptr(format),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
              outBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
              if err != nil {
                  log.Fatal(err)
              }
              if err := os.WriteFile("office.png", outBytes, 0644); err != nil {
                  log.Fatal(err)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var prompt = "An office group photo of these people, they are making funny faces.";
      var imageBytes = await File.ReadAllBytesAsync("/path/to/person.png");
      var base64Image = Convert.ToBase64String(imageBytes);

      var textContent = Content.CreateText(new TextContent { Text = prompt });
      var imageContent = Content.CreateImage(new ImageContent
      {
          Data = base64Image,
          MimeType = ImageContentMimeType.ImagePng,
      });

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              textContent,
              imageContent,
              imageContent,
              imageContent,
              imageContent,
              imageContent,
          }),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  AspectRatio = ImageResponseFormatAspectRatio.Of("5:4"),
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("office.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
      "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -H "Api-Revision: 2026-05-20" \
        -d "{
          \"model\": \"gemini-nano-banana-3\",
          \"input\": [
            {\"type\": \"text\", \"text\": \"An office group photo of these people, they are making funny faces.\"},
            {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_1]\"},
            {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_2]\"},
            {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_3]\"},
            {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_4]\"},
            {\"type\": \"image\", \"mime_type\": \"image/png\", \"data\": \"[BASE64_DATA_IMG_5]\"}
          ],
          \"response_format\": {
            \"type\": \"image\",
            \"aspect_ratio\": \"5:4\",
            \"image_size\": \"2K\"
          }
        }"
      ```

=== "CLI"

      ```bash
      # The CLI caps inline -i inputs at ~14 MB combined raw data per request (20 MB body with base64). Use gemini-api files upload --wait for larger files.
      gemini-api image "An office group photo of these people, they are making funny faces." \
        -i person1.png -i person2.png -i person3.png -i person4.png -i person5.png \
        --aspect-ratio 5:4 \
        --image-size 2K \
        --output-mime-type image/png \
        --out office.png
      ```


![AI 生成的辦公室團體照](https://www.gstatic.com/cloud-cms/e4b16a85c6cedde829bc7532c456fe5a.jpeg)

### 使用 Google 搜尋接地 {#use-with-grounding}

使用 [Google 搜尋工具](/docs/google-search/)，根據即時資訊（例如天氣預報、股價圖表或近期事件）生成圖像。

請注意，將 Google 搜尋接地與圖像生成搭配使用時，以圖像為基礎的搜尋結果不會傳遞給生成模型，也會從回應中排除（請見[使用 Google 圖片搜尋接地](/docs/image-generation/#image-search)）。


!!! note " "

      `gemini-3.1-flash-lite-image` 模型不支援 Google 搜尋接地。


=== "Python"

      ```python
      from google import genai
      from google.genai import types
      import base64
      prompt = "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day"

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=prompt,
          tools=[{"type": "google_search"}],
          response_format={
              "type": "image",
              "mime_type": "image/jpeg",
              "aspect_ratio": "16:9"
          },
      )

      with open("weather.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day",
          tools: [{"type": "google_search"}],
          response_format: {
            type: "image",
            mime_type: "image/jpeg",
            aspect_ratio: "16:9",
            image_size: "2K"
          },
        });

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, 'base64');
          fs.writeFileSync('weather.png', buffer);
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.GoogleSearch;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;

      String prompt =
          "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day";

      Client client = new Client();

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              ResponseFormat.of(
                  ImageResponseFormat.builder()
                      .mimeType(ImageResponseFormatMimeType.IMAGE_JPEG)
                      .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                      .build()));

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.of(prompt))
              .tools(Arrays.asList(new GoogleSearch()))
              .responseFormat(format)
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.outputImage().isPresent()
          && interaction.outputImage().get().data().isPresent()) {
        byte[] imageBytes =
            Base64.getDecoder().decode(interaction.outputImage().get().data().get());
        Files.write(Paths.get("weather.png"), imageBytes);
      }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          prompt := "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day"

          format := interactions.NewCreateModelInteractionResponseFormat(
              interactions.NewResponseFormat(interactions.ImageResponseFormat{
                  MimeType:    interactions.ImageResponseFormatMimeTypeImageJpeg.ToPointer(),
                  AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
              }),
          )

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput(prompt),
                  Tools: []interactions.Tool{
                      interactions.NewTool(interactions.GoogleSearch{}),
                  },
                  ResponseFormat: genai.Ptr(format),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
              imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
              if err != nil {
                  log.Fatal(err)
              }
              if err := os.WriteFile("weather.png", imageBytes, 0644); err != nil {
                  log.Fatal(err)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var prompt =
          "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(prompt),
          Tools = new List<Tool> { Tool.CreateGoogleSearch(new GoogleSearch()) },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  MimeType = ImageResponseFormatMimeType.ImageJpeg,
                  AspectRatio = ImageResponseFormatAspectRatio.Of("16:9"),
              })),
      });

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("weather.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": [
            {"type": "text", "text": "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day"}
          ],
          "tools": [{"type": "google_search"}],
          "response_format": {
            "type": "image",
            "mime_type": "image/jpeg",
            "aspect_ratio": "16:9"
          }
        }'
      ```

=== "CLI"

      ```bash
      # Add -o json to include citations and text when returned. Pass --raw-response -o json instead of --out to inspect search_suggestions.
      gemini-api image "Visualize the current weather forecast for the next 5 days in San Francisco as a clean, modern weather chart. Add a visual on what I should wear each day" \
        --search web \
        --output-mime-type image/jpeg \
        --aspect-ratio 16:9 \
        --out weather.jpg
      ```


![AI 生成的舊金山五日天氣圖表](https://www.gstatic.com/cloud-cms/3444f386f283ac68b9d97cfe37c2f588.png)

回應中包含 `google_search_call` 與 `google_search_result` 步驟，以及文字步驟上的行內 `url_citation` 註記：

- **`google_search_result`**：包含 `search_suggestions`，這是一段 HTML 程式碼片段，用於在你的 UI 中算繪搜尋建議。

- **`url_citation` 註記**：文字步驟上的行內引用，將回應的各個部分連結至其網路來源。


### 使用 Google 搜尋進行圖像接地（Nano Banana 3、Nano Banana 2.1 與 3.1 Flash）{#image-search}


!!! note " "

      這項功能適用於 Gemini Nano Banana 3、Gemini Nano Banana 2.1 與 Gemini 3.1 Flash Image 模型。


使用 Google 圖片搜尋接地，可讓模型將透過 Google 圖片搜尋擷取的網路圖像作為圖像生成的視覺上下文。圖片搜尋是既有的 Google 搜尋接地工具中的一種新搜尋類型，與標準的[網路搜尋](/docs/image-generation/#use-with-grounding)並行運作。

如要啟用圖片搜尋，請在 API 請求中設定 `google_search` 工具，並將 `image_search` 指定於 `search_types` 陣列中。圖片搜尋可單獨使用，也可與網路搜尋搭配使用。


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="A detailed painting of a Timareta butterfly resting on a flower",
          tools=[{
            "type": "google_search",
            "search_types": ["web_search", "image_search"]
          }]
      )
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "A detailed painting of a Timareta butterfly resting on a flower",
          tools: [{
            "type": "google_search",
            "search_types": ["web_search", "image_search"]
          }]
        });
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.GoogleSearch;
      import com.google.genai.gaos.models.interactions.GoogleSearchSearchType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.util.Arrays;

      Client client = new Client();

      GoogleSearch searchTool =
          GoogleSearch.builder()
              .searchTypes(
                  Arrays.asList(
                      GoogleSearchSearchType.WEB_SEARCH, GoogleSearchSearchType.IMAGE_SEARCH))
              .build();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "A detailed painting of a Timareta butterfly resting on a flower"))
              .tools(Arrays.asList(searchTool))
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          searchTool := interactions.GoogleSearch{
              SearchTypes: []interactions.GoogleSearchSearchType{
                  interactions.GoogleSearchSearchTypeWebSearch,
                  interactions.GoogleSearchSearchTypeImageSearch,
              },
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput("A detailed painting of a Timareta butterfly resting on a flower"),
                  Tools: []interactions.Tool{
                      interactions.NewTool(searchTool),
                  },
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

      var client = new Client();

      var searchTool = new GoogleSearch
      {
          SearchTypes = new List<GoogleSearchSearchType>
          {
              GoogleSearchSearchType.WebSearch,
              GoogleSearchSearchType.ImageSearch,
          },
      };

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "A detailed painting of a Timareta butterfly resting on a flower"),
          Tools = new List<Tool> { Tool.CreateGoogleSearch(searchTool) },
      });
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "A detailed painting of a Timareta butterfly resting on a flower",
          "tools": [{"type": "google_search", "search_types": ["web_search", "image_search"]}]
        }'
      ```


**顯示要求**

將圖片搜尋用於 Google 搜尋接地時，你必須顯示 `search_suggestions`（來自 `google_search_result` 步驟）。完整的使用要求詳見[服務條款](/docs/terms/#grounding-with-google-search)。

**回應**

對於使用圖片搜尋的接地回應，API 會在回應步驟中傳回行內引用與出處中繼資料：

* **`url_citation` 註記**：`model_output` 內文字內容區塊上的行內引用，將生成的內容連結至其來源。

* **`google_search_result`**：包含 `search_suggestions`，這是一段 HTML 程式碼片段，用於在你的 UI 中算繪搜尋建議。


### 影片轉圖像生成（Nano Banana 3、Nano Banana 2.1、3.1 Flash 與 3.1 Flash Lite）{#video-to-image}


!!! note " "

      這項功能適用於 Gemini Nano Banana 3、Gemini Nano Banana 2.1、Gemini 3.1 Flash Image 與 Gemini 3.1 Flash Lite Image 模型。


影片轉圖像生成可讓你以影片的上下文作為多模態參考，生成新的圖像。這適用於製作高品質的影片縮圖、電影海報、摘要資訊圖表，或受影片場景啟發的新作品。

生成過程中，模型會在上下文中分析影片畫面，擷取視覺主題與關鍵事件，再結合你的文字提示詞合成輸出圖像。

你可以在 API 請求中直接傳入公開的 [YouTube 網址](/docs/video-understanding/#youtube)，或使用 [Files API](/docs/files/) 上傳本機影片檔案。


=== "Python"

      ```python
      from google import genai
      from google.genai import types
      import base64

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {
                  "type": "video",
                  "uri": "https://www.youtube.com/watch?v=UTdfxFyOQTI",
                  "mime_type": "video/mp4"
              },
              {"type": "text", "text": "Generate a poster image that captures the key themes of this video."}
          ],
          response_format={"type": "image", "aspect_ratio": "16:9"}
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("video_poster.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
                      print("Image saved as video_poster.png")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            {
              type: "video",
              uri: "https://www.youtube.com/watch?v=UTdfxFyOQTI",
              mime_type: "video/mp4"
            },
            { type: "text", text: "Generate a poster image that captures the key themes of this video." }
          ],
          response_format: {
            type: "image",
            aspect_ratio: "16:9"
          }
        });

        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("video_poster.png", buffer);
              }
                console.log("Image saved as video_poster.png");
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.interactions.VideoContent;
      import com.google.genai.gaos.models.interactions.VideoContentMimeType;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      Client client = new Client();

      Content videoContent =
          VideoContent.builder()
              .uri("https://www.youtube.com/watch?v=UTdfxFyOQTI")
              .mimeType(VideoContentMimeType.VIDEO_MP4)
              .build();
      Content textContent =
          TextContent.builder()
              .text("Generate a poster image that captures the key themes of this video.")
              .build();

      List<Content> contents = Arrays.asList(videoContent, textContent);

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              ResponseFormat.of(
                  ImageResponseFormat.builder()
                      .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                      .build()));

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .responseFormat(format)
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content block : outputStep.content().get()) {
                if (block instanceof TextContent) {
                  System.out.println(((TextContent) block).text().orElse(""));
                } else if (block instanceof ImageContent) {
                  ImageContent img = (ImageContent) block;
                  if (img.data().isPresent()) {
                    byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("video_poster.png"), imgBytes);
                    System.out.println("Image saved as video_poster.png");
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          contents := []interactions.Content{
              interactions.NewContent(interactions.VideoContent{
                  URI:      genai.Ptr("https://www.youtube.com/watch?v=UTdfxFyOQTI"),
                  MimeType: interactions.VideoContentMimeTypeVideoMp4.ToPointer(),
              }),
              interactions.NewContent(interactions.TextContent{
                  Text: "Generate a poster image that captures the key themes of this video.",
              }),
          }

          format := interactions.NewCreateModelInteractionResponseFormat(
              interactions.NewResponseFormat(interactions.ImageResponseFormat{
                  AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
              }),
          )

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:          interactions.Model("gemini-nano-banana-3"),
                  Input:          interactions.NewInteractionsInput(contents),
                  ResponseFormat: genai.Ptr(format),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, block := range step.ModelOutputStep.Content {
                      if block.TextContent != nil {
                          fmt.Println(block.TextContent.Text)
                      } else if block.ImageContent != nil && block.ImageContent.Data != nil {
                          imgBytes, err := base64.StdEncoding.DecodeString(*block.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("video_poster.png", imgBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                          fmt.Println("Image saved as video_poster.png")
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateVideo(new VideoContent
              {
                  Uri = "https://www.youtube.com/watch?v=UTdfxFyOQTI",
                  MimeType = VideoContentMimeType.VideoMp4,
              }),
              Content.CreateText(new TextContent
              {
                  Text = "Generate a poster image that captures the key themes of this video.",
              }),
          }),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  AspectRatio = ImageResponseFormatAspectRatio.Of("16:9"),
              })),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var block in step.ModelOutputStep.Content)
              {
                  if (block.TextContent != null)
                  {
                      Console.WriteLine(block.TextContent.Text);
                  }
                  else if (block.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "video_poster.png",
                          Convert.FromBase64String(block.ImageContent.Data));
                      Console.WriteLine("Image saved as video_poster.png");
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": [
            {
              "type": "video",
              "uri": "https://www.youtube.com/watch?v=UTdfxFyOQTI",
              "mime_type": "video/mp4"
            },
            {
              "type": "text",
              "text": "Generate a poster image that captures the key themes of this video."
            }
          ],
          "response_format": {
            "type": "image",
            "aspect_ratio": "16:9"
          }
        }'
      ```

=== "CLI"

      ```bash
      gemini-api image "Generate a poster image that captures the key themes of this video." \
        -i "https://www.youtube.com/watch?v=UTdfxFyOQTI" \
        --aspect-ratio 16:9 \
        --output-mime-type image/png \
        --out video_poster.png
      ```


![AI 根據 YouTube 影片生成的資訊圖表](https://www.gstatic.com/cloud-cms/f0d79a97f2742cf79b96cc961e8625bb.jpg)

### 生成最高 8K 解析度的圖像 {#generate-4k-images}

Nano Banana 圖像模型預設生成 1K 圖像，並支援 2K 與 4K 輸出。Gemini Nano Banana 3（`gemini-nano-banana-3`）另外支援 8K 輸出，Gemini 3.1 Flash Image 則支援 512px（0.5K）輸出（Gemini Nano Banana 3 與 Gemini Nano Banana 2.1 不支援）。如要選擇解析度，請在 `response_format` 中設定 `image_size`。

請使用大寫的 `K`（`1K`、`2K`、`4K` 或 `8K`）。小寫值（例如 `1k`）會遭到拒絕。使用 `"8K"` 的請求需要 `v1beta` API 版本（Python 中為 `http_options={"api_version": "v1beta"}`，JavaScript 中為 `{ httpOptions: { apiVersion: "v1beta" } }`）。由於 `8K` 輸出的酬載較大，且需要額外的升採樣時間，請將用戶端逾時設定為 300 秒或以上。


=== "Python"

      ```python
      from google import genai
      from google.genai import types
      import base64

      prompt = "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English."

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=prompt,
          response_format={
              "type": "image",
              "mime_type": "image/jpeg",
              "aspect_ratio": "1:1",
              "image_size": "1K"
          },
      )

      print(interaction.output_text)

      with open("butterfly.png", "wb") as f:
          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English.",
          response_format: {
            type: "image",
            mime_type: "image/jpeg",
            aspect_ratio: "1:1",
            image_size: "1K",
          },
        });

        console.log(interaction.output_text);

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, 'base64');
          fs.writeFileSync('butterfly.png', buffer);
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatImageSize;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Base64;

      String prompt =
          "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English.";

      Client client = new Client();

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              ResponseFormat.of(
                  ImageResponseFormat.builder()
                      .mimeType(ImageResponseFormatMimeType.IMAGE_JPEG)
                      .aspectRatio(ImageResponseFormatAspectRatio.of("1:1"))
                      .imageSize(ImageResponseFormatImageSize.ONE_K)
                      .build()));

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.of(prompt))
              .responseFormat(format)
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      System.out.println(interaction.outputText().orElse(""));

      if (interaction.outputImage().isPresent()
          && interaction.outputImage().get().data().isPresent()) {
        byte[] imageBytes =
            Base64.getDecoder().decode(interaction.outputImage().get().data().get());
        Files.write(Paths.get("butterfly.png"), imageBytes);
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          prompt := "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English."

          format := interactions.NewCreateModelInteractionResponseFormat(
              interactions.NewResponseFormat(interactions.ImageResponseFormat{
                  MimeType:    interactions.ImageResponseFormatMimeTypeImageJpeg.ToPointer(),
                  AspectRatio: interactions.ImageResponseFormatAspectRatio("1:1").ToPointer(),
                  ImageSize:   interactions.ImageResponseFormatImageSizeOneK.ToPointer(),
              }),
          )

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:          interactions.Model("gemini-nano-banana-3"),
                  Input:          interactions.NewInteractionsInput(prompt),
                  ResponseFormat: genai.Ptr(format),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction.OutputText != nil {
              fmt.Println(*res.Interaction.OutputText)
          }

          if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
              imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
              if err != nil {
                  log.Fatal(err)
              }
              if err := os.WriteFile("butterfly.png", imageBytes, 0644); err != nil {
                  log.Fatal(err)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var prompt =
          "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(prompt),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  MimeType = ImageResponseFormatMimeType.ImageJpeg,
                  AspectRatio = ImageResponseFormatAspectRatio.Of("1:1"),
                  ImageSize = ImageResponseFormatImageSize.OneK,
              })),
      });

      Console.WriteLine(response.Interaction?.OutputText);

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("butterfly.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English.",
          "response_format": {
            "type": "image",
            "mime_type": "image/jpeg",
            "aspect_ratio": "1:1",
            "image_size": "1K"
          }
        }'
      ```

=== "CLI"

      ```bash
      gemini-api image "Da Vinci style anatomical sketch of a dissected Monarch butterfly. Detailed drawings of the head, wings, and legs on textured parchment with notes in English." \
        --output-mime-type image/jpeg \
        --aspect-ratio 1:1 \
        --image-size 1K \
        --out butterfly.jpg
      ```


以下是用這個提示詞生成的範例圖像：

![AI 生成的達文西風格帝王蝶解剖素描](https://www.gstatic.com/cloud-cms/c111455910e372aa2c46d7cb7b0c5d85.png)

### 思考流程 {#thinking-process}

Gemini 3 圖像模型是思考模型，會針對複雜的提示詞運用推理流程（「Thinking」）。這項功能預設啟用，且無法在 API 中停用。如需進一步瞭解思考流程，請參閱 [Gemini Thinking](/docs/thinking/) 指南。

模型最多會生成兩張中間圖像，用來測試構圖與邏輯。Thinking 中的最後一張圖像同時也是最終算繪的圖像。

你可以查看導出最終圖像的思考內容。


=== "Python"

      ```python
      for step in interaction.steps:
          if step.type == "thought":
              for content_block in step.summary:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      image = Image.open(io.BytesIO(base64.b64decode(content_block.data)))
                      image.show()
      ```

=== "JavaScript"

      ```javascript
      for (const step of interaction.steps) {
        if (step.type === "thought") {
          for (const contentBlock of step.summary) {
            if (contentBlock.type === "text") {
              console.log(contentBlock.text);
            } else if (contentBlock.type === "image") {
              if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("thought_image.png", buffer);
              }
            }
          }
        }
      }
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.interactions.ThoughtStep;
      import com.google.genai.gaos.models.interactions.ThoughtSummaryContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "A futuristic city built inside a giant glass bottle floating in space"))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ThoughtStep) {
            ThoughtStep thoughtStep = (ThoughtStep) step;
            if (thoughtStep.summary().isPresent()) {
              for (ThoughtSummaryContent contentBlock : thoughtStep.summary().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("thought_image.png"), imgBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput("A futuristic city built inside a giant glass bottle floating in space"),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ThoughtStep != nil {
                  for _, contentBlock := range step.ThoughtStep.Summary {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("thought_image.png", imgBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "A futuristic city built inside a giant glass bottle floating in space"),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.Thought) && step.ThoughtStep?.Summary != null)
          {
              foreach (var contentBlock in step.ThoughtStep.Summary)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "thought_image.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```



#### 交錯的文字與圖像 {#interleaved-output}

標準的圖像生成模型只會輸出圖像，但某些進階的 Gemini 3 模型（例如 `gemini-3-pro-image`）能在同一個回應中生成交錯的內容，例如同時包含文字區塊與插圖的故事或教學指南。

由於輸出內容複雜且交錯，`.output_image` 或 `.output_text` 等便利屬性無法擷取完整的序列。如要存取並儲存交錯內容，你必須手動逐一走訪 `steps`：


=== "Python"

      ```python
      interaction = client.interactions.create(
          model="gemini-3-pro-image",
          input="Write the story of the lifecycle of a monarch butterfly, interleave illustrations",
      )

      image_counter = 1
      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      filename = f"butterfly_lifecycle_{image_counter}.png"
                      with open(filename, "wb") as f:
                          f.write(base64.b64decode(content_block.data))
                      print(f"\n[Saved illustration: {filename}]\n")
                      image_counter += 1
      ```

=== "JavaScript"

      ```javascript
      const interaction = await ai.interactions.create({
          model: "gemini-3-pro-image",
          input: "Write the story of the lifecycle of a monarch butterfly, interleave illustrations",
      });

      let imageCounter = 1;
      for (const step of interaction.steps) {
        if (step.type === "model_output") {
          for (const contentBlock of step.content || []) {
            if (contentBlock.type === "text") {
              console.log(contentBlock.text);
            } else if (contentBlock.type === "image") {
              const buffer = Buffer.from(contentBlock.data, "base64");
              const filename = `butterfly_lifecycle_${imageCounter}.png`;
              fs.writeFileSync(filename, buffer);
              console.log(`\n[Saved illustration: ${filename}]\n`);
              imageCounter++;
            }
          }
        }
      }
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-3-pro-image"))
              .input(
                  InteractionsInput.of(
                      "Write the story of the lifecycle of a monarch butterfly, interleave illustrations"))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      int imageCounter = 1;
      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    String filename = String.format("butterfly_lifecycle_%d.png", imageCounter);
                    byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get(filename), imgBytes);
                    System.out.printf("%n[Saved illustration: %s]%n", filename);
                    imageCounter++;
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-3-pro-image"),
                  Input: interactions.NewInteractionsInput("Write the story of the lifecycle of a monarch butterfly, interleave illustrations"),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          imageCounter := 1
          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          filename := fmt.Sprintf("butterfly_lifecycle_%d.png", imageCounter)
                          imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile(filename, imgBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                          fmt.Printf("\n[Saved illustration: %s]\n", filename)
                          imageCounter++
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-3-pro-image",
          Input = InteractionsInput.CreateStr(
              "Write the story of the lifecycle of a monarch butterfly, interleave illustrations"),
      });

      int imageCounter = 1;
      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      var filename = $"butterfly_lifecycle_{imageCounter}.png";
                      await File.WriteAllBytesAsync(
                          filename,
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                      Console.WriteLine($"\n[Saved illustration: {filename}]\n");
                      imageCounter++;
                  }
              }
          }
      }
      ```



#### 控制思考等級 {#thinking-levels}

使用 Gemini Nano Banana 3、Gemini Nano Banana 2.1、Gemini 3.1 Flash Image 與 Gemini 3.1 Flash Lite Image 時，你可以控制模型使用的思考量，在品質與延遲之間取得平衡：

| 模型 | 支援的思考等級 | 預設值 |
| :--- | :--- | :--- |
| **Gemini Nano Banana 3** | `minimal`、`medium`、`high` | `medium` |
| **Gemini Nano Banana 2.1** | `minimal`、`medium`、`high` | `medium` |
| **Gemini 3.1 Flash Image** | `minimal`、`high` | `minimal` |
| **Gemini 3.1 Flash Lite Image** | `minimal`、`high` | `minimal` |

較低的等級（`minimal` 與 `medium`）可降低延遲。較高的等級（`high`）有助於處理密集版面、多物件分割與複雜的圖層拆分。


=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64
      import io

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="A futuristic city built inside a giant glass bottle floating in space",
          generation_config={"thinking_level": "high"},
      )

      print(interaction.output_text)

      image = Image.open(io.BytesIO(base64.b64decode(interaction.output_image.data)))

      image.show()
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "A futuristic city built inside a giant glass bottle floating in space",
          generation_config: { thinking_level: "high" },
        });

        console.log(interaction.output_text);

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, 'base64');
          fs.writeFileSync('image.png', buffer);
        }
      }
      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.GenerationConfig;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ThinkingLevel;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "A futuristic city built inside a giant glass bottle floating in space"))
              .generationConfig(GenerationConfig.builder().thinkingLevel(ThinkingLevel.HIGH).build())
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      System.out.println(interaction.outputText().orElse(""));

      if (interaction.outputImage().isPresent()
          && interaction.outputImage().get().data().isPresent()) {
        byte[] imageBytes =
            Base64.getDecoder().decode(interaction.outputImage().get().data().get());
        Files.write(Paths.get("futuristic_city.png"), imageBytes);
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput("A futuristic city built inside a giant glass bottle floating in space"),
                  GenerationConfig: &interactions.GenerationConfig{
                      ThinkingLevel: interactions.ThinkingLevelHigh.ToPointer(),
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction.OutputText != nil {
              fmt.Println(*res.Interaction.OutputText)
          }

          if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
              imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
              if err != nil {
                  log.Fatal(err)
              }
              if err := os.WriteFile("futuristic_city.png", imageBytes, 0644); err != nil {
                  log.Fatal(err)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "A futuristic city built inside a giant glass bottle floating in space"),
          GenerationConfig = new GenerationConfig { ThinkingLevel = ThinkingLevel.High },
      });

      Console.WriteLine(response.Interaction?.OutputText);

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("futuristic_city.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "A futuristic city built inside a giant glass bottle floating in space",
          "generation_config": {
            "thinking_level": "high"
          }
        }'
      ```

=== "CLI"

      ```bash
      gemini-api image "A futuristic city built inside a giant glass bottle floating in space" \
        --thinking-level high \
        --output-mime-type image/png \
        --out bottle_city.png
      ```


請注意，思考模型的思考 token 預設會計費，因為無論你是否查看[思考流程](/docs/image-generation/#thinking-process)，該流程預設都會進行。


!!! note " "

      Nano Banana 圖像生成模型不支援 `generation_config.max_output_tokens`，因此請勿在圖像生成請求中設定此參數。此參數不會限制圖像 token 或計費輸出，設定它可能導致請求不完整或失敗。請使用 `generation_config.thinking_level` 與 `response_format.image_size` 來控制推理深度、延遲與輸出 token。


## 其他圖像生成模式 {#other-modes}

雖然大多數用途都建議使用 Nano Banana 圖像生成模型，你也可以探索專用的圖像生成模型：

* **Imagen**：Google 的舊版文字轉圖像模型（已關閉）。

* **[Veo](/docs/video/)**：Google 的影片生成模型。


## 批次生成圖像 {#batch-api}

本頁所述的所有圖像生成功能，也能使用 [Batch API](/docs/batch-api/) 以批次工作的方式執行。

## 提示詞指南與策略 {#prompt-guide}

本節提供常見圖像生成與編輯工作流程的提示詞範例與範本。每個範例都包含一個可重複使用的範本，以及一個 Interactions API 的範例提示詞。

### 生成圖像的提示詞 {#image-generation-prompts}

下列範例示範如何使用文字提示詞生成各種類型的圖像。

#### 1. 擬真場景 {#1-photorealistic-scenes}

以豐富的細節描述場景。你描述得越具體，對結果的掌控就越強。


=== "範本"

      ```none
      A photorealistic [type of shot] of a [subject description] in a [setting
      description]. [Description of the light]. Shot from a [camera angle]
      with a [lens type].
      ```

=== "提示詞"

      ```none
      A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9.
      ```

=== "Python"

      ```python
      from google import genai
      from google.genai import types
      import base64

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9.",
          response_format=[
              {
                  "type": "image",
                  "mime_type": "image/jpeg",
                  "aspect_ratio": "16:9",
              }
          ],
      )

      print(interaction.output_text)

      with open("coral_reef.png", "wb") as f:

          f.write(base64.b64decode(interaction.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9.",
          response_format: [
            {
              type: "image",
              mime_type: "image/jpeg",
              aspect_ratio: "16:9",
            }
          ],
        });
        console.log(interaction.output_text);

        if (interaction.output_image && interaction.output_image.data) {
          const buffer = Buffer.from(interaction.output_image.data, 'base64');
          fs.writeFileSync('coral_reef.png', buffer);
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              Arrays.asList(
                  ResponseFormat.of(
                      ImageResponseFormat.builder()
                          .mimeType(ImageResponseFormatMimeType.IMAGE_JPEG)
                          .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                          .build())));

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9."))
              .responseFormat(format)
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      System.out.println(interaction.outputText().orElse(""));

      if (interaction.outputImage().isPresent()
          && interaction.outputImage().get().data().isPresent()) {
        byte[] imageBytes =
            Base64.getDecoder().decode(interaction.outputImage().get().data().get());
        Files.write(Paths.get("coral_reef.png"), imageBytes);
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          format := interactions.NewCreateModelInteractionResponseFormat([]interactions.ResponseFormat{
              interactions.NewResponseFormat(interactions.ImageResponseFormat{
                  MimeType:    interactions.ImageResponseFormatMimeTypeImageJpeg.ToPointer(),
                  AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
              }),
          })

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:          interactions.Model("gemini-nano-banana-3"),
                  Input:          interactions.NewInteractionsInput("A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9."),
                  ResponseFormat: genai.Ptr(format),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction.OutputText != nil {
              fmt.Println(*res.Interaction.OutputText)
          }

          if res.Interaction.OutputImage != nil && res.Interaction.OutputImage.Data != nil {
              imageBytes, err := base64.StdEncoding.DecodeString(*res.Interaction.OutputImage.Data)
              if err != nil {
                  log.Fatal(err)
              }
              if err := os.WriteFile("coral_reef.png", imageBytes, 0644); err != nil {
                  log.Fatal(err)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9."),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateArrayOfResponseFormat(
              new List<ResponseFormat>
              {
                  ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
                  {
                      MimeType = ImageResponseFormatMimeType.ImageJpeg,
                      AspectRatio = ImageResponseFormatAspectRatio.Of("16:9"),
                  }),
              }),
      });

      Console.WriteLine(response.Interaction?.OutputText);

      var data = response.Interaction?.OutputImage?.Data;
      if (data != null)
      {
          await File.WriteAllBytesAsync("coral_reef.png", Convert.FromBase64String(data));
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "A photorealistic wide-angle shot of a vibrant coral reef teeming with tropical fish. Crystal-clear turquoise water with sunbeams filtering down from the surface, illuminating a sea turtle gliding gracefully over the coral. Shot from a low perspective with a wide-angle lens. Aspect ratio 16:9.",
          "response_format": {
            "type": "image",
            "mime_type": "image/jpeg",
            "aspect_ratio": "16:9"
          }
        }'
      ```


#### 2. 風格化插圖與貼圖 {#2-stylized-illustrations-stickers}

描述藝術風格、主體與媒材。具體說明視覺細節（粗線條、色彩等），才能得到一致的結果。如要生成透明背景而非白色背景的貼圖，請在 `gemini-nano-banana-3` 上將 `response_format.background` 設定為 `"transparent"`（請參閱[原生 alpha 透明度](/docs/image-generation/#native-alpha-transparency)）。


=== "範本"

      ```none
      A [style] of a [subject, with details about accessories or actions]
      doing [activity]. The design features [visual qualities, e.g., bold outlines,
      cel-shading, etc.] and [color/background preference].
      ```

=== "提示詞"

      ```none
      A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white.
      ```

=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white.",
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("red_panda_sticker.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white.",
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("red_panda_sticker.png", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white."))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("red_panda_sticker.png"), imgBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput("A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white."),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("red_panda_sticker.png", imgBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white."),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "red_panda_sticker.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It is munching on a green bamboo leaf. The design features bold, clean outlines, simple cel-shading, and a vibrant color palette. The background must be white."
        }'
      ```


![A kawaii-style sticker of a happy red...](https://www.gstatic.com/cloud-cms/239971d11d553532aaf0f70ca49f30ef.png)

#### 3. 圖像中的精確文字 {#3-accurate-text-in-images}

Gemini 擅長算繪文字。請清楚說明文字內容、字體風格（以描述方式呈現）與整體設計。專業素材製作請使用 Gemini 3 Pro Image。


=== "範本"

      ```none
      Create a [image type] for [brand/concept] with the text "[text to render]"
      in a [font style]. The design should be [style description], with a
      [color scheme].
      ```

=== "提示詞"

      ```none
      Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way.
      ```

=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way.",
          response_format={"type": "image", "aspect_ratio": "1:1"},
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("logo_example.jpg", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way.",
          response_format: { type: "image", aspect_ratio: "1:1" },
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("logo_example.jpg", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              ResponseFormat.of(
                  ImageResponseFormat.builder()
                      .aspectRatio(ImageResponseFormatAspectRatio.of("1:1"))
                      .build()));

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way."))
              .responseFormat(format)
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("logo_example.jpg"), imgBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          format := interactions.NewCreateModelInteractionResponseFormat(
              interactions.NewResponseFormat(interactions.ImageResponseFormat{
                  AspectRatio: interactions.ImageResponseFormatAspectRatio("1:1").ToPointer(),
              }),
          )

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:          interactions.Model("gemini-nano-banana-3"),
                  Input:          interactions.NewInteractionsInput("Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way."),
                  ResponseFormat: genai.Ptr(format),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("logo_example.jpg", imgBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way."),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  AspectRatio = ImageResponseFormatAspectRatio.Of("1:1"),
              })),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "logo_example.jpg",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "Create a modern, minimalist logo for a coffee shop called The Daily Grind. The text should be in a clean, bold, sans-serif font. The color scheme is black and white. Put the logo in a circle. Use a coffee bean in a clever way.",
          "response_format": {
            "type": "image",
            "aspect_ratio": "1:1"
          }
        }'
      ```


![Create a modern, minimalist logo for a coffee shop called
'The Daily Grind'...](https://www.gstatic.com/cloud-cms/f501e05c7e3dbb96395eb156fa3faeb4.jpg)

#### 4. 產品模型圖與商業攝影 {#4-product-mockups-commercial-photography}

非常適合為電子商務、廣告或品牌製作乾淨、專業的產品照片。


=== "範本"

      ```none
      A high-resolution, studio-lit product photograph of a [product description]
      on a [background surface/description]. The lighting is a [lighting setup,
      e.g., three-point softbox setup] to [lighting purpose]. The camera angle is
      a [angle type] to showcase [specific feature]. Ultra-realistic, with sharp
      focus on [key detail]. [Aspect ratio].
      ```

=== "提示詞"

      ```none
      A high-resolution, studio-lit product photograph of a minimalist ceramic
      coffee mug in matte black, presented on a polished concrete surface. The
      lighting is a three-point softbox setup designed to create soft, diffused
      highlights and eliminate harsh shadows. The camera angle is a slightly
      elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with
      sharp focus on the steam rising from the coffee. Square image.
      ```

=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image.",
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("product_mockup.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image.",
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("product_mockup.png", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image."))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("product_mockup.png"), imgBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput("A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image."),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("product_mockup.png", imgBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image."),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "product_mockup.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image."
        }'
      ```


![A high-resolution, studio-lit product photograph of a minimalist
ceramic coffee mug...](https://www.gstatic.com/cloud-cms/4c77e8a2b3655d5d94b134b073b976c2.png)

#### 5. 極簡與負空間設計 {#5-minimalist-negative-space-design}

非常適合為網站、簡報或行銷素材製作背景，之後可在其上疊加文字。


=== "範本"

      ```none
      A minimalist composition featuring a single [subject] positioned in the
      [bottom-right/top-left/etc.] of the frame. The background is a vast, empty
      [color] canvas, creating significant negative space. Soft, subtle lighting.
      [Aspect ratio].
      ```

=== "提示詞"

      ```none
      A minimalist composition featuring a single, delicate red maple leaf
      positioned in the bottom-right of the frame. The background is a vast, empty
      off-white canvas, creating significant negative space for text. Soft,
      diffused lighting from the top left. Square image.
      ```

=== "Python"

      ```python
      from google import genai
      import base64

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image.",
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("minimalist_design.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image.",
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("minimalist_design.png", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image."))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("minimalist_design.png"), imgBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput("A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image."),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("minimalist_design.png", imgBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image."),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "minimalist_design.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "A minimalist composition featuring a single, delicate red maple leaf positioned in the bottom-right of the frame. The background is a vast, empty off-white canvas, creating significant negative space for text. Soft, diffused lighting from the top left. Square image."
        }'
      ```


![A minimalist composition featuring a single, delicate red maple leaf...](https://www.gstatic.com/cloud-cms/eabdf57912bb9e3412cb7ae92f1e7ce6.png)

#### 6. 連環圖像（漫畫格／分鏡） {#6-sequential-art-comic-panel-storyboard}

以角色一致性與場景描述為基礎，為視覺說故事建立分格。就文字準確度與說故事能力而言，這類提示詞最適合搭配 Gemini 3 Pro 與 Gemini 3.1 Flash Image。


=== "範本"

      ```none
      Make a 3 panel comic in a [style]. Put the character in a [type of scene].
      ```

=== "提示詞"

      ```none
      Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene.
      ```

=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      with open('/path/to/your/man_in_white_glasses.jpg', 'rb') as f:
          image_bytes = f.read()
      text_input = "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene."

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "text", "text": text_input},
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/jpeg"
              }
          ],
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("comic_panel.jpg", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const imagePath = "/path/to/your/man_in_white_glasses.jpg";
        const imageData = fs.readFileSync(imagePath);
        const base64Image = imageData.toString("base64");

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "text", text: "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene." },
            {
              type: "image",
              mime_type: "image/jpeg",
              data: base64Image
            },
          ],
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("comic_panel.jpg", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageContentMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      Client client = new Client();

      byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/man_in_white_glasses.jpg"));
      String base64Image = Base64.getEncoder().encodeToString(imageBytes);
      String textInput =
          "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene.";

      Content textContent = TextContent.builder().text(textInput).build();
      Content imageContent =
          ImageContent.builder()
              .data(base64Image)
              .mimeType(ImageContentMimeType.IMAGE_JPEG)
              .build();

      List<Content> contents = Arrays.asList(textContent, imageContent);

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] outBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("comic_panel.jpg"), outBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          imageBytes, err := os.ReadFile("/path/to/your/man_in_white_glasses.jpg")
          if err != nil {
              log.Fatal(err)
          }
          base64Image := base64.StdEncoding.EncodeToString(imageBytes)
          textInput := "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene."

          contents := []interactions.Content{
              interactions.NewContent(interactions.TextContent{
                  Text: textInput,
              }),
              interactions.NewContent(interactions.ImageContent{
                  Data:     genai.Ptr(base64Image),
                  MimeType: interactions.ImageContentMimeTypeImageJpeg.ToPointer(),
              }),
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput(contents),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("comic_panel.jpg", outBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var imageBytes = await File.ReadAllBytesAsync("/path/to/your/man_in_white_glasses.jpg");
      var base64Image = Convert.ToBase64String(imageBytes);
      var textInput =
          "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateText(new TextContent { Text = textInput }),
              Content.CreateImage(new ImageContent
              {
                  Data = base64Image,
                  MimeType = ImageContentMimeType.ImageJpeg,
              }),
          }),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "comic_panel.jpg",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": [
            {"type": "text", "text": "Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene."},
            {"type": "image", "data": "[BASE64_IMAGE_DATA]", "mime_type": "image/jpeg"}
          ]
        }'
      ```


| 輸入 | 輸出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/75f6d00e713587601b3fde0d1ce3f39f.jpg) 輸入圖像 | ![](https://www.gstatic.com/cloud-cms/aa62e80cd0c43fa1a4f086d3e4c720fb.jpg) Make a 3 panel comic in a gritty, noir art style... |


#### 7. 使用 Google 搜尋接地 {#grounding-with-search}

使用 Google 搜尋，根據近期或即時資訊生成圖像。這適用於新聞、天氣與其他時效性主題。


=== "提示詞"

      ```none
      Make a simple but stylish graphic of last night's Arsenal game in the Champion's League
      ```

=== "Python"

      ```python
      from google import genai
      from google.genai import types
      import base64

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="Make a simple but stylish graphic of last night's Arsenal game in the Champion's League",
          tools=[{"type": "google_search"}],
          response_format={"type": "image", "aspect_ratio": "16:9"},
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("football-score.jpg", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: "Make a simple but stylish graphic of last night's Arsenal game in the Champion's League",
          tools: [{ type: "google_search" }],
          response_format: { type: "image", aspect_ratio: "16:9", image_size: "2K" },
        });

        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("football-score.jpg", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.GoogleSearch;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;

      Client client = new Client();

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              ResponseFormat.of(
                  ImageResponseFormat.builder()
                      .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                      .build()));

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "Make a simple but stylish graphic of last night's Arsenal game in the Champion's League"))
              .tools(Arrays.asList(new GoogleSearch()))
              .responseFormat(format)
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] imgBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("football-score.jpg"), imgBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          format := interactions.NewCreateModelInteractionResponseFormat(
              interactions.NewResponseFormat(interactions.ImageResponseFormat{
                  AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
              }),
          )

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput("Make a simple but stylish graphic of last night's Arsenal game in the Champion's League"),
                  Tools: []interactions.Tool{
                      interactions.NewTool(interactions.GoogleSearch{}),
                  },
                  ResponseFormat: genai.Ptr(format),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          imgBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("football-score.jpg", imgBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "Make a simple but stylish graphic of last night's Arsenal game in the Champion's League"),
          Tools = new List<Tool> { Tool.CreateGoogleSearch(new GoogleSearch()) },
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  AspectRatio = ImageResponseFormatAspectRatio.Of("16:9"),
              })),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "football-score.jpg",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "Make a simple but stylish graphic of last nights Arsenal game in the Champions League",
          "tools": [{"type": "google_search"}],
          "response_format": {
            "type": "image",
            "aspect_ratio": "16:9"
          }
        }'
      ```


![AI 生成的兵工廠足球比分圖表](https://www.gstatic.com/cloud-cms/ab8ab85b1d93b1802adeb3ea7c3b8bea.jpg)

### 編輯圖像的提示詞 {#image-editing-prompts}

這些範例示範如何連同文字提示詞一起提供圖像，進行編輯、構圖與風格轉換。

#### 1. 新增與移除元素 {#1-adding-and-removing-elements}

提供一張圖像並描述你要的變更。模型會配合原始圖像的風格、光線與透視。


=== "範本"

      ```none
      Using the provided image of [subject], please [add/remove/modify] [element]
      to/from the scene. Ensure the change is [description of how the change should
      integrate].
      ```

=== "提示詞"

      ```none
      "Using the provided image of my cat, please add a small, knitted wizard hat
      on its head. Make it look like it's sitting comfortably and matches the soft
      lighting of the photo."
      ```

=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      with open('/path/to/your/cat_photo.png', 'rb') as f:
          image_bytes = f.read()
      text_input = """Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off."""

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {"type": "text", "text": text_input},
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              }
          ],
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("cat_with_hat.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const imagePath = "/path/to/your/cat_photo.png";
        const imageData = fs.readFileSync(imagePath);
        const base64Image = imageData.toString("base64");

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            { type: "text", text: "Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off." },
            {
              type: "image",
              mime_type: "image/png",
              data: base64Image
            },
          ],
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("cat_with_hat.png", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageContentMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      Client client = new Client();

      byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/cat_photo.png"));
      String base64Image = Base64.getEncoder().encodeToString(imageBytes);
      String textInput =
          "Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off.";

      Content textContent = TextContent.builder().text(textInput).build();
      Content imageContent =
          ImageContent.builder()
              .data(base64Image)
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();

      List<Content> contents = Arrays.asList(textContent, imageContent);

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] outBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("cat_with_hat.png"), outBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          imageBytes, err := os.ReadFile("/path/to/your/cat_photo.png")
          if err != nil {
              log.Fatal(err)
          }
          base64Image := base64.StdEncoding.EncodeToString(imageBytes)
          textInput := "Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off."

          contents := []interactions.Content{
              interactions.NewContent(interactions.TextContent{
                  Text: textInput,
              }),
              interactions.NewContent(interactions.ImageContent{
                  Data:     genai.Ptr(base64Image),
                  MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
              }),
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput(contents),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("cat_with_hat.png", outBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var imageBytes = await File.ReadAllBytesAsync("/path/to/your/cat_photo.png");
      var base64Image = Convert.ToBase64String(imageBytes);
      var textInput =
          "Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateText(new TextContent { Text = textInput }),
              Content.CreateImage(new ImageContent
              {
                  Data = base64Image,
                  MimeType = ImageContentMimeType.ImagePng,
              }),
          }),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "cat_with_hat.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H 'Content-Type: application/json' \
          -d "{
            \"model\": \"gemini-nano-banana-3\",
            \"input\": [
                  {\"type\": \"text\", \"text\": \"Using the provided image of my cat, please add a small, knitted wizard hat on its head. Make it look like it's sitting comfortably and not falling off.\"},
                  {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA]\"}
              ]
          }"
      ```


| 輸入 | 輸出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/4a26c9e6a813d316fcc515db9c6721e8.png) A photorealistic picture of a fluffy ginger cat... | ![](https://www.gstatic.com/cloud-cms/aaf4ca309bb3731c7a607e89dddd8a7a.png) Using the provided image of my cat, please add a small, knitted wizard hat... |


#### 2. 局部重繪（語意遮罩）{#2-inpainting-semantic-masking}

以對話方式定義「遮罩」，只編輯圖像的特定部分，其餘部分保持不動。


=== "範本"

      ```none
      Using the provided image, change only the [specific element] to [new
      element/description]. Keep everything else in the image exactly the same,
      preserving the original style, lighting, and composition.
      ```

=== "提示詞"

      ```none
      "Using the provided image of a living room, change only the blue sofa to be
      a vintage, brown leather chesterfield sofa. Keep the rest of the room,
      including the pillows on the sofa and the lighting, unchanged."
      ```

=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      with open('/path/to/your/living_room.png', 'rb') as f:
          image_bytes = f.read()
      text_input = """Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged."""

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              },
              {"type": "text", "text": text_input}
          ],
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("living_room_edited.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const imagePath = "/path/to/your/living_room.png";
        const imageData = fs.readFileSync(imagePath);
        const base64Image = imageData.toString("base64");

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            {
              type: "image",
              mime_type: "image/png",
              data: base64Image
            },
            { type: "text", text: "Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged." },
          ],
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("living_room_edited.png", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageContentMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      Client client = new Client();

      byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/living_room.png"));
      String base64Image = Base64.getEncoder().encodeToString(imageBytes);
      String textInput =
          "Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged.";

      Content imageContent =
          ImageContent.builder()
              .data(base64Image)
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();
      Content textContent = TextContent.builder().text(textInput).build();

      List<Content> contents = Arrays.asList(imageContent, textContent);

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] outBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("living_room_edited.png"), outBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          imageBytes, err := os.ReadFile("/path/to/your/living_room.png")
          if err != nil {
              log.Fatal(err)
          }
          base64Image := base64.StdEncoding.EncodeToString(imageBytes)
          textInput := "Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged."

          contents := []interactions.Content{
              interactions.NewContent(interactions.ImageContent{
                  Data:     genai.Ptr(base64Image),
                  MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
              }),
              interactions.NewContent(interactions.TextContent{
                  Text: textInput,
              }),
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput(contents),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("living_room_edited.png", outBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var imageBytes = await File.ReadAllBytesAsync("/path/to/your/living_room.png");
      var base64Image = Convert.ToBase64String(imageBytes);
      var textInput =
          "Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  Data = base64Image,
                  MimeType = ImageContentMimeType.ImagePng,
              }),
              Content.CreateText(new TextContent { Text = textInput }),
          }),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "living_room_edited.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H 'Content-Type: application/json' \
          -d "{
            \"model\": \"gemini-nano-banana-3\",
            \"input\": [
              {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA]\"},
              {\"type\": \"text\", \"text\": \"Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa. Keep the rest of the room, including the pillows on the sofa and the lighting, unchanged.\"}
            ]
          }"
      ```


| 輸入 | 輸出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/c4bc515821aabf9438b4140dd581ee04.png) A wide shot of a modern, well-lit living room... | ![](https://www.gstatic.com/cloud-cms/50e14b41157a17030d665ec71fbe17e0.png) Using the provided image of a living room, change only the blue sofa to be a vintage, brown leather chesterfield sofa... |


#### 3. 風格轉換 {#3-style-transfer}

提供一張圖像，請模型以不同的藝術風格重新創作其內容。


=== "範本"

      ```none
      Transform the provided photograph of [subject] into the artistic style of [artist/art style]. Preserve the original composition but render it with [description of stylistic elements].
      ```

=== "提示詞"

      ```none
      "Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows."
      ```

=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      with open('/path/to/your/city.png', 'rb') as f:
          image_bytes = f.read()
      text_input = """Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows."""

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {
                  "type": "image",
                  "data": base64.b64encode(image_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              },
              {"type": "text", "text": text_input}
          ],
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("city_style_transfer.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});
        const imageData = fs.readFileSync("/path/to/your/city.png");
        const base64Image = imageData.toString("base64");

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            {
              type: "image",
              mime_type: "image/png",
              data: base64Image
            },
            { type: "text", text: "Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows." },
          ],
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("city_style_transfer.png", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageContentMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      Client client = new Client();

      byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/city.png"));
      String base64Image = Base64.getEncoder().encodeToString(imageBytes);
      String textInput =
          "Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows.";

      Content imageContent =
          ImageContent.builder()
              .data(base64Image)
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();
      Content textContent = TextContent.builder().text(textInput).build();

      List<Content> contents = Arrays.asList(imageContent, textContent);

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] outBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("city_style_transfer.png"), outBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          imageBytes, err := os.ReadFile("/path/to/your/city.png")
          if err != nil {
              log.Fatal(err)
          }
          base64Image := base64.StdEncoding.EncodeToString(imageBytes)
          textInput := "Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows."

          contents := []interactions.Content{
              interactions.NewContent(interactions.ImageContent{
                  Data:     genai.Ptr(base64Image),
                  MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
              }),
              interactions.NewContent(interactions.TextContent{
                  Text: textInput,
              }),
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput(contents),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("city_style_transfer.png", outBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var imageBytes = await File.ReadAllBytesAsync("/path/to/your/city.png");
      var base64Image = Convert.ToBase64String(imageBytes);
      var textInput =
          "Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  Data = base64Image,
                  MimeType = ImageContentMimeType.ImagePng,
              }),
              Content.CreateText(new TextContent { Text = textInput }),
          }),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "city_style_transfer.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H 'Content-Type: application/json' \
          -d "{
            \"model\": \"gemini-nano-banana-3\",
            \"input\": [
              {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA]\"},
              {\"type\": \"text\", \"text\": \"Transform the provided photograph of a modern city street at night into the artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original composition of buildings and cars, but render all elements with swirling, impasto brushstrokes and a dramatic palette of deep blues and bright yellows.\"}
            ]
          }"
      ```


| 輸入 | 輸出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/c6c7a301a3e30f428a159cd359f37827.png) A photorealistic, high-resolution photograph of a busy city street... | ![](https://www.gstatic.com/cloud-cms/e749119638b1abc50d2620ed76a60706.png) Transform the provided photograph of a modern city street at night... |


#### 4. 進階構圖：結合多張圖像 {#4-advanced-composition-combining-multiple-images}

提供多張圖像作為上下文，建立新的合成場景。這非常適合產品模型圖或創意拼貼。


=== "範本"

      ```none
      Create a new image by combining the elements from the provided images. Take
      the [element from image 1] and place it with/on the [element from image 2].
      The final image should be a [description of the final scene].
      ```

=== "提示詞"

      ```none
      "Create a professional e-commerce fashion photo. Take the blue floral dress
      from the first image and let the woman from the second image wear it.
      Generate a realistic, full-body shot of the woman wearing the dress, with
      the lighting and shadows adjusted to match the outdoor environment."
      ```

=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      with open('/path/to/your/dress.png', 'rb') as f:
          dress_bytes = f.read()
      with open('/path/to/your/model.png', 'rb') as f:
          model_bytes = f.read()
      text_input = """Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment."""

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
              {
                  "type": "image",
                  "data": base64.b64encode(dress_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              },
              {
                  "type": "image",
                  "data": base64.b64encode(model_bytes).decode('utf-8'),
                  "mime_type": "image/png"
              },
              {"type": "text", "text": text_input}
          ],
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("fashion_ecommerce_shot.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const imagePath1 = "/path/to/your/dress.png";
        const imageData1 = fs.readFileSync(imagePath1);
        const base64Image1 = imageData1.toString("base64");
        const imagePath2 = "/path/to/your/model.png";
        const imageData2 = fs.readFileSync(imagePath2);
        const base64Image2 = imageData2.toString("base64");

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            {
              type: "image",
              mime_type: "image/png",
              data: base64Image1
            },
            {
              type: "image",
              mime_type: "image/png",
              data: base64Image2
            },
            { type: "text", text: "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment." },
          ],
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("fashion_ecommerce_shot.png", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageContentMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      Client client = new Client();

      byte[] dressBytes = Files.readAllBytes(Paths.get("/path/to/your/dress.png"));
      byte[] modelBytes = Files.readAllBytes(Paths.get("/path/to/your/model.png"));
      String textInput =
          "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.";

      Content dressContent =
          ImageContent.builder()
              .data(Base64.getEncoder().encodeToString(dressBytes))
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();
      Content modelContent =
          ImageContent.builder()
              .data(Base64.getEncoder().encodeToString(modelBytes))
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();
      Content textContent = TextContent.builder().text(textInput).build();

      List<Content> contents = Arrays.asList(dressContent, modelContent, textContent);

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] outBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("fashion_ecommerce_shot.png"), outBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          dressBytes, err := os.ReadFile("/path/to/your/dress.png")
          if err != nil {
              log.Fatal(err)
          }
          modelBytes, err := os.ReadFile("/path/to/your/model.png")
          if err != nil {
              log.Fatal(err)
          }
          textInput := "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment."

          contents := []interactions.Content{
              interactions.NewContent(interactions.ImageContent{
                  Data:     genai.Ptr(base64.StdEncoding.EncodeToString(dressBytes)),
                  MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
              }),
              interactions.NewContent(interactions.ImageContent{
                  Data:     genai.Ptr(base64.StdEncoding.EncodeToString(modelBytes)),
                  MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
              }),
              interactions.NewContent(interactions.TextContent{
                  Text: textInput,
              }),
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput(contents),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("fashion_ecommerce_shot.png", outBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var dressBytes = await File.ReadAllBytesAsync("/path/to/your/dress.png");
      var modelBytes = await File.ReadAllBytesAsync("/path/to/your/model.png");
      var textInput =
          "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  Data = Convert.ToBase64String(dressBytes),
                  MimeType = ImageContentMimeType.ImagePng,
              }),
              Content.CreateImage(new ImageContent
              {
                  Data = Convert.ToBase64String(modelBytes),
                  MimeType = ImageContentMimeType.ImagePng,
              }),
              Content.CreateText(new TextContent { Text = textInput }),
          }),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "fashion_ecommerce_shot.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H 'Content-Type: application/json' \
          -d "{
            \"model\": \"gemini-nano-banana-3\",
            \"input\": [
                  {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA_1]\"},
                  {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA_2]\"},
                  {\"type\": \"text\", \"text\": \"Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.\"}
            }]
          }"
      ```


| 輸入 1 | 輸入 2 | 輸出 |
| --- | --- | --- |
| ![](https://www.gstatic.com/cloud-cms/ef38320013ceae07bd42686c364a16a3.png) A blue floral summer dress on a neutral background | ![](https://www.gstatic.com/cloud-cms/39a9891907e0a1b80ecb168c32bda34d.png) Full-body shot of a woman with her hair in a bun... | ![](https://www.gstatic.com/cloud-cms/e6ea1787bd4158e76d6490d18301d7fd.png) A woman wearing a blue floral summer dress in an outdoor setting |


#### 5. 高擬真細節保留 {#5-high-fidelity-detail-preservation}

如要確保關鍵細節（例如臉孔或標誌）在編輯過程中獲得保留，請在編輯要求中一併詳細描述這些細節。


=== "範本"

      ```none
      Using the provided images, place [element from image 2] onto [element from
      image 1]. Ensure that the features of [element from image 1] remain
      completely unchanged. The added element should [description of how the
      element should integrate].
      ```

=== "提示詞"

      ```none
      "Take the first image of the woman with brown hair, blue eyes, and a neutral
      expression. Add the logo from the second image onto her black t-shirt.
      Ensure the woman's face and features remain completely unchanged. The logo
      should look like it's naturally printed on the fabric, following the folds
      of the shirt."
      ```

=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      with open('/path/to/your/woman.png', 'rb') as f:
          woman_bytes = f.read()
      with open('/path/to/your/logo.png', 'rb') as f:
          logo_bytes = f.read()
      text_input = """Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt."""

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
            {"type": "image", "mime_type":"image/png", "data": base64.b64encode(woman_bytes).decode('utf-8')},
            {"type": "image", "mime_type":"image/png", "data": base64.b64encode(logo_bytes).decode('utf-8')},
            {"type": "text", "text": text_input}
          ],
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("woman_with_logo.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const imagePath1 = "/path/to/your/woman.png";
        const imageData1 = fs.readFileSync(imagePath1);
        const base64Image1 = imageData1.toString("base64");
        const imagePath2 = "/path/to/your/logo.png";
        const imageData2 = fs.readFileSync(imagePath2);
        const base64Image2 = imageData2.toString("base64");

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            {"type": "image", "mime_type":"image/png", "data": base64Image1},
            {"type": "image", "mime_type":"image/png", "data": base64Image2},
            {"type": "text", "text": "Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt."},
          ],
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("woman_with_logo.png", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageContentMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      Client client = new Client();

      byte[] womanBytes = Files.readAllBytes(Paths.get("/path/to/your/woman.png"));
      byte[] logoBytes = Files.readAllBytes(Paths.get("/path/to/your/logo.png"));
      String textInput =
          "Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt.";

      Content womanContent =
          ImageContent.builder()
              .data(Base64.getEncoder().encodeToString(womanBytes))
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();
      Content logoContent =
          ImageContent.builder()
              .data(Base64.getEncoder().encodeToString(logoBytes))
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();
      Content textContent = TextContent.builder().text(textInput).build();

      List<Content> contents = Arrays.asList(womanContent, logoContent, textContent);

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] outBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("woman_with_logo.png"), outBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          womanBytes, err := os.ReadFile("/path/to/your/woman.png")
          if err != nil {
              log.Fatal(err)
          }
          logoBytes, err := os.ReadFile("/path/to/your/logo.png")
          if err != nil {
              log.Fatal(err)
          }
          textInput := "Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt."

          contents := []interactions.Content{
              interactions.NewContent(interactions.ImageContent{
                  Data:     genai.Ptr(base64.StdEncoding.EncodeToString(womanBytes)),
                  MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
              }),
              interactions.NewContent(interactions.ImageContent{
                  Data:     genai.Ptr(base64.StdEncoding.EncodeToString(logoBytes)),
                  MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
              }),
              interactions.NewContent(interactions.TextContent{
                  Text: textInput,
              }),
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput(contents),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("woman_with_logo.png", outBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var womanBytes = await File.ReadAllBytesAsync("/path/to/your/woman.png");
      var logoBytes = await File.ReadAllBytesAsync("/path/to/your/logo.png");
      var textInput =
          "Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  Data = Convert.ToBase64String(womanBytes),
                  MimeType = ImageContentMimeType.ImagePng,
              }),
              Content.CreateImage(new ImageContent
              {
                  Data = Convert.ToBase64String(logoBytes),
                  MimeType = ImageContentMimeType.ImagePng,
              }),
              Content.CreateText(new TextContent { Text = textInput }),
          }),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "woman_with_logo.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H 'Content-Type: application/json' \
          -d "{
            \"model\": \"gemini-nano-banana-3\",
            \"input\": [
              {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA_1]\"},
              {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA_2]\"},
              {\"type\": \"text\", \"text\": \"Take the first image of the woman with brown hair, blue eyes, and a neutral expression. Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt.\"}
            ]
          }"
      ```


| 輸入 1 | 輸入 2 | 輸出 |
| --- | --- | --- |
| ![](https://www.gstatic.com/cloud-cms/f1f3d04375e487bc630f1af0e2b081fb.png) A professional headshot of a woman with brown hair and blue eyes... | ![](https://www.gstatic.com/cloud-cms/5c6702cf25e4707c890457d7b315f0b2.png) Modern brand identifier with letters G and A | ![](https://www.gstatic.com/cloud-cms/2b6b85696ca48b750cffa82a29cf56b3.png) Take the first image of the woman with brown hair, blue eyes, and a neutral expression... |


#### 6. 讓事物栩栩如生 {#6-bring-something-to-life}

上傳一張粗略的素描或手稿，請模型將它完善成完整的圖像。


=== "範本"

      ```none
      Turn this rough [medium] sketch of a [subject] into a [style description]
      photo. Keep the [specific features] from the sketch but add [new details/materials].
      ```

=== "提示詞"

      ```none
      "Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting."
      ```

=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      with open('/path/to/your/car_sketch.png', 'rb') as f:
          sketch_bytes = f.read()
      text_input = """Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting."""

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
            {"type": "image", "mime_type":"image/png", "data": base64.b64encode(sketch_bytes).decode('utf-8')},
            {"type": "text", "text": text_input}
          ],
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("car_photo.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";
      import * as fs from "node:fs";

      async function main() {
        const ai = new GoogleGenAI({});

        const imagePath = "/path/to/your/car_sketch.png";
        const imageData = fs.readFileSync(imagePath);
        const base64Image = imageData.toString("base64");

        const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: [
            {"type": "image", "mime_type":"image/png", "data": base64Image},
            {"type": "text", "text": "Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting."},
          ],
        });
        for (const step of interaction.steps) {
          if (step.type === "model_output") {
            for (const contentBlock of step.content || []) {
              if (contentBlock.type === "text") {
                console.log(contentBlock.text);
              } else if (contentBlock.type === "image") {
                if (contentBlock.data) {
                const buffer = Buffer.from(contentBlock.data, "base64");
                fs.writeFileSync("car_photo.png", buffer);
              }
              }
            }
          }
        }
      }

      await main();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageContentMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      Client client = new Client();

      byte[] sketchBytes = Files.readAllBytes(Paths.get("/path/to/your/car_sketch.png"));
      String textInput =
          "Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting.";

      Content sketchContent =
          ImageContent.builder()
              .data(Base64.getEncoder().encodeToString(sketchBytes))
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();
      Content textContent = TextContent.builder().text(textInput).build();

      List<Content> contents = Arrays.asList(sketchContent, textContent);

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] outBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("car_photo.png"), outBytes);
                  }
                }
              }
            }
          }
        }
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          sketchBytes, err := os.ReadFile("/path/to/your/car_sketch.png")
          if err != nil {
              log.Fatal(err)
          }
          textInput := "Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting."

          contents := []interactions.Content{
              interactions.NewContent(interactions.ImageContent{
                  Data:     genai.Ptr(base64.StdEncoding.EncodeToString(sketchBytes)),
                  MimeType: interactions.ImageContentMimeTypeImagePng.ToPointer(),
              }),
              interactions.NewContent(interactions.TextContent{
                  Text: textInput,
              }),
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model: interactions.Model("gemini-nano-banana-3"),
                  Input: interactions.NewInteractionsInput(contents),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          for _, step := range res.Interaction.Steps {
              if step.ModelOutputStep != nil {
                  for _, contentBlock := range step.ModelOutputStep.Content {
                      if contentBlock.TextContent != nil {
                          fmt.Println(contentBlock.TextContent.Text)
                      } else if contentBlock.ImageContent != nil && contentBlock.ImageContent.Data != nil {
                          outBytes, err := base64.StdEncoding.DecodeString(*contentBlock.ImageContent.Data)
                          if err != nil {
                              log.Fatal(err)
                          }
                          if err := os.WriteFile("car_photo.png", outBytes, 0644); err != nil {
                              log.Fatal(err)
                          }
                      }
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var sketchBytes = await File.ReadAllBytesAsync("/path/to/your/car_sketch.png");
      var textInput =
          "Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting.";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateImage(new ImageContent
              {
                  Data = Convert.ToBase64String(sketchBytes),
                  MimeType = ImageContentMimeType.ImagePng,
              }),
              Content.CreateText(new TextContent { Text = textInput }),
          }),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "car_photo.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
          -H "x-goog-api-key: $GEMINI_API_KEY" \
          -H 'Content-Type: application/json' \
          -d "{
            \"model\": \"gemini-nano-banana-3\",
            \"input\": [
              {\"type\": \"image\", \"mime_type\":\"image/png\", \"data\": \"[BASE64_IMAGE_DATA]\"},
              {\"type\": \"text\", \"text\": \"Turn this rough pencil sketch of a futuristic car into a polished photo of the finished concept car in a showroom. Keep the sleek lines and low profile from the sketch but add metallic blue paint and neon rim lighting.\"}
            ]
          }"
      ```


| 輸入 | 輸出 |
| --- | --- |
| ![](https://www.gstatic.com/cloud-cms/937f4ad9bbc91213c1b069acf78da4eb.jpg) Rough sketch of a car | ![](https://www.gstatic.com/cloud-cms/93d2f7208f11510ad185f0572c7ca616.jpg) Polished photo of a car |


#### 7. 角色一致性：360 度視角 {#7-character-consistency-360-view}

你可以反覆以提示詞指定不同角度，生成角色的 360 度視角。為獲得最佳效果，請在後續提示詞中納入先前生成的圖像，以維持一致性。對於複雜的姿勢，請納入所選姿勢的參考圖像。


=== "範本"

      ```none
      A studio portrait of [person] against [background], [looking forward/in profile looking right/etc.]
      ```

=== "提示詞"

      ```none
      A studio portrait of this man against white, in profile looking right
      ```

=== "Python"

      ```python
      from google import genai
      from PIL import Image
      import base64

      client = genai.Client()

      with open('/path/to/your/man_in_white_glasses.jpg', 'rb') as f:
          image_bytes = f.read()
      text_input = """A studio portrait of this man against white, in profile looking right"""

      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=[
            {"type": "text", "text": text_input},
            {"type": "image", "mime_type":"image/png", "data": base64.b64encode(image_bytes).decode('utf-8')}
          ],
      )

      for step in interaction.steps:
          if step.type == "model_output":
              for content_block in step.content:
                  if content_block.type == "text":
                      print(content_block.text)
                  elif content_block.type == "image":
                      with open("man_right_profile.png", "wb") as f:
                          f.write(base64.b64decode(content_block.data))
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.Content;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.ImageContent;
      import com.google.genai.gaos.models.interactions.ImageContentMimeType;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ModelOutputStep;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.interactions.TextContent;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.Arrays;
      import java.util.Base64;
      import java.util.List;

      Client client = new Client();

      byte[] imageBytes = Files.readAllBytes(Paths.get("/path/to/your/man_in_white_glasses.jpg"));
      String textInput = "A studio portrait of this man against white, in profile looking right";

      Content textContent = TextContent.builder().text(textInput).build();
      Content imageContent =
          ImageContent.builder()
              .data(Base64.getEncoder().encodeToString(imageBytes))
              .mimeType(ImageContentMimeType.IMAGE_PNG)
              .build();

      List<Content> contents = Arrays.asList(textContent, imageContent);

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.ofContent(contents))
              .build();

      Interaction interaction =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      if (interaction.steps().isPresent()) {
        for (Step step : interaction.steps().get()) {
          if (step instanceof ModelOutputStep) {
            ModelOutputStep outputStep = (ModelOutputStep) step;
            if (outputStep.content().isPresent()) {
              for (Content contentBlock : outputStep.content().get()) {
                if (contentBlock instanceof TextContent) {
                  System.out.println(((TextContent) contentBlock).text().orElse(""));
                } else if (contentBlock instanceof ImageContent) {
                  ImageContent img = (ImageContent) contentBlock;
                  if (img.data().isPresent()) {
                    byte[] outBytes = Base64.getDecoder().decode(img.data().get());
                    Files.write(Paths.get("man_right_profile.png"), outBytes);
                  }
                }
              }
            }
          }
        }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var imageBytes = await File.ReadAllBytesAsync("/path/to/your/man_in_white_glasses.jpg");
      var textInput = "A studio portrait of this man against white, in profile looking right";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateArrayOfContent(new List<Content>
          {
              Content.CreateText(new TextContent { Text = textInput }),
              Content.CreateImage(new ImageContent
              {
                  Data = Convert.ToBase64String(imageBytes),
                  MimeType = ImageContentMimeType.ImagePng,
              }),
          }),
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.Type.Equals(StepType.ModelOutput) && step.ModelOutputStep?.Content != null)
          {
              foreach (var contentBlock in step.ModelOutputStep.Content)
              {
                  if (contentBlock.TextContent != null)
                  {
                      Console.WriteLine(contentBlock.TextContent.Text);
                  }
                  else if (contentBlock.ImageContent?.Data != null)
                  {
                      await File.WriteAllBytesAsync(
                          "man_right_profile.png",
                          Convert.FromBase64String(contentBlock.ImageContent.Data));
                  }
              }
          }
      }
      ```



| 輸入 | 輸出 1 | 輸出 2 |
| --- | --- | --- |
| ![](https://www.gstatic.com/cloud-cms/75f6d00e713587601b3fde0d1ce3f39f.jpg) Original image | ![](https://www.gstatic.com/cloud-cms/2143d148c8ca3169e2d42869ab4af6a6.jpg) Man in white glasses looking right | ![](https://www.gstatic.com/cloud-cms/91dd9874fa2cd0fe714418c9a4ba9f5c.jpg) Man in white glasses looking forward |


### 最佳做法 {#best-practices}

如要讓成果從良好提升到出色，請將這些專業策略納入你的工作流程。

* **極度具體**：你提供的細節越多，掌控程度就越高。不要只寫「奇幻盔甲」，而是這樣描述：「華麗的精靈板甲，蝕刻銀葉圖案，高領，肩甲形狀如獵鷹翅膀。」

* **提供上下文與意圖**：說明圖像的「用途」。模型對上下文的理解會影響最終輸出。例如，「為高級極簡保養品牌建立標誌」會比單寫「建立一個標誌」得到更好的結果。

* **反覆調整與完善**：不要期待第一次就得到完美的圖像。利用模型的對話特性進行小幅修改，接著使用這樣的提示詞：「很好，但可以讓光線再暖一點嗎？」或「其他都保持不變，但把角色的表情改得更嚴肅。」

* **使用逐步指令**：對於元素眾多的複雜場景，將提示詞拆成步驟。「首先，建立一個黎明時寧靜薄霧森林的背景。接著，在前景加一座覆滿苔蘚的古老石祭壇。最後，在祭壇上放一把發光的劍。」

* **使用「語意負面提示詞」**：不要說「不要有車」，而是以正向方式描述想要的場景：「一條空無一人、毫無交通跡象的荒涼街道。」

* **掌控鏡頭**：使用攝影與電影語言來掌控構圖，例如 `wide-angle shot`、`macro shot`、`low-angle
perspective` 等術語。


## 限制 {#limitations}

* 為獲得最佳效能，請使用下列語言：EN、ar-EG、de-DE、es-MX、fr-FR、hi-IN、id-ID、it-IT、ja-JP、ko-KR、pt-BR、ru-RU、ua-UA、vi-VN、zh-CN。

* 圖像生成不支援音訊輸入。僅 Gemini Nano Banana 3、Gemini Nano Banana 2.1、Gemini 3.1 Flash Image 與 Gemini 3.1 Flash Lite Image 支援影片輸入。

* 模型不一定會完全依照使用者明確要求的圖像輸出數量生成。

* `gemini-2.5-flash-image` 最適合以最多 3 張圖像作為輸入；`gemini-3-pro-image` 支援 5 張高擬真圖像，總計最多 14 張圖像。`gemini-nano-banana-3`、`gemini-nano-banana-2.1` 與 `gemini-3.1-flash-image` 在單一工作流程中，支援最多 4 個角色的相似度與最多 10 個物件的擬真度。

* 為圖像生成文字時，Gemini 的最佳做法是先生成文字，再要求產生包含該文字的圖像。

* `gemini-nano-banana-3`、`gemini-nano-banana-2.1` 與 `gemini-3.1-flash-image` 的 Google 搜尋接地不支援使用網路搜尋中找到的真人圖像。

* 在 `gemini-nano-banana-3` 上，透明背景輸出需要 PNG 格式。將 `response_format.background: "transparent"` 與 `response_format.mime_type: "image/jpeg"` 併用會傳回 `400 INVALID_ARGUMENT` 錯誤。

* 在 `gemini-nano-banana-3` 上，`generation_config.temperature` 與 `generation_config.top_p` 在 Interactions API 中已淘汰，僅適用於文字模型，而非圖像擴散取樣。如要調整品質與延遲，請使用 `generation_config.thinking_level`。

* Nano Banana 圖像生成模型不支援 `generation_config.max_output_tokens`，因此請勿在圖像生成請求中設定此參數。此參數不會限制圖像 token 或計費輸出，設定它可能導致請求不完整或失敗。在支援的模型上，請調整 [`thinking_level`](/docs/image-generation/#thinking-levels) 與 [`image_size`](/docs/image-generation/#aspect-ratios-and-image-size) 來控制延遲與輸出 token。

* 複雜的多圖層分解，以及 `high` 思考等級下的 `4K` 與 `8K` 輸出，可能需要數分鐘。請將用戶端逾時設定為 300 秒或以上。

* 所有生成的圖像都包含 [SynthID 浮水印](https://deepmind.google/technologies/synthid/)。


## 選用設定 {#optional-configurations}

你可以視需要使用 `response_format` 參數，設定輸出格式、長寬比與圖像大小。

### 輸出格式 {#output-format}

模型預設同時傳回文字與圖像回應。你可以在 `response_format` 參數中指定圖像格式，將回應設定為只傳回生成的圖像（省略對話文字）。

如要請求多種模態（例如同時傳回文字與生成的圖像），請改為將格式項目陣列傳入 `response_format`。

當你省略 `response_format.mime_type`、輸入圖像為不透明，且提示詞未要求透明背景時，`gemini-nano-banana-3` 預設使用 `image/jpeg`。需要無損 PNG 輸出時，請將 `response_format.mime_type` 設定為 `"image/png"`。


=== "Python"

      ```python
      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input="Write a short poem about a starry night and generate an image of it.",
          response_format=[
              {"type": "text"},
              {"type": "image"},
          ],
      )
      ```

=== "JavaScript"

      ```javascript
      const interaction = await ai.interactions.create({
        model: "gemini-nano-banana-3",
        input: "Write a short poem about a starry night and generate an image of it.",
        response_format: [
          { type: "text" },
          { type: "image" },
        ],
      });
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.interactions.TextResponseFormat;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.util.Arrays;

      Client client = new Client();

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              Arrays.asList(
                  ResponseFormat.of(TextResponseFormat.builder().build()),
                  ResponseFormat.of(ImageResponseFormat.builder().build())));

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(
                  InteractionsInput.of(
                      "Write a short poem about a starry night and generate an image of it."))
              .responseFormat(format)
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          format := interactions.NewCreateModelInteractionResponseFormat([]interactions.ResponseFormat{
              interactions.NewResponseFormat(interactions.TextResponseFormat{}),
              interactions.NewResponseFormat(interactions.ImageResponseFormat{}),
          })

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:          interactions.Model("gemini-nano-banana-3"),
                  Input:          interactions.NewInteractionsInput("Write a short poem about a starry night and generate an image of it."),
                  ResponseFormat: genai.Ptr(format),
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

      var client = new Client();

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(
              "Write a short poem about a starry night and generate an image of it."),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateArrayOfResponseFormat(
              new List<ResponseFormat>
              {
                  ResponseFormat.CreateTextResponseFormat(new TextResponseFormat()),
                  ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat()),
              }),
      });
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "Write a short poem about a starry night and generate an image of it.",
          "response_format": [
            { "type": "text" },
            { "type": "image" }
          ]
        }'
      ```

=== "CLI"

      ```bash
      gemini-api image "Write a short poem about a starry night and generate an image of it." \
        --body '{"response_format":[{"type":"text"},{"type":"image"}]}' \
        --raw-response -o json
      ```


### 長寬比與圖像大小 {#aspect-ratios-and-image-size}

模型預設會讓輸出圖像大小與你的輸入圖像相符，否則生成 1:1 的正方形圖像。你可以使用 `aspect_ratio` 與 `image_size` 欄位（位於 `response_format` 下），在 `type` 設為 `"image"` 時控制輸出圖像的長寬比與大小。


=== "Python"

      ```python
      interaction = client.interactions.create(
          model="gemini-nano-banana-3",
          input=prompt,
          response_format={
              "type": "image",
              "aspect_ratio": "16:9",
              "image_size": "2K",
          },
      )
      ```

=== "JavaScript"

      ```javascript
      const interaction = await ai.interactions.create({
          model: "gemini-nano-banana-3",
          input: prompt,
          response_format: {
            type: "image",
            aspect_ratio: "16:9",
            image_size: "2K",
          },
        });
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.CreateModelInteractionResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormat;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatAspectRatio;
      import com.google.genai.gaos.models.interactions.ImageResponseFormatImageSize;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Model;
      import com.google.genai.gaos.models.interactions.ResponseFormat;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

      Client client = new Client();
      String prompt = "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme";

      CreateModelInteractionResponseFormat format =
          CreateModelInteractionResponseFormat.of(
              ResponseFormat.of(
                  ImageResponseFormat.builder()
                      .aspectRatio(ImageResponseFormatAspectRatio.of("16:9"))
                      .imageSize(ImageResponseFormatImageSize.TWO_K)
                      .build()));

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-nano-banana-3"))
              .input(InteractionsInput.of(prompt))
              .responseFormat(format)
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
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          prompt := "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"

          format := interactions.NewCreateModelInteractionResponseFormat(
              interactions.NewResponseFormat(interactions.ImageResponseFormat{
                  AspectRatio: interactions.ImageResponseFormatAspectRatio("16:9").ToPointer(),
                  ImageSize:   interactions.ImageResponseFormatImageSizeTwoK.ToPointer(),
              }),
          )

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:          interactions.Model("gemini-nano-banana-3"),
                  Input:          interactions.NewInteractionsInput(prompt),
                  ResponseFormat: genai.Ptr(format),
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

      var client = new Client();
      var prompt =
          "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme";

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-nano-banana-3",
          Input = InteractionsInput.CreateStr(prompt),
          ResponseFormat = CreateModelInteractionResponseFormat.CreateResponseFormat(
              ResponseFormat.CreateImageResponseFormat(new ImageResponseFormat
              {
                  AspectRatio = ImageResponseFormatAspectRatio.Of("16:9"),
                  ImageSize = ImageResponseFormatImageSize.TwoK,
              })),
      });
      ```


=== "REST"

      ```bash
      curl -s -X POST \
        "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H 'Content-Type: application/json' \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-nano-banana-3",
          "input": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
          "response_format": {
            "type": "image",
            "aspect_ratio": "16:9",
            "image_size": "2K"
          }
        }'
      ```

=== "CLI"

      ```bash
      gemini-api image "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme" \
        --aspect-ratio 16:9 \
        --image-size 2K \
        --output-mime-type image/png \
        --out generated_image.png
      ```


下表列出可用的各種比例，以及生成的圖像大小：


=== "Nano Banana 3"


    | 長寬比 | 1K 解析度 | 1Ktokens數 | 2K 解析度 | 2Ktokens數 | 4K 解析度 | 4Ktokens數 | 8K 解析度 | 8Ktokens數 |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | **1:1** | 1024x1024 | 1120 | 2048x2048 | 1680 | 4096x4096 | 3780 | 8192x8192 | 11340 |
    | **1:4** | 512x2048 | 1120 | 1024x4096 | 1680 | 2048x8192 | 3780 | 4096x16384 | 11340 |
    | **1:8** | 352x2816 | 1120 | 704x5632 | 1680 | 1408x11264 | 3780 | 2816x22528 | 11340 |
    | **2:3** | 832x1248 | 1120 | 1664x2496 | 1680 | 3328x4992 | 3780 | 6656x9984 | 11340 |
    | **3:2** | 1248x832 | 1120 | 2496x1664 | 1680 | 4992x3328 | 3780 | 9984x6656 | 11340 |
    | **3:4** | 864x1152 | 1120 | 1752x2336 | 1680 | 3504x4672 | 3780 | 7008x9344 | 11340 |
    | **4:1** | 2048x512 | 1120 | 4096x1024 | 1680 | 8192x2048 | 3780 | 16384x4096 | 11340 |
    | **4:3** | 1152x864 | 1120 | 2336x1752 | 1680 | 4672x3504 | 3780 | 9344x7008 | 11340 |
    | **4:5** | 895x1120 | 1120 | 1817x2272 | 1680 | 3634x4544 | 3780 | 7268x9088 | 11340 |
    | **5:4** | 1120x895 | 1120 | 2272x1817 | 1680 | 4544x3634 | 3780 | 9088x7268 | 11340 |
    | **8:1** | 2816x352 | 1120 | 5632x704 | 1680 | 11264x1408 | 3780 | 22528x2816 | 11340 |
    | **9:16** | 756x1344 | 1120 | 1530x2720 | 1680 | 3060x5440 | 3780 | 6120x10880 | 11340 |
    | **16:9** | 1344x756 | 1120 | 2720x1530 | 1680 | 5440x3060 | 3780 | 10880x6120 | 11340 |
    | **21:9** | 1493x640 | 1120 | 3061x1312 | 1680 | 6122x2624 | 3780 | 12244x5248 | 11340 |

=== "Nano Banana 2.1"


    | 長寬比 | 1K 解析度 | 1Ktokens數 | 2K 解析度 | 2Ktokens數 | 4K 解析度 | 4Ktokens數 |
    | --- | --- | --- | --- | --- | --- | --- |
    | **1:1** | 1024x1024 | 1120 | 2048x2048 | 1680 | 4096x4096 | 2520 |
    | **1:4** | 512x2048 | 1120 | 1024x4096 | 1680 | 2048x8192 | 2520 |
    | **1:8** | 384x3072 | 1120 | 768x6144 | 1680 | 1536x12288 | 2520 |
    | **2:3** | 848x1264 | 1120 | 1696x2528 | 1680 | 3392x5056 | 2520 |
    | **3:2** | 1264x848 | 1120 | 2528x1696 | 1680 | 5056x3392 | 2520 |
    | **3:4** | 896x1200 | 1120 | 1792x2400 | 1680 | 3584x4800 | 2520 |
    | **4:1** | 2048x512 | 1120 | 4096x1024 | 1680 | 8192x2048 | 2520 |
    | **4:3** | 1200x896 | 1120 | 2400x1792 | 1680 | 4800x3584 | 2520 |
    | **4:5** | 928x1152 | 1120 | 1856x2304 | 1680 | 3712x4608 | 2520 |
    | **5:4** | 1152x928 | 1120 | 2304x1856 | 1680 | 4608x3712 | 2520 |
    | **8:1** | 3072x384 | 1120 | 6144x768 | 1680 | 12288x1536 | 2520 |
    | **9:16** | 768x1376 | 1120 | 1536x2752 | 1680 | 3072x5504 | 2520 |
    | **16:9** | 1376x768 | 1120 | 2752x1536 | 1680 | 5504x3072 | 2520 |
    | **21:9** | 1584x672 | 1120 | 3168x1344 | 1680 | 6336x2688 | 2520 |

=== "3.1 Flash Image"


    | 長寬比 | 512px 解析度 | 0.5Ktokens數 | 1K 解析度 | 1Ktokens數 | 2K 解析度 | 2Ktokens數 | 4K 解析度 | 4Ktokens數 |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | **1:1** | 512x512 | 747 | 1024x1024 | 1120 | 2048x2048 | 1680 | 4096x4096 | 2520 |
    | **1:4** | 256x1024 | 747 | 512x2048 | 1120 | 1024x4096 | 1680 | 2048x8192 | 2520 |
    | **1:8** | 192x1536 | 747 | 384x3072 | 1120 | 768x6144 | 1680 | 1536x12288 | 2520 |
    | **2:3** | 424x632 | 747 | 848x1264 | 1120 | 1696x2528 | 1680 | 3392x5056 | 2520 |
    | **3:2** | 632x424 | 747 | 1264x848 | 1120 | 2528x1696 | 1680 | 5056x3392 | 2520 |
    | **3:4** | 448x600 | 747 | 896x1200 | 1120 | 1792x2400 | 1680 | 3584x4800 | 2520 |
    | **4:1** | 1024x256 | 747 | 2048x512 | 1120 | 4096x1024 | 1680 | 8192x2048 | 2520 |
    | **4:3** | 600x448 | 747 | 1200x896 | 1120 | 2400x1792 | 1680 | 4800x3584 | 2520 |
    | **4:5** | 464x576 | 747 | 928x1152 | 1120 | 1856x2304 | 1680 | 3712x4608 | 2520 |
    | **5:4** | 576x464 | 747 | 1152x928 | 1120 | 2304x1856 | 1680 | 4608x3712 | 2520 |
    | **8:1** | 1536x192 | 747 | 3072x384 | 1120 | 6144x768 | 1680 | 12288x1536 | 2520 |
    | **9:16** | 384x688 | 747 | 768x1376 | 1120 | 1536x2752 | 1680 | 3072x5504 | 2520 |
    | **16:9** | 688x384 | 747 | 1376x768 | 1120 | 2752x1536 | 1680 | 5504x3072 | 2520 |
    | **21:9** | 792x168 | 747 | 1584x672 | 1120 | 3168x1344 | 1680 | 6336x2688 | 2520 |

=== "3 Pro Image"


    | 長寬比 | 1K 解析度 | 1Ktokens數 | 2K 解析度 | 2Ktokens數 | 4K 解析度 | 4Ktokens數 |
    | --- | --- | --- | --- | --- | --- | --- |
    | **1:1** | 1024x1024 | 1120 | 2048x2048 | 1120 | 4096x4096 | 2000 |
    | **2:3** | 848x1264 | 1120 | 1696x2528 | 1120 | 3392x5056 | 2000 |
    | **3:2** | 1264x848 | 1120 | 2528x1696 | 1120 | 5056x3392 | 2000 |
    | **3:4** | 896x1200 | 1120 | 1792x2400 | 1120 | 3584x4800 | 2000 |
    | **4:3** | 1200x896 | 1120 | 2400x1792 | 1120 | 4800x3584 | 2000 |
    | **4:5** | 928x1152 | 1120 | 1856x2304 | 1120 | 3712x4608 | 2000 |
    | **5:4** | 1152x928 | 1120 | 2304x1856 | 1120 | 4608x3712 | 2000 |
    | **9:16** | 768x1376 | 1120 | 1536x2752 | 1120 | 3072x5504 | 2000 |
    | **16:9** | 1376x768 | 1120 | 2752x1536 | 1120 | 5504x3072 | 2000 |
    | **21:9** | 1584x672 | 1120 | 3168x1344 | 1120 | 6336x2688 | 2000 |

=== "Gemini 2.5 Flash Image"


    | 長寬比 | 解析度 | token 數 |
    | --- | --- | --- |
    | 1:1 | 1024x1024 | 1290 |
    | 2:3 | 832x1248 | 1290 |
    | 3:2 | 1248x832 | 1290 |
    | 3:4 | 864x1184 | 1290 |
    | 4:3 | 1184x864 | 1290 |
    | 4:5 | 896x1152 | 1290 |
    | 5:4 | 1152x896 | 1290 |
    | 9:16 | 768x1344 | 1290 |
    | 16:9 | 1344x768 | 1290 |
    | 21:9 | 1536x672 | 1290 |


`gemini-nano-banana-3` 以像素面積而非標準 UHD 尺寸定義解析度等級，因此 `16:9` 的 `8K` 輸出為 `10880x6120`（約 66.6 MP，面積相當於 `8192x8192`）。

## 何時使用 Imagen {#choose-a-model}


!!! warning " "

      Imagen 模型已關閉。所有圖像生成任務請使用 Nano Banana 模型。


Imagen 已關閉，不再透過 Gemini API 提供。圖像生成與編輯請使用 Nano Banana。

## 後續步驟 {#what-is-next}

* 請參閱 [Veo 指南](/docs/video/)，瞭解如何使用 Gemini API 生成影片。

* 如需進一步瞭解 Gemini 模型，請參閱 [Gemini 模型](/docs/models/)。
