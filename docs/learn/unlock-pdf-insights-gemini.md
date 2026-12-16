# 在 Google AI Studio 中使用 Gemini 與任何 PDF 文件對話


**在 Google AI Studio 中試用**

上傳最多 1,000 頁的任何文件，立即開始查詢圖表與資料，全程無須撰寫程式碼。

[與 PDF 對話](/prompts/new_chat)


### 更多使用 Gemini 處理 PDF 的方式 {#more-ways-to-use-gemini-with-pdfs}

  * **打造自訂 PDF 應用程式**：為你的團隊建立專屬的網頁應用程式，上傳並分析 PDF，全程無須撰寫程式碼。[閱讀指南 →](/learn/build-a-custom-app-with-pdf/)
  * **使用 Gemini API 自動化**：運用 Google GenAI SDK 與具型別的 JSON 結構描述，大規模批次處理文件。[閱讀指南 →](/learn/automate-pdf-with-the-gemini-api/)

  

**相關指南**

**[文件處理文件](/docs/document-processing/)**

Files API、頁面 token 計算與結構描述


  

**[多模態 RAG 與 File Search](/learn/multimodal-rag-file-search/)**

為超過 1,000 頁的文件庫建立索引


## 像你一樣看懂文件的 AI {#ai-that-sees-documents-like-you-do}

大多數 PDF 工具只能擷取純文字。Gemini 以原生視覺讀取整個頁面，完整保留版面結構，包括多欄文字、表格、圖表與圖解。你可以詢問第 40 頁的圖表，或表格內的註腳，並獲得準確答案，無須另外建立 OCR 流程。

## 長文件，一個提示詞就夠 {#long-documents-one-prompt}

Gemini 可處理每個檔案最多 50 MB 或 1,000 頁的 PDF，許多模型還提供 100 萬 token 的上下文視窗。你也可以在一次請求中上傳多個 PDF。並排比較兩份廠商合約，或一次查詢整個資料夾的報告，無須先把檔案切成小塊。

## 按頁計費，而非按字計費 {#pay-for-pages-not-every-word}

Gemini 將每個 PDF 頁面計為圖像 token，因此密集的頁面與稀疏的頁面成本大致相同。使用 Gemini 3 與更新的模型時，PDF 中已內嵌文字的 token 不會收費，讓長篇報告與手冊的分析依然經濟實惠。

## 在 Playground 中摘要 {#summarize-in-the-playground}


**開啟新對話**

前往 Google AI Studio，開始一段新對話。

  [開始新對話 →](/prompts/new_chat)


  

**加入你的 PDF**

將 PDF 拖放到對話輸入框中，或使用提示詞框的加入按鈕，上傳一個或多個檔案。


  

!!! info " "

      **資訊**：

      **提示**：上傳前不需要正規化、裁切或旋轉掃描頁面。Gemini 的原生文件視覺會自動直接處理方向混雜與未格式化的掃描檔。


  

**索取摘要，再深入追問**

先從大方向開始，再以具體問題追問。Gemini 會在整段對話中把你上傳的文件保留在上下文裡。


  **提示詞範例**

  ```prompt
  “Summarize the key findings from this report in 3 bullet points. Then find the quarterly revenue table on page 4 and format it as a table ready to paste into Sheets.”
  ```

  

**擷取出結構化資料**

請 Gemini 把表格、發票或表單轉換成乾淨的 JSON，或可直接放進試算表的表格。再追問以微調確切的欄位名稱或資料型別。


## 選擇你處理 PDF 的方式 {#choose-how-you-want-to-work-with-pdfs}

從免程式碼的 Playground 開始、打造自訂網頁應用程式，或用 Gemini API 自動化文件流程。


  

**[在 AI Studio Playground 中對話](/prompts/new_chat)**

把 PDF 放進對話中，摘要報告、查詢圖表並提問，全程無須撰寫任何程式碼。


  

**[打造自訂 PDF 應用程式](/learn/build-a-custom-app-with-pdf/)**

把你的文件工作流程變成專屬的網頁工具。在 Build 模式中描述你的需求，免寫程式碼即可部署。


  

**[使用 Gemini API 自動化](/learn/automate-pdf-with-the-gemini-api/)**

運用 Google GenAI SDK、Files API 與具型別的結構化 JSON 輸出，大規模批次處理文件。


## 常見問題 {#faq}


  

??? note "**在 Google AI Studio 中與 PDF 對話需要付費嗎？**"


      開始使用不需要計費帳戶。以免費方案登入、開始新對話並上傳你的 PDF 即可。只有在連結付費 API 金鑰時才會按用量計費，這同時也確保你的文件不會被用於改善 Google 產品。


  

??? note "**Gemini 中 PDF 的檔案大小與頁數上限是多少？**"


      Gemini 支援每個檔案最多 50 MB 或 1,000 頁的 PDF。無論是直接在 Google AI Studio 中上傳，還是透過 Files API 上傳，上限都相同。對於超過 1,000 頁的文件集，你可以上傳多個檔案，或使用 File Search。


  

??? note "**Gemini 能讀取 PDF 中的圖表、表格與掃描頁面嗎？**"


      可以。Gemini 對 PDF 運用原生文件視覺，因此能同時讀取文字與圖片、圖解、圖表及跨頁表格。傳統 OCR 工具往往會捨棄格式，但 Gemini 會保留版面上下文。清晰、方向端正的掃描檔能產出最銳利的結果。


  

??? note "**我可以在單一提示詞中一次上傳多個 PDF 嗎？**"


      可以。只要文件與提示詞合計的 token 數量能放進模型的上下文視窗，你就可以在單一請求中放入多個 PDF。這讓並排比較兩份廠商合約，或在一個提示詞中查詢多份季度報告，變得輕而易舉。


  

??? note "**Gemini 理解 Word、HTML 或文字檔案的方式也一樣嗎？**"


      你可以上傳那些格式，但 Gemini 的原生文件視覺專門用於 PDF。其他檔案類型會以純文字形式攝入，因此視覺圖表、頁面版面與格式都會遺失。只要視覺版面重要，請先匯出為 PDF。


  

??? note "**我可以在對話中把 PDF 轉換成乾淨的表格資料嗎？**"


      可以。你可以請 Gemini 在對話中直接把特定表格、欄位或發票擷取成乾淨的 Markdown 表格或 CSV。接著就能一鍵把擷取出的表格複製到 Google Sheets 或 Excel 中。


**向你的 PDF 提問**

在 Google AI Studio Playground 中上傳文件，摘要各章節並擷取乾淨的資料。

[Chat with a PDF](/prompts/new_chat)


