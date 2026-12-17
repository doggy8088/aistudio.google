# 受管代理快速入門

本指南將帶你使用 [Antigravity 代理](/docs/antigravity-agent/)，在 Gemini API 上建立並使用 Managed Agents。你將完成第一次代理呼叫、延續多輪對話、串流回應、從沙箱下載檔案，並實際操作 Antigravity 受管代理。

## 執行第一次代理互動 {#run-your-first-agent-interaction}

只要呼叫一次 [Interactions API](/docs/)，系統就會佈建 Linux 沙箱、執行代理迴圈並回傳結果。你需要定義三個參數：

* 將 `agent` 傳入為 `"antigravity-preview-09-2026"`，這是目前預先定義的通用型受管代理版本。
* 將 `environment="remote"` 定義為佈建全新的沙箱環境。
* 建立輸入內容，說明你希望代理執行的任務。


=== "Python"

      ```py
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      interaction = client.interactions.create(
          agent="antigravity-preview-09-2026",
          input="Write a Python script that generates the first 20 Fibonacci numbers and saves them to fibonacci.txt. Then read the file and print its contents.",
          environment="remote",
      )

      # Print the agent's final output
      print(f"Interaction ID: {interaction.id}")
      print(f"Environment ID: {interaction.environment_id}")
      print(f"Output: {interaction.output_text}")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const interaction = await client.interactions.create({
          agent: "antigravity-preview-09-2026",
          input: "Write a Python script that generates the first 20 Fibonacci numbers and saves them to fibonacci.txt. Then read the file and print its contents.",
          environment: "remote",
      });

      console.log(`Interaction ID: ${interaction.id}`);
      console.log(`Environment ID: ${interaction.environment_id}`);

      console.log(`Output: ${interaction.output_text}`);
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("antigravity-preview-09-2026"))
          .input(InteractionsInput.of("Write a Python script that generates the first 20 Fibonacci numbers and saves them to fibonacci.txt. Then read the file and print its contents."))
          .environment(CreateAgentInteractionEnvironment.of("remote"))
          .build();

      Interaction interaction = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      // Print the agent's final output
      System.out.println("Interaction ID: " + interaction.id().orElse(""));
      System.out.println("Environment ID: " + interaction.environmentId().orElse(""));
      System.out.println("Output: " + interaction.outputText().orElse(""));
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

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent:       interactions.AgentOption("antigravity-preview-09-2026"),
                  Input:       interactions.NewInteractionsInput("Write a Python script that generates the first 20 Fibonacci numbers and saves them to fibonacci.txt. Then read the file and print its contents."),
                  Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment("remote")),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          interaction := res.Interaction
          // Print the agent's final output
          fmt.Printf("Interaction ID: %s\n", *interaction.ID)
          fmt.Printf("Environment ID: %s\n", *interaction.EnvironmentID)
          fmt.Printf("Output: %s\n", *interaction.OutputText)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

      var interaction = (await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = "antigravity-preview-09-2026",
          Input = InteractionsInput.CreateStr(
              "Write a Python script that generates the first 20 Fibonacci numbers and saves them to fibonacci.txt. Then read the file and print its contents."),
          Environment = "remote",
      })).Interaction!;

      // Print the agent's final output
      Console.WriteLine($"Interaction ID: {interaction.Id}");
      Console.WriteLine($"Environment ID: {interaction.EnvironmentId}");
      Console.WriteLine($"Output: {interaction.OutputText}");
      ```


