# 建構受管代理

Gemini API 上的受管代理可讓你以自己的指令、技能與資料擴充 Antigravity 代理。你可以在互動時[以內嵌方式自訂代理](/docs/custom-agents/#customize-inline)，[建立擁有持久沙箱環境的具狀態受管代理](/docs/custom-agents/#save-agent)，或定義具版本管理的[代理範本](/docs/custom-agents/#agent-templates)，為每位使用者或每個租戶產生彼此隔離的代理。

!!! warning " "

    **淘汰通知**（`base_environment`）：`base_environment` 欄位（位於 `POST /v1beta/agents` 上）已淘汰，預定於 **2027 年 1 月 15 日**移除。具備持久沙箱的具狀態代理請改用 `environment`（在 `agents.create` 上）；可重複使用的多使用者藍圖則請建立[代理範本](/docs/custom-agents/#agent-templates)。詳情請參閱[從 `base_environment` 遷移](/docs/custom-agents/#migrating-from-base-environment)。

## 自訂 Antigravity 代理 {#customize-inline}

建構自訂代理最快的方式，是在建立新互動時直接以內嵌方式傳入設定，無須任何註冊步驟。你可以透過以下幾種主要方式擴充代理：

* **[模型選取](/docs/antigravity-agent/#model-selection)**：透過 `agent_config` 選擇底層的 Gemini 模型（預設為 **Gemini Helium**，即 `gemini-helium`）。
* **系統指令**：透過 `system_instruction` 傳入內嵌文字，以塑造代理的行為。
* **工具**：覆寫預設工具（Code Execution、Search、URL Context）、註冊遠端 MCP 伺服器，或定義自訂函式（Function Calling）。
* **檔案與技能**：將 `AGENTS.md` 與 `SKILL.md` 等檔案掛載到環境中。

以下範例以內嵌方式傳入系統指令、`AGENTS.md` 檔案與一項技能：

=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      interaction = client.interactions.create(
          agent="antigravity-preview-09-2026",
          input="Analyze the Q1 revenue data and create a slide deck.",
          system_instruction="You are a data analyst. Always include visualizations and export results as PDF.",
          environment={
              "type": "remote",
              "sources": [
                  {
                      "type": "inline",
                      "target": ".agents/AGENTS.md",
                      "content": "Always use matplotlib for charts. Include a summary table in every report.",
                  },
                  {
                      "type": "inline",
                      "target": ".agents/skills/slide-maker/SKILL.md",
                      "content": "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
                  },
              ],
          },
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const interaction = await client.interactions.create({
          agent: "antigravity-preview-09-2026",
          input: "Analyze the Q1 revenue data and create a slide deck.",
          system_instruction: "You are a data analyst. Always include visualizations and export results as PDF.",
          environment: {
              type: "remote",
              sources: [
                  {
                      type: "inline",
                      target: ".agents/AGENTS.md",
                      content: "Always use matplotlib for charts. Include a summary table in every report.",
                  },
                  {
                      type: "inline",
                      target: ".agents/skills/slide-maker/SKILL.md",
                      content: "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
                  },
              ],
          },
      }, { timeout: 300000 });

      console.log(interaction.output_text);
      ```

=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
      -H "Content-Type: application/json" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -d '{
          "agent": "antigravity-preview-09-2026",
          "input": "Analyze the Q1 revenue data and create a slide deck.",
          "system_instruction": "You are a data analyst. Always include visualizations and export results as PDF.",
          "environment": {
              "type": "remote",
              "sources": [
                  {
                      "type": "inline",
                      "target": ".agents/AGENTS.md",
                      "content": "Always use matplotlib for charts. Include a summary table in every report."
                  },
                  {
                      "type": "inline",
                      "target": ".agents/skills/slide-maker/SKILL.md",
                      "content": "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results."
                  }
              ]
          }
      }'
      ```

      所有設定都在互動時定義，無須事先註冊任何內容。Antigravity 代理框架提供執行階段（程式碼執行、檔案管理、網頁存取），你的設定則疊加在其上。原始 REST 回應會傳回 `steps` 陣列（`model_output`、`thought` 與工具步驟），而非最上層的 `output_text` 欄位。SDK 會在用戶端計算 `output_text`。

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
      import com.google.genai.gaos.models.interactions.Environment;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Source;
      import com.google.genai.gaos.models.interactions.SourceType;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.util.List;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Environment env = Environment.builder()
          .sources(List.of(
              Source.builder()
                  .type(SourceType.INLINE)
                  .target(".agents/AGENTS.md")
                  .content("Always use matplotlib for charts. Include a summary table in every report.")
                  .build(),
              Source.builder()
                  .type(SourceType.INLINE)
                  .target(".agents/skills/slide-maker/SKILL.md")
                  .content("---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.")
                  .build()
          ))
          .build();

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("antigravity-preview-09-2026"))
          .input(InteractionsInput.of("Analyze the Q1 revenue data and create a slide deck."))
          .systemInstruction("You are a data analyst. Always include visualizations and export results as PDF.")
          .environment(CreateAgentInteractionEnvironment.of(env))
          .build();

      Interaction interaction = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
      System.out.println(interaction.outputText().orElse(""));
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

          env := interactions.Environment{
              Sources: []interactions.Source{
                  {
                      Type:    interactions.SourceTypeInline.ToPointer(),
                      Target:  genai.Ptr(".agents/AGENTS.md"),
                      Content: genai.Ptr("Always use matplotlib for charts. Include a summary table in every report."),
                  },
                  {
                      Type:    interactions.SourceTypeInline.ToPointer(),
                      Target:  genai.Ptr(".agents/skills/slide-maker/SKILL.md"),
                      Content: genai.Ptr("---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results."),
                  },
              },
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent:             interactions.AgentOption("antigravity-preview-09-2026"),
                  Input:             genai.Ptr(interactions.NewInteractionsInput("Analyze the Q1 revenue data and create a slide deck.")),
                  SystemInstruction: genai.Ptr("You are a data analyst. Always include visualizations and export results as PDF."),
                  Environment:       genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(env)),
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

      var response = await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = "antigravity-preview-09-2026",
          Input = InteractionsInput.CreateStr("Analyze the Q1 revenue data and create a slide deck."),
          SystemInstruction = "You are a data analyst. Always include visualizations and export results as PDF.",
          Environment = new EnvironmentConfig
          {
              Sources = new List<Source>
              {
                  new()
                  {
                      Type = SourceType.Inline,
                      Target = ".agents/AGENTS.md",
                      Content = "Always use matplotlib for charts. Include a summary table in every report.",
                  },
                  new()
                  {
                      Type = SourceType.Inline,
                      Target = ".agents/skills/slide-maker/SKILL.md",
                      Content = "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
                  },
              },
          },
      });

      Console.WriteLine(response.Interaction?.OutputText);
      ```

### 工具與系統指令 {#tools-and-system-instructions}

你可以使用 `system_instruction` 與 `tools` 參數，為特定互動自訂代理的行為與能力。

- **系統指令**：使用 `system_instruction` 參數傳入內嵌文字，以塑造代理的行為。這很適合你想在每次呼叫時調整的快速微調。`system_instruction` 與 `AGENTS.md` 具有加成效果；兩者同時存在時都會生效。
- **工具**：預設情況下，Antigravity 代理可存取 `code_execution`、`google_search` 與 `url_context`。傳入非空的 `tools` 清單會覆寫這份預設清單；傳入空清單（`[]`）則會回復為預設工具，而非停用工具。對於受管代理與範本上的 `google_search`，僅支援 `web_search`。你也可以註冊[遠端 MCP 伺服器](/docs/antigravity-agent/#mcp-servers)，或定義[自訂函式（函式呼叫）](/docs/antigravity-agent/#function-calling)，將代理連接到你自己的 API 與資料庫。如需可用工具的完整詳細資訊，請參閱 [Antigravity Agent：支援的工具](/docs/antigravity-agent/#supported-tools)。

### 以檔案為基礎的自訂方式 {#file-based-customization}

#### 代理目錄結構

雖然你可以透過內嵌方式傳入設定，但建議將代理的檔案整理在結構化的目錄中。這樣更容易管理、進行版本控制，並掛載到代理的環境中。

!!! note " "

      你也可以使用開放原始碼的 [Gemini API CLI](/docs/cli/)，直接從終端機建立與執行自訂代理，或連接本機沙箱環境。

典型的代理專案目錄如下：

```text
my-agent/
├── .agents/
│   ├── AGENTS.md        # Instructions on how the agent should operate
│   └── skills/          # Custom skills (subfolders with SKILL.md files)
│       └── slide-maker/
│           └── SKILL.md
└── workspace/           # Initial data files and knowledge
```

`AGENTS.md` 會由 Antigravity 執行階段從 `.agents/AGENTS.md`（解析為 `/.agents/AGENTS.md`）、`/workspace/AGENTS.md` 或 `/AGENTS.md` 載入，包含小寫的 `agents.md` 變體。技能僅會在 `.agents/skills/<skill-name>/SKILL.md`（解析為 `/.agents/skills/`）與 `/workspace/.agents/skills/<skill-name>/SKILL.md` 之下自動探索。直接放在根目錄 `skills/` 資料夾中的技能不會被自動探索。掛載 `target: "/"` 的來源會遭到拒絕。

#### AGENTS.md

代理在啟動時，會自動從環境載入 `.agents/AGENTS.md`（或 `/.agents/AGENTS.md`）、`/workspace/AGENTS.md` 或 `/AGENTS.md` 作為系統指令。`AGENTS.md` 適合用來撰寫長篇的人設定義、詳細準則，以及你想與程式碼一同納入版本控制的指令。

使用內嵌來源掛載 `AGENTS.md`：

=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      interaction = client.interactions.create(
          agent="antigravity-preview-09-2026",
          input="Analyze the Q1 revenue data and create a report.",
          system_instruction="You are a data analyst. Always include visualizations and export results as PDF.",
          environment={
              "type": "remote",
              "sources": [
                  {
                      "type": "inline",
                      "target": ".agents/AGENTS.md",
                      "content": "Always use matplotlib for charts. Include a summary table in every report.",
                  },
              ],
          },
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const interaction = await client.interactions.create({
          agent: "antigravity-preview-09-2026",
          input: "Analyze the Q1 revenue data and create a report.",
          system_instruction: "You are a data analyst. Always include visualizations and export results as PDF.",
          environment: {
              type: "remote",
              sources: [
                  {
                      type: "inline",
                      target: ".agents/AGENTS.md",
                      content: "Always use matplotlib for charts. Include a summary table in every report.",
                  },
              ],
          },
      }, { timeout: 300000 });

      console.log(interaction.output_text);
      ```

=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "agent": "antigravity-preview-09-2026",
            "input": "Analyze the Q1 revenue data and create a report.",
            "system_instruction": "You are a data analyst. Always include visualizations and export results as PDF.",
            "environment": {
                "type": "remote",
                "sources": [
                    {
                        "type": "inline",
                        "target": ".agents/AGENTS.md",
                        "content": "Always use matplotlib for charts. Include a summary table in every report."
                    }
                ]
            }
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
      import com.google.genai.gaos.models.interactions.Environment;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Source;
      import com.google.genai.gaos.models.interactions.SourceType;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.util.List;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Environment env = Environment.builder()
          .sources(List.of(
              Source.builder()
                  .type(SourceType.INLINE)
                  .target(".agents/AGENTS.md")
                  .content("Always use matplotlib for charts. Include a summary table in every report.")
                  .build()
          ))
          .build();

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("antigravity-preview-09-2026"))
          .input(InteractionsInput.of("Analyze the Q1 revenue data and create a report."))
          .systemInstruction("You are a data analyst. Always include visualizations and export results as PDF.")
          .environment(CreateAgentInteractionEnvironment.of(env))
          .build();

      Interaction interaction = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
      System.out.println(interaction.outputText().orElse(""));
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

          env := interactions.Environment{
              Sources: []interactions.Source{
                  {
                      Type:    interactions.SourceTypeInline.ToPointer(),
                      Target:  genai.Ptr(".agents/AGENTS.md"),
                      Content: genai.Ptr("Always use matplotlib for charts. Include a summary table in every report."),
                  },
              },
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent:             interactions.AgentOption("antigravity-preview-09-2026"),
                  Input:             genai.Ptr(interactions.NewInteractionsInput("Analyze the Q1 revenue data and create a report.")),
                  SystemInstruction: genai.Ptr("You are a data analyst. Always include visualizations and export results as PDF."),
                  Environment:       genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(env)),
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

      var response = await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = "antigravity-preview-09-2026",
          Input = InteractionsInput.CreateStr("Analyze the Q1 revenue data and create a report."),
          SystemInstruction = "You are a data analyst. Always include visualizations and export results as PDF.",
          Environment = new EnvironmentConfig
          {
              Sources = new List<Source>
              {
                  new()
                  {
                      Type = SourceType.Inline,
                      Target = ".agents/AGENTS.md",
                      Content = "Always use matplotlib for charts. Include a summary table in every report.",
                  },
              },
          },
      });

      Console.WriteLine(response.Interaction?.OutputText);
      ```

#### 技能：SKILL.md

技能是可擴充代理能力的檔案。將技能放在 `.agents/skills/<skill-name>/SKILL.md` 下，框架便會自動探索並註冊它們。

```text
.agents/
├── AGENTS.md
└── skills/
    └── slide-maker/
        └── SKILL.md
