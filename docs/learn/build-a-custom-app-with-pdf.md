# 在 Google AI Studio 中打造自訂網頁應用程式來分析 PDF


**在 AI Studio 中試用 Build 模式**

用白話英文描述你想要的 PDF 工具，免寫程式碼即可即時測試。

[開啟 Build 模式](/apps)


### 更多使用 Gemini 處理 PDF 的方式 {#more-ways-to-use-gemini-with-pdfs}

  * **在 AI Studio Playground 中對話**：把 PDF 放進對話中，摘要報告、查詢圖表並提問，全程免寫程式碼。[閱讀指南 →](/learn/unlock-pdf-insights-gemini/)
  * **使用 Gemini API 自動化**：運用 Google GenAI SDK 與具型別的 JSON 結構描述，大規模批次處理文件。[閱讀指南 →](/learn/automate-pdf-with-the-gemini-api/)

  

**相關指南**

**[文件處理文件](/docs/document-processing/)**

頁數上限、原生視覺與 token 計算


  

**[結構化輸出文件](/docs/structured-output/)**

為擷取出的表格定義乾淨的 JSON 結構描述


  

**[AI 應用程式建置工具指南](/learn/ai-app-builder/)**

用提示詞打造自訂網頁應用程式，免寫程式碼


## 把重複的 PDF 工作變成網頁應用程式 {#turn-repeatable-pdf-work-into-a-web-app}

當團隊每次都要對發票、合約或報告進行相同的審閱時，自訂網頁應用程式可以省下不少步驟。加入檔案上傳區、操作按鈕與乾淨的摘要檢視，完全配合你的工作流程打造。

## 用白話英文描述你的需求 {#describe-what-you-want-in-plain-english}

在 Google AI Studio 中開啟 Build 模式，描述你的工具。你可以要求建立發票檢查器、研究論文閱讀器，或並排合約檢視器。Build 模式會建立介面，並連結 Gemini 視覺功能，讀取圖表、表格與掃描文件。

## 每次都得到一致的表格 {#consistent-tables-every-time}

告訴 Build 模式，你的應用程式應從每份 PDF 擷取哪些確切的欄位。你的應用程式會在每次上傳時回傳相同的乾淨表格或可下載的試算表，無須手動複製貼上。

## 在 Build 模式中打造 PDF 應用程式 {#build-a-pdf-app-in-build-mode}


**開啟 Build 模式**

前往 Google AI Studio，開啟 Build 模式，從提示詞開始。

  [開啟 Build 模式 →](/apps)


  

**描述你的 PDF 應用程式**

說明使用者將上傳什麼樣的 PDF、要擷取哪些欄位，以及結果應該長什麼樣子。


  **Build 模式提示詞範例（點選 Copy 複製到剪貼簿）**

  ```prompt
  “Build a web app for reviewing commercial leases. Let users upload a lease PDF, pull the rent schedule, square footage, renewal dates, and security deposit into a clean table, highlight non-standard maintenance clauses, and add a Download CSV button.”
  ```

  

**使用真實 PDF 測試與微調**

把多頁 PDF 放進即時預覽，檢查你的應用程式如何處理表格、圖表與掃描頁面。在對話中追問，調整欄位或加入篩選器。


  

**發佈或分享你的應用程式**

將你的應用程式發佈到公開連結，讓隊友立即使用；或把程式碼儲存到 GitHub，進一步自訂。


!!! info " "

      **附上範例 PDF**：在 Build 模式的提示詞中直接放入一兩份真實 PDF。看到實際的發票或合約版面，有助於 Gemini 第一次就設計出確切的表格欄位。


## 選擇你處理 PDF 的方式 {#choose-how-you-want-to-work-with-pdfs}

從免程式碼的 Playground 開始、打造自訂網頁應用程式，或用 Gemini API 自動化文件流程。


  

**[在 AI Studio Playground 中對話](/learn/unlock-pdf-insights-gemini/)**

把 PDF 放進對話中，摘要報告、查詢圖表並提問，全程無須撰寫任何程式碼。


  

**[打造自訂 PDF 應用程式](/apps)**

把你的文件工作流程變成專屬的網頁工具。在 Build 模式中描述你的需求，免寫程式碼即可部署。


  

**[使用 Gemini API 自動化](/learn/automate-pdf-with-the-gemini-api/)**

運用 Google GenAI SDK、Files API 與具型別的結構化 JSON 輸出，大規模批次處理文件。


## 常見問題 {#faq}


  

??? note "**打造 PDF 應用程式需要程式設計經驗嗎？**"


      不需要。用白話英文描述你想要的上傳框、摘要檢視與輸出欄位，Google AI Studio 就會為你建置可實際運作的網頁應用程式。想修改任何地方，在對話中用像「Add a button to download the table as CSV.」這樣的提示詞追問即可。


  

??? note "**建置出的應用程式中，PDF 檔案大小與頁數上限是多少？**"


      Gemini 支援每個檔案最多 50 MB 或 1,000 頁的 PDF。只要文件能放進模型的上下文視窗，你也可以讓使用者一次上傳多個 PDF，例如並排比較兩份廠商合約。


  

??? note "**我可以分享我的 PDF 應用程式或匯出程式碼嗎？**"


      可以。將你的應用程式發佈到公開連結，讓隊友立即使用；或在你想自行代管、加入自訂品牌，或連結外部資料庫時，把程式碼儲存到 GitHub。


  

??? note "**在 Google AI Studio 中打造 PDF 應用程式需要付費嗎？**"


      開始使用不需要計費帳戶。你可以在免費方案下，於 Google AI Studio 中建置與測試 PDF 應用程式，日後發佈應用程式供更廣泛使用時，再連結付費 API 金鑰。


  

??? note "**我的 PDF 應用程式可以把擷取出的表格匯出到試算表嗎？**"


      可以。請 Build 模式以乾淨的表格顯示擷取出的欄位，並附上一鍵下載 CSV 的按鈕。試著用「Pull every invoice line item into a table and add a Download CSV button for Google Sheets.」這樣的提示詞。


  

??? note "**我的應用程式如何處理傾斜或掃描的 PDF 頁面？**"


      使用 Gemini 建置的應用程式採用原生文件視覺，而非純文字 OCR，能直接讀取圖表、多欄頁面與旋轉過的掃描檔。隊友可以把原始掃描檔直接放進你的應用程式，無須事先裁切或旋轉頁面。


**把你的 PDF 工作流程變成網頁應用程式**

在 Google AI Studio 中開啟 Build 模式，描述你想建立的文件工具。

[開啟 Build 模式](/apps)