=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "Content-Type: application/json" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -d '{
          "agent": "antigravity-preview-09-2026",
          "input": [{"type": "text", "text": "Write a Python script that generates the first 20 Fibonacci numbers and saves them to fibonacci.txt. Then read the file and print its contents."}],
          "environment": {"type": "remote"}
      }'
      ```


回應會回傳一個 `Interaction` 物件。請儲存 `interaction.id` 與
`interaction.environment_id`，以便在同一個沙箱中延續對話。
在 SDK 中，請使用用戶端的 `interaction.output_text` 便利屬性取得代理的最終回應。原始 REST 回應不包含 `output_text`，因此請讀取 `text` 內容項目，它們來自結尾的一個或多個 `model_output` 步驟（位於 `steps` 中）。`interaction.steps` 會列出代理執行的每個步驟（推理、工具呼叫、程式碼執行）。

## 延續對話（多輪） {#continue-conversation}

API 會追蹤兩個彼此獨立的狀態面向：

- **對話上下文**：聊天記錄、推理軌跡、工具使用，透過 `previous_interaction_id` 管理。
- [**環境狀態**：](/docs/agent-environment/)檔案、已安裝的套件與沙箱狀態，透過 `environment` 管理。

將兩者分別傳入對應位置，即可繼續先前的工作：


=== "Python"

      ```py
      interaction_2 = client.interactions.create(
          agent="antigravity-preview-09-2026",
          previous_interaction_id=interaction.id,
          environment=interaction.environment_id,
          input="Now plot the Fibonacci sequence as a line chart and save it as chart.png.",
      )

      print(interaction_2.output_text)
      ```

=== "JavaScript"

      ```javascript
      const interaction2 = await client.interactions.create({
          agent: "antigravity-preview-09-2026",
          previous_interaction_id: interaction.id,
          environment: interaction.environment_id,
          input: "Now plot the Fibonacci sequence as a line chart and save it as chart.png.",
      }, { timeout: 300_000 });

      console.log(interaction2.output_text);
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
      String interactionId = "INTERACTION_ID";
      String environmentId = "ENVIRONMENT_ID";

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("antigravity-preview-09-2026"))
          .previousInteractionId(interactionId)
          .environment(CreateAgentInteractionEnvironment.of(environmentId))
          .input(InteractionsInput.of("Now plot the Fibonacci sequence as a line chart and save it as chart.png."))
          .build();

      Interaction interaction2 = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
      System.out.println(interaction2.outputText().orElse(""));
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

          interactionID := "INTERACTION_ID"
          environmentID := "ENVIRONMENT_ID"

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent:                 interactions.AgentOption("antigravity-preview-09-2026"),
                  PreviousInteractionID: genai.Ptr(interactionID),
                  Environment:           genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(environmentID)),
                  Input:                 interactions.NewInteractionsInput("Now plot the Fibonacci sequence as a line chart and save it as chart.png."),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }
          if res.Interaction.OutputText != nil {
              fmt.Println(*res.Interaction.OutputText)
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });
      const string interactionId = "INTERACTION_ID";
      const string environmentId = "ENVIRONMENT_ID";

      var interaction2 = (await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = "antigravity-preview-09-2026",
          PreviousInteractionId = interactionId,
          Environment = environmentId,
          Input = InteractionsInput.CreateStr(
              "Now plot the Fibonacci sequence as a line chart and save it as chart.png."),
      })).Interaction!;

      Console.WriteLine(interaction2.OutputText);
      ```


=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "Content-Type: application/json" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -d '{
          "agent": "antigravity-preview-09-2026",
          "previous_interaction_id": "interaction_id_from_step_1",
          "environment": "environment_id_from_step_1",
          "input": [{"type": "text", "text": "Now plot the Fibonacci sequence as a line chart and save it as chart.png."}]
      }'
      ```


第 1 輪產生的檔案（`fibonacci.txt`）會保留到第 2 輪，代理也會保留對話上下文。

你可以依需求獨立組合這兩個面向：

- **清除對話、保留檔案**：省略 `previous_interaction_id`，僅透過 `environment` 傳入環境 ID，即可在同一個工作區開啟全新對話。
- **保留對話、使用新工作區**：傳入 `previous_interaction_id`，並將 `environment="remote"` 設定為全新的沙箱。

### 自動上下文壓縮 {#automatic-context-compaction}

在長時間執行的多輪對話中，推理步驟、工具呼叫與大型檔案內容的原始記錄會快速累積，佔用大量上下文空間。為避免 token 上限錯誤並維持代理的專注度（防止「上下文腐化」），Managed Agents API 內建原生上下文壓縮步驟，會在大約 135k token 時自動執行。

## 串流回應 {#stream-response}

對於長時間執行的任務，你可以串流回應，即時查看代理的工作過程：


