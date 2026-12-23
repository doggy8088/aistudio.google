# Gemini API CLI

Gemini API CLI（`gemini-api`）是一款無狀態、零相依性的命令列用戶端，專為具備 shell 存取權限的 AI 代理、指令碼與 CI 管線打造。您的程式設計代理可以用它生成文字與媒體、分析檔案，並將任務委派給 [Gemini 託管代理](/docs/agents/)。它可與 Antigravity、Claude Code、Cursor 以及任何標準 shell 環境搭配使用。


!!! info " "

      **使用 AI 程式設計代理嗎？**請在二進位檔旁一併安裝 [`gemini-api-cli`](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-cli) 技能，讓您的代理知道何時該呼叫 `gemini-api`，以及如何使用其旗標、結構描述與輸出格式：

      ```bash
      npx skills add google-gemini/gemini-skills --skill gemini-api-cli
      ```


模型與媒體指令以標準 shell 指令的形式，透過 [Interactions API](/docs/interactions-overview/) 執行。`decide` 指令則呼叫 [Decisions API](/docs/decisions-api/)。資源指令（例如 `files`、`models`、`voices` 與 `environments`）會呼叫各自的 Gemini API 端點。您可以從代理的子行程、您的終端機或 CI 管線執行相同的指令：

```bash
# 1. Install on macOS or Linux
curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash

# 2. Set your API key
export GEMINI_API_KEY="YOUR_API_KEY"

# 3. Generate media, analyze a file, or launch a background managed agent
gemini-api image "Minimalist isometric icon of a cloud database" \
  --output-mime-type image/jpeg \
  --out ./assets/db-icon.jpg
gemini-api analyze -i ./docs/quarterly-report.pdf "Summarize the key findings in three bullets."
gemini-api agent run "Compare WebRTC SFU architectures and cite sources" \
  --agent deep-research-preview-04-2026 \
  --background
```