```

使用內嵌來源掛載技能：

=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      interaction = client.interactions.create(
          agent="antigravity-preview-09-2026",
          input="Create a presentation about our Q1 results.",
          system_instruction="You create presentations from data.",
          environment={
              "type": "remote",
              "sources": [
                  {
                      "type": "inline",
                      "target": ".agents/skills/slide-maker/SKILL.md",
                      "content": "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html",
                  },
              ],
          },
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const interaction = await client.interactions.create({
          agent: "antigravity-preview-09-2026",
          input: "Create a presentation about our Q1 results.",
          system_instruction: "You create presentations from data.",
          environment: {
              type: "remote",
              sources: [
                  {
                      type: "inline",
                      target: ".agents/skills/slide-maker/SKILL.md",
                      content: "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html",
                  },
              ],
          },
      }, { timeout: 300000 });

      console.log(interaction.output_text);
      ```

=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "agent": "antigravity-preview-09-2026",
            "input": "Create a presentation about our Q1 results.",
            "system_instruction": "You create presentations from data.",
            "environment": {
                "type": "remote",
                "sources": [
                    {
                        "type": "inline",
                        "target": ".agents/skills/slide-maker/SKILL.md",
                        "content": "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html"
                    }
                ]
            }
        }'
      ```

      從 `.agents/skills/`、`/.agents/skills/` 與 `/workspace/.agents/skills/` 載入的技能都會自動被探索到。

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
      import com.google.genai.gaos.models.interactions.Environment;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Source;
      import com.google.genai.gaos.models.interactions.SourceType;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.util.List;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Environment env = Environment.builder()
          .sources(List.of(
              Source.builder()
                  .type(SourceType.INLINE)
                  .target(".agents/skills/slide-maker/SKILL.md")
                  .content("---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html")
                  .build()
          ))
          .build();

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("antigravity-preview-09-2026"))
          .input(InteractionsInput.of("Create a presentation about our Q1 results."))
          .systemInstruction("You create presentations from data.")
          .environment(CreateAgentInteractionEnvironment.of(env))
          .build();

      Interaction interaction = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
      System.out.println(interaction.outputText().orElse(""));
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

          env := interactions.Environment{
              Sources: []interactions.Source{
                  {
                      Type:    interactions.SourceTypeInline.ToPointer(),
                      Target:  genai.Ptr(".agents/skills/slide-maker/SKILL.md"),
                      Content: genai.Ptr("---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html"),
                  },
              },
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent:             interactions.AgentOption("antigravity-preview-09-2026"),
                  Input:             genai.Ptr(interactions.NewInteractionsInput("Create a presentation about our Q1 results.")),
                  SystemInstruction: genai.Ptr("You create presentations from data."),
                  Environment:       genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(env)),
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

      var response = await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = "antigravity-preview-09-2026",
          Input = InteractionsInput.CreateStr("Create a presentation about our Q1 results."),
          SystemInstruction = "You create presentations from data.",
          Environment = new EnvironmentConfig
          {
              Sources = new List<Source>
              {
                  new()
                  {
                      Type = SourceType.Inline,
                      Target = ".agents/skills/slide-maker/SKILL.md",
                      Content = "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html",
                  },
              },
          },
      });

      Console.WriteLine(response.Interaction?.OutputText);
      ```

## 建立受管代理 {#save-agent}

反覆調整設定之後，你可以使用 `agents.create`（在 `v1beta` 上提供）建立具狀態的受管代理。傳入 `environment` 會立即佈建一個由該代理擁有的持久沙箱，並在 `agent.environment_id` 中傳回其 ID。後續與該代理的互動會自動重複使用該環境，跨多次執行保留檔案、已安裝的套件與工作區狀態，無須在每次呼叫時追蹤 `environment_id`。