=== "Python"

      ```py
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      stream = client.interactions.create(
          agent="antigravity-preview-09-2026",
          input="Read Hacker News, summarize the top 5 stories, and save the results as a PDF.",
          environment="remote",
          stream=True,
      )

      for event in stream:
          print(event)
          if event.event_type == "step.stop" and event.usage:
              print(event.usage)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const stream = await client.interactions.create({
          agent: "antigravity-preview-09-2026",
          input: "Read Hacker News, summarize the top 5 stories, and save the results as a PDF.",
          environment: "remote",
          stream: true,
      });

      for await (const event of stream) {
          console.log(event);
          if (event.event_type === "step.stop" && event.usage) {
              console.log(event.usage);
          }
      }
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
      import com.google.genai.gaos.models.interactions.InteractionSSEStreamEvent;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.StepStop;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import com.google.genai.gaos.utils.EventStream;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("antigravity-preview-09-2026"))
          .input(InteractionsInput.of("Read Hacker News, summarize the top 5 stories, and save the results as a PDF."))
          .environment(CreateAgentInteractionEnvironment.of("remote"))
          .stream(true)
          .build();

      try (EventStream<InteractionSSEStreamEvent> stream =
          client.interactions.create(CreateInteractionRequestBody.of(params)).events()) {
        for (InteractionSSEStreamEvent event : stream) {
          System.out.println(event);
          if (event.data().isPresent() && event.data().get() instanceof StepStop stepStop) {
            stepStop.usage().ifPresent(System.out::println);
          }
        }
      }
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

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent:       interactions.AgentOption("antigravity-preview-09-2026"),
                  Input:       interactions.NewInteractionsInput("Read Hacker News, summarize the top 5 stories, and save the results as a PDF."),
                  Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment("remote")),
                  Stream:      genai.Ptr(true),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          stream := res.InteractionSSEStreamEvent
          defer stream.Close()

          for stream.Next() {
              event := stream.Value()
              fmt.Printf("%+v\n", event)
              if stepStop := event.GetDataStepStop(); stepStop != nil && stepStop.Usage != nil {
                  fmt.Printf("%+v\n", stepStop.Usage)
              }
          }
          if err := stream.Err(); err != nil {
              log.Fatal(err)
          }
      }
      ```

=== "C#"

      ```csharp
      using System.Text.Json;
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

      var response = await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = "antigravity-preview-09-2026",
          Input = InteractionsInput.CreateStr(
              "Read Hacker News, summarize the top 5 stories, and save the results as a PDF."),
          Environment = "remote",
          Stream = true,
      });

      if (response.InteractionSSEStreamEvent != null)
      {
          await foreach (var sseEvent in response.InteractionSSEStreamEvent)
          {
              Console.WriteLine(JsonSerializer.Serialize(sseEvent));
              var stepStop = sseEvent.GetDataStepStop();
              if (stepStop?.Usage != null)
              {
                  Console.WriteLine(JsonSerializer.Serialize(stepStop.Usage));
              }
          }
      }
      ```


=== "REST"

      ```shell
      curl -N -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "Content-Type: application/json" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -d '{
          "agent": "antigravity-preview-09-2026",
          "input": "Read Hacker News, summarize the top 5 stories, and save the results as a PDF.",
          "environment": "remote",
          "stream": true
      }'
      ```


串流會以步驟差異的形式回傳漸進式更新。當某個步驟完成時，
`step.stop` 事件會包含累計的使用統計。詳情請參閱
[串流指南](/docs/streaming/)。

## 從環境下載檔案 {#download-files}

當代理在沙箱內建立檔案（例如先前步驟中的 `fibonacci.txt` 與 `chart.png`）時，請使用 `client.environments.files` 列出並下載這些檔案：


=== "Python"

      ```py
      # List files in the workspace directory
      files = client.environments.files.list(
          environment=interaction.environment_id,
          path="workspace",
      )
      for file in files.files:
          print(f"{file.name} ({file.type}) - {file.path}")

      # Download chart.png created in the previous step
      content = client.environments.files.download(
          environment=interaction.environment_id,
          path="workspace/chart.png",
      )

      with open("chart.png", "wb") as f:
          f.write(content)
      ```

