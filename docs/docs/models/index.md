# 模型

不確定從何開始嗎？請閱讀[選擇模型](/docs/choosing-a-model/)，比較各 Gemini 模型的推理深度、速度與成本，或參閱[最新 Gemini 模型](/docs/latest-model/)。

## Gemini 4 {#gemini-4}


  

**Gemini 4 Carbon**

我們最強大的推理模型，專為複雜的軟體工程、多模態知識工作、科學推理與網路安全防禦而打造。

*   *Model code* **gemini-4-carbon**
  *   *Context* **1M tokens**
  *   *Max output* **64K / 1M tokens**
  *   *Modalities* **Text, Image, Audio, Video, Documents (PDF, Office, OpenDocument)**

  

  
  [在 AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-4-carbon) [/docs/models/gemini-4-carbon](/docs/models/gemini-4-carbon/)


  

**Gemini 4 Neon**

具備前沿級智慧，端到端任務完成速度快，適用於複雜的軟體工程、知識工作與科學工作流程。

*   *Model code* **gemini-4-neon**
  *   *Context* **1M tokens**
  *   *Max output* **64K / 1M tokens**
  *   *Modalities* **Text, Image, Audio, Video, Documents (PDF, Office, OpenDocument)**

  

  
  [在 AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-4-neon) [/docs/models/gemini-4-neon](/docs/models/gemini-4-neon/)


  

**Gemini 4 Hydrogen**

將尖端智慧帶給所有人，兼具速度與效率，適合日常程式設計與代理工作流程。

*   *Model code* **gemini-4-hydrogen**
  *   *Context* **1M tokens**
  *   *Max output* **64K / 1M tokens**
  *   *Modalities* **Text, Image, Audio, Video, Documents (PDF, Office, OpenDocument)**

  

  
  [在 AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-4-hydrogen) [/docs/models/gemini-4-hydrogen](/docs/models/gemini-4-hydrogen/)


  

**Gemini Live 1**

正式環境即時對話音訊與影片模型，支援 70 多種語言與超過 2,000 種富有表現力的語音，具備可設定的思考與 WebRTC 支援。