!!! warning " "

    **每位使用者或每個租戶一個具狀態代理**：由於以 `environment` 建立的代理會在多次互動之間重複使用同一個持久沙箱，請勿讓多位終端使用者共用同一個具狀態代理執行個體。對於多使用者或多租戶應用程式，請定義[代理範本](/docs/custom-agents/#agent-templates)，並為每位使用者或每個工作區各建立一個代理。

建立受管代理時你指定的 `id`，在你的專案中必須是唯一的，長度至多 128 個字元，不得為 `"templates"`，且不得以保留前綴開頭（例如 `google-` 或 `gemini-`）。完整清單請參閱[代理 ID 限制](/docs/custom-agents/#agent-id-restrictions)。

!!! note " "

    平台會在閒置 7 天後刪除隨選（`ON_DEMAND`）代理環境，包括綁定至具狀態代理與範本代理的持久環境。由於代理的 `environment_id` 不可變更，且在到期時不會被清除或重新佈建，在不傳入 `environment` 的情況下呼叫已到期的代理會傳回 `404 NOT_FOUND`。如需復原，請刪除並重新建立代理。如需全新的即棄沙箱，請在範本代理上傳入 `environment="remote"`；在獨立代理上則請傳入明確的 `environment` 物件，以免遺失初始的 `network` 限制、`sources` 或 `env`。`environment`、`template` 與舊版 `base_environment` 無法在同一個 `agents.create` 要求中同時結合。

### 來自來源 {#from-sources}

指定 `id`、`base_agent`、`agent_config`、`system_instruction`，以及帶有來源的 `environment`。平台會佈建一個預先填入你的檔案的持久沙箱，並將其綁定至代理（`agent.environment_id`）。可用的來源類型（Git、GCS、inline）請參閱[環境](/docs/agent-environment/)。

=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      agent = client.agents.create(
          id="data-analyst",
          base_agent="antigravity-preview-09-2026",
          agent_config={
              "type": "antigravity",
              "model": "gemini-helium",
          },
          system_instruction="You are a data analyst. Always include visualizations and export results as PDF.",
          environment={
              "type": "remote",
              "sources": [
                  {
                      "type": "inline",
                      "target": ".agents/AGENTS.md",
                      "content": "Always use matplotlib for charts. Include a summary table in every report.",
                  },
                  {
                      "type": "inline",
                      "target": ".agents/skills/slide-maker/SKILL.md",
                      "content": "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
                  },
                  {
                      "type": "repository",
                      "source": "https://github.com/my-org/analysis-templates",
                      "target": "/workspace/templates",
                  },
              ],
          },
      )

      print(f"Created agent: {agent.id} (environment: {agent.environment_id})")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const agent = await client.agents.create({
          id: "data-analyst",
          base_agent: "antigravity-preview-09-2026",
          agent_config: {
              type: "antigravity",
              model: "gemini-helium",
          },
          system_instruction: "You are a data analyst. Always include visualizations and export results as PDF.",
          environment: {
              type: "remote",
              sources: [
                  {
                      type: "inline",
                      target: ".agents/AGENTS.md",
                      content: "Always use matplotlib for charts. Include a summary table in every report.",
                  },
                  {
                      type: "inline",
                      target: ".agents/skills/slide-maker/SKILL.md",
                      content: "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
                  },
                  {
                      type: "repository",
                      source: "https://github.com/my-org/analysis-templates",
                      target: "/workspace/templates",
                  },
              ],
          },
      });

      console.log(`Created agent: ${agent.id} (environment: ${agent.environment_id})`);
      ```

=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents" \
      -H "Content-Type: application/json" \
      -H "x-goog-api-key: $GEMINI_API_KEY" \
      -d '{
          "id": "data-analyst",
          "base_agent": "antigravity-preview-09-2026",
          "agent_config": {
              "type": "antigravity",
              "model": "gemini-helium"
          },
          "system_instruction": "You are a data analyst. Always include visualizations and export results as PDF.",
          "environment": {
              "type": "remote",
              "sources": [
                  {
                      "type": "inline",
                      "target": ".agents/AGENTS.md",
                      "content": "Always use matplotlib for charts. Include a summary table in every report."
                  },
                  {
                      "type": "inline",
                      "target": ".agents/skills/slide-maker/SKILL.md",
                      "content": "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results."
                  },
                  {
                      "type": "repository",
                      "source": "https://github.com/my-org/analysis-templates",
                      "target": "/workspace/templates"
                  }
              ]
          }
      }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.Agent;
      import com.google.genai.gaos.models.agents.AgentConfig;
      import com.google.genai.gaos.models.agents.AgentEnvironment;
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
                  .content("Always use matplotlib for charts. Include a summary table in every report.")
                  .build(),
              Source.builder()
                  .type(SourceType.INLINE)
                  .target(".agents/skills/slide-maker/SKILL.md")
                  .content("---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.")
                  .build(),
              Source.builder()
                  .type(SourceType.REPOSITORY)
                  .source("https://github.com/my-org/analysis-templates")
                  .target("/workspace/templates")
                  .build()
          ))
          .build();

      Agent agentParams = Agent.builder()
          .id("data-analyst")
          .baseAgent("antigravity-preview-09-2026")
          .agentConfig(AgentConfig.of(
              AntigravityAgentConfig.builder()
                  .model("gemini-helium")
                  .build()
          ))
          .systemInstruction("You are a data analyst. Always include visualizations and export results as PDF.")
          .environment(AgentEnvironment.of(env))
          .build();

      Agent agent = client.agents.create(agentParams).agent().get();
      System.out.println("Created agent: " + agent.id().orElse("")
          + " (environment: " + agent.environmentId().orElse("") + ")");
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
                      Content: genai.Ptr("Always use matplotlib for charts. Include a summary table in every report."),
                  },
                  {
                      Type:    interactions.SourceTypeInline.ToPointer(),
                      Target:  genai.Ptr(".agents/skills/slide-maker/SKILL.md"),
                      Content: genai.Ptr("---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results."),
                  },
                  {
                      Type:   interactions.SourceTypeRepository.ToPointer(),
                      Source: genai.Ptr("https://github.com/my-org/analysis-templates"),
                      Target: genai.Ptr("/workspace/templates"),
                  },
              },
          }

          res, err := client.Agents.Create(ctx, operations.CreateAgentRequest{
              Body: agents.Agent{
                  ID:        genai.Ptr("data-analyst"),
                  BaseAgent: genai.Ptr("antigravity-preview-09-2026"),
                  AgentConfig: genai.Ptr(agents.NewAgentConfig(interactions.AntigravityAgentConfig{
                      Model: genai.Ptr("gemini-helium"),
                  })),
                  SystemInstruction: genai.Ptr("You are a data analyst. Always include visualizations and export results as PDF."),
                  Environment:       genai.Ptr(agents.NewAgentEnvironment(env)),
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("Created agent: %s (environment: %s)\n", *res.Agent.ID, *res.Agent.EnvironmentID)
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
          Id = "data-analyst",
          BaseAgent = "antigravity-preview-09-2026",
          AgentConfig = new AntigravityAgentConfig
          {
              Model = "gemini-helium",
          },
          SystemInstruction = "You are a data analyst. Always include visualizations and export results as PDF.",
          Environment = new EnvironmentConfig
          {
              Sources = new List<Source>
              {
                  new()
                  {
                      Type = SourceType.Inline,
                      Target = ".agents/AGENTS.md",
                      Content = "Always use matplotlib for charts. Include a summary table in every report.",
                  },
                  new()
                  {
                      Type = SourceType.Inline,
                      Target = ".agents/skills/slide-maker/SKILL.md",
                      Content = "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
                  },
                  new()
                  {
                      Type = SourceType.Repository,
                      SourceValue = "https://github.com/my-org/analysis-templates",
                      Target = "/workspace/templates",
                  },
              },
          },
      })).Agent!;

      Console.WriteLine($"Created agent: {agent.Id} (environment: {agent.EnvironmentId})");
      ```

### 來自既有環境（複製） {#from-existing-environment}

先使用基礎 Antigravity 代理反覆調整，直到環境就緒（套件已安裝、檔案已就位），再將其 `environment_id` 傳入 `environment`。平台會將該就緒的隨選環境複製為一個由代理擁有的新持久環境（`agent.environment_id`）。來源環境必須是就緒的 `ON_DEMAND` 環境，且不含網路出口的 `credential` 或 `transform` 規則。複製帶有網路憑證或標頭轉換的環境會傳回 `400 INVALID_ARGUMENT`。

=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      # Step 1: set up the environment interactively
      interaction = client.interactions.create(
          agent="antigravity-preview-09-2026",
          input="Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py.",
          environment="remote",
      )

      # Step 2: copy that environment into a stateful managed agent
      agent = client.agents.create(
          id="my-data-analyst",
          base_agent="antigravity-preview-09-2026",
          system_instruction="You are a data analyst. Use the template at /workspace/template.py for all reports.",
          environment=interaction.environment_id,
      )

      print(f"Created agent: {agent.id} (environment: {agent.environment_id})")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const interaction = await client.interactions.create({
          agent: "antigravity-preview-09-2026",
          input: "Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py.",
          environment: "remote",
      }, { timeout: 300000 });

      const agent = await client.agents.create({
          id: "my-data-analyst",
          base_agent: "antigravity-preview-09-2026",
          system_instruction: "You are a data analyst. Use the template at /workspace/template.py for all reports.",
          environment: interaction.environment_id,
      });

      console.log(`Created agent: ${agent.id} (environment: ${agent.environment_id})`);
      ```

=== "REST"

      ```shell
      # Step 1: set up the environment interactively
      RESPONSE=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "agent": "antigravity-preview-09-2026",
            "input": "Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py.",
            "environment": "remote"
        }')

      ENVIRONMENT_ID=$(echo "$RESPONSE" | jq -r '.environment_id')

      # Step 2: copy that environment into a stateful managed agent
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d "{
            \"id\": \"my-data-analyst\",
            \"base_agent\": \"antigravity-preview-09-2026\",
            \"system_instruction\": \"You are a data analyst. Use the template at /workspace/template.py for all reports.\",
            \"environment\": \"$ENVIRONMENT_ID\"
        }"
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.Agent;
      import com.google.genai.gaos.models.agents.AgentEnvironment;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      // Step 1: set up the environment interactively
      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("antigravity-preview-09-2026"))
          .input(InteractionsInput.of("Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py."))
          .environment(CreateAgentInteractionEnvironment.of("remote"))
          .build();

      Interaction interaction = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      // Step 2: copy that environment into a stateful managed agent
      Agent agentParams = Agent.builder()
          .id("my-data-analyst")
          .baseAgent("antigravity-preview-09-2026")
          .systemInstruction("You are a data analyst. Use the template at /workspace/template.py for all reports.")
          .environment(AgentEnvironment.of(interaction.environmentId().orElse("")))
          .build();

      Agent agent = client.agents.create(agentParams).agent().get();
      System.out.println("Created agent: " + agent.id().orElse("")
          + " (environment: " + agent.environmentId().orElse("") + ")");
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

          // Step 1: set up the environment interactively
          intRes, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent:       interactions.AgentOption("antigravity-preview-09-2026"),
                  Input:       genai.Ptr(interactions.NewInteractionsInput("Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py.")),
                  Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment("remote")),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }
          interaction := intRes.Interaction

          // Step 2: copy that environment into a stateful managed agent
          agentRes, err := client.Agents.Create(ctx, operations.CreateAgentRequest{
              Body: agents.Agent{
                  ID:                genai.Ptr("my-data-analyst"),
                  BaseAgent:         genai.Ptr("antigravity-preview-09-2026"),
                  SystemInstruction: genai.Ptr("You are a data analyst. Use the template at /workspace/template.py for all reports."),
                  Environment:       genai.Ptr(agents.NewAgentEnvironment(*interaction.EnvironmentID)),
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("Created agent: %s (environment: %s)\n", *agentRes.Agent.ID, *agentRes.Agent.EnvironmentID)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

      // Step 1: set up the environment interactively
      var interaction = (await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = "antigravity-preview-09-2026",
          Input = InteractionsInput.CreateStr(
              "Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py."),
          Environment = "remote",
      })).Interaction!;

      // Step 2: copy that environment into a stateful managed agent
      var agent = (await client.Agents.CreateAsync(new Agent
      {
          Id = "my-data-analyst",
          BaseAgent = "antigravity-preview-09-2026",
          SystemInstruction = "You are a data analyst. Use the template at /workspace/template.py for all reports.",
          Environment = interaction.EnvironmentId,
      })).Agent!;

      Console.WriteLine($"Created agent: {agent.Id} (environment: {agent.EnvironmentId})");
      ```

### 搭配網路規則 {#with-network-rules}

建立受管代理時，你可以限制對外存取，或注入憑證。如需允許清單結構定義、憑證模式與萬用字元的完整說明，請參閱[環境：網路設定](/docs/agent-environment/#network-configuration)。

在允許清單規則上以 ID 參照已儲存的[憑證](/docs/agent-credentials/)（`"credential": "github-production"`），egress proxy 便會在要求發出時注入機密，因此機密永遠不會出現在你的代理定義中。本範例改以 `transform` 內嵌設定標頭。proxy 對這兩種形式採用相同的處理方式，而使用憑證還能讓你在多個代理之間重複使用同一份機密，並在單一位置進行輪替。

以下範例建立一個 `issue-resolver` 代理，該代理只能存取 GitHub 與 PyPI，並為 GitHub 注入憑證：

=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      agent = client.agents.create(
          id="issue-resolver",
          base_agent="antigravity-preview-09-2026",
          system_instruction="You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.",
          environment={
              "type": "remote",
              "sources": [
                  {
                      "type": "repository",
                      "source": "https://github.com/my-org/backend",
                      "target": "/workspace/repo",
                  }
              ],
              "network": {
                  "allowlist": [
                      {
                          "domain": "api.github.com",
                          "transform": {
                              "Authorization": "Basic YOUR_BASE64_TOKEN"
                          },
                      },
                      {"domain": "pypi.org"},
                  ]
              },
          },
      )

      print(f"Created issue-resolver agent: {agent.id} (environment: {agent.environment_id})")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const agent = await client.agents.create({
          id: "issue-resolver",
          base_agent: "antigravity-preview-09-2026",
          system_instruction: "You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.",
          environment: {
              type: "remote",
              sources: [
                  {
                      type: "repository",
                      source: "https://github.com/my-org/backend",
                      target: "/workspace/repo",
                  }
              ],
              network: {
                  allowlist: [
                      {
                          domain: "api.github.com",
                          transform: {
                              "Authorization": "Basic YOUR_BASE64_TOKEN"
                          },
                      },
                      { domain: "pypi.org" },
                  ]
              }
          },
      });

      console.log(`Created issue-resolver agent: ${agent.id} (environment: ${agent.environment_id})`);
      ```

=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "id": "issue-resolver",
            "base_agent": "antigravity-preview-09-2026",
            "system_instruction": "You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.",
            "environment": {
                "type": "remote",
                "sources": [
                    {
                        "type": "repository",
                        "source": "https://github.com/my-org/backend",
                        "target": "/workspace/repo"
                    }
                ],
                "network": {
                    "allowlist": [
                        {
                            "domain": "api.github.com",
                            "transform": {
                                "Authorization": "Basic YOUR_BASE64_TOKEN"
                            }
                        },
                        {"domain": "pypi.org"}
                    ]
                }
            }
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.Agent;
      import com.google.genai.gaos.models.agents.AgentEnvironment;
      import com.google.genai.gaos.models.interactions.Allowlist;
      import com.google.genai.gaos.models.interactions.AllowlistEntry;
      import com.google.genai.gaos.models.interactions.Environment;
      import com.google.genai.gaos.models.interactions.EnvironmentNetworkEgressAllowlist;
      import com.google.genai.gaos.models.interactions.Network;
      import com.google.genai.gaos.models.interactions.Source;
      import com.google.genai.gaos.models.interactions.SourceType;
      import com.google.genai.gaos.models.interactions.Transform;
      import java.util.List;
      import java.util.Map;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Environment env = Environment.builder()
          .sources(List.of(
              Source.builder()
                  .type(SourceType.REPOSITORY)
                  .source("https://github.com/my-org/backend")
                  .target("/workspace/repo")
                  .build()
          ))
          .network(Network.of(
              EnvironmentNetworkEgressAllowlist.builder()
                  .allowlist(Allowlist.of(List.of(
                      AllowlistEntry.builder()
                          .domain("api.github.com")
                          .transform(Transform.of(Map.of(
                              "Authorization", "Basic YOUR_BASE64_TOKEN"
                          )))
                          .build(),
                      AllowlistEntry.builder().domain("pypi.org").build()
                  )))
                  .build()
          ))
          .build();

      Agent agentParams = Agent.builder()
          .id("issue-resolver")
          .baseAgent("antigravity-preview-09-2026")
          .systemInstruction("You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.")
          .environment(AgentEnvironment.of(env))
          .build();

      Agent agent = client.agents.create(agentParams).agent().get();
      System.out.println("Created issue-resolver agent: " + agent.id().orElse("")
          + " (environment: " + agent.environmentId().orElse("") + ")");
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
                      Type:   interactions.SourceTypeRepository.ToPointer(),
                      Source: genai.Ptr("https://github.com/my-org/backend"),
                      Target: genai.Ptr("/workspace/repo"),
                  },
              },
              Network: genai.Ptr(interactions.NewNetwork(interactions.EnvironmentNetworkEgressAllowlist{
                  Allowlist: genai.Ptr(interactions.NewAllowlist([]interactions.AllowlistEntry{
                      {
                          Domain: "api.github.com",
                          Transform: genai.Ptr(interactions.NewTransform(map[string]string{
                              "Authorization": "Basic YOUR_BASE64_TOKEN",
                          })),
                      },
                      {
                          Domain: "pypi.org",
                      },
                  })),
              })),
          }

          res, err := client.Agents.Create(ctx, operations.CreateAgentRequest{
              Body: agents.Agent{
                  ID:                genai.Ptr("issue-resolver"),
                  BaseAgent:         genai.Ptr("antigravity-preview-09-2026"),
                  SystemInstruction: genai.Ptr("You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR."),
                  Environment:       genai.Ptr(agents.NewAgentEnvironment(env)),
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("Created issue-resolver agent: %s (environment: %s)\n", *res.Agent.ID, *res.Agent.EnvironmentID)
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
          Id = "issue-resolver",
          BaseAgent = "antigravity-preview-09-2026",
          SystemInstruction =
              "You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.",
          Environment = new EnvironmentConfig
          {
              Sources = new List<Source>
              {
                  new()
                  {
                      Type = SourceType.Repository,
                      SourceValue = "https://github.com/my-org/backend",
                      Target = "/workspace/repo",
                  },
              },
              Network = new EnvironmentNetworkEgressAllowlist
              {
                  Allowlist = new List<AllowlistEntry>
                  {
                      new()
                      {
                          Domain = "api.github.com",
                          Transform = new Dictionary<string, string>
                          {
                              ["Authorization"] = "Basic YOUR_BASE64_TOKEN",
                          },
                      },
                      new() { Domain = "pypi.org" },
                  },
              },
          },
      })).Agent!;

      Console.WriteLine($"Created issue-resolver agent: {agent.Id} (environment: {agent.EnvironmentId})");
      ```

## 呼叫代理 {#invoke-agent}

使用 `interactions.create` 以 ID 呼叫你的受管代理。省略 `environment`，即可自動回復代理所綁定的環境，讓檔案與套件在多次互動之間持續保留。

!!! note " "

    想回復具狀態代理的持久沙箱時，請一律省略 `environment`。傳入 `environment="remote"` 會建立全新的單次互動沙箱，而非回復所綁定的環境（獨立代理與範本代理皆然）。在以 `environment` 建立的獨立代理上，傳入 `environment="remote"` 會建立空沙箱，不含代理初始的 `sources`、`env` 或 `network` 規則。若想在全新的單次互動沙箱中保留這些設定，請使用[代理範本](/docs/custom-agents/#agent-templates)，或在每次呼叫時傳入明確的內嵌 `environment` 物件。

=== "Python"

      ```python
      result = client.interactions.create(
          agent="data-analyst",
          input="Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck.",
      )

      print(result.output_text)
      ```

=== "JavaScript"

      ```javascript
      const result = await client.interactions.create({
          agent: "data-analyst",
          input: "Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck.",
      }, { timeout: 300000 });

      console.log(result.output_text);
      ```

=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "agent": "data-analyst",
            "input": "Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck."
        }'
      ```

      如需多輪對話與串流的說明，請參閱[快速入門](/docs/managed-agents-quickstart/)。傳入 `previous_interaction_id` 即可延續對話串；代理所綁定的環境會自動重複使用。

      受管代理也支援背景執行與取消。如需詳細資訊與程式碼範例，請參閱 [Antigravity Agent：背景執行](/docs/antigravity-agent/#background-execution)。

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("data-analyst"))
          .input(InteractionsInput.of("Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck."))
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
                  Agent: interactions.AgentOption("data-analyst"),
                  Input: genai.Ptr(interactions.NewInteractionsInput("Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck.")),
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
          Agent = "data-analyst",
          Input = InteractionsInput.CreateStr(
              "Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck."),
      })).Interaction!;

      Console.WriteLine(result.OutputText);
      ```

## 在呼叫時覆寫設定 {#overriding-configuration}

覆寫代理預設的 `system_instruction`、`tools` 或 `agent_config.model`，僅供單次執行使用，不會變更已儲存的代理定義。其他 `agent_config` 欄位無法覆寫。`system_instruction` 與 `tools` 的覆寫僅適用於新的回合；搭配 `previous_interaction_id` 變更這兩者會傳回 `400 INVALID_ARGUMENT`。你也可以更新所綁定環境的 `network` 規則，方式是傳入其 `environment_id`。在獨立的具狀態代理上，此更新會持續套用到後續回合。在範本代理上，後續省略 `environment` 的回合會重新套用範本的網路規則。

### 覆寫系統指令與工具 {#override-system-instruction}

=== "Python"

      ```python
      result = client.interactions.create(
          agent="data-analyst",
          input="Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table.",
          system_instruction="You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.",
          tools=[{"type": "code_execution"}], # Override to only use code execution
      )
      print(result.output_text)
      ```

=== "JavaScript"

      ```javascript
      const result = await client.interactions.create({
          agent: "data-analyst",
          input: "Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table.",
          system_instruction: "You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.",
          tools: [{ type: "code_execution" }], // Override to only use code execution
      }, { timeout: 300000 });

      console.log(result.output_text);
      ```

=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "agent": "data-analyst",
            "input": "Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table.",
            "system_instruction": "You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.",
            "tools": [{"type": "code_execution"}]
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CodeExecution;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.util.List;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("data-analyst"))
          .input(InteractionsInput.of("Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table."))
          .systemInstruction("You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.")
          .tools(List.of(CodeExecution.builder().build())) // Override to only use code execution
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
                  Agent:             interactions.AgentOption("data-analyst"),
                  Input:             genai.Ptr(interactions.NewInteractionsInput("Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table.")),
                  SystemInstruction: genai.Ptr("You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides."),
                  Tools:             []interactions.Tool{interactions.NewTool(interactions.CodeExecution{})}, // Override to only use code execution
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
          Agent = "data-analyst",
          Input = InteractionsInput.CreateStr(
              "Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table."),
          SystemInstruction =
              "You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.",
          Tools = new List<Tool> { Tool.CreateCodeExecution(new CodeExecution()) }, // Override to only use code execution
      })).Interaction!;

      Console.WriteLine(result.OutputText);
      ```