=== "JavaScript"

      ```javascript
      import * as fs from "fs";

      // List files in the workspace directory
      const files = await client.environments.files.list({
          environment: interaction.environment_id,
          path: "workspace",
      });
      for (const file of files.files || []) {
          console.log(`${file.name} (${file.type}) - ${file.path}`);
      }

      // Download chart.png created in the previous step
      const bytes = await client.environments.files.download({
          environment: interaction.environment_id,
          path: "workspace/chart.png",
      });

      fs.writeFileSync("chart.png", Buffer.from(bytes));
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.environments.EnvironmentFile;
      import com.google.genai.gaos.models.environments.GetEnvironmentFilesResponse;
      import com.google.genai.gaos.models.operations.GetEnvironmentFilesRequest;
      import java.nio.file.Files;
      import java.nio.file.Paths;
      import java.util.List;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
      String envId = "ENVIRONMENT_ID";

      // List files in the workspace directory
      GetEnvironmentFilesResponse files =
          client.environments.files()
              .list(
                  GetEnvironmentFilesRequest.builder()
                      .environment(envId)
                      .path("workspace")
                      .build())
              .getEnvironmentFilesResponse()
              .orElseThrow();
      for (EnvironmentFile file : files.files().orElse(List.of())) {
          System.out.println(
              file.name().orElse("")
                  + " ("
                  + file.type().map(t -> t.value()).orElse("")
                  + ") - "
                  + file.path().orElse(""));
      }

      // Download chart.png created in the previous step
      byte[] content = client.environments.files().download(envId, "workspace/chart.png");
      Files.write(Paths.get("chart.png"), content);
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"
          "os"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          envID := "ENVIRONMENT_ID"

          // List files in the workspace directory
          filesRes, err := client.Environments.Files.List(ctx, operations.GetEnvironmentFilesRequest{
              Environment: envID,
              Path:        "workspace",
          })
          if err != nil {
              log.Fatal(err)
          }
          if filesRes.GetEnvironmentFilesResponse != nil {
              for _, file := range filesRes.GetEnvironmentFilesResponse.Files {
                  fmt.Printf("%s (%s) - %s\n", *file.Name, *file.Type, *file.Path)
              }
          }

          // Download chart.png created in the previous step
          content, err := client.Environments.Files.Download(ctx, envID, "workspace/chart.png")
          if err != nil {
              log.Fatal(err)
          }
          if err := os.WriteFile("chart.png", content, 0644); err != nil {
              log.Fatal(err)
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Requests;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
      const string envId = "ENVIRONMENT_ID";

      // List files in the workspace directory
      var filesRes = await client.Environments.Files.ListAsync(
          envId,
          new GetEnvironmentFilesOptions { Path = "workspace" });

      foreach (var file in filesRes.GetEnvironmentFilesResponseValue?.Files ?? [])
      {
          Console.WriteLine($"{file.Name} ({file.Type}) - {file.Path}");
      }

      // Download chart.png created in the previous step
      var content = await client.Environments.Files.DownloadAsync(envId, "workspace/chart.png");
      await System.IO.File.WriteAllBytesAsync("chart.png", content);
      ```


=== "REST"

      ```shell
      ENV_ID="your_environment_id_here"

      # List files in the workspace directory
      curl -X GET "https://generativelanguage.googleapis.com/v1beta/environments/$ENV_ID/files/workspace" \
        -H "x-goog-api-key: $GEMINI_API_KEY"

      # Download chart.png created in the previous step
      curl -L -X GET "https://generativelanguage.googleapis.com/v1beta/environments/$ENV_ID/files/workspace/chart.png?alt=media" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -o chart.png
      ```


