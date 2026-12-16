# 如何透過 Gemini API 使用 Deep Research


[在 AI Studio 中試用 Deep Research](/prompts/new_chat?model=deep-research-preview-04-2026)


### 最新消息 {#what-s-new}

  * **協作規劃**：在執行前檢視並微調研究計畫
  * **原生圖表與資訊圖表**：由代理生成的圖表、圖形與資訊圖表
  * **遠端 MCP 伺服器**：透過 Model Context Protocol 連接外部工具
  * **擴充工具**：Google Search、URL Context、Code Execution、MCP 與 File Search
  * **多模態研究接地**：傳入圖片、PDF 與音訊作為研究上下文

  

**資源**

**[Deep Research 文件](/docs/deep-research/)**

ai.google.dev


  

**[Interactions API 文件](/docs/interactions-overview/)**

ai.google.dev


Deep Research 會在背景執行，藉此處理長時間運行的任務。它只能透過 Interactions API 使用（不支援 `generate_content`）。

目前提供兩個版本：

* `deep-research-preview-04-2026`：為速度與效率設計，適合串流回傳至用戶端 UI
* `deep-research-max-preview-04-2026`：最大程度的全面性，適合自動化的上下文蒐集與綜整

## 設定 {#setup}

安裝 Python SDK：

```bash
pip install google-genai
```

將你的 API 金鑰設定為環境變數。你可以在 [aistudio.google.com/apikey](/apikey) 建立一把。

```bash
export GEMINI_API_KEY="your-api-key"
```

## 執行你的第一個 Deep Research 任務 {#run-your-first-deep-research-task}

以 `background=True` 啟動研究任務，並輪詢取得結果。Deep Research 採非同步運作，因為任務可能需要數分鐘才能完成。

```prompt
Research the history of Google TPUs.
```

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    input="Research the history of Google TPUs.",
    agent="deep-research-preview-04-2026",
    background=True,
)

while True:
    interaction = client.interactions.get(interaction.id)
    if interaction.status == "completed":
        print(interaction.outputs[-1].text)
        break
    elif interaction.status == "failed":
        print(f"Research failed: {interaction.error}")
        break
    time.sleep(10)
```

## 協作規劃 {#collaborative-planning}

設定 `collaborative_planning=True`，即可先取得研究計畫，而不是立即執行。用 `previous_interaction_id` 迭代計畫，然後設定 `collaborative_planning=False` 來執行。

### 步驟 1：請求一份計畫 {#step-1-request-a-plan}

在 `agent_config` 中設定 `collaborative_planning=True`，請求一份初始計畫：

```prompt
Research Google TPUs vs competitor hardware.
```

```python
import time
from google import genai

client = genai.Client()

plan = client.interactions.create(
    agent="deep-research-preview-04-2026",
    input="Research Google TPUs vs competitor hardware.",
    agent_config={"type": "deep-research", "collaborative_planning": True},
    background=True,
)

while (result := client.interactions.get(id=plan.id)).status != "completed":
    time.sleep(5)

print(result.outputs[-1].text)
```

### 步驟 2：微調計畫 {#refine-the-plan}

使用 `previous_interaction_id` 繼續對話。保持 `collaborative_planning=True`，以停留在規劃模式。視需要重複此步驟。

```prompt
Add a section comparing power efficiency.
```

```python
refined = client.interactions.create(
    agent="deep-research-preview-04-2026",
    input="Add a section comparing power efficiency.",
    agent_config={"type": "deep-research", "collaborative_planning": True},
    previous_interaction_id=plan.id,
    background=True,
)

while (result := client.interactions.get(id=refined.id)).status != "completed":
    time.sleep(5)

print(result.outputs[-1].text)
```

### 步驟 3：核准並執行 {#approve-and-execute}

設定 `collaborative_planning=False`，核准計畫並開始研究。


!!! warning " "

      **重要：**你必須在最後一輪明確設定 `collaborative_planning=False`。只傳送「go ahead」而不切換這個旗標，將不會觸發報告生成。


```prompt
Plan looks good!
```

```python
report = client.interactions.create(
    agent="deep-research-preview-04-2026",
    input="Plan looks good!",
    agent_config={"type": "deep-research", "collaborative_planning": False},
    previous_interaction_id=refined.id,
    background=True,
)

while (result := client.interactions.get(id=report.id)).status != "completed":
    time.sleep(5)

print(result.outputs[-1].text)
```

## 原生圖表與資訊圖表 {#native-charts-and-infographics}

設定 `visualization="auto"`，並在提示詞中要求視覺內容。代理會生成圖表與資訊圖表，以 base64 編碼的圖片回傳。

```prompt
Analyze global semiconductor market trends. Include charts showing market share changes.
```

```python
import base64
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    agent="deep-research-preview-04-2026",
    input="Analyze global semiconductor market trends. Include charts showing market share changes.",
    agent_config={"type": "deep-research", "visualization": "auto"},
    background=True,
)

while (result := client.interactions.get(id=interaction.id)).status != "completed":
    time.sleep(5)

for output in result.outputs:
    if output.type == "text":
        print(output.text)
    elif output.type == "image" and output.data:
        image_bytes = base64.b64decode(output.data)
        # display(Image(data=image_bytes))  # Jupyter
