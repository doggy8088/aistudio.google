# Gemini API CLI 簡介


**Google AI Studio**

取得 Gemini API 金鑰，開始在終端機中使用 Gemini API CLI。

[取得 API 金鑰](/apikey)


  

**資源與相關指南**

**[GitHub 存放庫](https://github.com/google-gemini/gemini-api-cli)**

google-gemini/gemini-api-cli


  

**[安裝指南](https://github.com/google-gemini/gemini-api-cli#installation)**

macOS、Linux、Windows 與 Go


  

**[給程式設計代理的 Gemini API 技能](/learn/gemini-api-skills/)**

代理技能與工作流程


  

**[Gemini API 中的 Managed Agents](/learn/managed-agents-updated-harness-files-credentials/)**

代理執行框架、Files API 與憑證


  

**[Gemini API 文件](/docs/)**

模型、媒體與 Interactions API


今天，我們正式發布 [Gemini API CLI](https://github.com/google-gemini/gemini-api-cli)（`gemini-api`）的實驗性預覽版，這是一個零相依性的二進位檔，可將 Google 最新的推理模型、媒體生成、多模態分析與 [Managed Agents](/learn/managed-agents-updated-harness-files-credentials/) 帶進你的終端機與程式設計代理。

在 macOS 與 Linux（`bash`）、Windows（`powershell`）上安裝 `gemini-api` CLI，或從原始碼（`go`）安裝：

**安裝 gemini-api CLI**


=== "Bash"

      ```bash
      # Install on macOS and Linux
      curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash
      ```

=== "PowerShell"

      ```powershell
      # Install on Windows
      iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 | iex
      ```

=== "Go"

      ```bash
      # Install with Go
      go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest
      ```


版本釘選與手動下載二進位檔，請參閱 [GitHub 上的安裝說明](https://github.com/google-gemini/gemini-api-cli#installation)。

## 擴充 Gemini 開發人員工具組 {#expanding-the-gemini-developer-stack}

應用程式與 AI 代理和模型的互動方式各不相同。正式服務需要具型別的用戶端程式庫。終端機中的使用者與自主代理迴圈，則需要無狀態、可自我描述、輸入可預測且輸出乾淨的 CLI。

沒有專用的 CLI，代理只能猜測模型 ID、撰寫用完即丟的 SDK 指令碼，並把原始 base64 酬載傾倒進上下文視窗。

Gemini 開發人員工具組有 3 層：

* **[Gemini API](/docs/)**：推理（Gemini 3.8 Flash）、媒體生成（Gemini Nano Banana 2.1、[Gemini Omni 1.1 Flash](/docs/video/)、Lyria 3.5、[Gemini 3.8 Flash TTS](/learn/gemini-3-8-flash-tts-developer-guide/)）與 [Managed Agents](/learn/managed-agents-updated-harness-files-credentials/)（[Deep Research](/learn/deep-research-developer-guide/)、Antigravity）的多模態基礎。
* **[Google Gen AI SDKs](/docs/libraries/)**：適用於正式應用程式與後端服務的 Python、TypeScript、Go 與 Java 用戶端程式庫。
* **[Gemini API CLI](https://github.com/google-gemini/gemini-api-cli)（`gemini-api`）**：適用於 macOS、Linux 與 Windows 的無狀態零相依性二進位檔，讓開發人員與具備 Shell 存取能力的代理直接存取 API。

![Gemini 開發人員工具組架構圖：Gemini API 基礎層支撐 Google Gen AI SDKs（Python、TypeScript、Go、Java）與 Gemini API CLI](https://www.gstatic.com/cloud-cms/5e625f9351d93a3634174d7ceac3a43c.webp)

## 依工作流程選擇合適的層級 {#choose-the-right-layer-for-your-workflow}

使用 gemini-api CLI 處理 Shell 管線與程式設計代理，使用 Gen AI SDKs 處理應用程式後端，或直接使用 REST 與 Interactions API 規格。


  

**[Gemini API CLI](https://github.com/google-gemini/gemini-api-cli)**

New · CLI

無狀態、零相依性的 CLI 二進位檔，適用於終端機探索、多模態素材生成與程式設計代理執行軌道。


  

**[Google Gen AI SDKs](/docs/libraries/)**

用戶端程式庫

具型別的 Python、TypeScript、Go 與 Java 用戶端程式庫，適用於將 Gemini 嵌入正式服務。


  

**[Gemini API 與 Managed Agents](/docs/)**

基礎層

適用於 Gemini 3.8 Flash、Nano Banana 2.1、Omni 1.1 Flash、Lyria 3.5 與 Deep Research 的統一多模態端點。


## 從終端機到代理 {#from-your-terminal-to-agents}

使用 `gemini-api` CLI 執行意圖導向的指令，測試提示詞、生成媒體、分析文件或 YouTube 影片，以及轉錄音訊。媒體指令會把檔案直接寫入磁碟，並只把檔案路徑印到 stdout，因此能乾淨地接進 Shell 管線。

### 1. 探索模型並生成視覺素材 {#explore-models-and-generate-visual-assets}

先互動式探索指令與模型，或直接把圖片與影片片段生成到 `./assets/`：

```bash
# Explore commands interactively or list available models
gemini-api explore
gemini-api models

# Generate images and video directly to disk (prints only the file path to stdout)
gemini-api image "Isometric icon of a distributed database" --out ./assets/
gemini-api video "A slow camera move through a sunlit workshop" --out ./assets/
```

**從 Shell 生成圖片與影片**

上述 gemini-api image 與 gemini-api video CLI 指令寫入磁碟的實際輸出。


**[等距分散式資料庫圖示](https://github.com/google-gemini/gemini-api-cli)**

寫入 ./assets/

gemini-api image

以單一 CLI 指令生成並直接寫入 ./assets/，只把檔案路徑印到 stdout。

![由 gemini-api CLI 生成的等距分散式資料庫圖示](https://www.gstatic.com/cloud-cms/e8b2e8d86474b325b61b37ae69c4453a.jpg)


  

**[陽光工作室鏡頭移動](https://github.com/google-gemini/gemini-api-cli)**

MP4 輸出

gemini-api video

從終端機生成的影片片段，不需要手動輪詢指令碼或 base64 解碼。

![由 gemini-api CLI 生成的陽光工作室影片畫面](https://www.gstatic.com/cloud-cms/36b8babdefd2791f875dcc12401e1994.webp)


### 2. 合成多講者語音與音樂 {#synthesize-multi-speaker-speech-and-music}

使用 Gemini 3.8 Flash TTS 合成多講者對話，並使用 Lyria 3.5 生成器樂背景音樂：

```bash
# Generate multi-speaker speech and background music to disk
gemini-api tts "Alice: Deployment succeeded! Bob: Let's ship it." \
  --multi-speaker "Alice=Kore,Bob=Puck"
gemini-api music "Lo-fi ambient background track for a focus app" --out ./assets/
```


**聆聽多講者 TTS、音樂與轉錄音訊範例**

[多講者 TTS](https://www.gstatic.com/cloud-cms/6e34690ce77d8d503f1b6d27a53f1dc9.wav)


  

[Lyria 專注音樂](https://www.gstatic.com/cloud-cms/609ff48aa20f3b472a7bed29921a8a6b.wav)


  

[法說會音訊](https://www.gstatic.com/cloud-cms/05372404e6dde2e5db67bdb36cec3d80.wav)


### 3. 分析文件並把音訊轉錄為 SRT {#analyze-documents-and-transcribe-audio-to-srt}

使用 `-i` 傳入本機 PDF、圖片或音訊檔，摘要文件或把音訊轉錄為附時間戳記的 SRT 字幕：

```bash
# Analyze documents and transcribe audio to SRT
gemini-api analyze -i architecture.pdf "Summarize the key bottlenecks"
gemini-api transcribe -i earnings_call.mp3 --format srt --out earnings_call.srt

# Generated earnings_call.srt:
# 1
# 00:00:03,000 --> 00:00:07,000
# Speaker 1: Welcome to the third quarter earnings call.
#
# 2
# 00:00:16,000 --> 00:00:20,000
# Speaker 1: Revenue grew 20% year-over-year.
```

### 4. 啟動並輪詢背景 Managed Agents {#launch-and-poll-background-managed-agents}

將多步驟研究或程式設計任務委派給背景 [Managed Agents](/learn/managed-agents-updated-harness-files-credentials/)，例如 [Deep Research](/learn/deep-research-developer-guide/)，使用 `--jq` 擷取互動 ID，並輪詢結構化結果：

```bash
# Start a background Deep Research run and capture its interaction ID
INTERACTION_ID=$(gemini-api agent run "Research battery recycling approaches and cite sources" \
  --agent deep-research-preview-04-2026 \
  --background \
  --stream=false \
  --jq '.id')

# Check progress or retrieve structured JSON output
gemini-api agent status "$INTERACTION_ID" --stream=false --output-format json
```

### 在 Google Antigravity 中使用 {#inside-google-antigravity}

[Google Antigravity](https://antigravity.google/) 的原生整合即將推出，你今天已經可以在 Antigravity 內使用 `gemini-api` CLI。Antigravity 會直接呼叫 `gemini-api` CLI，並使用回傳的檔案路徑或互動 ID。試用方式如下：

1. **安裝並驗證**：安裝 `gemini-api` CLI（或請 Antigravity 幫你安裝），並設定你的 [`GEMINI_API_KEY`](/apikey)。
2. **提示 Antigravity**：請 Antigravity 使用 `gemini-api` CLI 生成圖片、影片、音訊或音樂、分析文件，或執行背景代理。

在 Antigravity 2.0 中，我們請 Gemini 使用 `gemini-api` CLI 為本次發布生成主視覺影片。它在工作區中執行 `gemini-api video` 來建立片段：

![在 Antigravity 2.0 中，Gemini 直接在工作區中執行 gemini-api CLI 來生成發布影片](https://www.gstatic.com/cloud-cms/98075d518f5576a9f77c2107c7bf276b.png)

### 在任何程式設計或自主代理中使用 {#inside-any-coding-or-autonomous-agent}

`gemini-api` CLI 可搭配任何具備 Shell 存取能力的程式設計代理使用，包括 Claude Code、Codex、OpenClaw、Hermes、Cursor，或你自己的自訂迴圈。

`gemini-api` CLI 中的每個指令都能離線自我描述。代理可以透過 `--help` 或 `--usage`（機器可讀的 KDL）檢視指令與旗標，使用 `--schema` 檢查請求結構描述，透過 `--dry-run` 在無網路存取的情況下驗證呼叫，並使用內嵌的 `--jq` 篩選功能解析乾淨的 `--output-format json` 或精簡的 `toon` 輸出。

在環境、作業系統金鑰鏈或 `~/.config/gemini-api/config.yaml` 中設定 API 金鑰，或執行 `gemini-api configure` 開啟互動式設定介面：

**設定你的 Gemini API 金鑰**

```bash
# Export in your environment or save to your OS keychain
export GEMINI_API_KEY="your-api-key"
gemini-api configure --api-key "your-api-key"

# Or launch the interactive CLI configuration UI
gemini-api configure
```

接著在提示詞中告訴你的代理使用 `gemini-api` CLI（或將其加入 `AGENTS.md`），當你需要媒體生成、檔案分析或背景 Managed Agents 時：

```prompt
Build the landing page. Use the gemini-api CLI to generate an image of "Minimalist hero illustration of a cloud server" in ./public/hero.jpg and a welcome voiceover saying "Welcome to the new developer portal." in ./public/intro.wav.
```

## 開始使用與早期回饋 {#getting-started-and-early-feedback}

這個 v0.4.x 版的 `gemini-api` CLI 是實驗性預覽版，會隨著 [Gemini Interactions API](/docs/interactions/) 持續演進。我們正在積極調整 CLI 指令介面，也很想聽聽你的回饋。

### 用 4 個步驟開始使用 gemini-api CLI {#get-up-and-running-with-the-gemini-api-cli-in-4-steps}


**1. 安裝 gemini-api CLI 二進位檔**

執行 macOS／Linux 或 Windows PowerShell 的自動安裝程式，或使用 `go install` 從原始碼安裝。


  

**2. 使用 Gemini API 金鑰進行驗證**

在 Shell 環境中匯出 `GEMINI_API_KEY`，或使用 `gemini-api configure` 將其儲存到作業系統金鑰鏈。


  

**3. 離線驗證 CLI 設定**

執行 `gemini-api whoami` 驗證憑證，並執行 `gemini-api generate "Hello from my agent" --dry-run`，在不發出網路呼叫的情況下驗證請求。


  

**4. 探索 CLI 指令與結構描述**

使用 `gemini-api explore`、`gemini-api models` 與 `gemini-api image --schema` 檢視可用的指令與模型。


**驗證並探索 gemini-api CLI**

```bash
# Verify credentials and validate requests offline
gemini-api whoami
gemini-api generate "Hello from my agent" --dry-run

# Explore commands, models, and schemas
gemini-api --help
gemini-api explore
gemini-api models
gemini-api image --schema
```


!!! info " "

      **在 GitHub 上分享你的回饋。** 查看 [Gemini API CLI 存放庫](https://github.com/google-gemini/gemini-api-cli)，在終端機與代理工作流程中試用 `gemini-api` CLI，並回報問題或功能需求。

      [在 GitHub Issues 上回報問題 →](https://github.com/google-gemini/gemini-api-cli/issues)


## 常見問題 {#faq}


  

??? note "**什麼時候該用 gemini-api CLI，而不是 Google Gen AI SDKs？**"


      將 Gemini 嵌入正式應用程式程式碼庫與後端服務時，請使用具型別的 Google Gen AI SDKs（Python、TypeScript、Go、Java）。互動式終端機工作流程、Shell 指令碼與自主程式設計代理，則使用 `gemini-api` CLI，無狀態的 CLI 二進位檔可避免用完即丟的指令碼與原始 base64 酬載。


  

??? note "**gemini-api CLI 如何避免程式設計代理的上下文視窗膨脹？**"


      在 `gemini-api` CLI 中，媒體生成指令（`image`、`tts`、`music`、`video`）會把二進位檔案直接寫入磁碟，並只把輸出檔案路徑印到 stdout。代理也可以傳入 `--output-format json`、精簡的 `toon` 輸出，或內嵌的 `--jq` 篩選器，只擷取需要的欄位。


  

??? note "**哪些程式設計代理可搭配 Gemini API CLI 使用？**"


      任何具備 Shell 存取能力的代理都能直接使用 `gemini-api` CLI，包括 Google Antigravity、Claude Code、Codex、OpenClaw、Hermes、Cursor，或自訂代理迴圈。代理需要的一切，都能透過 `--help`、`--usage`（KDL）、`--schema` 與 `--dry-run` 離線自我描述。


  

??? note "**如何為 gemini-api CLI 設定驗證？**"


      在環境中設定 `GEMINI_API_KEY`，執行 `gemini-api configure --api-key "your-api-key"` 將其儲存在作業系統金鑰鏈或 `~/.config/gemini-api/config.yaml` 中，或執行 `gemini-api configure` 開啟互動式 CLI 設定提示。


**在終端機與代理中試用 Gemini API CLI**

在 macOS、Linux 或 Windows 上安裝實驗性的 v0.4.x 預覽版，並在 GitHub 上分享你的回饋。

[在 GitHub 上探索](https://github.com/google-gemini/gemini-api-cli)

