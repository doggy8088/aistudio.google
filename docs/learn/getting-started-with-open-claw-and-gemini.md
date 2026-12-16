# OpenClaw 與 Gemini 入門


**取得 Gemini API 金鑰**

從 Google AI Studio 取得免費金鑰，開始建置。

[取得 API 金鑰](/apikey)


  

**相關指南**

**[Gemini 模型總覽](/docs/models/)**

比較 Gemini 模型的速度、推理與上下文大小


  

**[使用 Google 搜尋接地](/docs/grounding/?mode=search)**

讓模型連接即時網路搜尋並附引用


  

**[OpenClaw Google 供應商文件](https://docs.openclaw.ai/providers/google)**

OpenClaw 與 Google AI 整合的官方指南


  

**[Gemini Live API 指南](/docs/live/)**

雙向即時語音串流


  

**[使用 Gemini 進行函式呼叫](/docs/function-calling/)**

建置自訂工具與結構化 API 整合


[OpenClaw](https://openclaw.ai/) 是一個開源的個人 AI 助理（[OpenClaw 2.0](https://openclaw.ai/blog/openclaw-2-accidentally)），設計為在你的裝置上本機運行、整合你日常使用的通訊管道，並執行真實世界的任務。將 OpenClaw 與 Google Gemini API 搭配，你就得到代理運算的理想基礎：高 token 輸送量（[每秒 300+ token](https://artificialanalysis.ai/#speed)）、龐大的上下文視窗，以及零設定的 Google 搜尋接地。無論你是透過瀏覽器 Control UI 互動，還是把你的 Claw 連接到 Telegram、Discord、WhatsApp 或 Slack，OpenClaw 都會在你的規則下運作，具備跨工作階段的持久記憶、完整的檔案系統存取權、瀏覽器自動化，以及沙箱化的 shell 執行能力。在 [OpenClaw 文件](https://docs.openclaw.ai) 中了解更多，並探索 [Gemini API 文件](/docs/)。

## OpenClaw 能做什麼 {#what-openclaw-can-do}


  

**隨時隨地聊天**

從瀏覽器 Control UI、Telegram、Discord、WhatsApp 或 Slack 與你的助理對話，無需更換後端。


  

**原生網路搜尋接地**

每當需要最新上下文，Gemini 就會自動搜尋 Google 並回傳行內引用。不需要額外的搜尋金鑰。


  

**整合的本機工具**

配備瀏覽器自動化、本機終端機執行與直接的檔案系統存取，為你執行工作流程。


  

**持久記憶**

跨對話保留記憶，讓它了解你的偏好、專案與工作風格。


**取得 Gemini API 金鑰**

從 Google AI Studio 取得免費金鑰，開始建置。

[取得 API 金鑰](/apikey)


## 1. 安裝 OpenClaw 2.0 {#1-install-openclaw-2-0}

使用 npm 全域安裝 OpenClaw。發行詳情請參閱 [OpenClaw v2026.8.1 發行說明](https://docs.openclaw.ai/releases/2026.8.1)。

```bash
npm install -g openclaw@2026.8.1

# Verify installation
openclaw --version
# Output: OpenClaw 2026.8.1 (ea80657)
```

## 2. 設定 Gemini 驗證 {#2-configure-gemini-authentication}

從 [Google AI Studio](/apikey) 取得免費的 API 金鑰。驗證與速率限制的詳情，可閱讀 [Gemini API 快速入門](/docs/quickstart/)。

在你的終端機中匯出你的金鑰，並執行 onboarding 將它存入 OpenClaw 的本機設定檔儲存區：

```bash
export GEMINI_API_KEY="your-gemini-api-key-here"

openclaw onboard --non-interactive --accept-risk --skip-health \
  --mode local \
  --auth-choice gemini-api-key \
  --gemini-api-key "$GEMINI_API_KEY"
```


!!! info " "

      **不需要額外的搜尋金鑰**：你可以安心忽略 onboarding 中關於設定 Brave 搜尋金鑰的任何建議。Gemini 會透過 [Google 搜尋接地](/docs/grounding/?mode=search)原生處理搜尋。詳情請參閱 [OpenClaw 搜尋工具文件](https://docs.openclaw.ai/tools/gemini-search)。

      [檢視 Gemini 模型。](/docs/models/)


## 3. 選取你的 Gemini 模型 {#3-select-your-gemini-model}

OpenClaw 不綁定特定模型，可支援 Google 的整個 Gemini 產品線。你可以依需求，從 [Gemini 模型指南](/docs/models/) 設定任何模型，例如用 Flash 進行快速的互動回合，或用 Pro 進行深度的多步驟程式設計。

將 [**Gemini 3.8 Flash**](/docs/models/gemini-3.8-flash/) 設為你的預設代理模型，然後檢查你的供應商設定：

```bash
# Set Gemini 3.8 Flash as default agent model
openclaw models set google/gemini-3.8-flash

# Verify model discovery and authentication status
openclaw models list --provider google
```


!!! info " "

      **不綁定特定模型**：OpenClaw 支援所有 Gemini 模型。隨時可用 `openclaw models set <model-name>` 切換模型。如果 OpenClaw 警告該模型不在本機目錄中，你可以安心忽略。OpenClaw 會在你的第一個回合，依 Google AI Studio 解析並驗證該模型。


## 4. 透過 CLI 測試推論 {#4-test-inference-via-cli}

直接在終端機中執行一個獨立的代理回合，驗證驗證與模型推論是否正常運作：

```bash
openclaw agent --local --agent main --message "Hello! What model are you running?"
```

**輸出**

```none
I am currently running on google/gemini-3.8-flash.
What would you like to call me?
```

![在終端機中執行 Gemini 的 OpenClaw CLI 設定](https://www.gstatic.com/cloud-cms/844907bd58c4e555a74696c4c4a8c380.webp)

## 5. 啟動 gateway 並開啟 Control UI {#5-start-the-gateway-launch-control-ui}

將 gateway 設為本機模式並啟動它。接著在 `http://127.0.0.1:18789/` 開啟瀏覽器 Control UI 儀表板，並以你的本機工作階段 token 進行驗證：

```bash
# Set gateway to local mode and start it
openclaw config set gateway.mode local
openclaw gateway run

# Open the dashboard in your browser
openclaw dashboard
```

![連接到 Gemini 的 OpenClaw Control UI](https://www.gstatic.com/cloud-cms/52072f79186fdb69b7c380d46f3f0de9.png)

## Google 搜尋接地（預設啟用） {#google-search-grounding-enabled-by-default}

只要存在 `GEMINI_API_KEY`，Google 搜尋接地就會預設啟用。你不需要額外的設定或搜尋金鑰。在聊天工作階段中，Gemini 會在需要最新上下文時，自主執行附引用的網路搜尋。詳情請參閱 [OpenClaw 搜尋工具文件](https://docs.openclaw.ai/tools/gemini-search) 與 Google 的[搜尋接地指南](/docs/grounding/?mode=search)。

直接從你的終端機測試搜尋接地：

```bash
openclaw capability web search --query "Latest gemini models"
```

![在 OpenClaw Control UI 中附引用的 Google 搜尋接地](https://www.gstatic.com/cloud-cms/817ff603f82ee5873ff344a59461af9b.webp)

## 使用其他 Gemini 功能 {#using-other-gemini-capabilities}

OpenClaw 也連接 Google 的專門多模態模型。你可以為圖片、影片與音訊任務設定專用模型：

* **[圖片生成](https://docs.openclaw.ai/tools/image-generation)**：以 `openclaw models set-image google/gemini-3.1-flash-image` 設定 Google 的圖片模型（參閱 [Gemini Vision 文件](/docs/image-understanding/)）。
* **[影片生成](https://docs.openclaw.ai/tools/video-generation)**：以 `google/veo-3.1-fast-generate-preview` 生成 4–8 秒影片。
* **[音樂生成](https://docs.openclaw.ai/tools/music-generation)**：透過 `google/lyria-3-clip-preview` 以提示詞驅動音樂生成。
* **[文字轉語音](https://docs.openclaw.ai/providers/google#text-to-speech)**：Gemini 批次文字轉語音，支援風格提示詞（`gemini-3.1-flash-tts-preview`）。
* **[即時語音](https://docs.openclaw.ai/providers/google#realtime-voice)**：使用 [Gemini Live API](/docs/live/) 的低延遲雙向語音串流（`gemini-3.1-flash-live-preview`）。

如需最新的模型變體、上下文長度與配額，請查閱官方 [Gemini 模型指南](/docs/models/) 與 [OpenClaw Google 文件](https://docs.openclaw.ai/providers/google)。

## 連接聊天管道 {#connecting-chat-channels}

使用 CLI 指令將你的 Gemini 助理連接到你的通訊應用程式。各平台的設定步驟請參閱 [OpenClaw 管道文件](https://docs.openclaw.ai/channels)：

```bash
# Browse all supported channels
openclaw channels list --all

# Interactive setup wizard
openclaw channels add

# Add Telegram bot
openclaw channels add --channel telegram --token "<BOT_TOKEN>"

# Add WhatsApp via QR code terminal login
openclaw channels login --channel whatsapp

# Add Discord bot
openclaw channels add --channel discord --token "<BOT_TOKEN>"

# Verify channel status
openclaw channels status --probe
```

## 常見問題 {#faq}


  

??? note "**OpenClaw 可以使用哪些 Gemini 模型？**"


      OpenClaw 可與 Gemini API 支援的任何模型搭配運作。你可以執行 Gemini Flash 模型進行快速的互動代理迴圈、Gemini Pro 模型處理複雜推理與大型程式碼庫，或 Gemini Live API 進行即時語音串流。最新的模型變體、功能與上下文大小，請查閱 Gemini 模型指南。你可以隨時用 openclaw models set MODEL_NAME 切換使用中的模型。


  

??? note "**網路搜尋接地需要另外的 API 金鑰嗎？**"


      不需要。當你設定 GEMINI_API_KEY 時，OpenClaw 會使用 Gemini 原生的 Google 搜尋接地。搜尋會透過 Gemini API 執行並附上引用，因此你不需要 Brave 或 Bing 這類第三方搜尋金鑰。


  

??? note "**OpenClaw 把記憶與認證資訊儲存在哪裡？**"


      OpenClaw 在你的機器上本機運行。認證資訊、對話紀錄、工具設定與記憶設定檔都留在你的本機設定檔目錄中。哪些工具啟用、權限如何運作，都由你控制。


  

??? note "**可以在無頭伺服器上執行 OpenClaw 嗎？**"


      可以。執行 openclaw gateway install && openclaw gateway start，把 OpenClaw 註冊為持久的背景常駐程式。接著你可以連接 Telegram、Discord 或 WhatsApp 與助理聊天，不必保持終端機視窗開啟。


**開始使用 OpenClaw 與 Gemini 建置**

從 Google AI Studio 取得免費的 API 金鑰、安裝 OpenClaw，在一分鐘內啟動你的助理。

[取得 Gemini API 金鑰](/apikey)