### 覆寫網路設定（重新整理憑證） {#override-network}

輪替 token 或 API 金鑰的建議方式，是在代理的環境上參照已儲存的[憑證](/docs/agent-credentials/)。以 `PATCH` 輪替憑證後，所有參照它的代理都會在下一次執行時自動更新，無須在呼叫時進行任何覆寫。

如果你的受管代理改用內嵌的網路憑證，請傳入一個 `environment` 物件，其中同時包含代理所綁定的 `environment_id` 與新的 `network` 設定。在**獨立的具狀態代理**（以 `environment` 建立）上，更新所綁定環境的 `network` 會將這些網路規則持續套用到後續回合。在**範本代理**上，呼叫時的 `network` 覆寫僅適用於該回合；後續省略 `environment` 的回合會重新套用範本的網路設定，若範本未定義網路設定，則會清除已儲存的網路規則。請改為更新範本，或使用已儲存的憑證。

!!! warning " "

    更新獨立代理的內嵌網路規則時，請一律包含 `environment_id`（取自 `agent.environment_id`）。傳入 `environment` 物件但不含 `environment_id`，會建立一個全新的空沙箱，不含代理的存放區、檔案或已安裝套件。

=== "Python"

      ```python
      # Look up the agent's bound environment_id (or reuse agent.environment_id from create)
      env_id = client.agents.get(id="issue-resolver").environment_id

      # Update inline network credentials on the bound sandbox (persists to later turns)
      result = client.interactions.create(
          agent="issue-resolver",
          input="Fix issue #42 and open a PR.",
          environment={
              "type": "remote",
              "environment_id": env_id,
              "network": {
                  "allowlist": [
                      {
                          "domain": "api.github.com",
                          "transform": {
                              "Authorization": "Bearer ghp_REFRESHED_TOKEN"
                          },
                      },
                      {"domain": "pypi.org"},
                  ]
              },
          },
      )

      print(result.output_text)
      ```

=== "JavaScript"

      ```javascript
      // Look up the agent's bound environment_id (or reuse agent.environment_id from create)
      const envId = (await client.agents.get("issue-resolver")).environment_id;

      // Update inline network credentials on the bound sandbox (persists to later turns)
      const result = await client.interactions.create({
          agent: "issue-resolver",
          input: "Fix issue #42 and open a PR.",
          environment: {
              type: "remote",
              environment_id: envId,
              network: {
                  allowlist: [
                      {
                          domain: "api.github.com",
                          transform: {
                              "Authorization": "Bearer ghp_REFRESHED_TOKEN"
                          },
                      },
                      { domain: "pypi.org" },
                  ]
              },
          },
      }, { timeout: 300000 });

      console.log(result.output_text);
      ```