!!! note " "

      `gemini-api` 是開源的 beta 版本，會隨 [Interactions API](/docs/interactions-overview/) 一同演進。次要版本之間可能出現破壞性變更。在自動化代理環境與 CI 管線中，請鎖定特定的[發行版本](https://github.com/google-gemini/gemini-api-cli/releases)。


## 選擇合適的 Gemini 工具 {#choose-tool}

當代理或指令碼需要直接從 shell **呼叫** Gemini、又不想在專案中加入 SDK 程式碼時，請使用 `gemini-api`。當您要將 Gemini **建置**進應用程式時，則請使用 SDK 與[程式設計代理設定](/docs/coding-agents/)：

| 工具 | 功能 | 使用時機 |
| :--- | :--- | :--- |
| **Gemini API CLI**（`gemini-api`） | 從任何 shell 呼叫 Gemini 模型與託管代理。 | 您的程式設計代理、shell 指令碼或 CI 工作需要在零專案相依性的情況下生成媒體、分析檔案，或執行背景研究代理。 |
| **[Google GenAI SDKs](/docs/libraries/)** | 將 Gemini 用戶端程式庫匯入 Python、TypeScript、JavaScript、Go、Java 或 C# 程式碼。 | 您要將 Gemini 功能建置進應用程式、後端服務，或即時的 [Live API](/docs/live-api/) 工作階段。 |
| **[Gemini Docs MCP & skills](/docs/coding-agents/)** | 為程式設計代理提供即時文件搜尋與最新 SDK 規則。 | 您的程式設計代理正在撰寫匯入 Google GenAI SDK 的應用程式程式碼。 |


!!! note " "

      `gemini-api` 是無狀態的 API 用戶端，並非互動式程式設計代理。它與 `@google/gemini-cli` 不同，後者已淘汰。


## 運作方式 {#how-it-works}

原始 REST 呼叫與互動式 CLI 經常為程式設計代理帶來問題：Base64 媒體會塞滿上下文視窗、互動式提示會卡住子行程，過時的訓練資料則會導致虛構的旗標。

四項設計抉擇讓 `gemini-api` 對代理而言保持可靠：

- **離線結構定義查詢**：傳入 `--usage` 可以 [KDL](https://kdl.dev) 格式輸出指令樹（約 59 KB）。在接受 `--body` 的指令上傳入 `--schema`，可輸出 JSON Schema（互動約 100 KB 至 110 KB，`decide` 約 24 KB）。請將這些輸出重新導向到檔案，或使用 `jq` 篩選，不要直接傾倒進代理的上下文。

- **檔案寫入磁碟、路徑印到 `stdout`**：媒體與轉錄指令將檔案寫入磁碟，只印出輸出路徑，讓二進位資料不進入上下文。當指令回傳多個檔案時，每行印出一個路徑。

- **預演與結構化輸出**：`--dry-run` 可驗證輸入、遮蔽憑證，並離線預覽 HTTP 請求，且不會讀取作業系統鑰匙圈。傳入 `-o json`、`-o toon` 或 `--jq` 可取得機器可讀的輸出，以及 `stderr` 上的結構化 JSON 錯誤。加上 `--agent-mode` 可將非串流 `stdout` 預設為精簡 TOON、在 `stderr` 輸出結構化 JSON 錯誤，並抑制互動式表單與色彩。在串流的 `generate` 與 `agent run` 上，傳入 `--stream=false` 可取得單一 TOON 物件，或傳入 `-o toon` 取得 TOON 格式的 SSE 事件。

  API 請求指令絕不會跳出提示，除非傳入 `--interactive`。設定指令（`configure`、`auth login` 與 `install-skill`）在無旗標呼叫時，會在 TTY 上開啟互動式表單。在 PTY 工作階段中請傳入 `--no-interactive` 或 `--agent-mode`，並請注意 `explore` 需要 TTY。請查看[結束碼](/docs/cli/#exit-codes)來處理失敗。

- **預設無狀態**：指令不保存任何隱藏的本機狀態。多步驟工作請明確串連：使用 `--previous-interaction-id`、上傳後的 `files/<id>` URI，或背景互動 ID。


使用 `-o json` 時，`image`、`music` 與 `video` 仍會將檔案寫入磁碟，並將中繼資料印到 `stdout`：

```json
{
  "kind": "image",
  "mime_type": "image/jpeg",
  "path": "/path/to/project/assets/db-icon.jpg",
  "response_id": "v1_...",
  "size_bytes": 2914159,
  "status": "completed"
}
```

當 `image` 回傳多個檔案時，`path` 只保存第一個檔案。請讀取 `paths`、`artifacts` 與 `count` 以取得所有輸出。API 回傳 `citations` 與 `text` 時，`image` 指令也會一併加入。`tts -o json` 會印出 `model`、`path`、`mime_type`、`size_bytes`，以及 `voice_id` 與 `usage` 等選用欄位，但不包含 `kind`、`response_id` 或 `status`。

## 開始使用 {#get-started}

安裝 CLI、將 `gemini-api` 加入 `PATH`、設定 `GEMINI_API_KEY`，並為您的程式設計代理安裝 `gemini-api-cli` 技能。

### 1. 安裝二進位檔 {#install}


=== "macOS and Linux"

      ```bash
      curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash
      ```

      若要安裝特定版本，請將 `GEMINI_VERSION` 設為發行標籤：

      ```bash
      curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | GEMINI_VERSION=<release-tag> bash
      ```

=== "Windows (PowerShell)"

      ```powershell
      iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 | iex
      ```

      若要安裝特定版本，請將 `$env:GEMINI_VERSION` 設為發行標籤：

      ```powershell
      $env:GEMINI_VERSION="<release-tag>"; iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 | iex
      ```

=== "Go"

      需要 **Go 1.26.10** 或更新版本：

      ```bash
      go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest
      ```

      若要鎖定特定發行標籤而非 `@latest`，請使用 `@<release-tag>`（例如 `@v0.8.0`）。

=== "Prebuilt binaries"

      從 [GitHub Releases](https://github.com/google-gemini/gemini-api-cli/releases) 下載 macOS、Linux 與 Windows 的版本封存檔，並將 `gemini-api` 加入您的 `PATH`。在 Docker 映像與 CI 中，請使用預先建置的封存檔來鎖定確切版本。

      安裝指令碼支援 `amd64` 與 `arm64`，並會驗證 SHA-256 校驗和。設定 `GEMINI_INSTALL_DIR` 可覆寫目標目錄。`install.sh` 不會修改 `PATH`，而 `install.ps1` 會更新您的使用者 `Path`。若要升級，請重新執行安裝程式或 `go install`。


### 2. 設定驗證並確認 {#authentication}

在 [Google AI Studio](https://aistudio.google.com/apikey) 建立 API 金鑰（請參閱 [API 金鑰](/docs/api-key/)）。在您的 shell 與代理的子行程環境中設定 `GEMINI_API_KEY`：

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

`gemini-api` 會讀取 `GEMINI_API_KEY`（OAuth 2.0 則讀取 `GEMINI_ACCESS_TOKEN`），且**不會讀取 `GOOGLE_API_KEY`**。憑證會依優先順序解析：CLI 旗標（`--api-key`／`--access-token`）＞ 環境變數 ＞ 作業系統鑰匙圈 ＞ `~/.config/gemini-api/config.yaml`。在 Windows 上，設定路徑為 `%USERPROFILE%\.config\gemini-api\config.yaml`，且 CLI 會忽略 `XDG_CONFIG_HOME`。每次請求只會傳送一個憑證；若在同一層級同時設定了 API 金鑰與存取 token，API 金鑰優先（在 `files register` 等僅限 OAuth 的指令上，請明確傳入 `--access-token`）。

在本機工作站上，請執行 `gemini-api auth login`，開啟 Google AI Studio 並驗證您的金鑰。它會以互動方式將金鑰儲存到作業系統鑰匙圈（macOS Keychain、Linux Secret Service 或 Windows Credential Manager），不必將明文金鑰貼進 shell 歷史記錄。傳入 `--api-key "$GEMINI_API_KEY"` 可直接儲存、不進行驗證。若鑰匙圈無法使用、寫入失敗，或在 2 秒後逾時，CLI 會改用明文 `config.yaml`（在 macOS 與 Linux 上模式為 `0600`）。

互動式 `auth login` 也會清除 `config.yaml` 中已儲存的任何 OAuth 存取 token；若作業系統鑰匙圈已啟用且可連線，也會一併清除（傳入 `--api-key` 則不會）。若要設定持續性預設值（例如 `--default-output-format` 或 `--clear`）與互動式輸入 OAuth token，請使用 `gemini-api configure`。傳入 `--no-keyring`（或設定 `GEMINI_NO_KEYRING=true`，請使用確切的小寫字串 `"true"`，而非 `"1"`），可改將憑證儲存在 `~/.config/gemini-api/config.yaml`。請執行以下指令登入並確認您的設定：

```bash
# Guided interactive setup (or pass --api-key "$GEMINI_API_KEY" to save directly)
gemini-api auth login

# Check the active credential source
gemini-api whoami

# Preview a request offline (does not touch the network, check the key, or read the keychain)
gemini-api generate "Confirm CLI setup in one sentence." --dry-run

# Verify your active credential against the live API
gemini-api models get gemini-helium
```

執行 `gemini-api auth logout` 可清除已儲存的憑證。若已設定 `--no-keyring` 或 `GEMINI_NO_KEYRING=true`，或作業系統鑰匙圈無法使用或逾時，它只會清除 `config.yaml`，且仍以 `0` 結束。


!!! warning " "

      請將 `GEMINI_API_KEY` 視為機密。在 CI 中，請從您的機密儲存空間注入該金鑰，不要將它提交到存放庫或建置檔案中。


### 3. 安裝代理技能 {#agent-instructions}

安裝 [`gemini-api-cli`](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-cli) 技能，讓您的程式設計代理知道何時該使用 `gemini-api`、如何查看 `--usage` 與 `--schema`，以及如何串連檔案路徑與互動 ID：

```bash
# Install the latest skill from GitHub (add --global for all projects)
npx skills add google-gemini/gemini-skills --skill gemini-api-cli

# Or install the copy bundled in the CLI offline, with no Node or npx
# (pass --agent with a name or "all", or --no-interactive, in scripts)
gemini-api install-skill --agent antigravity
```

在 Antigravity 中，您也可以安裝 [Gemini API plugin](/docs/coding-agents/#gemini-api-plugin)（`agy plugin install https://github.com/google-gemini/gemini-skills`），它將 `gemini-api-cli` 與所有官方 Gemini 技能及 Docs MCP 伺服器打包在一起。


??? note "手動備援（`AGENTS.md` / `CLAUDE.md`）"


      如果您的環境不支援代理技能，請將以下片段加入專案的 `AGENTS.md`、`CLAUDE.md`、`.cursorrules` 或系統提示詞：

      ```markdown
      ## Gemini API CLI (`gemini-api`)

      You have access to `gemini-api` through the shell. Use it to generate text or media (images, speech, music, video), analyze documents and recordings, run structured decisions (`decide`), or run and manage Gemini managed agents.

      1. Run `gemini-api --help` or `gemini-api <command> --help` to choose a command and check flags. Avoid printing `--usage` (~59 KB) or `--schema` (~100-110 KB for interaction commands) directly into context; redirect them to a file (`> schema.json`) or filter with `jq` (for example, `gemini-api generate --schema | jq '."$defs".ModelInteraction.properties | keys'`).
      2. Preview unfamiliar or complex calls offline with `--dry-run -o json` and confirm every nested `--body` field is preserved in the preview.
      3. For a single JSON result or `--jq` filtering on `generate` or `agent run`, pass `--stream=false -o json` (or `--stream=false --jq '<expr>'` so results stay single-object even when `GEMINI_OUTPUT_FORMAT` is set).
      4. To chain multi-step workflows, capture the output paths that media and transcription commands print to stdout (if `-o json` or `--agent-mode` is active, use `--jq '(.paths // [.path])[]'` for `image`, `--jq '.path'` for `tts`/`music`/`video`, `--jq '.id'` for `video --async`, `--jq '.results[].path'` for `transcribe`, and `--jq '.name'` for `files upload`), and the `id` values returned by `generate` or `agent run`.
      ```


接著照常向您的程式設計代理下達提示詞：

```none
Build a landing page for our developer tool. Use Gemini to generate a hero
illustration and a 15-second welcome voiceover, and start a background Deep
Research agent to compare competing CLI onboarding flows. Wire the assets and
findings into the page.
```

## 指令 {#commands}

執行 `gemini-api --help` 可列出所有指令、執行 `gemini-api explore` 以互動方式瀏覽、執行 `gemini-api version`（或 `-v`）查看已安裝的版本，或執行 `gemini-api completion` 產生 shell 自動完成設定（`bash`、`fish`、`powershell`、`zsh`）。

| 群組 | 指令 | 預設模型 | 功能 |
| :--- | :--- | :--- | :--- |
| Create | `generate` | `gemini-4-neon` | 生成文字並串流至 `stdout`（`--stream=false` 會回傳一個完整結果）。 |
| Create | `image` | `gemini-nano-banana-3` | 生成或編輯圖片（`-i`），寫入一或多個圖片檔案（預設格式取決於模型；傳入 `--output-mime-type image/png` 或 `image/jpeg` 以符合 `--out`），並印出每個路徑（每行一個）。 |
| Create | `tts` | `gemini-3.8-flash-tts` | 合成 24 kHz 單聲道 WAV 語音（一或兩位講者），可選用 `--style` 與 `--voice-prompt`，並印出輸出路徑。 |
| Create | `music` | `lyria-4` | 生成音樂曲目，寫入音訊檔案（預設為 48 kHz 立體聲 MP3，或使用 `--body` 取得 WAV），並印出其路徑。 |
| Create | `video` | `gemini-omni-1.2-flash` | 生成或編輯 MP4 影片並等待完成（`--async` 會立即回傳 ID）。 |
| Understand | `analyze` | `gemini-4-neon` | 回答關於 PDF、圖片、音訊、影片、CSV 與文字檔案、Office 文件，或公開 YouTube 網址的問題。 |
| Understand | `decide` | `gemini-decision-2` | 評估關於文字或媒體的是／否、單選與評分問題，並回傳校準後的機率。 |
| Understand | `transcribe` | `gemini-transcribe-1`（音訊）／`gemini-4-neon`（影片） | 寫入附講者標籤與時間戳記的轉錄稿（`md`、`text`、`json` 或 `srt`）並印出輸出路徑。 |
| Manage | `agent` | `gemini-4-neon`（模型執行） | 執行模型或託管代理（`run`、`status`、`cancel`、`delete-interaction`），管理自訂代理定義（`[Experimental]` `create`、`list`、`get`、`update`、`delete`），並管理可重複使用的代理範本（`templates` `create`、`list`、`get`、`update`、`delete`）。 |
| Manage | `voices` | — | 設計、混音、複製、列出、檢視與刪除自訂語音（`create`、`list`、`get`、`delete`）。`list` 子指令會同時回傳預建與自訂語音。 |
| Manage | `files` | — | 管理 Files API 中的檔案（`upload`、`list`、`get`、`delete`、`generated-files-list`，以及使用 OAuth 2.0 `--access-token` 為 Cloud Storage 檔案註冊的 `register`）。 |
| Manage | `models` | — | 不帶子指令的 `models` 會印出離線精選模型目錄；`models list`（可選用 `--all`）與 `models get <id>` 會查詢即時 API。 |
| Manage | `configure`、`auth`、`whoami` | — | 設定憑證與預設值（`configure`）、管理已儲存憑證（`auth login`、`auth whoami`、`auth logout`），並顯示目前的驗證狀態（`whoami`）。 |
| Manage | `install-skill` | — | 為支援的程式設計代理離線安裝內建的 `gemini-api-cli` 代理技能（`--agent`、`--global`、`--dry-run`）。 |
| Advanced | `environments` | — | 管理代管與自行代管沙箱環境（`[Experimental]` `create`、`list`、`get`、`delete`）、工作區檔案（`[Experimental]` `files list`；`files upload`、`files download`），以及自行代管執行階段（`connect`、`poll`、`serve`）。 |
| Advanced | `credentials` | — | `[Experimental]` 管理託管代理的已儲存伺服器端憑證（`create`、`list`、`get`、`update`、`delete`）。 |
| Advanced | `webhooks` | — | 管理 webhook 端點與簽署密鑰（`create`、`list`、`get`、`update`、`ping`、`rotate-signing-secret`、`delete`）。 |
| Advanced | `triggers` | — | `[Experimental]` 檢視、執行、更新與刪除現有的 cron 觸發條件（`list`、`get`、`update`、`run`、`list-executions`、`delete`）。目前尚不支援透過 CLI 建立新的觸發條件。 |

## 工作流程 {#workflows}

每個指令都預設使用適合其任務的模型。傳入 `--model`（`-m`）可選擇其他模型。執行 `gemini-api models` 可查看離線目錄，或執行 `gemini-api models list` 查看您的金鑰可用的即時模型。

有四個預設模型需要付費 API 金鑰：`gemini-4-neon`（也用於影片 `transcribe` 與 `agent run` 的模型執行）、`gemini-nano-banana-3`、`lyria-4` 與 `gemini-omni-1.2-flash`。`tts`、`decide` 與音訊 `transcribe` 的預設模型可在 Free tier 使用（語音混音與複製需要 Paid Tier 1+）。在 Free tier 上，文字與分析指令請傳入 `-m gemini-helium`。

### 圖片生成與編輯 {#image}

建置 Web 或行動 UI 的代理可以使用 [Nano Banana](/docs/image-generation/)（預設：`gemini-nano-banana-3`）生成預留位置圖片、圖示與主視覺圖片。請傳入 `--output-mime-type` 以符合您的 `--out` 副檔名（`.png` 使用 `image/png`，`.jpg` 使用 `image/jpeg`）。不透明提示詞預設為 JPEG，透明提示詞預設為 PNG。將生成出的路徑以 `-i` 傳回（或傳入 `--previous-interaction-id`）即可編輯該圖片：

```bash
# Generate a 16:9 JPEG image at 2K resolution (1K, 2K, 4K, or 8K) and capture its path
HERO_PATH=$(gemini-api image "Friendly robot mascot in a sunlit workshop, space on left for headline" \
  --aspect-ratio 16:9 \
  --image-size 2K \
  --output-mime-type image/jpeg \
  --out ./public/images/hero.jpg)

# Edit the generated image
gemini-api image "Add a winter scarf and soft snowfall outside the window" \
  -i "$HERO_PATH" \
  --output-mime-type image/jpeg \
  --out ./public/images/hero-winter.jpg
```

多次傳入 `-i` 可合併參考圖片，例如角色圖與風格指南。其他圖片旗標包括 `--background`（`auto`、`transparent`、`opaque`）、`--mask`（用於遮罩編輯的無損 PNG）與 `--task`（不帶提示詞的 `upscale`，或 `svg_layering`）。您也可以傳入 `--input-resolution`、`--thinking-level`、`--search`（`web`、`image` 或 `web,image`）、`--stdin` 與 `--raw-response`。`gemini-3.1-flash-image` 也支援 `--image-size 512`。

### 語音合成與自訂語音 {#tts}

`gemini-api tts` 可合成 24 kHz 單聲道 WAV 音訊（`gemini-3.8-flash-tts`），適用於 UI 提示音、無障礙預覽與旁白導覽。預設語音為 `Kore`。使用 `--voice`（`-v`）可選擇預建或自訂的 `voice_<id>` 語音，或使用 `--voice-prompt` 直接設計新的自訂語音。

使用 `--style` 調整整體語氣。模型會逐字朗讀提示詞文字，因此請將表演指示放在 `--style` 中。若是雙人對話，請在提示詞中為每一輪標記講者（可選擇性地加入行內 `[style]` 指示），並將講者對應到語音：

```bash
# Single-speaker speech with delivery style
gemini-api tts "Build succeeded. All integration tests passed." \
  --voice Aoede \
  --style "calm and cheerful" \
  --out ./public/audio/build-ok.wav

# Multi-speaker dialogue with per-turn style cues (exactly two prebuilt voices; synthesize custom voices as separate turns)
gemini-api tts "Alice [excited]: Welcome to the release walkthrough! Bob [calm]: Let's look at what shipped today." \
  --multi-speaker "Alice=Kore,Bob=Puck" \
  --out ./public/audio/release-intro.wav

# Design and store a custom voice on the fly, then speak with it
# (stored voice counts toward project quota and expires after 1 year of inactivity)
gemini-api tts "Welcome to the release briefing." \
  --voice-prompt "Warm, upbeat narrator" \
  --out ./public/audio/welcome.wav
```

若要另外建立、檢視、列出或刪除可重複使用的語音，請使用 `gemini-api voices`（請參閱[語音設計](/docs/voice-design/)、[語音混音](/docs/voice-remixing/)與[語音複製](/docs/voice-replication/)）：

```bash
# Design and persist a reusable voice (returns a voice_<id>)
gemini-api voices create \
  --store=true \
  --voice '{"type":"prompted","prompted":{"input":"Warm, calm narrator with a British accent"}}'

# List available voices filtered by language (array filter flags take JSON arrays; --search takes a plain string)
gemini-api voices list --language-code '["en-US"]'
```

### 音樂與影片 {#music-video}

使用 [Lyria](/docs/music-generation/)（預設：`lyria-4`）創作原創曲目，並使用 [Gemini Omni](/docs/omni/)（預設：`gemini-omni-1.2-flash`）生成 MP4 影片：

```bash
gemini-api music "Warm ambient synth and acoustic guitar background track, 95 BPM" \
  --out ./public/audio/bg-track.mp3

gemini-api video "A drone shot of a mountain landscape at sunrise." \
  --aspect-ratio 16:9 \
  --resolution 1080p \
  --out ./public/video/mountain-sunrise.mp4
```

`lyria-4` 可生成約 45 秒至 5 分鐘的曲目。它接受文字與一個純器樂 WAV 或 MP3 音訊參考（以 `--body` 傳入），不接受圖片。若要以 `--body` 進行圖片轉音樂，請傳入 `-m lyria-3.5`；若要 30 秒片段，請傳入 `-m lyria-3-clip-preview`。

`video` 指令預設會等待生成完成，並將 MP4 檔案寫入磁碟。傳入 `--async` 可立即回傳互動 ID，之後再執行 `gemini-api video --resume <id> --out <path>`。傳入 `-i` 可讓現有圖片動起來，或傳入 `--previous-interaction-id` 來延伸或編輯先前的影片。

### 文字生成 {#generate}

`gemini-api generate` 會使用 `gemini-4-neon`（預設）將文字串流至 `stdout`：

```bash
gemini-api generate "Write a one-paragraph welcome message for new users of a note-taking app."
```

加上 `--stdin` 可將純文字以管線傳入提示詞（未加上 `--stdin` 時，以管線傳入的 stdin 會被解析為 JSON 格式的 `--body`）。傳入 `-i` 可附加檔案、`--system` 可設定系統指令，或傳入 `--previous-interaction-id` 接續先前的互動。在 `generate` 或 `agent run` 上傳入 `--store=false` 可略過儲存該互動。`tts`、`analyze` 與 `transcribe` 指令在互動請求中一律傳送 `store: false`，不過 `tts --voice-prompt` 仍會以 `store: true` 建立已儲存的語音。

當 API 在 `generate`、`agent run`、`image` 與 `music` 上回傳 `requires_continuation` 時，長回應會自動接續。對於 `agent run --background`、`--body` 中的 `"background": true` 與 `--agent`，CLI 會略過自動接續。傳入 `--auto-continue=false` 可停用，或傳入 `--max-continuations` 限制包含第一個回應在內的回應總數（預設為 `10`）。在 `generate` 與 `agent run` 上，傳入 `--continuation-token` 可手動接續。

### 文件分析與轉錄 {#analyze}

`analyze`（`gemini-4-neon`）可回答關於 PDF、圖片、音訊、影片、CSV 與文字檔案、Office 與 OpenDocument 檔案，以及公開 YouTube 網址的問題。`transcribe`（音訊使用 `gemini-transcribe-1`；影片會自動改用 `gemini-4-neon`）會將格式化的轉錄稿（`md`、`text`、`json` 或 `srt`）寫入磁碟：

```bash
gemini-api analyze -i ./docs/product-brief.pdf "List the open questions and who owns each one." > open-questions.md

gemini-api transcribe -i ./fixtures/customer-call.mp4 --format srt --out ./fixtures/customer-call.srt
```

`gemini-transcribe-1` 支援最長 8 小時的音訊轉錄與詞彙層級時間戳記，啟用講者分離時最長 15 分鐘（請參閱[音訊轉錄](/docs/transcribe/#speaker-diarization)）。講者標籤預設開啟，因此音訊超過 15 分鐘時請傳入 `--no-speakers`，或傳入 `-m gemini-3.5-transcribe`，以講者標籤轉錄最長 30 分鐘。`transcribe` 指令會將輸出格式化為片段層級時間戳記（包括 `--format json`），並以同步方式執行，等待完整轉錄稿完成後才回傳。若需要原始詞彙層級時間戳記，或對 1 至 8 小時的音訊執行背景工作，請使用 `generate` 或 `agent run`。

`-i`（`--input`）接受本機路徑、上傳後的 `files/<id>` URI，或公開 YouTube 網址。CLI 會拒絕其他 `https://` 網址（完整的 Files API 網址除外），且 `transcribe` 只接受本機檔案與 `files/<id>`（不接受 YouTube 網址）。多次將 `-i` 傳入 `analyze` 可比較檔案，例如修改前後的螢幕截圖。

對於試算表或其他 Office 文件（`.xlsx`、`.xls`、`.ods`、`.docx`、`.pptx`），若您的作業系統缺少對應的 MIME 類型項目，請加入 `--mime-type`。`--mime-type` 旗標適用於單一 `-i` 輸入。多個檔案請先使用 `files upload --mime-type` 上傳。

`gemini-api` 以行內方式傳送本機檔案，每次請求在所有 `-i` 輸入之間共用 CLI 強制執行的上限，約為原始二進位資料 **累計** 14 MB（包含 base64 編碼的請求酬載為 20 MB）。對於較大的檔案，請先用 `files upload --wait` 上傳一次，再重複使用回傳的 `files/<id>` URI：

```bash
# In default pretty mode, stdout prints the bare files/<id> URI.
# If GEMINI_OUTPUT_FORMAT or --agent-mode is set, append --jq '.name'.
FILE_URI=$(gemini-api files upload ./recordings/all-hands.mp4 --wait)

gemini-api analyze -i "$FILE_URI" "List action items with owners and timestamps."
gemini-api transcribe -i "$FILE_URI" --format json --out ./recordings/all-hands.json
```

### 結構化決策 {#decide}

`gemini-api decide` 使用 [Decisions API](/docs/decisions-api/)（預設：`gemini-decision-2`）評估是／否（`noul`）、單選（`choice`）與評分量尺評分（`score`）問題，並回傳校準後的機率。傳入加引號的問題可進行單次是／否檢查；傳入 `--body` 則可用於 `choice`、`score` 與批次問題（使用 `--schema` 查看欄位）：

```bash
# Single yes/no check over piped text
echo "The blue mug arrived cracked on Wednesday." | \
  gemini-api decide --stdin "Did the item arrive damaged?"

# Route a ticket with a choice question
gemini-api decide -i ./ticket.txt --body '{
  "questions": {
    "queue": {
      "type": "choice",
      "instructions": "Which support queue should handle this message?",
      "criteria": {
        "billing": "Payment, invoice, or refund questions.",
        "replacements": "Damaged, missing, or wrong items.",
        "general": "Product questions and account updates."
      }
    }
  }
}'
```

`decide` 使用 `-i` 接受本機檔案、`files/<id>` URI，以及指向圖片、音訊、影片或 PDF 的 `https://` 連結。若您依賴針對 Gemini Decision 1 校準的門檻值，請傳入 `-m gemini-decision-1`（請參閱[模型校準與遷移](/docs/decisions-api/#calibration-migration)）。

### 執行與管理代理 {#managed-agents}

您的程式設計代理可以將多步驟研究或沙箱任務委派給 [Gemini 託管代理](/docs/agents/)，例如 [Deep Research 代理](/docs/deep-research/)。在 `agent run` 上傳入 `--background`，可立即取得互動 ID，不必保持串流開啟：

```bash
# Launch a Deep Research job in the background and capture its interaction ID
RESEARCH_ID=$(gemini-api agent run "Compare open-source vector index benchmarks and cite primary papers." \
  --agent deep-research-preview-04-2026 \
  --background \
  --jq '.id')

# Check status or fetch the finished result while continuing other work
gemini-api agent status "$RESEARCH_ID" -o json
```

執行 `gemini-api agent cancel <id>` 可停止執行中的工作。使用 `agent run` 與 `--body '{"environment":"remote"}'`，可在遠端沙箱中啟動 [Antigravity 代理](/docs/antigravity-agent/)。使用 `gemini-api environments files`（`list`、`upload`、`download`）可檢視或傳輸沙箱工作區檔案。使用 `agent create`、`list`、`get`、`update` 與 `delete` 可管理[自訂代理](/docs/custom-agents/)，或使用 `agent templates` 管理可重複使用的範本（請參閱 [Agents API 參考資料](/api-reference/agents/)）。

若要連接自己的沙箱執行階段，請使用 `gemini-api environments create --mode self_hosted` 建立環境。接著設定 `GEMINI_ENVIRONMENT_KEY` 並執行 `gemini-api environments connect`（建議採用此方式而非 `--environment-key`，讓機密不留在 shell 歷史記錄與行程清單中）。詳情請參閱[自行代管環境](/docs/agent-environment/#self-hosted-environments)。

## 自訂請求主體 {#custom-bodies}

在 `generate`、`image`、`music`、`video` 與 `agent run` 上，使用 `--body` 傳入原始的 [Interactions API](/docs/interactions-overview/) JSON 酬載（行內、`@file.json`，或以 `@-` 從 stdin 傳入）。`decide` 指令使用 [Decisions API](/docs/decisions-api/) 請求格式。另有十四個資源指令接受 `--body` 與 `--schema`，並使用各自的結構定義，總計 20 個指令。這些指令涵蓋建立與更新指令，以及 `files register`、`webhooks ping` 與 `webhooks rotate-signing-secret`。

使用 `--body` 可設定 `response_format` 結構定義、函式呼叫工具、`generation_config`，或 `"store": false`（在 `generate` 與 `agent run` 上也可使用 `--store=false`）。若以管線傳入的 stdin 較慢，請明確傳入 `--body @-`。隱含的管線 stdin 有 1 秒期限；當 CLI 引數或輸入旗標已設定時，CLI 會靜默略過閒置的管線（包括 `"store": false` 等欄位）。

任務指令（`tts`、`analyze`、`transcribe`）與檔案上傳指令（`files upload`、`environments files upload`）不接受 `--body` 或 `--schema`。若需要完整控制請求，請使用 `gemini-api generate` 或 `gemini-api agent run`。請執行 `gemini-api <command> --schema`，並重新導向到檔案或以管線傳入 `jq`，檢查有效欄位：

```bash
# Inspect the JSON Schema for the request body
gemini-api generate --schema > generate-schema.json

# Return schema-constrained JSON and skip storing the interaction
cat logs.txt | gemini-api generate "Extract every error message from these logs." \
  --stdin \
  --body '{
    "response_format": {
      "type": "text",
      "mime_type": "application/json",
      "schema": {
        "type": "object",
        "properties": {"errors": {"type": "array", "items": {"type": "string"}}},
        "required": ["errors"]
      }
    },
    "store": false
  }'
```

`--body` 會與指令旗標合併。在意圖指令（`generate`、`image`、`music`、`video`、`agent run`）與 `decide` 上，旗標與 `--body` 的鍵若衝突，會以 `2` 結束。不過，`-i`、`--stdin`、`image --mask` 與 `music -f` 會合併進 `input`，而 `image --search` 會附加到 `tools`，除非已有 `google_search` 工具。在資源指令上，旗標則會覆寫 `--body`（`credentials` 的 `--body-param` 除外，它會以 `2` 結束）。


!!! warning " "

      意圖指令、`decide` 與 `credentials` 上的未知**頂層**鍵會以 `2` 結束。其他資源指令會發出警告並捨棄這些鍵；若傳入 `--agent-mode`，則會以 `2` 結束。單一 JSON 物件中重複的鍵會保留最後一個值。

      `decide` 上的未知**巢狀**鍵會以 `2` 結束。在 `generation_config` 等型別化物件中，CLI 會靜默捨棄這些鍵。在 `response_format` 中，未知鍵通常會傳遞至伺服器，不過具有多鍵 `schema` 的 `type: "text"` 物件仍可能靜默捨棄未知的同層鍵，且 `schema` 內不受支援的 JSON Schema 關鍵字可能會遭到忽略。請務必使用 `--dry-run -o json` 驗證自訂酬載，並確認每個巢狀欄位都出現在請求預覽中。


## 結束碼 {#exit-codes}

每個指令都會回傳具型別的結束碼，讓指令碼與代理無需解析錯誤文字即可處理失敗。例如，`3` 表示驗證問題，`2` 表示指令語法無效：

| 代碼 | 意義 |
| :--- | :--- |
| `0` | 指令執行成功（不帶其他引數的 `auth login --agent-mode` 也會以狀態 `action_required` 以 `0` 結束）。 |
| `1` | 執行階段或 API 錯誤，例如網路故障、需要付款（`402`）、速率限制（`429`）、找不到（`404`）、伺服器錯誤（`5xx`）、服務或計費已停用、達到 `--max-continuations`，或 `decide` 安全封鎖。互動以 `failed` 或 `cancelled` 結束時也會回傳此碼；在 `video`、`tts`、`analyze`、`transcribe` 上以 `incomplete` 或 `budget_exceeded` 結束時，或 `image` 或 `music` 沒有媒體時亦然。 |
| `2` | 使用方式或驗證錯誤，例如未知旗標、缺少輸入、旗標與 `--body` 鍵衝突，或請求驗證失敗（通常為 HTTP `400` 或 `422`）。 |
| `3` | 驗證或授權失敗，例如 API 金鑰或 token 遺失或無效（通常為 HTTP `401` 或 `403`，或 API 金鑰遭拒時的 `400`）。 |

執行 `gemini-api --help-global` 可列出每個指令共用的全域旗標（驗證、輸出、網路與診斷）。

## 限制 {#limitations}

- **API 版本預設值**：與最新的 Google GenAI SDKs（預設為 `v1`）不同，`gemini-api` 預設使用 **`v1beta`**，讓 `v1beta` 端點與模型（例如 TTS、音樂、轉錄、決策與託管代理）無需額外設定即可運作。請使用 `--api-version` 或 `GEMINI_API_VERSION` 覆寫（請參閱 [API 版本](/api-reference/api-versions/)）。
- **串流與 `--jq`**：在 `generate` 與 `agent run` 上傳入 `--stream=false` 搭配 `-o json`，可回傳單一 JSON 回應物件，而非 NDJSON SSE 事件。將 `--jq` 與 `-o` 或 `GEMINI_OUTPUT_FORMAT` 併用時，也請加入 `--stream=false`，讓篩選器針對完整回應執行。
- **行內檔案大小與網址輸入**：行內 `-i` 輸入共用 CLI 強制執行的上限，約為每次請求原始二進位資料 **累計** 14 MB（包含 base64 編碼的酬載為 20 MB）。在大多數指令上，`-i` 接受本機路徑、`files/<id>` 與公開 YouTube 網址（不接受任意 `https://` 網址；`transcribe` 不接受 YouTube 網址）。`decide` 接受本機路徑、`files/<id>`，以及指向圖片、音訊、影片與 PDF 的 `https://` 連結（CLI 會拒絕 YouTube 網址）。較大的檔案請使用 `gemini-api files upload` 上傳（每個檔案上限 2 GB，PDF 與 Office／OpenDocument 檔案上限 50 MB；48 小時後刪除）。
- **旗標語法說明**：`-o` 一律代表 `--output-format`（`--out` 沒有短旗標）。API 陣列型旗標（例如 `files register --uris`、`webhooks create --subscribed-events`，以及 `--search` 以外的 `voices list` 篩選條件）接受單一 JSON 陣列字串（`'["a","b"]'`），而非重複傳入旗標。相對地，`-i` 與 `-H` 只能重複傳入，`image --search` 只能以逗號分隔（`web,image`），而 `install-skill --agent` 與 `configure --clear` 兩種方式皆可。
- **不支援雙向串流**：對於模型與媒體呼叫，`gemini-api` 支援標準 HTTP 請求、SSE 串流與非同步輪詢，不支援雙向 WebSocket 或 WebRTC。只有自行代管的 `environments connect` 與 `serve` 會開啟外連 `wss://` 連線。即時語音、影片或互動世界請使用搭配 [Google GenAI SDKs](/docs/libraries/) 的 [Live API](/docs/live-api/) 或 [Genie 4](/docs/genie/)。

## 後續步驟 {#whats-next}

- [程式設計代理設定](/docs/coding-agents/)
- [Interactions API](/docs/interactions-overview/)
- [Gemini 託管代理](/docs/agents/)
- [GitHub 上的 gemini-api-cli 技能](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-cli)
- [GitHub 上的 gemini-api-cli](https://github.com/google-gemini/gemini-api-cli)
