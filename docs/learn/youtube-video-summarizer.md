# 在 Google AI Studio 中使用 AI 摘要 YouTube 影片


[摘要一部影片](/prompts/new_chat)


### 關鍵步驟 {#key-steps}

  * **貼上連結**：把公開的 YouTube 網址拖進新對話。
  * **要求摘要**：說明長度與閱讀對象。
  * **依時間戳記深入探索**：使用 MM:SS 詢問任何時刻。

  

**深入指南**

**[代理式影片理解](/docs/video-understanding/#agentic-video-understanding)**

放大檢視關鍵影格，token 用量最多減少 88%


  

**[影片理解文件](/docs/video-understanding/)**

裁剪偏移、FPS 控制與 Files API


## 看懂畫面內容，而不只是聽到什麼 {#understand-what-s-on-screen-not-just-what-s-said}

僅靠字幕的工具會錯過所有沒有說出口的內容。由於 Gemini 會同時檢視影片影格與音軌，因此可以讀取簡報投影片、檢視終端機操作示範中的程式碼，並解說畫面上的圖解。

對於冗長的演講、主題演講與網路研討會，Gemini 支援[代理式影片理解](/docs/video-understanding/#agentic-video-understanding)。模型不會一開始就以高解析度解碼每一個影格，而是先掃描時間軸，再只針對相關時刻動態放大檢視高解析度影格，token 用量最多可減少 88%。

## 從任何公開影片中可以擷取的內容 {#what-you-can-extract-from-any-public-video}

摘要只是開始。你可以要求配合工作流程的結構化輸出，從附時間戳記的章節分析，到學習指南與可直接使用的程式碼片段。


  

**摘要演講與講座**

把長達一小時的演講或錄製的講座，轉化為精簡的重點、主管簡報或學習筆記。


  

**依時間戳記查詢特定時刻**

詢問特定的 MM:SS 時刻以檢視畫面細節，或要求大略的章節標記以快速總覽。


  

**檢視畫面上的投影片與程式碼**

讀取畫面上顯示的投影片簡報、白板草圖、終端機指令與圖表。


  

**提出後續問題**

繼續對話，釐清技術要點、擷取引言，或更深入探究任何段落。


## 在 Google AI Studio Playground 中摘要 {#summarize-in-google-ai-studio-playground}


**開啟新對話**

前往 [Google AI Studio Playground](/prompts/new_chat)，登入並開始新對話。


  

**加入 YouTube 影片**

把 YouTube 連結貼進提示詞方塊，或從新增選單中選取 YouTube Video。對於冗長的演講或講座，點選影片卡片以開啟[代理式影片理解](/docs/video-understanding/#agentic-video-understanding)——這讓 Gemini 能動態掃描影片，只針對相關時刻進行高解析度處理，相較於標準靜態處理，token 用量最多可減少 88%。


  

**索取想要的摘要**

具體說明長度、格式與閱讀對象。你提供的細節越多，回答就越有用。


  

!!! note " "

      **提示詞技巧**

      要求提供重點摘要與章節里程碑。


  ```prompt
  Summarize this video in 3 to 5 key takeaways, followed by a high-level chapter outline of major topics with approximate timestamps. Highlight any key code, diagrams, or conclusions shown on screen.
  ```

  

**在對話中提出後續問題**

把影片當成持續進行的對話。你可以請 Gemini 展開說明技術要點、解說畫面上的圖解，或使用 `MM:SS` 時間戳記（例如 `04:15`）深入探究特定時刻。


## 使用 Gemini API 摘要 {#summarize-with-the-gemini-api}

在 API 請求中，將公開 YouTube 網址直接以檔案資料的形式傳送，並搭配你的提示詞。你只需要把 Gemini API 金鑰儲存在環境中。使用 `pip install google-genai` 或 `npm install @google/genai` 安裝 Google GenAI SDK。

**使用 Gemini API 摘要 YouTube 網址**


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      interaction = client.interactions.create(
          model="gemini-3.8-flash",
          input=[
              {"type": "text", "text": "Summarize the key takeaways and provide high-level chapter milestones with approximate timestamps."},
              {
                  "type": "video",
                  "uri": "https://www.youtube.com/watch?v=OyimE74UMF8"
              }
          ]
      )

      print(interaction.output_text)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({});

      const interaction = await ai.interactions.create({
        model: "gemini-3.8-flash",
        input: [
          { type: "text", text: "Summarize the key takeaways and provide high-level chapter milestones with approximate timestamps." },
          {
            type: "video",
            uri: "https://www.youtube.com/watch?v=OyimE74UMF8",
          }
        ],
      });

      console.log(interaction.output_text);
      ```

=== "cURL"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-3.8-flash",
          "input": [
            {"type": "text", "text": "Summarize the key takeaways and provide high-level chapter milestones with approximate timestamps."},
            {
              "type": "video",
              "uri": "https://www.youtube.com/watch?v=OyimE74UMF8"
            }
          ]
        }' 2> /dev/null
      ```


## 需要知道的影片限制 {#video-limits-to-know}

使用 AI Studio 與 Gemini API 處理 YouTube 網址時的重要限制。


  

**僅限公開影片**

僅限公開網址。不公開列出或私人影片，請直接上傳原始檔案。


  

**每日免費上限 8 小時**

免費方案每天包含 8 小時的影片。付費方案會移除此上限。


  

**一次最多 10 部影片**

在一個提示詞中傳入最多 10 個 YouTube 網址，以對照多部影片。


  

**每部影片最長 3 小時**

支援每部影片最長 3 小時。代理模式可減少 88% 的 token 用量。


## 常見問題 {#faq}


  

??? note "**Gemini 可以直接從連結摘要 YouTube 影片，不需下載嗎？**"


      可以。把任何公開的 YouTube 連結直接貼進 Google AI Studio，或傳給 Gemini API。Gemini 會在 Google 後端原生處理視覺影格與音軌，你不需下載影片檔案、擷取 MP3，或手動複製逐字稿。


  

??? note "**Gemini 可以摘要私人或不公開列出的影片嗎？**"


      不行。Gemini 只處理公開的 YouTube 影片。由於私人與不公開列出的影片需要創作者驗證與受限權限，無法透過 YouTube 網址存取。私人或不公開列出的錄影，請將影片檔案直接上傳到 Google AI Studio，或透過 Files API 上傳。


  

??? note "**為什麼播放器顯示「影片擁有者已停用在其他網站上播放」？**"


      當創作者在 YouTube 上關閉第三方嵌入時，這則通知只會影響 Google AI Studio 中的內嵌瀏覽器播放器預覽。它不會阻止 Gemini 分析影片。Gemini 在 Google 後端處理公開影片，因此即使影片無法在瀏覽器小工具中播放，模型仍會檢視視覺影格、聆聽音軌，並回答你的問題。


  

??? note "**開啟或關閉代理式影片理解有什麼作用？**"


      靜態模式（關閉）以每秒 1 個影格均勻取樣整部影片。這最適合兩分鐘以內的短片，每一秒都很重要。[代理模式](/docs/video-understanding/#agentic-video-understanding)（開啟）讓 Gemini 能作為具備影片工具的代理：它先檢視時間軸與逐字稿，再只針對相關時刻選擇性放大檢視高解析度影格。對於演講與講座，代理模式可減少最多 88% 的 token 用量，並加快回應速度。


  

??? note "**使用 Gemini 摘要時，YouTube 影片可以多長？**"


      你可以處理低解析度約 3 小時長的影片，或預設設定下約 1 小時的影片。免費方案的專案每天可處理最多 8 小時的 YouTube 影片，無需計費。


  

??? note "**我可以一次摘要多部 YouTube 影片嗎？**"


      可以。你可以在單一提示詞或 API 呼叫中傳入最多 10 個公開的 YouTube 網址。這讓你能彙整整個播放清單的見解、對照不同講者的觀點，或並排比較相互競爭的簡報。


**摘要你的第一部影片**

把 YouTube 連結貼進 Google AI Studio，看看 Gemini 會發現什麼。

[在 AI Studio 中試用](/prompts/new_chat)