```


!!! note " "

      **注意：**設定 `visualization="auto"` 能啟用這項功能，但明確說出你想要什麼，效果最好。


## 遠端 MCP 伺服器 {#remote-mcp-servers}

連接遠端 MCP 伺服器，讓代理能存取外部工具。傳入伺服器的 `name`、`url`，以及選擇性的驗證 `headers`。

```prompt
Research how recent geopolitical events influenced USD interest rates
```

```python
interaction = client.interactions.create(
    agent="deep-research-preview-04-2026",
    input="Research how recent geopolitical events influenced USD interest rates",
    tools=[
        {
            "type": "mcp_server",
            "name": "Finance Data Provider",
            "url": "https://finance.example.com/mcp",
            "headers": {"Authorization": "Bearer my-token"},
        }
    ],
    background=True,
)
```

MCP 伺服器支援免驗證、bearer token 與 OAuth。若使用 OAuth，請用 `google-auth` 這類程式庫取得 token，並在 `headers` 中傳入。使用 `allowed_tools` 限制代理可以呼叫伺服器上的哪些工具。

## 工具設定 {#tool-configuration}

代理預設使用 Google Search、URL Context 與 Code Execution。你可以提供工具清單，自訂代理可使用的工具，方式與模型類似。舉例來說，你可以只搜尋網路（透過 `google_search` 與 `url_context`）、只搜尋私人來源（透過 `file_search` 與自訂 MCP 伺服器），或混用兩者。


| 工具 | 類型 | 預設 | 說明 |
| --- | --- | --- | --- |
| Google Search | `google_search` | ✅ 是 | 搜尋公開網路 |
| URL Context | `url_context` | ✅ 是 | 讀取並摘要網頁 |
| Code Execution | `code_execution` | ✅ 是 | 執行程式碼進行**計算**與資料分析。 |
| MCP Server | `mcp_server` | ❌ 否 | 連接遠端 MCP 伺服器。詳情請參閱[文件](/docs/deep-research/)。 |
| File Search | `file_search` | ❌ 否 | 搜尋已上傳的文件語料庫 |


**使用受限工具的要求**

```prompt
Latest developments in quantum computing.
```

```python
# Only web search allowed
interaction = client.interactions.create(
    agent="deep-research-preview-04-2026",
    input="Latest developments in quantum computing.",
    tools=[{"type": "google_search"}],
    background=True,
)
```


!!! note " "

      **注意：**完全不傳入工具時，預設會啟用 Search、URL Context 與 Code Execution。


## 多模態研究接地 {#multimodal-research-grounding}

在文字提示詞之外一併傳入圖片、PDF 與文件，為研究提供接地依據。

```prompt
What has been the impact of this research paper?
```

```python
interaction = client.interactions.create(
    agent="deep-research-preview-04-2026",
    input=[
        {"type": "text", "text": "What has been the impact of this research paper?"},
        {"type": "document", "uri": "https://arxiv.org/pdf/1706.03762", "mime_type": "application/pdf"},
    ],
    background=True,
)
```

## 含視覺內容與思考摘要的即時串流 {#real-time-streaming-with-visuals-and-thought-summaries}

即時串流研究進度。啟用 `thinking_summaries="auto"`，即可在文字與生成的圖片之外，一併接收代理的中間推理過程。

```prompt
Research AI chip market trends. Include charts comparing vendors.
```

```python
import base64
from google import genai
from IPython.display import Image, display

client = genai.Client()

interaction_id = None
last_event_id = None
is_complete = False

def process_stream(stream):
    global interaction_id, last_event_id, is_complete
    for chunk in stream:
        if chunk.event_type == "interaction.start":
            interaction_id = chunk.interaction.id
        if chunk.event_id:
            last_event_id = chunk.event_id
        if chunk.event_type == "content.delta":
            if chunk.delta.type == "text":
                print(chunk.delta.text, end="", flush=True)
            elif chunk.delta.type == "thought_summary":
                print(f"\n💭 {chunk.delta.content.text}", flush=True)
            elif chunk.delta.type == "image" and chunk.delta.data:
                image_bytes = base64.b64decode(chunk.delta.data)
                display(Image(data=image_bytes))
        elif chunk.event_type in ("interaction.complete", "error"):
            is_complete = True
            if chunk.event_type == "interaction.complete":
                print("\n✅ Research Complete")

stream = client.interactions.create(
    input="Research AI chip market trends. Include charts comparing vendors.",
    agent="deep-research-preview-04-2026",
    background=True,
    stream=True,
    agent_config={
        "type": "deep-research",
        "thinking_summaries": "auto",
        "visualization": "auto",
    },
)
process_stream(stream)

# Reconnect if the connection drops
while not is_complete and interaction_id:
    status = client.interactions.get(interaction_id)
    if status.status != "in_progress":
        break
    stream = client.interactions.get(
        id=interaction_id, stream=True, last_event_id=last_event_id,
    )
    process_stream(stream)
```


**準備好用 Deep Research 開始打造了嗎？**

今天就在 AI Studio 中試用 Gemini Deep Research。

[開始使用](/prompts/new_chat?model=deep-research-preview-04-2026)