=== "REST"

      ```shell
      # Replace $ENV_ID with the agent's bound environment_id from GET /v1beta/agents/issue-resolver
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "agent": "issue-resolver",
            "input": "Fix issue #42 and open a PR.",
            "environment": {
                "type": "remote",
                "environment_id": "'"$ENV_ID"'",
                "network": {
                    "allowlist": [
                        {
                            "domain": "api.github.com",
                            "transform": {
                                "Authorization": "Bearer ghp_REFRESHED_TOKEN"
                            }
                        },
                        {"domain": "pypi.org"}
                    ]
                }
            }
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.Allowlist;
      import com.google.genai.gaos.models.interactions.AllowlistEntry;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
      import com.google.genai.gaos.models.interactions.Environment;
      import com.google.genai.gaos.models.interactions.EnvironmentNetworkEgressAllowlist;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Network;
      import com.google.genai.gaos.models.interactions.Transform;
      import com.google.genai.gaos.models.operations.CreateInteractionRequest;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import com.google.genai.gaos.models.operations.GetAgentRequest;
      import java.util.List;
      import java.util.Map;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      // Look up the agent's bound environment_id (or reuse agent.environmentId() from create)
      String envId = client.agents.get(GetAgentRequest.builder().id("issue-resolver").build())
          .agent().get().environmentId().orElseThrow();

      // Update inline network credentials on the bound sandbox (persists to later turns)
      Environment env = Environment.builder()
          .environmentId(envId)
          .network(Network.of(
              EnvironmentNetworkEgressAllowlist.builder()
                  .allowlist(Allowlist.of(List.of(
                      AllowlistEntry.builder()
                          .domain("api.github.com")
                          .transform(Transform.of(Map.of(
                              "Authorization", "Bearer ghp_REFRESHED_TOKEN"
                          )))
                          .build(),
                      AllowlistEntry.builder().domain("pypi.org").build()
                  )))
                  .build()
          ))
          .build();

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of("issue-resolver"))
          .input(InteractionsInput.of("Fix issue #42 and open a PR."))
          .environment(CreateAgentInteractionEnvironment.of(env))
          .build();

      Interaction result = client.interactions.create(
          CreateInteractionRequest.builder()
              .body(CreateInteractionRequestBody.of(params))
              .build()
      ).interaction().get();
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

          // Look up the agent's bound environment_id (or reuse agent.EnvironmentID from create)
          agentRes, err := client.Agents.Get(ctx, operations.GetAgentRequest{ID: "issue-resolver"})
          if err != nil {
              log.Fatal(err)
          }
          if agentRes.Agent == nil || agentRes.Agent.EnvironmentID == nil {
              log.Fatal("agent has no bound environment_id")
          }

          // Update inline network credentials on the bound sandbox (persists to later turns)
          env := interactions.Environment{
              EnvironmentID: agentRes.Agent.EnvironmentID,
              Network: genai.Ptr(interactions.NewNetwork(interactions.EnvironmentNetworkEgressAllowlist{
                  Allowlist: genai.Ptr(interactions.NewAllowlist([]interactions.AllowlistEntry{
                      {
                          Domain: "api.github.com",
                          Transform: genai.Ptr(interactions.NewTransform(map[string]string{
                              "Authorization": "Bearer ghp_REFRESHED_TOKEN",
                          })),
                      },
                      {
                          Domain: "pypi.org",
                      },
                  })),
              })),
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent:       interactions.AgentOption("issue-resolver"),
                  Input:       genai.Ptr(interactions.NewInteractionsInput("Fix issue #42 and open a PR.")),
                  Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(env)),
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

      // Look up the agent's bound environment_id (or reuse agent.EnvironmentId from create)
      var envId = (await client.Agents.GetAsync("issue-resolver")).Agent!.EnvironmentId;

      // Update inline network credentials on the bound sandbox (persists to later turns)
      var result = (await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = "issue-resolver",
          Input = InteractionsInput.CreateStr("Fix issue #42 and open a PR."),
          Environment = new EnvironmentConfig
          {
              EnvironmentId = envId,
              Network = new EnvironmentNetworkEgressAllowlist
              {
                  Allowlist = new List<AllowlistEntry>
                  {
                      new()
                      {
                          Domain = "api.github.com",
                          Transform = new Dictionary<string, string>
                          {
                              ["Authorization"] = "Bearer ghp_REFRESHED_TOKEN",
                          },
                      },
                      new() { Domain = "pypi.org" },
                  },
              },
          },
      })).Interaction!;

      Console.WriteLine(result.OutputText);
      ```

## 代理範本 {#agent-templates}

**代理範本**（`/v1beta/agents/templates`）是可重複使用且具版本管理的藍圖，用於建立多個彼此隔離的具狀態代理（例如為每位客戶、使用者或專案各建立一個代理）。範本本身不會直接執行任何內容；你需要從範本實例化出具狀態代理，每個代理都有自己的持久環境。

每次更新範本都會建立一個新的不可變版本（`<id>@v1`、`<id>@v2`，依此類推）。從範本實例化代理時，你可以將其釘選至確切版本（`video-agent@v1`），或追蹤最新版本（`video-agent@latest`，或不加後綴的 `video-agent`）。

### 從零建立範本 {#create-template}

使用 `agents.templates.create` 定義範本。回應會傳回所建立的範本，並附上 `@v1` 版本後綴。

=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      template = client.agents.templates.create(
          id="support-assistant",
          description="Reusable customer support agent blueprint",
          base_agent="antigravity-preview-09-2026",
          agent_config={
              "type": "antigravity",
              "model": "gemini-helium",
          },
          system_instruction="You are a customer support specialist. Keep replies concise and cite ticket IDs.",
          environment={
              "type": "remote",
              "sources": [
                  {
                      "type": "inline",
                      "target": ".agents/AGENTS.md",
                      "content": "Always verify account details before proposing billing adjustments.",
                  },
              ],
          },
      )

      print(f"Created template: {template.id}")  # support-assistant@v1
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

      const template = await client.agents.templates.create({
          id: "support-assistant",
          description: "Reusable customer support agent blueprint",
          base_agent: "antigravity-preview-09-2026",
          agent_config: {
              type: "antigravity",
              model: "gemini-helium",
          },
          system_instruction: "You are a customer support specialist. Keep replies concise and cite ticket IDs.",
          environment: {
              type: "remote",
              sources: [
                  {
                      type: "inline",
                      target: ".agents/AGENTS.md",
                      content: "Always verify account details before proposing billing adjustments.",
                  },
              ],
          },
      });

      console.log(`Created template: ${template.id}`); // support-assistant@v1
      ```

=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents/templates" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "id": "support-assistant",
            "description": "Reusable customer support agent blueprint",
            "base_agent": "antigravity-preview-09-2026",
            "agent_config": {
                "type": "antigravity",
                "model": "gemini-helium"
            },
            "system_instruction": "You are a customer support specialist. Keep replies concise and cite ticket IDs.",
            "environment": {
                "type": "remote",
                "sources": [
                    {
                        "type": "inline",
                        "target": ".agents/AGENTS.md",
                        "content": "Always verify account details before proposing billing adjustments."
                    }
                ]
            }
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.AgentConfig;
      import com.google.genai.gaos.models.agents.AgentTemplate;
      import com.google.genai.gaos.models.agents.AgentTemplateCreateParams;
      import com.google.genai.gaos.models.interactions.AntigravityAgentConfig;
      import com.google.genai.gaos.models.interactions.Environment;
      import com.google.genai.gaos.models.interactions.Source;
      import com.google.genai.gaos.models.interactions.SourceType;
      import com.google.genai.gaos.models.operations.CreateAgentTemplateRequest;
      import java.util.List;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Environment env = Environment.builder()
          .sources(List.of(
              Source.builder()
                  .type(SourceType.INLINE)
                  .target(".agents/AGENTS.md")
                  .content("Always verify account details before proposing billing adjustments.")
                  .build()
          ))
          .build();

      AgentTemplateCreateParams params = AgentTemplateCreateParams.builder()
          .id("support-assistant")
          .description("Reusable customer support agent blueprint")
          .baseAgent("antigravity-preview-09-2026")
          .agentConfig(AgentConfig.of(
              AntigravityAgentConfig.builder()
                  .model("gemini-helium")
                  .build()
          ))
          .systemInstruction("You are a customer support specialist. Keep replies concise and cite ticket IDs.")
          .environment(env)
          .build();

      AgentTemplate template = client.agents.templates()
          .create(CreateAgentTemplateRequest.builder().body(params).build())
          .agentTemplate().get();
      System.out.println("Created template: " + template.id().orElse(""));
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

          res, err := client.Agents.Templates.Create(ctx, operations.CreateAgentTemplateRequest{
              Body: agents.AgentTemplateCreateParams{
                  ID:          genai.Ptr("support-assistant"),
                  Description: genai.Ptr("Reusable customer support agent blueprint"),
                  BaseAgent:   genai.Ptr("antigravity-preview-09-2026"),
                  AgentConfig: genai.Ptr(agents.NewAgentConfig(interactions.AntigravityAgentConfig{
                      Model: genai.Ptr("gemini-helium"),
                  })),
                  SystemInstruction: genai.Ptr("You are a customer support specialist. Keep replies concise and cite ticket IDs."),
                  Environment: &interactions.Environment{
                      Sources: []interactions.Source{
                          {
                              Type:    interactions.SourceTypeInline.ToPointer(),
                              Target:  genai.Ptr(".agents/AGENTS.md"),
                              Content: genai.Ptr("Always verify account details before proposing billing adjustments."),
                          },
                      },
                  },
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("Created template: %s\n", *res.AgentTemplate.ID)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

      var template = (await client.Agents.Templates.CreateAsync(new AgentTemplateCreateParams
      {
          Id = "support-assistant",
          Description = "Reusable customer support agent blueprint",
          BaseAgent = "antigravity-preview-09-2026",
          AgentConfig = new AntigravityAgentConfig
          {
              Model = "gemini-helium",
          },
          SystemInstruction = "You are a customer support specialist. Keep replies concise and cite ticket IDs.",
          Environment = new EnvironmentConfig
          {
              Sources = new List<Source>
              {
                  new()
                  {
                      Type = SourceType.Inline,
                      Target = ".agents/AGENTS.md",
                      Content = "Always verify account details before proposing billing adjustments.",
                  },
              },
          },
      })).AgentTemplate!;

      Console.WriteLine($"Created template: {template.Id}");
      ```

### 從既有代理建立範本 {#create-template-from-agent}

完成代理的原型開發與測試後，你可以使用 `from_agent` 將其快照為範本。這會複製 `base_agent`、`agent_config`、`system_instruction` 與 `tools`，但不包含 `/workspace` 檔案、`environment.env`，以及整個 `environment.network` 區塊，包括出口憑證與非機密的允許清單網域。請注意，`from_agent` 會逐字複製 `tools`，保留任何 `mcp_server` 工具的 `credential` 參照或內嵌驗證 `headers`（API 在讀回時會遮蔽標頭）。在跨租戶共用範本之前，請先檢視或移除 MCP 憑證。`from_agent` 僅在 `.agents/` 來源定義儲存在代理的版本設定中時（範本代理或舊版 `base_environment` 代理），才會複製這些定義。對於以 `environment` 建立的獨立代理，`from_agent` 會讓 `environment` 保持空白。請在建立時明確傳入 `.agents/` 來源至範本的 `environment` 欄位，或透過 `agents.templates.update` 傳入。`from_agent` 僅在建立時有效，且無法與內容欄位（`base_agent`、`agent_config`、`system_instruction`、`tools` 或 `environment`）同時使用。

=== "Python"

      ```python
      template = client.agents.templates.create(
          id="data-analyst-template",
          description="Promoted from tested data-analyst prototype",
          from_agent="data-analyst",
      )

      print(f"Created template: {template.id}")  # data-analyst-template@v1
      ```

=== "JavaScript"

      ```javascript
      const template = await client.agents.templates.create({
          id: "data-analyst-template",
          description: "Promoted from tested data-analyst prototype",
          from_agent: "data-analyst",
      });

      console.log(`Created template: ${template.id}`); // data-analyst-template@v1
      ```

