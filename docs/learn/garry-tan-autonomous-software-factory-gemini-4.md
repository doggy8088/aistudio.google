# Garry Tan 如何以 Gemini 4 運作一座自主軟體工廠

試用 Gemini 4 Neon — 在 Playground 測試 Gemini 4 Neon，或以 Gemini API 建置。 — [開啟 Playground](/prompts/new_chat?model=gemini-4-neon)

### 使用的技術 {#built-with}

* [Gemini 4 Neon](/docs/models/gemini-4-neon/) (xhigh)
* [Gemini 4 Carbon](/docs/models/gemini-4-carbon/) (high)
* [Gemini API](/docs/)
* [Google AI Studio](/prompts/new_chat)

相關指南

[Gemini 4 Neon 新功能](/docs/whats-new-gemini-4-neon/) — 思考層級、功能與開始使用

[Gemini 4 Carbon 開發者指南](/learn/gemini-4-carbon-developer-guide/) — 深度推理、Long Decode 與稽核

[YC x Google DeepMind Startups Day](/learn/yc-gdm-startups-day-building-agi-era/) — 與創辦人一起為 AGI 時代建置

![Y Combinator 總裁暨執行長 Garry Tan 在 YC x Google DeepMind Startups Day 的舞台上發言。](https://www.gstatic.com/cloud-cms/091adf29b03b7980fca467b7bfcd9151.jpg)

## Garry Tan 使用 Gemini 4 Neon 與 Gemini 4 Carbon 運作一座自主軟體工廠，每週在 12 個程式碼庫交付數百個拉取請求，AI 模型彼此撰寫、審查與稽核程式碼。 {#overview}

Y Combinator 總裁暨執行長 Garry Tan 也打造了 [gstack](https://github.com/garrytan/gstack) 與 [gbrain](https://github.com/garrytan/gbrain)，一套開源工程生態系。在這套生態系裡，**13 個 AI 代理**（稱為協調者）跨六種程式語言協調程式設計工作，在每輪讀取約 234,000 個 token 上下文的工作階段中，每週交付 **800 到 1,000 個已合併的拉取請求**。

這種規模的工作，需要能在數百輪對話中保持敏銳、抓出細微 bug 並可靠評分工作的模型。Gemini 兩者兼備：Neon 撰寫大部分程式碼，再由 Neon 與 Carbon 共同檢查。

## 成效 {#impact}

Gemini 4 Neon 上線頭 3 天 — 252 個已合併的拉取請求

從開啟拉取請求到合併的中位數時間 — 1.28 小時

切換到 Neon 後的 424 個 commit — 0 次 revert

Gemini 4 Neon 與 Carbon 在長期記憶測試中與人類評分者的一致率 — 92% 以上

![Garry Tan 在 X 發文：Gemini Neon 是 A+++，並引用 Suhail 的話：對 Neon 印象深刻，現在是我的預設選擇。](https://www.gstatic.com/cloud-cms/fd783825da3ed24a7db496528dd2b4f4.png)

## 將一座 12 個儲存庫的工廠遷移到 Gemini 4 Neon {#moving-a-12-repo-factory-to-gemini-4-neon}

直到 12 月，Garry 的工程代理幾乎全跑在單一供應商的模型上，沒有任何一個使用 Gemini。12 月 1 日，他透過 Gemini API 試用 Gemini 4 後，把每個協調者與自己的預設程式設計模型都切換到最高推理設定的 Gemini 4 Neon（`xhigh`），並引進 Gemini 4 Carbon 負責稽核與評估。

短短三天內，Neon 已處理**超過 90%**的工程執行緒，以及 **94.5%** 實際交付程式碼的執行緒，處理了**近 150 億個 token**。這份工作橫跨 **11 個儲存庫**，從 [garrytan/gstack](https://github.com/garrytan/gstack) 與 [garrytan/gbrain](https://github.com/garrytan/gbrain)，到多人連線網頁遊戲與個人助理應用程式。

## 在分層架構中搭配 Gemini 4 Neon 與 Carbon {#pairing-gemini-4-neon-and-carbon-in-a-tiered-architecture}

Garry 沒有要單一模型包辦一切，而是把路由機制建進 [garrytan/gstack](https://github.com/garrytan/gstack)，依風險為每項任務配對模型。

* **以 Gemini 4 Neon 建置**：Neon 處理大部分日常工程工作，包括冗長的跨檔案任務。每項變更都由不同家族的模型審查，沒有模型為自己的工作評分。
* **以 Gemini 4 Carbon 稽核**：在身分驗證、計費、儲存遷移或大規模重構等高風險變更之前，gstack 會執行盲測的唯讀稽核，將 Carbon 與另外兩個家族的模型配對。

> **資訊：盲測艦隊稽核發現**
> 
> 這樣的搭配很快就有了回報。在一次全艦隊盲測稽核中，Neon 與 Carbon 各自獨立抓到了同一個關鍵 bug：一個卡在無限迴圈的速率限制看門狗。Carbon 還找出了另外兩個其他模型漏掉的問題：評估小組票數加權失衡，以及關閉閒置虛擬機器的程序有 bug。

> ### 「**Gemini 4 Neon 是 A+++。**這是模型的新時代。
> 
> ### 我們把**全部 13 個工程協調者**都遷移到 Neon，**72 小時內**，它就跑著 **12 個儲存庫中超過 90% 的活躍工程工作**，並**交付數百個 PR**。當模型既能以這種速度建置，又能以人類水準的精確度驗證複雜工作，**自主軟體工廠就不再只是展示，而是現代團隊交付產品的方式。**」
> 
> — **Garry Tan**

## 以品味評分代理記憶 {#grading-agent-memory-with-taste}

一大驚喜是 Neon 與 Carbon 處理長期記憶的能力，以及它們出色的判斷力。

在 Garry 的[公開記憶基準測試](https://github.com/garrytan/gbrain-evals)中，Neon 在維持代理記憶即時更新上拿到 **240 分滿分**、零錯誤，並在 **98.3%** 的情況下標記出互相衝突的來源。在公開的長期記憶基準測試 LongMemEval 中，Neon 在盲測人工標記測試的一半拿下第一名（**κ = 0.952**），另一半則與 Carbon 並列第一（**κ = 0.828**）。重播完整對話紀錄時，Carbon 的評分與人工標記者一致的比例為 **93.5%**，Neon 為 **92.2%**。

這樣的準確度讓 Garry 的團隊能以不同家族的模型小組取代人工標記。在公開測試中，包含 Neon 與 Carbon 的小組，對**全部 312 個**被塞入假資訊到代理記憶的案例達成一致，96 次即時回想檢查中也一致了 **94 次**。Neon 現在是這些小組的主要評判者。

## 分享藍圖 {#sharing-the-blueprint}

Garry 已將路由機制開源在 [garrytan/gstack](https://github.com/garrytan/gstack)，評估套件則開源在 [garrytan/gbrain-evals](https://github.com/garrytan/gbrain-evals) 與 [garrytan/gstack-evals](https://github.com/garrytan/gstack-evals)，任何工程團隊都能查驗他的成果，或採用相同設定。

在 Google AI Studio 以 Gemini 4 建置 — 在 Playground 或透過 Gemini API，以 Gemini 4 Neon 與 Gemini 4 Carbon 從提示詞一路做到正式上線。 — [開啟 Google AI Studio](/prompts/new_chat?model=gemini-4-neon)