*   *Model code* **gemini-live-1**
  *   *API* **Live Interactions (WebRTC/WS) & BidiGenerateContent**
  *   *Context* **128K tokens**
  *   *Max output* **64K tokens**
  *   *Modalities* **Audio, Video, Image, Text**

  

  
  [在 AI Studio 中試用](https://aistudio.google.com/live?model=gemini-live-1) [/docs/models/gemini-live-1](/docs/models/gemini-live-1/)


  

**Gemini Live Duplex 1**

全雙工音訊與視覺同儕模型，於 v1beta 發佈，能同時聆聽、觀看 1 FPS 即時影片並說話，支援附和回應與流暢插話。

*   *Model code* **gemini-live-duplex-1**
  *   *Release* **v1beta (Free & Paid tiers)**
  *   *API* **Live Interactions (WebRTC & WebSocket) only**
  *   *Modalities* **Streaming Audio & 1 FPS Video**

  

  
  [在 AI Studio 中試用](https://aistudio.google.com/live?model=gemini-live-duplex-1) [/docs/models/gemini-live-duplex-1](/docs/models/gemini-live-duplex-1/)


  

**Gemini 4 Live Translate**

跨 70 多種語言的即時語音對語音翻譯，不到兩秒即可開始，並提供即時語音複製或超過 2,000 種預設語音。

*   *Model code* **gemini-4-live-translate**
  *   *API* **Live API (WebSocket) only**
  *   *Context* **16K tokens**
  *   *Max output* **32K tokens**
  *   *Modalities* **Audio input (speech); Audio & Text (transcript) output**

  

  
  [在 AI Studio 中試用](https://aistudio.google.com/live?model=gemini-4-live-translate) [/docs/models/gemini-4-live-translate](/docs/models/gemini-4-live-translate/)


## 所有 Gemini 4 模型 {#all-gemini-4-models}


!!! note " "

      `gemini-4-argon` 已[淘汰](/docs/deprecations/#gemini-4-models)，已無法再於 Google AI Studio 中選取。自 2026 年 12 月 15 日起，現有專案發往 `gemini-4-argon` 的 API 要求會自動路由至 [`gemini-4-carbon`](/docs/models/gemini-4-carbon/)，並按 [Gemini 4 Carbon 計價](/docs/pricing/#gemini-4-carbon)收費。新專案無法呼叫 `gemini-4-argon`。請將模型字串更新為 `gemini-4-carbon`，或使用 [`gemini-4-neon`](/docs/models/gemini-4-neon/) 以獲得更快的回應。請參閱 [Gemini 4 Carbon 移轉指南](/docs/whats-new-gemini-4-carbon/#migrate-from-gemini-4-argon)或 [Gemini 4 Neon 移轉指南](/docs/whats-new-gemini-4-neon/#migrate-from-gemini-4)。


| 模型 | 端點 |
| --- | --- |
| [Gemini 4 Carbon](/docs/models/gemini-4-carbon/) | `gemini-4-carbon` |
| [Gemini 4 Neon](/docs/models/gemini-4-neon/) | `gemini-4-neon` |
| [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen/) | `gemini-4-hydrogen` |
| [Gemini Live 1](/docs/models/gemini-live-1/)（Live Interactions API 與 `BidiGenerateContent`） | `gemini-live-1` |
| [Gemini Live Duplex 1](/docs/models/gemini-live-duplex-1/)（Live Interactions API，`v1beta`） | `gemini-live-duplex-1` |
| [Gemini 4 Live](/docs/models/gemini-4-live/)（僅限 Live API / WebSocket） | `gemini-4-live` |
| [Gemini 4 Live Translate](/docs/models/gemini-4-live-translate/)（僅限 Live API / WebSocket；音訊輸入） | `gemini-4-live-translate` |


## Gemini 3 {#gemini-3}


  

**[Gemini 3.8 Flash](/docs/models/gemini-3.8-flash/)** — Stable

我們上一代的 Flash 模型，適用於軟體工程、自主代理與複雜的企業工作流程。


  

**[Gemini 3.8 Live](/docs/models/gemini-3.8-live/)** — Stable

上一代 Live API 模型，適用於低延遲語音代理體驗。


  

**[Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking/)** — Stable

上一代 Live API 模型，具備語音互動的背景推理。


  

**[Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts/)** — New

旗艦級創意文字轉語音模型，具備錄音室等級的語音擬真度、富有表現力的演繹、Voice design 與 Voice replication。


  

**[Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts/)** — New

快速且具成本效益的文字轉語音模型，適用於大量製作、即時語音代理串聯，以及 Voice replication。


  

**[Gemini 3.6 Flash](/docs/models/gemini-3.6-flash/)** — Stable

我們上一代的 Flash 模型，在一般代理與日常任務中兼顧速度與多模態能力。


  

**[Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite/)** — Stable

我們速度最快、最具成本效益的 3.5 模型，專為高輸送量執行而設計。


  

**[Gemini 3.1 Flash-Lite](/docs/models/gemini-3.1-flash-lite/)** — Stable

以遠低於大型模型的成本，提供足以媲美前沿等級的效能。


  

**[Nano Banana 3](/docs/models/gemini-nano-banana-3/)** — New

具備原生 alpha 透明度、圖層分解與物件分割的圖片生成與編輯模型，支援 1K、2K、4K 與 8K 解析度。


  

**[Nano Banana 2.1](/docs/models/gemini-nano-banana-2.1/)** — Stable

高效率的圖片生成與編輯模型，視覺品質、排版與多回合一致性皆有所提升。


  

**[Nano Banana 2](/docs/models/gemini-3.1-flash-image/)** — Stable

強大且高效率的圖片生成與編輯，專為速度與大量使用情境最佳化。


  

**[Nano Banana 2 Lite](/docs/models/gemini-3.1-flash-lite-image/)** — Stable

延遲極低且具成本效益的圖片生成與編輯，專為大量互動式使用情境設計。


  

**[Nano Banana Pro](/docs/models/gemini-3-pro-image/)** — Stable

頂尖的圖片生成與編輯模型，能以高度情境化的方式原生創作圖片。


  

**[Gemini Transcribe 1](/docs/models/gemini-transcribe-1/)** — New

適用於最長 8 小時預錄音訊的語音轉文字模型，具備單字層級時間戳記、說話者分離、1,000 個詞彙的自訂詞彙與智慧轉錄。


  

**[Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1/)** — New

Live API 上的低延遲即時串流語音轉文字模型，支援 8 kHz 電話音訊、自訂詞彙與智慧轉錄。


  

**[Gemini 3.5 Transcribe](/docs/models/gemini-3.5-transcribe/)** — Stable

上一代語音轉文字模型。建議更新至 Gemini Transcribe 1 或 Gemini Transcribe Live 1。


  

**[Gemini Omni Flash](/docs/models/gemini-omni-flash/)** — New

生成並編輯最長 15 秒的影片，具備原生音訊、關鍵影格插值、影片延伸與角色一致性。


  

**[Genie 4](/docs/models/genie-4/)** — New

即時串流可操控的 24 fps 互動世界，並同步 48 kHz 立體聲音訊，透過 WebRTC 與 WebSockets 傳輸。


  

**[Lyria 4](/docs/models/lyria-4/)** — New

生成 48 kHz 立體聲歌曲，最長 5 分鐘，來源可為文字或器樂音訊參考，並可反覆編輯曲目與單一分軌。


  

**[Gemini 3 Flash](/docs/models/gemini-3-flash-preview/)** — Preview

以遠低於大型模型的成本，提供足以媲美前沿等級的效能。


  

**[Gemini 3.5 Live Translate](/docs/models/gemini-3.5-live-translate-preview/)** — Preview

上一代即時語音對語音翻譯模型。建議更新至 Gemini 4 Live Translate。


  

**[Gemini 3.1 Flash Live](/docs/models/gemini-3.1-flash-live-preview/)** — Preview

舊版 Live API 預覽模型。建議更新至 Gemini Live 1。


  

**[Gemini 3.1 Flash TTS](/docs/models/gemini-3.1-flash-tts-preview/)** — Preview

舊版 TTS 預覽模型。建議更新至 Gemini 3.8 Flash TTS 或 Gemini 3.8 Flash-Lite TTS。


## 所有 Gemini 3 模型 {#all-gemini-3-models}


| 模型 | 端點 |
| --- | --- |
| [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash/) | `gemini-3.8-flash` |
| [Gemini 3.8 Live](/docs/models/gemini-3.8-live/) | `gemini-3.8-live` |
| [Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking/) | `gemini-3.8-live-extended-thinking` |
| [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts/) | `gemini-3.8-flash-tts` |
| [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts/) | `gemini-3.8-flash-lite-tts` |
| [Gemini 3.6 Flash](/docs/models/gemini-3.6-flash/) | `gemini-3.6-flash` |
| [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite/) | `gemini-3.5-flash-lite` |
| [Gemini 3.1 Flash-Lite](/docs/models/gemini-3.1-flash-lite/) | `gemini-3.1-flash-lite` |
| [Nano Banana 3](/docs/models/gemini-nano-banana-3/) | `gemini-nano-banana-3` |
| [Nano Banana 2.1](/docs/models/gemini-nano-banana-2.1/) | `gemini-nano-banana-2.1` |
| [Nano Banana 2](/docs/models/gemini-3.1-flash-image/) | `gemini-3.1-flash-image` |
| [Nano Banana 2 Lite](/docs/models/gemini-3.1-flash-lite-image/) | `gemini-3.1-flash-lite-image` |
| [Nano Banana Pro](/docs/models/gemini-3-pro-image/) | `gemini-3-pro-image` |
| [Gemini 3.5 Transcribe](/docs/models/gemini-3.5-transcribe/) | `gemini-3.5-transcribe` `gemini-3.5-transcribe-live` |
| [Gemini Omni Flash](/docs/models/gemini-omni-flash/) | `gemini-omni-1.2-flash` |
| [Gemini 3.1 Pro](/docs/models/gemini-3.1-pro-preview/) | `gemini-3.1-pro-preview` |
| [Gemini 3 Flash](/docs/models/gemini-3-flash-preview/) | `gemini-3-flash-preview` |
| [Gemini 3.5 Live Translate](/docs/models/gemini-3.5-live-translate-preview/) | `gemini-3.5-live-translate-preview` |
| [Gemini 3.1 Flash Live](/docs/models/gemini-3.1-flash-live-preview/) | `gemini-3.1-flash-live-preview` |
| [Gemini 3.1 Flash TTS](/docs/models/gemini-3.1-flash-tts-preview/) | `gemini-3.1-flash-tts-preview` |



## Gemini 2.5 Flash {#gemini-25-flash}


!!! note " "

      `gemini-2.5-flash` 已[淘汰](/docs/deprecations/#gemini-2.5-flash-models)，且無法再於 Google AI Studio 中選取。發往 `gemini-2.5-flash` 的 API 要求會自動路由至其替代模型 [`gemini-3.5-flash-lite`](/docs/models/gemini-3.5-flash-lite/)。請將模型字串更新為 `gemini-3.5-flash-lite`，並參閱 [Gemini 3.5 Flash-Lite 移轉指南](/docs/whats-new-gemini-3.6/#migrate-to-gemini-3-5-flash-lite)。


| 模型 | 說明 | 端點 |
| --- | --- | --- |
| [Nano Banana](/docs/models/gemini-2.5-flash-image/) | 頂尖的原生圖片生成與編輯，專為快速、創意的工作流程設計。 | `gemini-2.5-flash-image` |
| [Gemini 2.5 Flash Live](/docs/models/gemini-2.5-flash-native-audio-preview-12-2025/) | 專為即時對話代理最佳化，具備低於一秒的原生音訊串流。 | `gemini-2.5-flash-native-audio-preview-12-2025` |
| [Gemini 2.5 Flash TTS](/docs/models/gemini-2.5-flash-preview-tts/) | 可控制的文字轉語音音訊生成，能精細掌控風格與節奏。 | `gemini-2.5-flash-preview-tts` |


## Gemini 2.5 Flash-Lite {#gemini-25-flash-lite}


!!! note " "

      為確保所有人都能獲得可靠的效能，我們將 2.5 模型的存取限制為過去曾實際使用過的使用者。`gemini-2.5-flash-lite` 並未淘汰，在另行通知前將持續透過 API 提供服務。新專案請使用我們的最新模型：Gemini 4 Hydrogen 或 3.5 Flash-Lite。這有助於我們為既有的舊版工作流程與新應用維持足夠的容量。


| 模型 | 說明 | 端點 |
| --- | --- | --- |
| [Gemini 2.5 Flash-Lite](/docs/models/gemini-2.5-flash-lite/) | 2.5 系列中速度最快、最省預算的多模態模型。 | `gemini-2.5-flash-lite` |


## Gemini 2.5 Pro {#gemini-25-pro}


!!! note " "

      `gemini-2.5-pro` 已[淘汰](/docs/deprecations/#gemini-2.5-pro-models)，且無法再於 Google AI Studio 中選取。發往 `gemini-2.5-pro` 的 API 要求會自動路由至其替代模型 [`gemini-3.8-flash`](/docs/models/gemini-3.8-flash/)。請將模型字串更新為 `gemini-3.8-flash`，並參閱 [Gemini 3.8 Flash 移轉指南](/docs/whats-new-gemini-3.8/#migrate-to-gemini-3-8-flash)。


| 模型 | 說明 | 端點 |
| --- | --- | --- |
| [Gemini 2.5 Pro TTS](/docs/models/gemini-2.5-pro-preview-tts/) | 高擬真語音合成，專為 Podcast 與有聲書等結構化工作流程的品質最佳化。 | `gemini-2.5-pro-preview-tts` |


## 音訊模型 {#audio-models}

*本節收錄所有音訊模型，包含可能已列於其他章節的模型*


| 模型 | 說明 | 端點 |
| --- | --- | --- |
| [Gemini Live 1](/docs/models/gemini-live-1/) | 正式環境即時對話音訊與影片模型，支援 70 多種語言與超過 2,000 種富有表現力的語音，具備可設定的思考層級。支援 **Live Interactions API (WebRTC and WebSocket)** 與 **`BidiGenerateContent` (WebSocket)**。 | `gemini-live-1` |
| [Gemini Live Duplex 1](/docs/models/gemini-live-duplex-1/) | 全雙工音訊與視覺同儕模型，於 `v1beta` 發佈，支援重疊說話、附和回應、流暢插話，以及持續的 1 FPS 即時視覺（針對英文與預設語音最佳化；其他語言的效能、一致性與語音品質可能有所不同；不適用於常駐應用程式）。**僅限 Live Interactions API (WebRTC and WebSocket)**。 | `gemini-live-duplex-1` |
| [Gemini 4 Live](/docs/models/gemini-4-live/) | 統一的即時多模態音訊模型，具備快速預設回應、可設定的思考層級、超過 2,000 種富有表現力的語音，以及 Proactive Video。**僅限 Live API (WebSocket)**（`BidiGenerateContent`；不支援 `generateContent` 或 Interactions API）。 | `gemini-4-live` |
| [Gemini 4 Live Translate](/docs/models/gemini-4-live-translate/) | 跨 70 多種語言的即時語音對語音翻譯，不到兩秒即可開始，並提供即時語音複製或超過 2,000 種預設語音。**僅限 Live API (WebSocket)**（`BidiGenerateContent`），且**僅接受音訊輸入**；不支援 `generateContent` 或 Interactions API。 | `gemini-4-live-translate` |
| [Gemini Transcribe 1](/docs/models/gemini-transcribe-1/) | 適用於最長 8 小時預錄音訊的語音轉文字模型，具備單字層級時間戳記、8 位說話者分離、1,000 個詞彙的自訂詞彙，以及支援最多 93 種語言的智慧轉錄。 | `gemini-transcribe-1` |
| [Gemini Transcribe Live 1](/docs/models/gemini-transcribe-live-1/) | Live API 上的低延遲串流語音轉文字模型，支援 8 kHz 與 16 kHz PCM 音訊、1,000 個詞彙的自訂詞彙，以及支援 88 種語言的智慧轉錄。 | `gemini-transcribe-live-1` |
| [Gemini 3.8 Live](/docs/models/gemini-3.8-live/) | 上一代 Live API 模型，適用於低延遲語音代理體驗。建議更新至 Gemini Live 1。 | `gemini-3.8-live` |
| [Gemini 3.8 Live Extended Thinking](/docs/models/gemini-3.8-live-extended-thinking/) | 上一代 Live API 模型，具備語音互動的背景推理。建議更新至 Gemini Live 1。 | `gemini-3.8-live-extended-thinking` |
| [Gemini 3.8 Flash TTS](/docs/models/gemini-3.8-flash-tts/) | 旗艦級創意文字轉語音模型，具備錄音室等級的語音擬真度、富有表現力的演繹，以及涵蓋 130 種語言的地區方言。 | `gemini-3.8-flash-tts` |
| [Gemini 3.8 Flash-Lite TTS](/docs/models/gemini-3.8-flash-lite-tts/) | 快速且具成本效益的文字轉語音模型，專為涵蓋 101 種語言的高輸送量正式環境工作負載打造。 | `gemini-3.8-flash-lite-tts` |
| [Gemini 3.1 Flash Live](/docs/models/gemini-3.1-flash-live-preview/) | 舊版音訊對音訊預覽模型。建議更新至 Gemini Live 1。 | `gemini-3.1-flash-live-preview` |
| [Gemini 3.1 Flash TTS](/docs/models/gemini-3.1-flash-tts-preview/) | 舊版文字轉語音預覽模型。建議更新至 Gemini 3.8 Flash TTS 或 Gemini 3.8 Flash-Lite TTS。 | `gemini-3.1-flash-tts-preview` |
| [Gemini 2.5 Flash Live](/docs/models/gemini-2.5-flash-native-audio-preview-12-2025/) | 舊版 Live API 預覽模型，適用於雙向語音與影片代理（預定於 2027 年 3 月 31 日停用）。建議更新至 Gemini Live 1。 | `gemini-2.5-flash-native-audio-preview-12-2025` |
| [Gemini 2.5 Flash TTS](/docs/models/gemini-2.5-flash-preview-tts/) | 快速且可控制的文字轉語音，適用於低延遲、具成本效益的應用與即時助理。 | `gemini-2.5-flash-preview-tts` |
| [Gemini 2.5 Pro TTS](/docs/models/gemini-2.5-pro-preview-tts/) | 高擬真語音合成，專為 Podcast 與有聲書等結構化工作流程的品質最佳化。 | `gemini-2.5-pro-preview-tts` |


## 生成式媒體模型 {#generative-media-models}

*本節收錄所有生成式媒體模型，包含可能已列於其他章節的模型*


| 模型 | 說明 | 端點 |
| --- | --- | --- |
| [Nano Banana 3](/docs/models/gemini-nano-banana-3/) | 具備原生 alpha 透明度、圖層分解與物件分割的圖片生成與編輯模型，支援 1K、2K、4K 與 8K 解析度。 | `gemini-nano-banana-3` |
| [Nano Banana 2.1](/docs/models/gemini-nano-banana-2.1/) | 高效率的圖片生成與編輯模型，視覺品質、排版與多回合一致性皆有所提升。 | `gemini-nano-banana-2.1` |
| [Nano Banana 2](/docs/models/gemini-3.1-flash-image/) | 高效率的正式環境規模視覺創作，結合 Gemini 3 系列的智慧與極快的生成速度。 | `gemini-3.1-flash-image` |
| [Nano Banana 2 Lite](/docs/models/gemini-3.1-flash-lite-image/) | 我們速度最快、價格最低的 Gemini 圖片模型，專為速度與規模而設計，適合以速度與成本為主要營運考量的情境。不針對多個參考輸入或多回合連續編輯最佳化。 | `gemini-3.1-flash-lite-image` |
| [Nano Banana Pro](/docs/models/gemini-3-pro-image/) | 具備推理核心的專業設計引擎，能打造錄音室品質的 4K 視覺內容、複雜版面與精準的文字呈現。 | `gemini-3-pro-image` |
| [Genie 4](/docs/models/genie-4/) | 即時互動世界生成，串流 24 fps 16:9 影片，並同步 48 kHz 立體聲音訊，透過 WebRTC 與 WebSockets 傳輸。 | `genie-4` |
| [Gemini Omni Flash](/docs/models/gemini-omni-flash/) | 快速生成與編輯最長 15 秒的影片，具備原生音訊、關鍵影格插值與影片延伸。 | `gemini-omni-1.2-flash` |
| [Nano Banana](/docs/models/gemini-2.5-flash-image/) | 頂尖的原生圖片生成與編輯，專為快速、創意的工作流程設計。 | `gemini-2.5-flash-image` |
| Imagen 4（已關閉） | 文字轉圖片模型，具備快速與超快速生成（已關閉）。 | `imagen-4.0-generate` |



## 音樂生成模型 {#music-models}

*本節收錄所有音樂生成模型，包含可能已列於其他章節的模型*


| 模型 | 說明 | 端點 |
| --- | --- | --- |
| [Lyria 4](/docs/models/lyria-4/) | 生成 48 kHz 立體聲歌曲（約 45 秒至 5 分鐘），來源可為文字或純器樂音訊參考，並可反覆編輯歌曲與單一分軌。 | `lyria-4` |
| [Lyria 3.5](/docs/models/lyria-3.5/) | 上一代音樂生成模型，支援以文字或圖片輸入生成完整歌曲。 | `lyria-3.5` |
| [Lyria 3 Clip](/docs/models/lyria-3-clip-preview/) | 專為生成最長 30 秒的短篇音樂片段、循環樂段與預覽最佳化。 | `lyria-3-clip-preview` |
| [Lyria 3 Pro](/docs/models/lyria-3-pro-preview/) | 上一代的音樂生成模型，適用於完整歌曲。 | `lyria-3-pro-preview` |


## 工具與代理模型 {#tool-and-agent-models}


| 模型 | 說明 | 端點 |
| --- | --- | --- |
| [Gemini Deep Research](/docs/models/deep-research-preview-04-2026/) | 代理模型，能自主規劃並執行跨越數百個來源的多步驟研究，產出附引用來源的互動式報告。 | `deep-research-preview-04-2026` |
| [Gemini Deep Research Max](/docs/models/deep-research-max-preview-04-2026/) | 以最全面的方式，自動跨越數百個來源蒐集情境並加以綜整。 | `deep-research-max-preview-04-2026` |
| [Antigravity Agent](/docs/models/antigravity-preview-09-2026/) | 通用型受管理代理，能在安全隔離的 Linux 沙箱中自主規劃、推理、執行程式碼、管理檔案並瀏覽網路。 | `antigravity-preview-09-2026` |


## 專門任務模型 {#specialized-task-models}


| 模型 | 說明 | 端點 |
| --- | --- | --- |
| [Gemini Decision 2](/docs/models/gemini-decision-2/) | 最新多模態決策模型，能透過 [Decisions API](/docs/decisions-api/) 以零輸出 tokens 做出經過校準的是/否、選擇與評分決策。 | `gemini-decision-2` |
| [Gemini Decision 1](/docs/models/gemini-decision-1/) | 快速且經過校準的多模態是/否、選擇與評分決策，透過 [Decisions API](/docs/decisions-api/) 以零輸出 tokens 完成。 | `gemini-decision-1` |
| [Gemini Embedding 2](/docs/models/gemini-embedding-2/) | 我們的第一個多模態嵌入模型，將文字、圖片、影片、音訊與 PDF 對映至統一的嵌入空間，適用於進階語意搜尋與 RAG 系統。 | `gemini-embedding-2` |
| [Gemini Embedding](/docs/models/gemini-embedding-001/) | 高維度向量表示，適用於進階語意搜尋、文字分類與 RAG 系統。 | `gemini-embedding-001` |
| [Gemini Robotics ER 2](/docs/robotics-overview/) | 具身推理模型，為機器人技術任務提供進階的影片理解、空間推理、多步驟工具編排與多機器人協作。 | `gemini-robotics-er-2-preview` |


## 先前的模型 {#previous-models}


!!! warning " "

      這些模型已[淘汰](/docs/deprecations/)，且已關閉。請移轉至受支援的模型，或參閱[淘汰頁面](/docs/deprecations/)瞭解建議替代模型。


| 模型 | 說明 | 端點 |
| --- | --- | --- |
| [Lyria RealTime](/docs/models/lyria-realtime-exp/)（已關閉） | 實驗性即時串流音樂生成模型（已於 2026 年 12 月 15 日關閉，不會自動轉向）。 | `lyria-realtime-exp` |
| [Gemini Robotics ER 1.6](/docs/models/gemini-robotics-er-1.6-preview/)（已關閉） | 進階的具身推理模型，能理解實體空間並為機器人代理規劃多步驟任務，並具備儀器讀取、更強的空間與物理推理等新能力。 | `gemini-robotics-er-1.6-preview` |
| [Computer Use](/docs/models/gemini-2.5-computer-use-preview-10-2025/)（已關閉） | 專門模型，能「看見」數位螢幕並執行點選、輸入與導覽等 UI 動作，以自動化複雜的瀏覽器任務。 | `gemini-2.5-computer-use-preview-10-2025` |
| [Gemini 2.0 Flash](/docs/models/gemini-2.0-flash/)（已關閉） | 我們的第二代主力模型，具備新一代功能與更強的能力，包括更快的速度、原生工具使用與 1Mtokens上下文視窗。 | `gemini-2.0-flash` |
| [Gemini 2.0 Flash-Lite](/docs/models/gemini-2.0-flash-lite/)（已關閉） | 我們速度最快的第二代模型，專為成本效益與低延遲最佳化。 | `gemini-2.0-flash-lite` |
| [Gemini 3.1 Flash-Lite Preview](/docs/models/gemini-3.1-flash-lite-preview/)（已關閉） | 我們最具成本效益的多模態模型，為高頻率、輕量任務提供最快的效能。 | `gemini-3.1-flash-lite-preview` |
| [Gemini 3 Pro Preview](/docs/models/gemini-3-pro-preview/)（已關閉） | 我們頂尖的推理模型，具備進階的多模態理解能力。 | `gemini-3-pro-preview` |


## 模型版本命名模式 {#model-versions}

Gemini 模型提供*穩定版*、*預覽版*、*最新版*或*實驗版*等版本。


!!! note " "

      注意：以下清單指的是截至 2025 年 9 月的模型字串命名慣例。在此之前發布的模型可能採用不同的命名慣例；若使用較舊的模型，請以確切的模型字串為準。


### 穩定版 {#stable}

指向特定的穩定模型。穩定模型通常不會變更。多數正式環境應用程式應使用特定的穩定模型。

例如：`gemini-3.6-flash`。

### 預覽版 {#preview}

指向可供正式環境使用的預覽模型。預覽模型通常會啟用計費，速率限制可能較嚴格，並會在至少提前 2 週通知的情況下淘汰。

例如：`gemini-2.5-flash-preview-09-2025`。

### 最新版 {#latest}

指向特定模型變體的最新版本，可以是穩定版、預覽版或實驗版。此別名會在該模型變體每次發布新版本時熱抽換。在最新版背後的版本變更前，會透過電子郵件提供 **2 週通知**。

例如：`gemini-flash-latest`。

### 實驗版 {#experimental}

指向實驗模型，通常不適合正式環境使用，速率限制也較嚴格。我們發布實驗模型，是為了蒐集回饋，並讓開發者能快速取得我們的最新更新。

實驗模型並不穩定，模型端點的可用性可能變更。

## 模型淘汰 {#model-deprecations}

如需模型淘汰的相關資訊，請造訪 [Gemini 淘汰](/docs/deprecations/)頁面。