你也可以將整個目錄下載為 tar 壓縮檔，或使用 `client.environments.files.upload()` 將檔案與壓縮檔上傳至沙箱。詳情請參閱[管理環境中的檔案](/docs/agent-environment/#download-files-from-the-environment)。

## 儲存受管代理 {#save-managed-agent}

在前面的步驟中，我們使用預設的 Antigravity 代理，並以內嵌方式自訂設定。當你反覆調整好設定（指令、技能、模型選擇與環境）後，就可以將其儲存為可重複使用的受管代理。如此一來，你便能以 ID 呼叫代理，無須每次重複設定。

儲存代理時，請留意其架構與內嵌互動的對稱性：你會指定 `base_agent: "antigravity-preview-09-2026"`，並可傳入 `agent_config`，其中包含你所選的 `model`，做法與在
`interactions.create` 上相同。你還需要定義 `base_environment`（可從來源建立，或從既有環境分岔）。除了指令（`.agents/AGENTS.md`）與技能（`.agents/skills`）之外，你的 `base_environment` 還可以掛載確定性的 [hooks](/docs/agent-hooks/)（`.agents/hooks.json`），並附加伺服器管理的 [credentials](/docs/agent-credentials/)，讓密鑰絕不會以明文進入沙箱。代理在每次新的互動中，都會使用這個環境與模型設定。

**從來源建立**：以內嵌方式定義來源，或使用 GitHub、Cloud Storage 等其他來源。


=== "Python"

      ```py
      agent = client.agents.create(
          id="fibonacci-analyst",
          base_agent="antigravity-preview-09-2026",
          agent_config={
              "type": "antigravity",
              "model": "gemini-4-hydrogen",
          },
          system_instruction="You are a math analysis agent. Generate sequences, visualize them, and export results as PDF reports.",
          base_environment={
              "type": "remote",
              "sources": [
                  {
                      "type": "inline",
                      "target": ".agents/AGENTS.md",
                      "content": "Always include a chart and a summary table in your reports.",
                  },
                  {
                      "type": "repository",
                      "source": "https://github.com/your-org/skills",
                      "target": ".agents/skills"
                  }
              ],
          },
      )

      print(f"Saved agent: {agent.id}")
      ```

=== "JavaScript"

      ```javascript
      const agent = await client.agents.create({
          id: "fibonacci-analyst",
          base_agent: "antigravity-preview-09-2026",
          agent_config: {
              type: "antigravity",
              model: "gemini-4-hydrogen",
          },
          system_instruction: "You are a math analysis agent. Generate sequences, visualize them, and export results as PDF reports.",
          base_environment: {
              type: "remote",
              sources: [
                  {
                      type: "inline",
                      target: ".agents/AGENTS.md",
                      content: "Always include a chart and a summary table in your reports.",
                  },
                  {
                      type: "repository",
                      source: "https://github.com/your-org/skills",
                      target: ".agents/skills"
                  }
              ],
          },
      });

      console.log(`Saved agent: ${agent.id}`);
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.Agent;
      import com.google.genai.gaos.models.agents.AgentConfig;
      import com.google.genai.gaos.models.agents.BaseEnvironment;
      import com.google.genai.gaos.models.interactions.AntigravityAgentConfig;
      import com.google.genai.gaos.models.interactions.Environment;
      import com.google.genai.gaos.models.interactions.Source;
      import com.google.genai.gaos.models.interactions.SourceType;
      import java.util.List;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Environment env = Environment.builder()
          .sources(List.of(
              Source.builder()
                  .type(SourceType.INLINE)
                  .target(".agents/AGENTS.md")
                  .content("Always include a chart and a summary table in your reports.")
                  .build(),
              Source.builder()
                  .type(SourceType.REPOSITORY)
                  .source("https://github.com/your-org/skills")
                  .target(".agents/skills")
                  .build()
          ))
          .build();

      Agent agentParams = Agent.builder()
          .id("fibonacci-analyst")
          .baseAgent("antigravity-preview-09-2026")
          .agentConfig(AgentConfig.of(
              AntigravityAgentConfig.builder()
                  .model("gemini-4-hydrogen")
                  .build()
          ))
          .systemInstruction("You are a math analysis agent. Generate sequences, visualize them, and export results as PDF reports.")
          .baseEnvironment(BaseEnvironment.of(env))
          .build();

      Agent agent = client.agents.create(agentParams).agent().get();
      System.out.println("Saved agent: " + agent.id().orElse(""));
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/agents"
          "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          env := interactions.Environment{
              Sources: []interactions.Source{
                  {
                      Type:    interactions.SourceTypeInline.ToPointer(),
                      Target:  genai.Ptr(".agents/AGENTS.md"),
                      Content: genai.Ptr("Always include a chart and a summary table in your reports."),
                  },
                  {
                      Type:   interactions.SourceTypeRepository.ToPointer(),
                      Source: genai.Ptr("https://github.com/your-org/skills"),
                      Target: genai.Ptr(".agents/skills"),
                  },
              },
          }

          res, err := client.Agents.Create(ctx, operations.CreateAgentRequest{
              Body: agents.Agent{
                  ID:        genai.Ptr("fibonacci-analyst"),
                  BaseAgent: genai.Ptr("antigravity-preview-09-2026"),
                  AgentConfig: genai.Ptr(agents.NewAgentConfig(interactions.AntigravityAgentConfig{
                      Model: genai.Ptr("gemini-4-hydrogen"),
                  })),
                  SystemInstruction: genai.Ptr("You are a math analysis agent. Generate sequences, visualize them, and export results as PDF reports."),
                  BaseEnvironment:   genai.Ptr(agents.NewBaseEnvironment(env)),
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("Saved agent: %s\n", *res.Agent.ID)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

      var agent = (await client.Agents.CreateAsync(new Agent
      {
          Id = "fibonacci-analyst",
          BaseAgent = "antigravity-preview-09-2026",
          AgentConfig = new AntigravityAgentConfig
          {
              Model = "gemini-4-hydrogen",
          },
          SystemInstruction =
              "You are a math analysis agent. Generate sequences, visualize them, and export results as PDF reports.",
          BaseEnvironment = new EnvironmentConfig
          {
              Sources = new List<Source>
              {
                  new()
                  {
                      Type = SourceType.Inline,
                      Target = ".agents/AGENTS.md",
                      Content = "Always include a chart and a summary table in your reports.",
                  },
                  new()
                  {
                      Type = SourceType.Repository,
                      SourceValue = "https://github.com/your-org/skills",
                      Target = ".agents/skills",
                  },
              },
          },
      })).Agent!;

      Console.WriteLine($"Saved agent: {agent.Id}");
      ```


=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents" \
      -H "Content-Type: application/json" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -d '{
          "id": "fibonacci-analyst",
          "base_agent": "antigravity-preview-09-2026",
          "agent_config": {
              "type": "antigravity",
              "model": "gemini-4-hydrogen"
          },
          "system_instruction": "You are a math analysis agent. Generate sequences, visualize them, and export results as PDF reports.",
          "base_environment": {
              "type": "remote",
              "sources": [
                  {
                      "type": "inline",
                      "target": ".agents/AGENTS.md",
                      "content": "Always include a chart and a summary table in your reports."
                  },
                  {
                      "type": "repository",
                      "source": "https://github.com/your-org/skills",
                      "target": ".agents/skills"
                  }
              ]
          }
      }'
      ```


## 呼叫受管代理 {#invoke-managed-agent}

儲存受管代理後，即可以 ID 呼叫它。每次呼叫都會從基礎環境分岔，因此每次執行都從乾淨的狀態開始：


=== "Python"

      ```py
      result = client.interactions.create(
          agent="fibonacci-analyst",
          input="Generate the first 50 prime numbers, plot their distribution, and save a PDF report.",
          environment="remote",
      )

      print(result.output_text)
      ```

=== "JavaScript"

      ```javascript
      const result = await client.interactions.create({
          agent: "fibonacci-analyst",
          input: "Generate the first 50 prime numbers, plot their distribution, and save a PDF report.",
          environment: "remote",
      }, {
          timeout: 300_000,
      });

      console.log(result.output_text);
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("fibonacci-analyst"))
          .input(InteractionsInput.of("Generate the first 50 prime numbers, plot their distribution, and save a PDF report."))
          .environment(CreateAgentInteractionEnvironment.of("remote"))
          .build();

      Interaction result = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
      System.out.println(result.outputText().orElse(""));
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

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent:       interactions.AgentOption("fibonacci-analyst"),
                  Input:       interactions.NewInteractionsInput("Generate the first 50 prime numbers, plot their distribution, and save a PDF report."),
                  Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment("remote")),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }
          if res.Interaction.OutputText != nil {
              fmt.Println(*res.Interaction.OutputText)
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

      var result = (await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = "fibonacci-analyst",
          Input = InteractionsInput.CreateStr(
              "Generate the first 50 prime numbers, plot their distribution, and save a PDF report."),
          Environment = "remote",
      })).Interaction!;

      Console.WriteLine(result.OutputText);
      ```


=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "Content-Type: application/json" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -d '{
          "agent": "fibonacci-analyst",
          "environment": "remote",
          "input": "Generate the first 50 prime numbers, plot their distribution, and save a PDF report."
      }'
      ```


## 後續步驟 {#whats-next}

-   [Managed Agents Dashboard](/docs/aistudio-agents/#managed-agents-dashboard)：
    在 Google AI Studio 中觀察多輪 Interactions、就地編輯 Configuration、
    管理與執行排程 Triggers，並檢視沙箱檔案與 egress 規則。
- [Antigravity Agent](/docs/antigravity-agent/)：功能、模型選擇、預算控制、背景執行、排程觸發與定價。
- [建構 Managed Agents](/docs/custom-agents/)：以你自己的指令（`AGENTS.md`）、技能（`SKILL.md`）與自訂工具擴充 Antigravity。
- [Environments](/docs/agent-environment/)：檔案上傳與下載、環境變數、網路，以及環境生命週期 API。
- [Credentials](/docs/agent-credentials/)：將 API 金鑰與 OAuth2 token 儲存為伺服器管理的機密，由 egress proxy 注入。
- [Hooks](/docs/agent-hooks/)：執行確定性的 `pre_tool_execution` 與 `post_tool_execution` 防護機制與稽核指令碼。
- [Interactions API](/docs/interactions-overview/)：模型與代理背後的基礎 API。

