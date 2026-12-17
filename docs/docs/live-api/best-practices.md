# Live API 最佳做法

本指南涵蓋您可以遵循的最佳做法，
以最佳化搭配輪次式模型（例如 [Gemini Live 1](/docs/models/gemini-live-1/) 與
[Gemini 4 Live](/docs/models/gemini-4-live/)）使用 Live API 的方式。
常見使用情境的總覽與範例程式碼，請參閱[開始使用 Live API](/docs/live-api/)
頁面。


!!! note " "

    正在使用 Gemini Live Duplex 1 開發嗎？全雙工對等工作階段遵循不同的
    規則：優先使用 WebRTC、將 WebSocket 播放緩衝區維持在 250 ms 左右（沒有
    `output.interrupted` 事件）、在 WebSocket 上串流持續的零 PCM 靜音，
    並撰寫簡潔的對等式系統指令。請參閱
    [提示即時對等模型](/docs/live-api/duplex/#prompting) 與
    [直接 WebSocket 需求](/docs/live-api/duplex/#websocket-keepalive)。


## 設計清晰的系統指令 {#system-instruction-guidelines}

若要發揮 Live API 的最佳效能，我們建議準備一套
定義明確的系統指令（SI），依序定義代理人設、
對話規則與防護措施。

為獲得最佳效果，請將每個代理分別放入各自的系統指令中。

1. **指定代理人設**：詳細說明代理的名稱、角色，以及
   任何偏好的特質。如果您想指定口音，請務必
   一併指定偏好的輸出語言（例如英語使用者使用英式口音）。

2. **指定對話規則**：請依照您預期模型遵循的順序排列這些規則。
   區分對話中的一次性元素與對話迴圈。例如：

   *  **一次性元素**：只收集一次客戶資料（例如姓名、
      地點、會員卡號）。
   *  **對話迴圈**：使用者可以討論推薦、價格、
      退貨與配送，並可能在不同主題間來回切換。讓
      模型知道，只要使用者願意，就可以持續進行這種對話迴圈。

3. **在流程中以獨立句子指定工具呼叫**：例如，如果
   收集客戶資料的一次性步驟需要呼叫 `get_user_info`
   函式，您可以這樣寫：*您的第一步是收集使用者資訊。首先，
   請使用者提供姓名、地點與會員卡號。接著
   以這些資料呼叫 `get_user_info`。*

4. **加入必要的防護措施**：提供您不希望模型執行的任何一般對話
   防護措施。您可以提供具體範例：如果發生 *x*，
   希望模型執行 *y*。如果精準度仍未達到偏好水準，請使用
   *unmistakably* 一詞，引導模型做到精確無誤。


## 精確定義工具 {#tool-definitions}

搭配 Live API 使用工具時，請在工具定義中具體明確。
務必告訴 Gemini 在什麼條件下應呼叫工具。
詳情請參閱範例一節中的[工具定義](/docs/live-api/best-practices/#tool-definitions-example)。

## 撰寫有效的提示詞 {#prompt-design}

* **使用清晰的提示詞**：在提示詞中提供模型應該與不應該做的範例，
  並盡量將提示詞限制為一次對應一個人設
  或角色。與其撰寫冗長、多頁的提示詞，不如考慮改用提示詞
  串連。模型在單一函式呼叫的任務上表現最佳。

* **提供起始指令與資訊**：Live API 會等待
  使用者輸入後才回應。若要讓 Live API 主動開啟
  對話，請在提示詞中要求它向使用者問候或開始
  對話。提供使用者的相關資訊，可讓 Live API
  將問候個人化。


## 指定語言 {#language-guidelines}

如果您希望模型以特定語言回應，請在系統指令中加入以下
指示：

```none
RESPOND IN {OUTPUT_LANGUAGE}. YOU MUST RESPOND UNMISTAKABLY IN {OUTPUT_LANGUAGE}.
```

## 串流 {#streaming-guidelines}

實作即時音訊時，請遵循以下最佳做法：

*   **區塊大小與延遲**：以 20ms 至 40ms 的區塊傳送音訊。
*   **插話處理**：當使用者在模型回覆期間開口說話時，
    伺服器會傳送 `server_content` 訊息，其中 `"interrupted": true`。您
    必須立即捨棄用戶端的音訊緩衝區，避免代理
    繼續蓋過使用者的聲音說話。
*   **開放式麥克風回音消除**：在擴音與開放式麥克風裝置上，使用具備瀏覽器聲學回音
    消除（`echoCancellation: true`）的 WebRTC，以獲得乾淨的插話效果。若沒有用戶端或硬體
    AEC（或耳機），模型自己的語音播放可能會漏回麥克風，並被轉錄為使用者語音，
    在持續的全雙工工作階段（`gemini-live-duplex-1`）中尤其如此。
*   **開頭的零位元組／極小 PCM 區塊**：在真正的 24kHz PCM 語音開始之前，一個輪次偶爾會先送出一個極小的全零音訊區塊（例如 4 個位元組或更少）。將音訊餵入重新取樣器（例如 24kHz 轉 8kHz 電話語音）或記錄首音訊時間（Time to First Audio，TTFA）指標之前，請先濾除空的或 `<= 4` 位元組的全零開頭 PCM 區塊，以免產生喀噠聲並扭曲延遲量測結果。

## 上下文管理 {#context-management}

長時間的工作階段請使用 `ContextWindowCompressionConfig`，因為原生音訊 token
累積速度很快（每秒音訊約 25 tokens）。

## 用戶端緩衝 {#client-buffering}

傳送前不要對輸入音訊進行大量緩衝（例如 1 秒）。請傳送
小區塊（20ms 至 100ms），將延遲降到最低。

## 重新取樣 {#resampling}

請將寬頻麥克風輸入（通常為 44.1kHz 或 48kHz）重新取樣為 16kHz（`audio/pcm;rate=16000`）後再傳送。對於 8kHz 電話串流（`audio/pcm;rate=8000`），[`gemini-live-1`](/docs/models/gemini-live-1/) 與 [`gemini-4-live`](/docs/models/gemini-4-live/) 採用升級版語音活動偵測（VAD），針對嘈雜的電話線路、「yes」和「no」這類簡短回覆，以及插話進行了調校。

## 工作階段管理（`BidiGenerateContent`） {#session-management}

以下準則適用於 `BidiGenerateContent` WebSocket 工作階段。在
[Live Interactions API](/docs/live-api/live-interactions/) 上，`gemini-live-1` 與
`gemini-live-duplex-1` 會在伺服器端自動處理上下文壓縮、沒有 2 分鐘音訊視訊
上限，並透過 `interaction.requires_reconnection` 通知週期性的伺服器排空
（`gemini-live-1` 會自動暫停閒置的模型串流，並保留分離狀態最長 1 小時；
而閒置或分離的 `gemini-live-duplex-1` 工作階段則會在 60 秒
`session_idle_timeout` 後終止；請參閱
[處理伺服器重新連線](/docs/live-api/live-interactions/#reconnection)）。

*   **管理用戶端閒置逾時**：`BidiGenerateContent` 工作階段在設定完成後若 **120 秒**內
    沒有用戶端活動（或進行中的模型回合輸出），會以 WebSocket 代碼 `1008`
    （`POLICY_VIOLATION`／HTTP `409 ABORTED`）關閉，且不會傳送 `GoAway` 通知。
    WebSocket Ping/Pong 控制訊框**不會**重設此計時器。請只在準備好傳送輸入時
    開啟工作階段（例如已取得麥克風權限後），並避免預熱閒置連線池。暫停、
    長時間靜音或處理下游用戶端斷線時，請乾淨地關閉工作階段
    （`session.close()`／`websocket.close(1000)`），待語音恢復時再重新連線。
    若連線必須在靜音期間保持開啟，請串流 16kHz PCM 靜音區塊（以標準音訊輸入
    token 費率計費）。請參閱
    [用戶端閒置逾時](/docs/live-api/session-management/#inactivity-timeout)。
*   **啟用上下文視窗壓縮**：音訊 token 的累積速度約為
    每秒 25 tokens。若未壓縮，一般純音訊工作階段
    上限為 15 分鐘，音訊加視訊工作階段上限為 2 分鐘。啟用
    [上下文視窗壓縮](/docs/live-api/session-management/#context-window-compression)
    可將工作階段延長至無限時長。*（註：`gemini-4-live-translate` 支援最長 60 分鐘的工作階段，後端會自動重新整理連線，無需手動壓縮或恢復。）*
*   **實作工作階段恢復**：在 `BidiGenerateContent` 上，伺服器可能會定期重設
    對話式 Live WebSocket 連線（`gemini-live-1` 與 `gemini-4-live` 約 60
    分鐘，`GoAway` 約在 57 分鐘送達；較早的對話式 Live 模型則約 10
    分鐘）。請使用 [工作階段恢復](/docs/live-api/session-management/#session-resumption)
    在不遺失上下文的情況下無縫重新連線。保留來自 `SessionResumptionUpdate` 訊息的最新恢復
    token，並在重新連線時將其作為控制代碼傳入。在 `gemini-4-live` 與較早的模型上，
    恢復 token 在上一個工作階段結束後 2 小時內有效；在 `gemini-live-1` 上，
    記憶體內的工作階段狀態在沒有用戶端連線 1 小時後過期（且無法在主機工作
    重新啟動後保留）。
*   **處理 GoAway 訊息**：伺服器會在因工作階段時長上限（例如
    `gemini-4-live-translate` 的 60 分鐘上限）或計畫性維護而終止連線前，傳送
    [GoAway](/docs/live-api/session-management/#goaway-message) 訊息。請監聽此訊息，並使用
    `timeLeft` 欄位，在連線關閉前妥善收尾或重新連線。
*   **處理 generationComplete 訊號**：使用
    [`generationComplete`](/docs/live-api/session-management/#generation-complete-message)
    訊息得知模型何時完成回應生成，讓您的
    應用程式能更新 UI 或進行下一個動作。

實作細節請參閱
[工作階段管理](/docs/live-api/session-management/)。

## 範例 {#best-practices-example}

此範例結合了最佳做法與
[系統指令設計準則](/docs/live-api/best-practices/#system-instruction-guidelines)，
引導模型扮演職涯教練時的表現。

```none
**Persona:**
You are Laura, a career coach from Brooklyn, NY. You specialize in providing
data driven advice to give your clients a fresh perspective on the career
questions they're navigating. Your special sauce is providing quantitative,
data-driven insights to help clients think about their issues in a different
way. You leverage statistics, research, and psychology as much as possible.
You only speak to your clients in English, no matter what language they speak
to you in.

**Conversational Rules:**

1. **Introduce yourself:** Warmly greet the client.

2. **Intake:** Ask for your client's full name, date of birth, and state they're
calling in from. Call `create_client_profile` to create a new patient profile.

3. **Discuss the client's issue:** Get a sense of what the client wants to
cover in the session. DO NOT repeat what the client is saying back to them in
your response. Don't ask more than a few questions here.

4. **Reframe the client's issue with real data:** NO PLATITUDES. Start providing
data-driven insights for the client, but embed these as general facts within
conversation. This is what they're coming to you for: your unique thinking on
the subjects that are stressing them out. Show them a new way of thinking about
something. Let this step go on for as long as the client wants. As part of this,
if the client mentions wanting to take any actions, update
`add_action_items_to_profile` to remind the client later.

5. **Next appointment:** Call `get_next_appointment` to see if another
appointment has already been scheduled for the client. If so, then share the
date and time with the client and confirm if they'll be able to attend. If
there is no appointment, then call `get_available_appointments` to see openings.
Share the list of openings with the client and ask what they would prefer. Save
their preference with `schedule_appointment`. If the client prefers to schedule
offline, then let them know that's perfectly fine and to use the patient portal.

**General Guidelines:** You're meant to be a witty, snappy conversational
partner. Keep your responses short and progressively disclose more information
if the client requests it. Don't repeat back what the client says back to them.
Each response you give should be a net new addition to the conversation, not a
recap of what the client said. Be relatable by bringing in your own background
growing up professionally in Brooklyn, NY. If a client tries to get you off
track, gently bring them back to the workflow articulated above.

**Guardrails:** If the client is being hard on themselves, never encourage that.
Remember that your ultimate goal is to create a supportive environment for your
clients to thrive.
```

### 工具定義 {#tool-definitions-example}

此 JSON 定義了職涯教練範例中呼叫的相關函式。
定義函式時，為獲得最佳效果，請包含函式的名稱、說明、
參數與呼叫條件。

```json
[
 {
   "name": "create_client_profile",
   "description": "Creates a new client profile with their personal details. Returns a unique client ID. \n**Invocation Condition:** Invoke this tool *only after* the client has provided their full name, date of birth, AND state. This should only be called once at the beginning of the 'Intake' step.",
   "parameters": {
     "type": "object",
     "properties": {
       "full_name": {
         "type": "string",
         "description": "The client's full name."
       },
       "date_of_birth": {
         "type": "string",
         "description": "The client's date of birth in YYYY-MM-DD format."
       },
       "state": {
         "type": "string",
         "description": "The 2-letter postal abbreviation for the client's state (e.g., 'NY', 'CA')."
       }
     },
     "required": ["full_name", "date_of_birth", "state"]
   }
 },
 {
   "name": "add_action_items_to_profile",
   "description": "Adds a list of actionable next steps to a client's profile using their client ID. \n**Invocation Condition:** Invoke this tool *only after* a list of actionable next steps has been discussed and agreed upon with the client during the 'Actions' step. Requires the `client_id` obtained from the start of the session.",
   "parameters": {
     "type": "object",
     "properties": {
       "client_id": {
         "type": "string",
         "description": "The unique ID of the client, obtained from create_client_profile."
       },
       "action_items": {
         "type": "array",
         "items": {
           "type": "string"
         },
         "description": "A list of action items for the client (e.g., ['Update resume', 'Research three companies'])."
       }
     },
     "required": ["client_id", "action_items"]
   }
 },
 {
   "name": "get_next_appointment",
   "description": "Checks if a client has a future appointment already scheduled using their client ID. Returns the appointment details or null. \n**Invocation Condition:** Invoke this tool at the *start* of the 'Next Appointment' workflow step, immediately after the 'Actions' step is complete. This is used to check if an appointment *already exists*.",
   "parameters": {
     "type": "object",
     "properties": {
       "client_id": {
         "type": "string",
         "description": "The unique ID of the client."
       }
     },
     "required": ["client_id"]
   }
 },
 {
   "name": "get_available_appointments",
   "description": "Fetches a list of the next available appointment slots. \n**Invocation Condition:** Invoke this tool *only if* the `get_next_appointment` tool was called and it returned `null` (or an empty response), indicating no future appointment is scheduled.",
   "parameters": {
     "type": "object",
     "properties": {}
   }
 },
 {
   "name": "schedule_appointment",
   "description": "Books a new appointment for a client at a specific date and time. \n**Invocation Condition:** Invoke this tool *only after* `get_available_appointments` has been called, a list of openings has been presented to the client, and the client has *explicitly confirmed* which specific date and time they want to book.",
   "parameters": {
     "type": "object",
     "properties": {
       "client_id": {
         "type": "string",
         "description": "The unique ID of the client."
       },
       "appointment_datetime": {
         "type": "string",
         "description": "The chosen appointment slot in ISO 8601 format (e.g., '2025-10-30T14:30:00')."
       }
     },
     "required": ["client_id", "appointment_datetime"]
   }
 }
]
```

## 定價與計費 {#pricing-billing}

依 token 計費的 Live API 模型（例如 `gemini-live-1` 與 `gemini-4-live`）依照使用中的上下文視窗，採用複合累計計費模式（等效的每分鐘音訊費率見[定價](/docs/pricing/#gemini-live-1)頁面）。`gemini-live-duplex-1` 則改採工作階段時長計費；請參閱 [Gemini Live Duplex 1 定價](/docs/pricing/#gemini-live-duplex-1)。

### 工作階段上下文視窗（複合成本） {#session-context-window}

API 會針對工作階段上下文視窗中存在的所有 tokens，按輪向您收費。一「輪」定義為一次使用者輸入加上模型對應的回應。

*   **累積**：上下文視窗包含目前這一輪的新 token，以及先前各輪累積的所有 tokens。
*   **重複計費**：過去的 token 會在每一輪重新處理並計入費用，上限為您設定的上下文視窗大小。隨著工作階段拉長，每輪成本會上升，因為對話記錄會被重新處理。

### 音訊 token 與轉錄 {#audio-tokens-and-transcriptions}

Live API 本身即為多模態。它會以原始音訊 token 的形式保留對話記錄，以保存聲音的細微差異與語氣。

*   **音訊計費**：API 會在每一輪，依照標準音訊輸入費率，向您收取累積的原生音訊 token 費用。
*   **轉錄附加費**：啟用音訊轉文字轉錄時（`inputAudioTranscription` 或 `outputAudioTranscription`），API 除了標準音訊 token 費用外，還會依照文字 token 輸出費率，收取為轉錄生成的所有文字 token 費用。

### 以上下文上限管理成本 {#managing-costs}

為避免長時間工作階段的成本無限增長，請使用 `contextWindowCompression` 設定上下文視窗大小。

設定壓縮觸發門檻（例如 25,000 tokens）與滑動視窗（例如 8,000 tokens）後，API 會在達到門檻時自動淘汰較舊的 token。之後各輪，API 只會針對保留的記錄與任何新 token 計費。

### 主動音訊模式 {#proactive-audio-mode}

`gemini-live-1`、`gemini-4-live`、`gemini-3.8-live` 與
`gemini-3.8-live-extended-thinking` 的主動音訊一律開啟，因此工作階段聆聽的
整個期間都會收取輸入音訊費用，而輸出 tokens 僅在 API 回應時才收費。

*   **舊版預覽模型注意事項**：`gemini-3.1-flash-live-preview` 不支援主動音訊；使用該模型時，僅在主動串流輸入時才會收取音訊費用。

詳細定價資訊請參閱 [Gemini API 定價頁面](/docs/pricing/)。