=== "REST"

      ```shell
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents/templates" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "id": "data-analyst-template",
            "description": "Promoted from tested data-analyst prototype",
            "from_agent": "data-analyst"
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.AgentTemplate;
      import com.google.genai.gaos.models.agents.AgentTemplateCreateParams;
      import com.google.genai.gaos.models.operations.CreateAgentTemplateRequest;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      AgentTemplateCreateParams params = AgentTemplateCreateParams.builder()
          .id("data-analyst-template")
          .description("Promoted from tested data-analyst prototype")
          .fromAgent("data-analyst")
          .build();

      AgentTemplate template = client.agents.templates()
          .create(CreateAgentTemplateRequest.builder().body(params).build())
          .agentTemplate().get();
      System.out.println("Created template: " + template.id().orElse(""));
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
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Agents.Templates.Create(ctx, operations.CreateAgentTemplateRequest{
              Body: agents.AgentTemplateCreateParams{
                  ID:          genai.Ptr("data-analyst-template"),
                  Description: genai.Ptr("Promoted from tested data-analyst prototype"),
                  FromAgent:   genai.Ptr("data-analyst"),
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("Created template: %s\n", *res.AgentTemplate.ID)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      var template = (await client.Agents.Templates.CreateAsync(new AgentTemplateCreateParams
      {
          Id = "data-analyst-template",
          Description = "Promoted from tested data-analyst prototype",
          FromAgent = "data-analyst",
      })).AgentTemplate!;

      Console.WriteLine($"Created template: {template.Id}");
      ```

### 從範本建立代理 {#create-agent-from-template}

將 `template` 設定為 `<id>@vN`（釘選版本）、`<id>@latest`，或不加後綴的 `<id>`（在回應中會正規化為 `<id>@latest`），即可從範本實例化出具狀態代理。對於 `ON_DEMAND` 範本（預設），每個所建立的代理都會取得自己隔離的持久沙箱（`agent.environment_id`）。設定為 `mode: "self_hosted"` 的範本，在建立時不會佈建所綁定的 `environment_id`。範本代理的回應也會包含解析後的舊版 `base_environment` 欄位，以及 `environment_id` 與 `template`。

從範本建立代理時，請勿傳入 `base_agent`、`agent_config`、`system_instruction`、`tools`、`environment` 或 `base_environment`。這些欄位繼承自範本，在建立時覆寫它們會傳回 `400 INVALID_ARGUMENT`。

=== "Python"

      ```python
      # Create one isolated stateful agent per customer from the template
      customer_agent = client.agents.create(
          id="support-acme-corp",
          template="support-assistant@v1",
      )

      print(f"Agent: {customer_agent.id}, Environment: {customer_agent.environment_id}")

      # Invoke the customer's agent (omit environment to reuse its bound sandbox)
      result = client.interactions.create(
          agent=customer_agent.id,
          input="Summarize open billing questions for Acme Corp.",
      )
      print(result.output_text)
      ```

=== "JavaScript"

      ```javascript
      // Create one isolated stateful agent per customer from the template
      const customerAgent = await client.agents.create({
          id: "support-acme-corp",
          template: "support-assistant@v1",
      });

      console.log(`Agent: ${customerAgent.id}, Environment: ${customerAgent.environment_id}`);

      // Invoke the customer's agent (omit environment to reuse its bound sandbox)
      const result = await client.interactions.create({
          agent: customerAgent.id,
          input: "Summarize open billing questions for Acme Corp.",
      }, { timeout: 300000 });

      console.log(result.output_text);
      ```

=== "REST"

      ```shell
      # Create one isolated stateful agent per customer from the template
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "id": "support-acme-corp",
            "template": "support-assistant@v1"
        }'

      # Invoke the customer's agent (omit environment to reuse its bound sandbox)
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "agent": "support-acme-corp",
            "input": "Summarize open billing questions for Acme Corp."
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.Agent;
      import com.google.genai.gaos.models.interactions.AgentOption;
      import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.operations.CreateAgentRequest;
      import com.google.genai.gaos.models.operations.CreateInteractionRequest;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Agent customerAgent = client.agents.create(
          CreateAgentRequest.builder()
              .body(Agent.builder()
                  .id("support-acme-corp")
                  .template("support-assistant@v1")
                  .build())
              .build()
      ).agent().get();

      System.out.println("Agent: " + customerAgent.id().orElse("")
          + ", Environment: " + customerAgent.environmentId().orElse(""));

      CreateAgentInteraction params = CreateAgentInteraction.builder()
          .agent(AgentOption.of(customerAgent.id().orElse("")))
          .input(InteractionsInput.of("Summarize open billing questions for Acme Corp."))
          .build();

      Interaction result = client.interactions.create(
          CreateInteractionRequest.builder()
              .body(CreateInteractionRequestBody.of(params))
              .build()
      ).interaction().get();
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

          agentRes, err := client.Agents.Create(ctx, operations.CreateAgentRequest{
              Body: agents.Agent{
                  ID:       genai.Ptr("support-acme-corp"),
                  Template: genai.Ptr("support-assistant@v1"),
              },
          })
          if err != nil {
              log.Fatal(err)
          }
          fmt.Printf("Agent: %s, Environment: %s\n", *agentRes.Agent.ID, *agentRes.Agent.EnvironmentID)

          intRes, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
                  Agent: interactions.AgentOption(*agentRes.Agent.ID),
                  Input: genai.Ptr(interactions.NewInteractionsInput("Summarize open billing questions for Acme Corp.")),
              }),
          })
          if err != nil {
              log.Fatal(err)
          }
          if intRes.Interaction.OutputText != nil {
              fmt.Println(*intRes.Interaction.OutputText)
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Interactions.Models.Interactions;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      var customerAgent = (await client.Agents.CreateAsync(new Agent
      {
          Id = "support-acme-corp",
          Template = "support-assistant@v1",
      })).Agent!;

      Console.WriteLine($"Agent: {customerAgent.Id}, Environment: {customerAgent.EnvironmentId}");

      var result = (await client.Interactions.CreateAsync(new CreateAgentInteraction
      {
          Agent = customerAgent.Id!,
          Input = InteractionsInput.CreateStr("Summarize open billing questions for Acme Corp."),
      })).Interaction!;

      Console.WriteLine(result.OutputText);
      ```

### 更新範本（建立新版本） {#update-template}

使用 `PATCH /v1beta/agents/templates/{id}` 並指定不加後綴的範本 ID（不含 `@vN` 後綴），即可發佈新的不可變版本（`@v2`、`@v3`，依此類推）。`update_mask` 為選用：省略它（或傳入 `*`）會將要求中已填入的欄位合併到最新版本；當你需要清除欄位或修補巢狀路徑時，請傳入以逗號分隔的 `update_mask`。

以 `@latest` 建立的代理，會在下一次互動時自動採用更新後的 `base_agent`、`system_instruction`、`tools`、`agent_config` 與 `environment.network` 規則。釘選至 `@v1` 的代理則會停留在 `@v1`，直到你更新它們為止。由於平台會在建立時立即佈建持久沙箱，既有所綁定的沙箱會保留其建立時的 `environment.sources`（`.agents/AGENTS.md`、`.agents/skills/`）、`environment.env` 與 `/workspace` 檔案。即使是尚未被呼叫過的 `@latest` 代理也適用此規則。只有新建的代理（或全新的 `environment="remote"` 執行）才會取得更新後的 `sources` 與 `env`。

=== "Python"

      ```python
      v2 = client.agents.templates.update(
          "support-assistant",
          system_instruction="You are a customer support specialist. Cite ticket IDs and include next steps.",
      )

      print(f"Published template version: {v2.id}")  # support-assistant@v2
      ```

=== "JavaScript"

      ```javascript
      const v2 = await client.agents.templates.update("support-assistant", {
          system_instruction: "You are a customer support specialist. Cite ticket IDs and include next steps.",
      });

      console.log(`Published template version: ${v2.id}`); // support-assistant@v2
      ```

=== "REST"

      ```shell
      curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/agents/templates/support-assistant" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "system_instruction": "You are a customer support specialist. Cite ticket IDs and include next steps."
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.AgentTemplate;
      import com.google.genai.gaos.models.agents.AgentTemplateUpdate;
      import com.google.genai.gaos.models.operations.UpdateAgentTemplateRequest;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      AgentTemplate v2 = client.agents.templates()
          .update(UpdateAgentTemplateRequest.builder()
              .id("support-assistant")
              .body(AgentTemplateUpdate.builder()
                  .systemInstruction("You are a customer support specialist. Cite ticket IDs and include next steps.")
                  .build())
              .build())
          .agentTemplate().get();

      System.out.println("Published template version: " + v2.id().orElse(""));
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
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Agents.Templates.Update(ctx, operations.UpdateAgentTemplateRequest{
              ID: "support-assistant",
              Body: agents.AgentTemplateUpdate{
                  SystemInstruction: genai.Ptr("You are a customer support specialist. Cite ticket IDs and include next steps."),
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("Published template version: %s\n", *res.AgentTemplate.ID)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      var v2 = (await client.Agents.Templates.UpdateAsync(
          "support-assistant",
          new AgentTemplateUpdate
          {
              SystemInstruction = "You are a customer support specialist. Cite ticket IDs and include next steps.",
          })).AgentTemplate!;

      Console.WriteLine($"Published template version: {v2.Id}");
      ```

### 將代理切換至新的範本版本 {#roll-template-version}

如需升級或回復已釘選版本的代理，請修補其 `template` 欄位，方式是使用 `PATCH /v1beta/agents/{id}`。你可以在同一範本內變更版本（例如從 `@v1` 改為 `@v2` 或 `@latest`），但無法將代理切換至不同的範本 ID，也無法使其脫離所屬範本。切換既有代理的版本，會在回復時更新 `base_agent`、`system_instruction`、`tools`、`agent_config` 與 `environment.network`，同時保留 `/workspace`。不過，它不會重寫既有所綁定沙箱內的建立時 `environment.sources`（`.agents/` 檔案）或 `environment.env`。請注意，`PATCH` 與 `GET` 仍會回顯新範本版本的設定。如需套用更新後的 `.agents/` 檔案或 `env`，請重新建立代理。

=== "Python"

      ```python
      updated = client.agents.update(
          "support-acme-corp",
          template="support-assistant@v2",
      )
      print(f"Updated {updated.id} to {updated.template}")
      ```

=== "JavaScript"

      ```javascript
      const updated = await client.agents.update("support-acme-corp", {
          template: "support-assistant@v2",
      });
      console.log(`Updated ${updated.id} to ${updated.template}`);
      ```

=== "REST"

      ```shell
      curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/agents/support-acme-corp" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "template": "support-assistant@v2"
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.Agent;
      import com.google.genai.gaos.models.agents.AgentUpdate;
      import com.google.genai.gaos.models.operations.UpdateAgentRequest;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Agent updated = client.agents.update(UpdateAgentRequest.builder()
          .id("support-acme-corp")
          .body(AgentUpdate.builder().template("support-assistant@v2").build())
          .build()).agent().get();
      System.out.println("Updated " + updated.id().orElse("") + " to " + updated.template().orElse(""));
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
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Agents.Update(ctx, operations.UpdateAgentRequest{
              ID: "support-acme-corp",
              Body: agents.AgentUpdate{
                  Template: genai.Ptr("support-assistant@v2"),
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("Updated %s to %s\n", *res.Agent.ID, *res.Agent.Template)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      var updated = (await client.Agents.UpdateAsync(
          "support-acme-corp",
          new AgentUpdate { Template = "support-assistant@v2" })).Agent!;

      Console.WriteLine($"Updated {updated.Id} to {updated.Template}");
      ```

