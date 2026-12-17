# Gemini Live API 總覽

Gemini Live API 以同一個 Live 模型家族的兩條互補路線，支援低延遲、即時的語音與影片應用程式：[Gemini Live 1](/docs/models/gemini-live-1/) 適用於輪流對話的對話代理，[Gemini Live Duplex 1](/docs/models/gemini-live-duplex-1/) 則適用於全雙工、能重疊交談的影音同伴。

![](https://www.gstatic.com/cloud-cms/995b16822e9fa0e87694e97e1da60e42.png)

[試用 Gemini Live 1](https://aistudio.google.com/live?model=gemini-live-1)

[試用 Duplex 1](https://aistudio.google.com/live?model=gemini-live-duplex-1)

[從 GitHub 複製範例應用程式](https://github.com/google-gemini/gemini-live-api-examples)

[使用程式設計代理技能](/docs/coding-agents/)

## 選擇 Live 模型 {#choose-a-model}

請依你的延遲、互動方式與部署需求，挑選合適的路線：

*   選擇 [Gemini Live 1](/docs/models/gemini-live-1/)（`gemini-live-1`，Stable / GA），適用於全球正式環境的語音代理、客戶支援、電話通訊、多語言對話（70 多種語言）、多步驟工具呼叫，以及第三方框架外掛。
*   選擇 [Gemini Live Duplex 1](/docs/models/gemini-live-duplex-1/)（`gemini-live-duplex-1`，於 `v1beta` 發佈），打造能聆聽、即時觀看 1 FPS 相機或螢幕畫面，並同時以自然的附和回應與流暢插話開口說話的全雙工影音同伴。針對英文最佳化並提供預設語音；其他語言的效能、一致性與語音品質可能有所差異。免費與付費層級皆可使用，並依層級設有同時工作階段上限；不適合全天候常駐的應用程式。
*   若你的專案仰賴既有的 `BidiGenerateContent` 整合且不想更換模型，請保留 [Gemini 4 Live](/docs/models/gemini-4-live/)（`gemini-4-live`，Stable / GA）。


| 功能 | [Gemini Live 1](/docs/models/gemini-live-1/) | [Gemini Live Duplex 1](/docs/models/gemini-live-duplex-1/) | [Gemini 4 Live](/docs/models/gemini-4-live/) | [Gemini 4 Live Translate](/docs/models/gemini-4-live-translate/) | [Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1/) |
| --- | --- | --- | --- | --- | --- |
| 模型 ID | `gemini-live-1` | `gemini-live-duplex-1` | `gemini-4-live` | `gemini-4-live-translate` | `gemini-transcribe-live-1` |
| 狀態與存取 | Stable（GA）；免費與付費層級 | 於 `v1beta` 發佈；免費與付費層級，同時連線上限 1/10/25/50，不適合全天候常駐應用程式 | Stable（GA）；免費與付費層級 | Stable（GA）；免費與付費層級 | Stable（GA）；免費與付費層級 |
| 計費 | 依 token 計費 | 依工作階段分鐘數 + 思考 token 計費 | 依 token 計費 | 依 token 計費 | 依 token 計費 |
| 互動方式 | 輪流對話、插話、自動或手動 VAD、Proactive Video | 全雙工影音串流、附和回應、連續 1 FPS 視覺 | 輪流對話、插話、Proactive Video | 連續語音對語音翻譯（僅音訊） | 連續語音轉文字轉錄（僅音訊） |
| API 與傳輸 | [Live Interactions](/docs/live-api/live-interactions/)（WebRTC、WebSocket）與 `BidiGenerateContent`（WebSocket） | 僅 [Live Interactions](/docs/live-api/live-interactions/)（建議 WebRTC、WebSocket） | 僅 `BidiGenerateContent`（WebSocket） | 僅 `BidiGenerateContent`（WebSocket） | 僅 `BidiGenerateContent`（WebSocket） |
| 語言與語音 | 70 多種語言；2,000 多種預設語音；Tier 3 語音複製 | 針對英文最佳化（其他語言的效能、一致性與語音品質可能有所差異）；預設語音（無語音複製） | 70 多種語言；2,000 多種預設語音；Tier 3 語音複製 | 70 多種語言；2,000 多種語音；即時語音複製 | 88 種語言；1,000 個詞彙的自訂詞彙表 |
| 推理與工具 | `thinking_level`（`minimal` 至 `high`）、非同步工具、Google 搜尋 | 非同步推理（`low` 至 `high`；無 `minimal`）、非同步工具、Google 搜尋 | `thinking_level`（`minimal` 至 `high`）、工具、Google 搜尋 | 專用的即時翻譯 | 智慧轉錄與語音編輯 |
| 最適合 | 正式環境語音代理、客戶支援、電話通訊、合作夥伴 SDK | 全雙工同伴、即時評論、螢幕協作、相機指導 | 既有的 `BidiGenerateContent` 應用程式 | 即時多語言語音翻譯 | 即時字幕、會議 ASR、8 kHz 電話通訊 |


各 Live 模型（包含先前世代）之間的 API 旗標對照，請見[模型比較](/docs/live-api/capabilities/#model-comparison)。

## 選擇 API 與傳輸方式 {#implementation-approach}

你可以依模型與用戶端架構，透過兩種 API 介面連接到 Live 模型：


| API 介面 | 傳輸方式 | 支援的模型 | 何時選擇 |
| --- | --- | --- | --- |
| [Live Interactions API](/docs/live-api/live-interactions/) | WebRTC（`/v1beta/interactions/{id}:webrtc`）與 WebSocket（`wss://generativelanguage.googleapis.com/v1beta/interactions/live`） | `gemini-live-1`、`gemini-live-duplex-1` | `gemini-live-duplex-1` 必須使用。建議用於使用 `InteractionWebRTCTransport` 與 interaction 範圍臨時 `auth_tokens` 的瀏覽器與行動 WebRTC 應用程式。 |
| Live API（`BidiGenerateContent`） | WebSocket（`BidiGenerateContent` 與 `BidiGenerateContentConstrained`） | `gemini-live-1`、`gemini-4-live`、`gemini-4-live-translate`、`gemini-transcribe-live-1` | [第三方合作夥伴整合](/docs/live-api/#partner-integrations)、Live Translate 與 Live Transcription 必須使用。 |


請在用戶端對伺服器與伺服器對伺服器兩種連線方式之間選擇：

*   用戶端對伺服器（建議用於瀏覽器與行動裝置）：你的前端使用後端核發的短效臨時 token，直接透過 WebRTC 或 WebSocket 連線（[Live Interactions 驗證 token](/docs/live-api/live-interactions/#auth-tokens) 或 [`BidiGenerateContent` 臨時 token](/docs/live-api/ephemeral-tokens/)）。省去後端媒體代理可降低延遲。
*   伺服器對伺服器：你的 Python 或 Node.js 後端使用 API 金鑰透過 WebSocket 連線，適用於電話閘道、伺服器端工具執行與音訊重播管線。

## 開始使用 {#get-started}

請選擇符合你的模型與整合路線的指南：


  

**[Live Interactions API](/docs/live-api/live-interactions/)**

WebRTC 與 WebSocket · Live 1 與 Duplex 1

使用 interaction 範圍的驗證 token，讓瀏覽器透過 WebRTC、或後端透過 WebSocket，連接 Gemini Live 1 與 Gemini Live Duplex 1。


  

**[使用 Duplex 1 進行全雙工互動](/docs/live-api/duplex/)**

全雙工 · WebRTC 與 WebSocket

以連續 1 FPS 視覺、Rolling Captions 與同伴式提示詞配方，打造能重疊交談的影音同伴體驗。


  

**[GenAI SDK 教學](/docs/live-api/get-started-sdk/)**

BidiGenerateContent · 伺服器對伺服器

使用 Python 或 JavaScript GenAI SDK，透過 BidiGenerateContent 連接 Gemini Live 1。


  

**[WebSocket 教學](/docs/live-api/get-started-websocket/)**

BidiGenerateContent · 原始 WebSocket

使用臨時 token，透過 WebSockets 直接與 BidiGenerateContent 整合。


  

**[ADK Streaming](https://google.github.io/adk-docs/streaming/)**

Agent Development Kit

使用 Agent Development Kit（ADK）打造串流語音與影片代理。

## 使用案例 {#use-cases}

*   客戶支援與零售：以 `gemini-live-1` 打造正式環境語音代理，以 70 多種語言處理多步驟訂單、查詢與退貨。
*   即時腦力激盪、評論與協作：以 `gemini-live-duplex-1` 打造全雙工影音同伴，觀看你的螢幕或相機畫面，即時與你你來我往地討論。
*   教育與免手持指導：互動式導師與相機輔助教練，在你雙手忙碌時即時提供口語指導。
*   遊戲與新一代介面：反應靈敏的非玩家角色（NPC），以及車輛、智慧眼鏡與機器人中的多模態體驗。
*   翻譯與即時字幕：使用 [Gemini 4 Live Translate](/docs/live-api/live-translate/) 進行即時語音對語音翻譯，並使用 [Gemini Transcribe Live 1](/docs/live-api/live-transcribe/) 進行串流 ASR。

## 主要功能 {#key-features}

*   [全雙工影音串流](/docs/live-api/duplex/)：在 `gemini-live-duplex-1` 上同時聆聽、觀看 1 FPS 即時畫面，並以附和回應與流暢插話開口說話。
*   [多語言支援](/docs/live-api/capabilities/#supported-languages)：在 `gemini-live-1` 與 `gemini-4-live` 上，以 70 多種語言和 2,000 多種預設語音對話。
*   [可設定的思考](/docs/live-api/thinking/)：以 `thinking_level` 在最低延遲對話與更深入的背景推理及口語敘述之間取得平衡。
*   [工具使用](/docs/live-api/tools/)：執行非同步函式呼叫與 Google 搜尋接地，不會出現冷場。
*   [音訊轉錄](/docs/live-api/capabilities/#audio-transcription)：在音訊旁串流使用者與模型的文字轉錄。
*   [即時轉錄](/docs/live-api/live-transcribe/)與[即時翻譯](/docs/live-api/live-translate/)：專用的串流語音轉文字與語音對語音翻譯模型。

## 技術規格 {#technical-specifications}


| 類別 | Live Interactions API | Live API（`BidiGenerateContent`） |
| --- | --- | --- |
| 輸入模態 | 音訊（WebRTC Opus RTP 或 16 kHz 16 位元 PCM）、影片（WebRTC 軌道或 1 FPS JPEG）、文字（僅 `gemini-live-1`） | 音訊（原始 16 位元 PCM、16 kHz、小端序；支援 8 kHz 電話通訊）、圖片／影片（JPEG <= 1 FPS）、文字 |
| 輸出模態 | 音訊（WebRTC Opus RTP 或 24 kHz 16 位元 PCM）、串流轉錄（`output.transcript.*`） | 音訊（原始 16 位元 PCM、24 kHz、小端序）、文字轉錄 |
| 傳輸方式 | WebRTC（`:webrtc` + `"events"` DataChannel）與 WebSocket（WSS） | 具狀態的 WebSocket 連線（WSS） |


## 合作夥伴整合 {#partner-integrations}

你也可以透過處理 WebRTC 路由、電話通訊與用戶端 SDK 的第三方即時媒體平台連線。


!!! note " "

      API 相容性：下列第三方合作夥伴整合目前透過 `BidiGenerateContent` 連線（支援 `gemini-live-1` 與 `gemini-4-live`），尚未支援 `gemini-live-duplex-1` 或 Live Interactions API。


  

**[LiveKit](https://docs.livekit.io/agents/models/realtime/plugins/gemini/)**

搭配 LiveKit Agents 使用 Gemini Live API。


  

**[Pipecat by Daily](https://docs.pipecat.ai/guides/features/gemini-live)**

使用 Gemini Live 與 Pipecat 建立即時 AI 聊天機器人。


  

**[Agora](https://docs.agora.io/en/conversational-ai/models/mllm/gemini)**

使用 Agora 打造即時對話式 AI 應用程式。


  

**[Stream Agents](https://getstream.io/agents/with/gemini)**

使用 Stream Agents 打造即時語音與影片 AI 應用程式。


  

**[Vercel](https://vercel.com/docs/ai-gateway/modalities/realtime)**

使用 Gemini Live 與 Vercel AI Gateway 打造即時語音代理。


  

**[Fishjam by Software Mansion](https://docs.fishjam.io/tutorials/gemini-live-integration)**

使用 Fishjam 建立即時影片與音訊串流應用程式。


  

**[Voximplant](https://voximplant.com/products/gemini-client)**

透過 Voximplant 將來電與去電連接到 Live API。


  

**[Firebase AI SDK](https://firebase.google.com/docs/ai-logic/live-api?api=dev)**

使用 Firebase AI Logic 開始使用 Gemini Live API。

## 後續步驟 {#whats-next}

*   透過 [Live Interactions API 指南](/docs/live-api/live-interactions/)，讓瀏覽器以 WebRTC、或後端以 WebSocket 連線。
*   以[全雙工指南（Gemini Live Duplex 1）](/docs/live-api/duplex/)打造全雙工影音同伴。
*   在 [Live API 功能](/docs/live-api/capabilities/#model-comparison)中比較各模型的旗標對照。
*   擴大至正式環境前，先查看[價格](/docs/pricing/)與[速率限制](/docs/rate-limits/)。
