# 在你的程式設計代理中使用 Google AI Ultra 開始建置

連結你的個人 Google AI Ultra 方案，在固定的 30 天試辦期間，直接於符合資格的程式設計工具與代理中試用 Gemini 4 模型。

作者：[Gabby Ong](https://ai.studio/)、[Mark McDonald](https://linktr.ee/markmcd)
發布於 2026 年 12 月 9 日
閱讀時間 5 分鐘

![極簡編輯風格橫幅，畫面顯示 Gemini 星芒與 Google AI Ultra 並列，文字寫著「在符合資格的程式設計代理中直接使用 Gemini 4」，並附有 OpenCode、Hermes Agent、OpenClaw、Amp、Pi、omp 與 Vercel 的 fx 等標籤。](https://www.gstatic.com/aistudio-static/editorial/use-google-ai-ultra-in-coding-tools/255a6e5d.png)

自即日起，在至 2027 年 1 月 9 日止的固定 30 天試辦期間，個人 Google AI Ultra 訂閱者將獲得一筆獨立的共用每月額度，可直接在符合資格的第三方程式設計工具與代理中試用 Gemini 4 模型，且完全不影響 Gemini 應用程式、Google AI Studio 或 Google Antigravity 中既有的用量上限。

## 在符合資格的程式設計應用程式中連結你的 Google AI Ultra 方案

在符合資格的程式設計代理的模型供應商設定中，選取 **Google AI Ultra plan**（部分 CLI 選單顯示為 **Sign in with Google (AI Ultra)** 或 **Continue with Google**）。在系統瀏覽器中，選擇與你的 Google AI Ultra 方案連結的個人 Google 帳戶（`@gmail.com`；個人訂閱者或付費家庭方案管理員），確認同意畫面顯示符合資格應用程式的名稱與標誌，然後選取 **Connect**。返回應用程式，在 **Google AI Ultra plan** 下挑選一個 Gemini 4 模型。請閱讀你所使用之符合資格程式設計代理的設定文件：

### Amp

### fx

### Hermes Agent

### omp

### OpenClaw

### OpenCode

### Pi

## 每月額度與權限範圍的運作方式

用量會從一筆獨立的共用每月額度中扣抵，在固定的 30 天試辦期間（至 2027 年 1 月 9 日止）Google 不另收費用，且不影響你在 Gemini 應用程式、Google AI Studio 或 [Google Antigravity](https://antigravity.google/) 中既有的用量上限。全部四個可用的 Gemini 模型與所有已連結的符合資格應用程式，依每月滾動排程共用這一筆額度池。短暫的每分鐘要求爆發上限會在短暫暫停後自動恢復，而達到每月額度時，所有已連結應用程式中的四個 Gemini 模型都會暫停，直到額度重設為止。對於高強度的日常程式設計，[Google Antigravity](https://antigravity.google/) 仍是你的 Google AI Ultra 方案的主要歸宿，提供我們最高的每週用量上限與最深入的 Gemini 4 整合。由於較大的推理模型消耗共用額度池的速度較快，切換任務時請開啟新的工作階段，並以 Gemini 4 Hydrogen 或 Gemini 3.5 Flash-Lite 處理例行工作，以延長額度的使用時間。若想在達到每月額度後或試辦結束後繼續使用第三方應用程式，可隨時連結 [Gemini API 金鑰](https://aistudio.google.com/apikey)，並領取[個人 Google AI Ultra 訂閱所含的每月 API 點數](/learn/use-google-ai-plan-credits-in-ai-studio/)。在此期間訂閱，不會影響試辦結束後你的 Google AI Ultra 方案對 Google 應用程式的存取權。連結後，符合資格的應用程式僅取得推論專用權限，可透過你的 Google AI Ultra 方案執行 Gemini 模型要求，絕不會分享你的 Gmail、Google Drive、Google Chat、Gemini 應用程式對話、Cloud Billing 或 Gemini API 金鑰。工作階段會綁定你的裝置、每 7 天續期一次，並可隨時在應用程式設定或你的 [Google 帳戶](https://myaccount.google.com/connections)中中斷連結。

## 為你的任務挑選合適的模型

挑選符合你任務的 Gemini 模型，或在[模型選擇指南](/docs/choosing-a-model/)中比較思考層級。

| 模型 | 適用時機 | 模型 ID |
| --- | --- | --- |
| [**Gemini 4 Neon**](/docs/models/gemini-4-neon/) | 深度推理，並在軟體工程、知識工作與科學領域快速完成端到端工作。 | `gemini-4-neon` |
| [**Gemini 4 Carbon**](/docs/models/gemini-4-carbon/) | 能力最強的推理模型，適用於最困難的長程專案、深度除錯與複雜研究。 | `gemini-4-carbon` |
| [**Gemini 4 Hydrogen**](/docs/models/gemini-4-hydrogen/) | 速度與效率兼具，適用於日常互動式程式設計與代理工作流程。 | `gemini-4-hydrogen` |
| [**Gemini 3.5 Flash-Lite**](/docs/models/gemini-3.5-flash-lite/) | 低延遲、高輸送量的效能，適用於快速搜尋、輕量背景任務，以及節省你的每月額度。 | `gemini-3.5-flash-lite`, `gemini-flash-lite-latest` |

## 人們以 Gemini 與程式設計工具打造的成果

建置者與開發者正於他們最愛的程式設計工具中使用 Gemini 4 模型，從開發 UI 框架、視覺化代理遙測，到真實生活的業務自動化，無所不包。

### OpenCode：以 Gemini 4 Carbon 建置 Rune

OpenCode 團隊主要以 Gemini 4 Carbon 與 Gemini 4 Neon 建置了 [Rune](https://github.com/anomalyco/rune)，一個原生 GPU 渲染的 Rust UI 框架。每個 Rune 應用程式都能以無頭模式執行，讓代理將畫面渲染為 PNG、檢視元素樹，並直接驗證 UI 變更。「我給了 Gemini 4 Carbon 一份需求清單，請它在 Slack 發布進度更新，然後就去睡了。醒來時看到大約 20 則更新，它已從零建置出一個新的 Rust UI 程式庫並錄製了可運作的示範，包括重寫我們的 OpenCode 桌面應用程式。Carbon 是個聰明得難以置信的模型，對我們最困難的任務大有幫助。」**Kit Langton**，OpenCode 軟體工程師。在 GitHub 上探索此專案：[OpenCode Rune](https://github.com/anomalyco/rune)。

### Hermes Agent 的即時虛擬辦公室

Hermes Agent 使用者 Shaker 建置了 Office 2.0，將即時 Hermes WebSocket 遙測轉化為像素藝術工作區，為橫跨 Telegram、Desktop、WebUI 與 CLI 的多模型工作階段製作動畫。點選任一代理即可顯示最新輸出、進行中的工具呼叫、訊息／工具／成本統計、模型與設定檔標籤，以及串流提示詞／工具記錄，還有可更換的房間外觀與校園螢幕保護程式。Shaker 使用 Gemini 4 Neon，在一個下午內以超過 6,100 行零相依性的 Canvas 2D 重建了渲染器。

### Hermes Agent：物業營運與計費機器人

Hermes Agent 使用者 VengefulPineappl 使用 Gemini 4 Neon 與 Gemini 4 Hydrogen，橫跨兩個 Hermes 設定檔，建置了一套多設定檔的物業營運與計費系統。它為一個 26 戶的租賃投資組合執行日常營運，供使用 3 種語言的員工使用，涵蓋自動化計費、租金帳本稽核、Google Workspace Drive 發票封存、Sheets 帳本與 Calendar 提醒，以及依天氣調整的清潔排程、停電期間與員工排班。