### 列出、取得與刪除範本 {#manage-templates}

你可以列出專案中的範本、檢視特定版本（`<id>@vN`、`<id>@latest`，或不加後綴的 `<id>`），並以不加後綴的 ID 刪除範本。只要同一專案中仍有任何代理參照該範本，刪除便會以 `FAILED_PRECONDITION` 失敗。

=== "Python"

      ```python
      # List latest version of all templates in the project
      templates = client.agents.templates.list()
      for t in templates.agent_templates or []:
          print(f"{t.id}: {t.description}")

      # Get a specific version (or omit @vN for @latest)
      v1 = client.agents.templates.get(id="support-assistant@v1")
      print(v1.system_instruction)

      # Delete a template (requires no agents referencing it)
      client.agents.templates.delete(id="support-assistant")
      ```

=== "JavaScript"

      ```javascript
      // List latest version of all templates in the project
      const templates = await client.agents.templates.list();
      for (const t of templates.agent_templates ?? []) {
          console.log(`${t.id}: ${t.description}`);
      }

      // Get a specific version (or omit @vN for @latest)
      const v1 = await client.agents.templates.get("support-assistant@v1");
      console.log(v1.system_instruction);

      // Delete a template (requires no agents referencing it)
      await client.agents.templates.delete("support-assistant");
      ```

=== "REST"

      ```shell
      # List latest version of all templates in the project
      curl -X GET "https://generativelanguage.googleapis.com/v1beta/agents/templates" \
        -H "x-goog-api-key: $GEMINI_API_KEY"

      # Get a specific version (or omit @vN for @latest)
      curl -X GET "https://generativelanguage.googleapis.com/v1beta/agents/templates/support-assistant@v1" \
        -H "x-goog-api-key: $GEMINI_API_KEY"

      # Delete a template (requires no agents referencing it)
      curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/agents/templates/support-assistant" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.AgentTemplate;
      import com.google.genai.gaos.models.operations.DeleteAgentTemplateRequest;
      import com.google.genai.gaos.models.operations.GetAgentTemplateRequest;
      import com.google.genai.gaos.models.operations.ListAgentTemplatesRequest;
      import java.util.List;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      List<AgentTemplate> templates = client.agents.templates()
          .list(ListAgentTemplatesRequest.builder().build())
          .agentTemplateListResponse().get().agentTemplates().orElse(List.of());
      for (AgentTemplate t : templates) {
          System.out.println(t.id().orElse("") + ": " + t.description().orElse(""));
      }

      AgentTemplate v1 = client.agents.templates()
          .get(GetAgentTemplateRequest.builder().id("support-assistant@v1").build())
          .agentTemplate().get();
      System.out.println(v1.systemInstruction().orElse(""));

      client.agents.templates().delete(DeleteAgentTemplateRequest.builder().id("support-assistant").build());
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          listRes, err := client.Agents.Templates.List(ctx, operations.ListAgentTemplatesRequest{})
          if err != nil {
              log.Fatal(err)
          }
          if listRes.AgentTemplateListResponse != nil {
              for _, t := range listRes.AgentTemplateListResponse.AgentTemplates {
                  id, desc := "", ""
                  if t.ID != nil {
                      id = *t.ID
                  }
                  if t.Description != nil {
                      desc = *t.Description
                  }
                  fmt.Printf("%s: %s\n", id, desc)
              }
          }

          getRes, err := client.Agents.Templates.Get(ctx, operations.GetAgentTemplateRequest{
              ID: "support-assistant@v1",
          })
          if err != nil {
              log.Fatal(err)
          }
          if getRes.AgentTemplate != nil && getRes.AgentTemplate.SystemInstruction != nil {
              fmt.Println(*getRes.AgentTemplate.SystemInstruction)
          }

          _, err = client.Agents.Templates.Delete(ctx, operations.DeleteAgentTemplateRequest{
              ID: "support-assistant",
          })
          if err != nil {
              log.Fatal(err)
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      var listRes = await client.Agents.Templates.ListAsync();
      foreach (var t in listRes.AgentTemplateListResponse?.AgentTemplates ?? new List<AgentTemplate>())
      {
          Console.WriteLine($"{t.Id}: {t.Description}");
      }

      var v1 = (await client.Agents.Templates.GetAsync("support-assistant@v1")).AgentTemplate!;
      Console.WriteLine(v1.SystemInstruction);

      await client.Agents.Templates.DeleteAsync("support-assistant");
      ```

## 管理代理 {#manage-agents}

你可以列出、取得、更新與刪除受管代理。

### 列出代理 {#list-agents}

傳入選用的 `template` 查詢參數，即可篩選從特定範本實例化的代理：不加後綴的 `<id>` 會比對任何版本，`<id>@vN` 會比對釘選至該版本的代理，`<id>@latest` 則會比對追蹤最新版本的代理。

=== "Python"

      ```python
      agents = client.agents.list(template="support-assistant")
      for a in agents.agents or []:
          print(f"{a.id}: {a.description} (env={a.environment_id})")
      ```

=== "JavaScript"

      ```javascript
      const agents = await client.agents.list({ template: "support-assistant" });
      if (agents.agents) {
          for (const a of agents.agents) {
              console.log(`${a.id}: ${a.description} (env=${a.environment_id})`);
          }
      }
      ```

=== "REST"

      ```shell
      curl -X GET "https://generativelanguage.googleapis.com/v1beta/agents?template=support-assistant" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.Agent;
      import com.google.genai.gaos.models.operations.ListAgentsRequest;
      import java.util.List;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      List<Agent> agents = client.agents
          .list(ListAgentsRequest.builder().template("support-assistant").build())
          .agentListResponse().get().agents().orElse(List.of());
      for (Agent a : agents) {
          System.out.println(a.id().orElse("") + ": " + a.description().orElse(""));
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
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Agents.List(ctx, operations.ListAgentsRequest{
              Template: genai.Ptr("support-assistant"),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.AgentListResponse != nil {
              for _, a := range res.AgentListResponse.Agents {
                  desc := ""
                  if a.Description != nil {
                      desc = *a.Description
                  }
                  fmt.Printf("%s: %s\n", *a.ID, desc)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Interactions.Models.Requests;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      var response = await client.Agents.ListAsync(new ListAgentsOptions { Template = "support-assistant" });
      foreach (var a in response.AgentListResponse?.Agents ?? new List<Agent>())
      {
          Console.WriteLine($"{a.Id}: {a.Description}");
      }
      ```

### 更新代理 {#update-agent}

使用 `PATCH /v1beta/agents/{id}` 更新獨立代理的 `description`、`base_agent`、`system_instruction`、`tools` 或 `agent_config`，或將範本代理切換至不同的範本版本。`update_mask` 為選用：省略它會合併已填入的欄位。傳入 `update_mask` 可清除欄位或指定特定子路徑。代理所綁定的 `environment_id` 在建立後無法變更。

=== "Python"

      ```python
      updated = client.agents.update(
          "data-analyst",
          system_instruction="You are a data analyst. Export both CSV and PDF reports.",
      )
      print(f"Updated agent: {updated.id}")
      ```

=== "JavaScript"

      ```javascript
      const updated = await client.agents.update("data-analyst", {
          system_instruction: "You are a data analyst. Export both CSV and PDF reports.",
      });
      console.log(`Updated agent: ${updated.id}`);
      ```

=== "REST"

      ```shell
      curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/agents/data-analyst" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
            "system_instruction": "You are a data analyst. Export both CSV and PDF reports."
        }'
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.Agent;
      import com.google.genai.gaos.models.agents.AgentUpdate;
      import com.google.genai.gaos.models.operations.UpdateAgentRequest;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Agent updated = client.agents.update(UpdateAgentRequest.builder()
          .id("data-analyst")
          .body(AgentUpdate.builder()
              .systemInstruction("You are a data analyst. Export both CSV and PDF reports.")
              .build())
          .build()).agent().get();
      System.out.println("Updated agent: " + updated.id().orElse(""));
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
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Agents.Update(ctx, operations.UpdateAgentRequest{
              ID: "data-analyst",
              Body: agents.AgentUpdate{
                  SystemInstruction: genai.Ptr("You are a data analyst. Export both CSV and PDF reports."),
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("Updated agent: %s\n", *res.Agent.ID)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Agents;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      var updated = (await client.Agents.UpdateAsync(
          "data-analyst",
          new AgentUpdate
          {
              SystemInstruction = "You are a data analyst. Export both CSV and PDF reports.",
          })).Agent!;

      Console.WriteLine($"Updated agent: {updated.Id}");
      ```

### 取得代理 {#get-agent}

=== "Python"

      ```python
      agent = client.agents.get(id="data-analyst")
      print(agent)
      ```

=== "JavaScript"

      ```javascript
      const agent = await client.agents.get("data-analyst");
      console.log(agent);
      ```

=== "REST"

      ```shell
      curl -X GET "https://generativelanguage.googleapis.com/v1beta/agents/data-analyst" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;
      import com.google.genai.gaos.models.agents.Agent;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      Agent agent = client.agents.get("data-analyst").agent().get();
      System.out.println(agent);
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Agents.Get(ctx, operations.GetAgentRequest{
              ID: "data-analyst",
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Printf("%+v\n", res.Agent)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      var agent = (await client.Agents.GetAsync("data-analyst")).Agent!;
      Console.WriteLine(agent.Id);
      ```

### 刪除代理 {#delete-agent}

刪除具狀態代理（以 `environment` 或 `template` 建立）會永久刪除該代理、其擁有的環境（`environment_id`），以及附加於其上的任何觸發條件。過去的互動記錄仍可存取。

=== "Python"

      ```python
      client.agents.delete(id="data-analyst")
      ```

=== "JavaScript"

      ```javascript
      await client.agents.delete("data-analyst");
      ```

=== "REST"

      ```shell
      curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/agents/data-analyst" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.types.HttpOptions;

      Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

      client.agents.delete("data-analyst");
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
          if err != nil {
              log.Fatal(err)
          }

          _, err = client.Agents.Delete(ctx, operations.DeleteAgentRequest{
              ID: "data-analyst",
          })
          if err != nil {
              log.Fatal(err)
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Types;

      var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

      await client.Agents.DeleteAsync("data-analyst");
      ```

## 從 `base_environment` 遷移 {#migrating-from-base-environment}

`Agent.base_environment` 已在 `v1beta` 上淘汰，預定於 **2027 年 1 月 15 日**移除。在過渡期間，舊版 `base_environment` 會繼續運作，維持其既有的逐次呼叫分支行為，並與新的 `environment` 及 `template` 欄位並存（你無法在同一個 `agents.create` 呼叫中同時結合它們）。

