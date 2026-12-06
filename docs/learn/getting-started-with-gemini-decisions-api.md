# 開始使用 Gemini Decisions API

針對文字、圖片、音訊、影片與 PDF，提供快速且經過校準的是非、選項與評分量表評分，且零輸出 token。

作者：[Philipp Schmid](https://x.com/_philschmid)、[Jack Wotherspoon](https://x.com/JackWoth98)

閱讀時間 6 分鐘

[Gemini Decisions API](/docs/decisions-api/) 由 [Gemini Decision 1](/docs/models/gemini-decision-1/) 驅動，可在單次前向傳遞中評估具型別的問題，並直接回傳經過校準的機率與信心分數。透過 Decisions API，您可以：

- 將支援工單、查詢或代理回合路由到正確的佇列、模型或工具。
- 針對單一輸入，並行執行數十項安全、合規或政策檢查。
- 依據評分量表為相片、PDF、音訊或影片評分，無需另外執行 OCR 或轉錄步驟。

## 運作方式

每個請求會傳送一個共用的 `input`，以及最多 1,000 個獨立 `questions` 的對映。共用輸入採用與 [Interactions API](/docs/interactions-overview/) 相同的內容區塊格式，可結合文字、序列化 JSON、PDF、圖片、音訊與影片，最高達 262,144 個 token。

![Animated diagram showing multimodal inputs and typed questions flowing into Gemini Decision 1 and returning calibrated answers with zero output tokens](https://firebasestorage.googleapis.com/v0/b/ais-content-production-3.firebasestorage.app/o/editorial-assets%2Fgetting-started-with-gemini-decisions-api%2F697e03fd.gif?alt=media&token=697e03fd)

問題會並行執行且彼此隔離。從 1 個問題到 100 個問題，模型運算量幾乎持平，維持在 50 至 100 毫秒（端對端為 150 至 250 毫秒）。每個答案都會回傳一個值與 0 到 1 之間的 `confidence` 分數。請用該值選擇行動，並用 `confidence` 決定自動處理或升級處理。請讓每個問題保持原子性，並在程式碼中以一般的 `if` 陳述式組合答案。

| 問題類型 | 目標 | 主要輸出 | 限制 |
| --- | --- | --- | --- |
| `noul`（是非） | 檢查某項陳述是否成立 | `noul`（0.01 至 0.99）、`confidence` | 可選的 true 與 false 條件 |
| `choice` | 從固定清單中選擇一個選項 | `choice`、`probabilities`、`confidence` | 2 至 255 個選項 |
| `score` | 依有序評分量表為輸入評分 | `score`、`probabilities`、`legend`、`confidence` | 2 至 255 個等級（建議 2 至 10 個） |

## 三種問題類型

以下每個互動範例顯示的，都是以 `gemini-decision-1` 呼叫 `POST /v1beta/decisions` 實際記錄到的校準機率。切換分頁，即可同時看到輸出與對應的 Python 程式碼更新。

### 是非題（noul）

使用 `noul` 處理二元判斷，例如損壞檢查、語音情緒升級或代理確認檢查。

### 選擇一個選項（choice）

使用 `choice` 將請求路由到 2 至 255 個固定類別，並取得每個選項的正規化機率。

### 依量表評分（score）

使用 `score` 依從 0 開始的有序評分量表為輸入評分，同時回傳連續的機率加權分數與各等級的機率。

## 完整多模態快速入門

請安裝 `google-genai` 3.2 或更新版本（`pip install -U google-genai`），並將 `api_version` 設為 `v1beta`。以下可實際執行的範例會在單一請求中結合一張圖片、一段音訊與一份 PDF 發票，並在單次前向傳遞中評估全部三種問題類型：

請在圖片與影片區塊上設定 `resolution`（圖片可為 `low`、`medium`、`high` 或 `ultra_high`），以控制 token 用量。JavaScript 與 REST 範例請見[Decisions API 文件](/docs/decisions-api/)。

## 試用使用 Gemini Decisions API 的應用程式

在 Google AI Studio 中測試路由、相片檢查與即時評分。

![Gemini Decisions API Playground app in Google AI Studio](https://www.gstatic.com/aistudio-static/applets/gemini-decision-api-playground/image.png)

### Decisions Playground

![Doorstep Parcels delivery photo inspection app in Google AI Studio](https://www.gstatic.com/aistudio-static/applets/doorstep-parcels-qa/image_2.png)

### Doorstep Parcels

![Find the Zoo Keeper pixel-art game in Google AI Studio](https://www.gstatic.com/aistudio-static/applets/find-the-zoo-keeper/image_1.png)

### Find the Zoo Keeper

![Speed Sketch quick-draw game in Google AI Studio](https://www.gstatic.com/aistudio-static/applets/speed-sketch/image_1.png)

### Speed Sketch

## 功能與計價

Gemini Decision 1（`gemini-decision-1`）針對文字、圖片、音訊、影片與 PDF 輸入，每個請求將共用輸入計費一次：每 100 萬個輸入 token 收費 $0.10，輸出 token 免費，Google AI Studio 另提供免費方案。

| 屬性 | 值 |
| --- | --- |
| 模型 ID | `gemini-decision-1` |
| 端點 | `POST /v1beta/decisions` |
| 上下文視窗 | 262,144 個輸入 token、0 個輸出 token |
| 批次大小 | 每個請求 1 至 1,000 個獨立問題 |
| 付費方案計價 | 每 100 萬個輸入 token $0.10、輸出 token $0 |

## 後續步驟

請以自身流量的標記範例校準機率與 `confidence` 閾值，並在高風險操作中保留人工審查步驟。

- [Decisions API 文件](/docs/decisions-api/)
- [Gemini Decision 1 模型頁面](/docs/models/gemini-decision-1/)
- [Decisions Playground](https://aistudio.google.com/apps/bundled/gemini-decisions-api-playground?fullscreenApplet=true)
- [Gemini Decisions API 入門 Codelab](https://codelabs.developers.google.com/getting-started-with-gemini-decisions-api)
- [Gemini API 中的動態工具擷取](/learn/dynamic-tool-retrieval-gemini-api/)
