# 使用 Gemini API 自動處理 PDF


**取得你的 Gemini API 金鑰**

在免費方案上測試 PDF 內嵌擷取與結構化輸出。

[取得 API 金鑰](https://aistudio.google.com/app/apikey)


### 更多使用 Gemini 處理 PDF 的方式 {#more-ways-to-use-gemini-with-pdfs}

  * **在 AI Studio Playground 中聊天**：把 PDF 拖進聊天中，不用寫程式就能摘要報告、查詢圖表並提出問題。[閱讀指南 →](/learn/unlock-pdf-insights-gemini/)
  * **打造自訂 PDF 應用程式**：為你的團隊建立專屬的網頁應用程式，不用寫程式就能上傳與審閱 PDF。[閱讀指南 →](/learn/build-a-custom-app-with-pdf/)

  

**相關指南**

**[文件處理文件](/docs/document-processing/)**

內嵌位元組、頁面 token 與多份 PDF 呼叫


  

**[Files API 文件](/docs/files/)**

上傳最大 50 MB 的 PDF，儲存 48 小時


  

**[Batch API 文件](/docs/batch-api/)**

非同步工作，費用為標準價格的 50%


  

**[結構化輸出文件](/docs/structured-output/)**

用於擷取的 Pydantic 與 Zod JSON 結構描述


## 捨棄脆弱的 OCR 流程 {#skip-brittle-ocr-pipelines}

傳統 OCR 流程會把 PDF 壓平成純文字，並丟失版面配置的上下文。Gemini 以原生視覺讀取每一頁，在單一 API 呼叫中完整保留多欄文字、表格、圖表、圖解與註腳。

## 小型 PDF 直接內嵌傳送，大型檔案只需上傳一次 {#pass-small-pdfs-inline-upload-larger-files-once}

並非每次請求都需要使用 Files API。當 PDF 小於 20 MB 且只使用一次時，直接以位元組內嵌傳送，可省去一次上傳呼叫。PDF 在 20 MB 至 50 MB 之間（最多 1,000 頁），或需要在多輪對話中查詢同一檔案時，請使用 Files API。上傳的檔案會免費儲存 48 小時。

## 可預期的頁面 token 計費 {#predictable-page-token-accounting}

Gemini 以圖像 token 計算每個 PDF 頁面（每頁 258 個 token），而非按字數計費。使用 Gemini 3 與更新的模型時，PDF 中已內嵌的文字不收取額外 token 費用，讓密集的申報文件與手冊處理起來依然經濟實惠。

**使用 Google GenAI SDK 從 PDF 擷取型別化 JSON**


=== "Python (inline)"

      ```python
      from pathlib import Path
      from google import genai
      from google.genai import types
      from pydantic import BaseModel, Field

      client = genai.Client()

      class InvoiceData(BaseModel):
          vendor_name: str
          invoice_number: str
          total_amount: float
          line_items: list[str] = Field(description="Individual billed items")

      # Pass single-call PDFs under 20 MB directly inline (no Files API needed)
      pdf_bytes = Path("quarterly_invoice.pdf").read_bytes()

      response = client.models.generate_content(
          model="gemini-3.8-flash",
          contents=[
              types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf"),
              "Extract the invoice details and line items.",
          ],
          config={
              "response_mime_type": "application/json",
              "response_json_schema": InvoiceData.model_json_schema(),
          },
      )
      invoice = InvoiceData.model_validate_json(response.text)
      print(invoice)
      ```

=== "Python (Files API)"

      ```python
      from google import genai
      from pydantic import BaseModel, Field

      client = genai.Client()

      class InvoiceData(BaseModel):
          vendor_name: str
          invoice_number: str
          total_amount: float
          line_items: list[str] = Field(description="Individual billed items")

      # Use the Files API for PDFs from 20 MB to 50 MB or multi-turn queries
      pdf_file = client.files.upload(file="annual_vendor_invoices.pdf")

      response = client.models.generate_content(
          model="gemini-3.8-flash",
          contents=[
              pdf_file,
              "Extract the invoice details and line items.",
          ],
          config={
              "response_mime_type": "application/json",
              "response_json_schema": InvoiceData.model_json_schema(),
          },
      )
      invoice = InvoiceData.model_validate_json(response.text)
      print(invoice)
      ```

=== "TypeScript"

      ```typescript
      import { GoogleGenAI, createPartFromUri } from "@google/genai";
      import { z } from "zod";

      const ai = new GoogleGenAI({});

      const invoiceSchema = z.object({
        vendorName: z.string(),
        invoiceNumber: z.string(),
        totalAmount: z.number(),
        lineItems: z.array(z.string()).describe("Individual billed items"),
      });

      // Upload PDFs > 20 MB or reused across turns via the Files API
      // (For single-call PDFs < 20 MB, pass base64 inlineData instead)
      const file = await ai.files.upload({
        file: "quarterly_invoice.pdf",
        config: { mimeType: "application/pdf" },
      });

      const response = await ai.models.generateContent({
        model: "gemini-3.8-flash",
        contents: [
          createPartFromUri(file.uri!, file.mimeType!),
          "Extract the invoice details and line items.",
        ],
        config: {
          responseMimeType: "application/json",
          responseJsonSchema: z.toJSONSchema(invoiceSchema),
        },
      });

      const invoice = invoiceSchema.parse(JSON.parse(response.text!));
      console.log(invoice);
      ```


## 使用 Gemini API 自動處理 {#automate-with-the-gemini-api}


**1. 取得 API 金鑰**

在 Google AI Studio 中建立 API 金鑰，並將它設為你環境中的 GEMINI_API_KEY。

  [取得 API 金鑰 →](https://aistudio.google.com/app/apikey)


  

**2. 以位元組內嵌傳送，或使用 Files API 上傳**

單次呼叫且小於 20 MB 的 PDF，可直接以原始位元組內嵌傳送，不需額外的上傳請求。PDF 在 20 MB 至 50 MB 之間（最多 1,000 頁），或需要多輪查詢時，使用 Files API 上傳一次，即可在 48 小時內免費重複使用該 URI。

  [閱讀 Files API 文件 →](/docs/files/)


  

!!! info " "

      **略過 OCR 前處理**：傳送前不需校正歪斜、裁切或旋轉掃描的 PDF。Gemini 的原生文件視覺可直接讀取傾斜的掃描檔、手寫筆記與密集的表格。


  

**4. 定義 JSON 輸出結構描述**

在 Python 中傳入 Pydantic 模型，或在 TypeScript 中傳入 Zod 結構描述，讓 Gemini 回傳可預期的 JSON 鍵與型別。


  

**5. 執行擷取並解析 JSON**

傳送你的 PDF 與提示詞，即可收到通過結構描述驗證的 JSON，可直接供你的資料庫或下游工作使用。


## 選擇你處理 PDF 的方式 {#choose-how-you-want-to-work-with-pdfs}

從免寫程式的 Playground 開始、打造自訂網頁應用程式，或使用 Gemini API 自動處理文件流程。


  

**[在 AI Studio Playground 中聊天](/learn/unlock-pdf-insights-gemini/)**

把 PDF 拖進聊天中，不用寫任何程式就能摘要報告、查詢圖表並提出問題。


  

**[打造自訂 PDF 應用程式](/learn/build-a-custom-app-with-pdf/)**

把你的文件工作流程變成專屬的網頁工具。在 Build 模式中描述你的需求，不用寫程式即可部署。


  

**[使用 Gemini API 自動處理](/docs/document-processing/)**

使用 Google GenAI SDK、Files API 與型別化結構化 JSON 輸出，大規模處理文件批次。


## 常見問題 {#faq}


  

??? note "**何時應以位元組內嵌傳送 PDF，何時應使用 Files API？**"


      檔案小於 20 MB 且只需用於單一請求時，以原始 PDF 位元組內嵌傳送，可省去一次上傳往返。較大的 PDF（20 MB 至 50 MB，最多 1,000 頁），或需要在多個請求中查詢同一檔案時，請使用 Files API，可在 48 小時內免費使用。


  

??? note "**Gemini API 的 PDF 大小與頁數上限是多少？**"


      Gemini API 在內嵌請求與 Files API 上傳中，皆支援最大 50 MB 或 1,000 頁的 PDF 檔案。文件收藏超過 1,000 頁時，你可以在一個請求中傳入多份 PDF，或使用 File Search 為你的文件庫建立索引。


  

??? note "**可以對擷取的 PDF 資料強制套用 JSON 結構描述嗎？**"


      可以。設定結構化輸出時，在 Python 中傳入 Pydantic 模型，或在 TypeScript 中傳入 Zod 結構描述。Gemini 會依你的確切欄位與資料型別格式化回應，回傳乾淨的 JSON，不需再去除 Markdown 包裝。


  

??? note "**傳送掃描的 PDF 前，需要 OCR 或校正歪斜的步驟嗎？**"


      不需要任何前處理步驟。Gemini 以原生文件視覺讀取 PDF，可直接處理傾斜的掃描檔、多欄文字、圖表與表格，不需外部 OCR 或裁切流程。清晰易讀的掃描檔能產生最精確的擷取結果。


  

??? note "**可以在單一 API 呼叫中比較多份 PDF 嗎？**"


      可以。只要合計的 token 能放入模型的上下文視窗，就可以在一個請求中加入多個內嵌 PDF 部分或 Files API 參照。許多 Gemini 模型支援 100 萬 token 的視窗，讓你能輕鬆比較廠商合約或季度申報文件。


  

??? note "**有免費方案可以測試 PDF 擷取嗎？**"


      有。在 Google AI Studio 中建立 API 金鑰，即可在免費方案上製作 PDF 擷取原型，不需新增付款方式。準備好需要更高的正式環境速率限制，或以標準費用 50% 計價的非同步 Batch API 工作時，再連結 Cloud Billing 帳戶即可。


**開始自動處理你的 PDF 工作流程**

在 Google AI Studio 中建立 Gemini API 金鑰，從你的文件中擷取乾淨的結構化 JSON。

[取得 API 金鑰](https://aistudio.google.com/app/apikey)