!!! warning " "

    **將 `base_environment` 改名為 `environment` 之前，請先確認你的隔離模型**：舊版 `base_environment` 會在每次互動時分支出一個全新的沙箱。新的 `environment` 欄位則會將**一個持久沙箱**綁定至代理，跨多次互動持續使用。如果多位終端使用者會呼叫同一個代理，請勿就地將 `base_environment` 改名為 `environment`，因為這些使用者將共用同一個檔案系統。請改為將該定義移至**代理範本**，並為每位使用者或每個工作階段各建立一個代理。

| 舊版模式（`base_environment`） | 新模式（2027 年 1 月 15 日之前） | 呼叫方式變更 |
| :--- | :--- | :--- |
| 單一使用者或內部使用的持久代理 | 將 `base_environment` 換成 `environment`（在 `agents.create` 上），並讀取 `agent.environment_id`。 | 省略 `environment`（在 `interactions.create` 上），即可自動回復代理的持久沙箱。 |
| 多位使用者或多個租戶共用的定義 | 將定義移至 `agents.templates.create`（使用 `environment`），並為每位使用者或每個租戶呼叫 `agents.create(id=..., template="<id>@v1")`。 | 呼叫 `interactions.create(agent=user_agent_id, ...)`，且不傳入 `environment`。每位使用者都會取得隔離的持久沙箱。 |
| 需要在每個回合使用乾淨沙箱的無狀態一次性執行 | 將定義移至[代理範本](/docs/custom-agents/#agent-templates)，並傳入 `environment="remote"`（在 `interactions.create` 上）；或傳入內嵌的 `system_instruction` 與明確的內嵌 `environment`（包含 `sources` 與 `network` 規則），於每次 `interactions.create` 呼叫時。 | 在範本代理上傳入 `environment="remote"`，即可建立全新的沙箱，同時保留範本的 `sources`、`env` 與 `network` 規則。請注意，傳入 `environment="remote"` 至以 `environment` 建立的獨立代理，會建立空沙箱，並捨棄其初始的 `sources` 與 `network` 限制。 |

## 代理定義參考文件 {#agent-definition-reference}

| 欄位 | 類型 | 必填 | 說明 |
| :--- | :--- | :--- | :--- |
| `id` | string | Yes | 在 Google Cloud 專案中唯一的代理識別碼（至多 128 個字元）。不得為 `"templates"`，也不得以保留前綴開頭。請參閱[代理 ID 限制](/docs/custom-agents/#agent-id-restrictions)。 |
| `description` | string | No | 代理的易讀說明。 |
| `base_agent` | string | Yes（除非已設定 `template`） | 基礎代理 ID（例如 `antigravity-preview-09-2026`）。從 `template` 建立時會繼承此欄位。 |
| `agent_config` | object | No | 基礎代理的設定，包含模型選取（`{"type": "antigravity", "model": "gemini-helium"}`）。省略時預設為 `gemini-helium`。對於具名代理，你可以在互動時覆寫 `model`，但無法覆寫其他 `agent_config` 欄位。 |
| `system_instruction` | string | No | 定義行為與人設的系統提示詞。 |
| `tools` | array | No | 代理可使用的工具。省略或為空（`[]`）時，預設為 `code_execution`、`google_search` 與 `url_context`。支援的工具包含 `code_execution`、`google_search`（僅限 `web_search`）、`url_context`、`mcp_server`，以及自訂的 `function` 定義。 |
| `template` | string | No | 用於實例化代理的範本參照（`<id>@vN`、`<id>@latest`，或不加後綴的 `<id>`，後者會正規化為 `<id>@latest`）。在建立時與 `environment`、`base_environment` 及繼承的設定欄位互斥。 |
| `environment` | string or object | No | **僅供輸入**。環境設定（`{"type": "remote", ...}`），或在建立具狀態代理時要複製的既有就緒 `ON_DEMAND` 環境 ID（該環境不得含有網路出口的 `credential` 或 `transform` 規則）。與 `template` 及 `base_environment` 互斥。建立後無法變更。 |
| `environment_id` | string | Output only | 建立時佈建並綁定至此代理的持久環境 ID。`self_hosted` 範本不會填入此欄位。 |
| `base_environment` | string or object | No | **已淘汰**（2027 年 1 月 15 日移除）。舊版的逐回合分支環境定義。請遷移至 `environment` 或[代理範本](/docs/custom-agents/#agent-templates)。 |

## 代理範本參考文件 {#agent-template-reference}

| 欄位 | 類型 | 必填 | 說明 |
| :--- | :--- | :--- | :--- |
| `id` | string | No | 建立時的範本 slug（例如 `support-assistant`；省略時會自動產生）。回應會包含版本後綴（`support-assistant@v1`）。 |
| `description` | string | No | 範本的易讀說明。 |
| `base_agent` | string | Yes（除非已設定 `from_agent`） | 基礎代理 ID（例如 `antigravity-preview-09-2026`）。 |
| `agent_config` | object | No | 基礎代理的設定（`{"type": "antigravity", "model": "gemini-helium"}`）。 |
| `system_instruction` | string | No | 從此範本建立的代理所繼承的系統提示詞。 |
| `tools` | array | No | 從此範本建立的代理所繼承的工具。 |
| `environment` | object | No | 遠端環境設定（`{"type": "remote", "sources": [...], "network": {...}}`），會為從此範本實例化的每個代理佈建。 |
| `from_agent` | string | No | **僅供輸入**（僅限建立時）。要快照為 `@v1` 的既有代理 ID。會複製 `base_agent`、`agent_config`、`system_instruction` 與 `tools`，包括任何 `mcp_server` 的 `credential` 參照或內嵌驗證 `headers`（讀取時會遮蔽）。當 `.agents/` 來源儲存在代理的版本設定中時（範本代理或舊版 `base_environment` 代理），也會複製這些來源。以 `environment` 建立的獨立代理會省略 `.agents/`。API 一律排除 `/workspace`、`environment.env`，以及整個 `environment.network` 區塊，包括非機密的允許清單網域。無法與 `base_agent`、`agent_config`、`system_instruction`、`tools` 或 `environment` 同時使用。 |
| `create_time` | timestamp | Output only | 此範本版本建立的時間戳記。 |

### 代理 ID 限制 {#agent-id-restrictions}

建立受管代理或代理範本時，你指定的 `id` 必須遵循以下規則：

* 它在你的 Google Cloud 專案中必須是唯一的、不得為空（在 `POST /v1beta/agents` 上）、至多 128 個字元，且不得包含 `/`。請避免在代理 ID 中使用空格或 `@` 字元，以免需要進行 URL 編碼，或看起來像範本版本參照（`<id>@vN`）。
* 對於受管代理，它**不得**是確切的保留 ID `templates`（該 ID 會與 `/v1beta/agents/templates` 衝突）。
* 它**不得**以下列任何保留前綴開頭（不區分大小寫），否則建立將會失敗：
  *   `antigravity-`
  *   `veo-`
  *   `omni-`
  *   `lyria-`
  *   `imagen-`
  *   `gemma-`
  *   `gemini-`
  *   `google-`
  *   `youtube-`
  *   `android-`
  *   `chrome-`
  *   `pixel-`
  *   `waze-`
  *   `fitbit-`
  *   `nest-`
  *   `kaggle-`
  *   `gcp-`
  *   `aistudio-`

## 迭代工作流程 {#iteration-workflow}

1. **原型開發**：使用基礎 Antigravity 代理。以內嵌方式傳入 `system_instruction` 與 `environment` 來源，並以互動方式反覆調整。
2. **建立具狀態代理**：使用 `agents.create` 並指定 `environment`（來自來源，或複製已設定好的沙箱）。以 ID 持續與它對話，無須追蹤 `environment_id`。
3. **提升為範本**：當代理已準備好供多位使用者或多個租戶使用時，使用 `agents.templates.create`。請直接傳入 `environment`，如果範本需要 `.agents/` 來源或 `network` 規則；或以 `from_agent` 快照代理，加入 `environment`（透過 `agents.templates.update`），如果來源代理使用的是 `environment`。
4. **實例化並推出版本**：使用 `agents.create(template="<id>@v1")` 建立隔離的每位使用者專屬代理，使用 `agents.templates.update` 發佈新的不可變版本，並使用 `agents.update` 將已釘選版本的代理向前切換。

## 限制 {#limitations}

* **預覽狀態（僅限 `v1beta`）與最低 SDK 版本**：受管代理與代理範本僅在 `v1beta` 上提供。已發佈的 SDK 預設使用 `v1`，因此請以 `api_version="v1beta"` 設定你的用戶端。具狀態代理環境與範本的完整支援，需要 Python `google-genai >= 3.9.0`、JavaScript `@google/genai >= 3.9.0`、Java `com.google.genai:google-genai >= 2.9.0`（`@BetaApi`，Android 上不提供）、Go `google.golang.org/genai >= v1.82.0`，或 C# `Google.GenAI >= 2.6.0`。
* **基礎代理與模型**：僅支援以 `antigravity-preview-09-2026` 作為 `base_agent`。`agent_config` 中支援的模型選項為 `gemini-helium`（預設）、`gemini-4-hydrogen`、`gemini-4-carbon`、`gemini-4-neon`、`gemini-3.8-flash`、`gemini-3.6-flash`，以及 `gemini-3.5-flash-lite`。對於具名代理，你可以在互動時覆寫 `agent_config.model`，但無法覆寫其他 `agent_config` 欄位。API 不會驗證 `agent_config.model`（無論是在 `agents.create` 或 `agents.templates.create` 期間）。不受支援的模型 ID 會在互動時以 `404 NOT_FOUND` 失敗。
* **範本版本管理**：範本在更新時會建立不可變版本（`@v1`、`@v2`、……），你可以透過 `GET /v1beta/agents/templates/{id}@vN` 取得特定版本。目前尚不提供專用的版本清單端點。
* **環境閒置到期**：平台會在閒置 7 天後刪除隨選（`ON_DEMAND`）代理環境，包括綁定至具狀態代理與範本代理的持久環境。由於 `environment_id` 不可變更，且不會自動重新佈建，在不傳入 `environment` 的情況下呼叫已到期的代理會傳回 `404 NOT_FOUND`。請刪除並重新建立代理以復原。如需全新的即棄沙箱，請在範本代理上傳入 `environment="remote"`；在獨立代理上則請傳入明確的 `environment` 物件，以保留 `network` 限制、`sources` 與 `env`。
* **無子代理巢狀**：目前尚不支援子代理委派。
* **專案限制**：每個專案至多 50,000 個受管代理與 1,000 個代理範本。

## 後續步驟 {#whats-next}

* [代理總覽](/docs/agents/)：了解受管代理的核心概念。
* [快速入門](/docs/managed-agents-quickstart/)：開始建構多輪對話與串流功能。
* [Antigravity Agent](/docs/antigravity-agent/)：探索預設代理的功能、工具與定價。
* [代理環境](/docs/agent-environment/)：設定沙箱、來源與網路。
* [憑證](/docs/agent-credentials/)：儲存密鑰，並透過 egress proxy 注入驗證標頭。
* [Hooks](/docs/agent-hooks/)：以確定性指令與 HTTP hook 攔截工具呼叫。
* [Agent Platform 上的受管代理 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents)：建立具備內建組織治理功能的代理。
