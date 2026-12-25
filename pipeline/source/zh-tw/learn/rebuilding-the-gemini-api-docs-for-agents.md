# 為代理重建 Gemini API 文件


**探索 Gemini API 文件**

瀏覽即時參考文件、複製原始 Markdown，或連接你的程式設計代理。

[閱讀文件](/docs)


  

**代理文件與工具**

**[程式設計代理設定](/docs/coding-agents)**

連接 Docs MCP、技能與外掛程式


  

**[完整文件索引（llms.txt）](https://aistudio.google.com/llms.txt)**

每頁的輕量 Markdown 索引


  

**[選擇 Gemini 模型](/docs/choosing-a-model)**

挑選合適的 Gemini 4 模型


  

**[Gemini API CLI](/docs/cli)**

從終端機呼叫 Gemini 模型與媒體


想像一下，Gemini Neon 這類新模型上線那天。你打開程式設計代理試用它。也許你根本沒打開文件，你的代理就自行決定去找文件、前往正確的頁面，並寫好你的程式碼。或者你打開了文件，複製連結，把 URL 丟給你的代理。

不論哪一種，你的代理都和你一起在閱讀文件。今天，造訪我們文件的所有 HTTP 要求中，超過半數來自代理、CLI 與自動化工具，而非網頁瀏覽器。

我們檢視舊版 Gemini API 文件在 `ai.google.dev` 上線那天的情況時，裂縫顯而易見。和多數現有的文件網站一樣，那套架構是先為發佈網頁而建的。想提供其他格式，例如 Markdown，就得另外維護一條管線。每當出現新的格式或管道，我們就得在一個只懂 HTML 的系統上再接一條管線。當代理成為主要讀者，我們無法快速適應新格式，更新也要花很久才送達新的發佈管道。在一個標準變化極快的領域，我們需要一套能跟上腳步、讓我們搶先行動的架構。

同時，你仍得在 `ai.google.dev` 閱讀模型資訊，和 Google AI Studio 取得 API 金鑰或在 [Build](https://ai.studio/build) 中建立之間來回切換。把文件移進 AI Studio 解決了這個分裂，我們的團隊可以建構新的前端與發佈管線，但仍得想清楚內容本身應該放在哪裡，才能讓每個介面在上線當天保持同步。

大約在同一時間，Google Cloud 的文件平台團隊（他們建構了我們先前的平台）也在開發類似的無頭 CMS，於是我們攜手合作，一起把它建起來。我們在 [Google AI Studio](/docs) 內推出 Gemini API 文件，成為這套基礎架構上的第一個大型網站，如今同一平台也正在 Google 各處陸續上線。

## 針對代理閱讀文件的方式進行設計 {#designing-for-how-agents-read-docs}

從頭重建讓我們有機會，圍繞代理實際造訪你的網站時會做的事來設計。

### 一條管線供應所有介面 {#one-pipeline-for-every-surface}

代理瀏覽文件的方式和人類不同。在最近一週的流量中，AI 程式設計代理的頁面擷取中，近五分之二（39%）直接前往五個重量級參考頁面：定價（單獨就佔 23%）、模型、速率限制、更新日誌與淘汰項目。文件首頁、開始使用與快速入門等介紹頁面加起來不到 0.5%。這些參考頁面也是每次上線都會變動的頁面，因此讓每種格式保持同步非常重要。

不論你是在瀏覽互動式定價表，還是你的代理在任務中途擷取模型 ID，每個人都需要在同一時間得到相同的答案。我們需要一條管線，同時提供網頁應用程式與 Markdown，並在新增或編輯文件時，自動更新我們的內部知識 API，以及 `/llms.txt` 與 `/llms-full.txt`，讓代理能以任何適合的方式發現與閱讀內容。

為此，我們在 AI Studio 儲存庫中維持 docs-as-code 工作流程，並搭配無頭 CMS。我們以 Markdoc 撰寫，讓程式碼分頁與模型卡片等互動元件共用同一份定義，團隊需要任何元件時也能快速建立。每次提交都會在合併前檢查連結與路由，再把每個頁面編譯為結構化語法樹，連同其 Markdown 來源一起儲存。

從這裡開始，AI Studio 網頁應用程式只是其中一個用戶端。網站從語法樹渲染互動式 HTML，代理則從同一來源取得對應的 Markdown。例如，推出 Gemini Neon 時，一次發佈就同時更新了網站、每一個 Markdown URL、`/llms.txt`、`/llms-full.txt`，以及我們的內部知識 API。由於內容與網頁版面脫鉤，我們日後還能新增渲染器，例如結構化 JSON 或具型別的工具結構描述，而不必重寫任何頁面。

![圖表顯示從舊版 ai.google.dev 的轉變：過去各代理輸出管道各自獨立、逐漸失同步，現在改為單一無頭 CMS 來源，同時更新網站與代理格式，服務 Gemini Neon。](https://www.gstatic.com/cloud-cms/1ceaf0579bbb3353efc7d11facecd18c.gif)

### 自動提供 Markdown，必要時附上指引 {#automatic-markdown-with-signposts-just-in-case}

只有當你的代理真的收到 Markdown，Markdown 才有幫助。我們不想等代理在 URL 後面加上 `.md`，或送出 `text/markdown` 標頭，因為它們往往只是擷取一般連結，然後卡在臃腫的 HTML 裡。因此現在，當代理 CLI、`curl` 或程式碼程式庫要求標準文件 URL 時，我們的伺服器會自動回傳 Markdown，而瀏覽器與 `Googlebot` 仍可獲得完整的 HTML 體驗。

萬一代理落到 HTML 頁面，或想從單一連結找到其餘文件，我們也在每個層級標示替代方案：

* **每個 Markdown 頁面的頂端**：一段簡短的標頭會直接指引代理前往完整的文件索引（`/llms.txt`）、我們的 MCP 伺服器，以及程式設計代理設定指南。請親自到 [aistudio.google.com/docs/pricing.md](https://aistudio.google.com/docs/pricing) 看看。
* **每個 HTML 頁面內部**：文件 `<head>` 中的連結探索標籤與 HTTP 回應標頭，會指向該頁面的 `.md` 版本與 `/llms.txt`。

![並排 HTTP 回應圖表，比較 aistudio.google.com/docs/function-calling：瀏覽器與 Googlebot 收到附有 head 探索標籤的 text/html，代理 CLI、curl 與 Accept: text/markdown 要求則自動收到附有 AI Agent Context 區塊的 text/markdown，體積大約小 70%。](https://www.gstatic.com/cloud-cms/2eecaf1bc0809060e5595efde80b0c91.png)

我們在 `aistudio.google.com/docs` 上線後的第一個完整流量週，說明了自動提供 Markdown 為何重要。代理 CLI 的擷取中近 97%、`curl` 要求中三分之二，都是直接命中不含 `.md` 的一般瀏覽器 URL。整週下來，所有 HTTP 文件回應中有 57% 以 Markdown 或 `/llms.txt` 提供。省去 HTML 外殼後，平均回應大小減少了約 70%，token 數量也減少到三分之一以下。

### 超越原始頁面 {#beyond-raw-pages}

一旦你的代理知道要找哪一頁，Markdown 就能讓單一頁面讀得又快又準。實務上，代理仍會遇到兩個問題。第一，逐頁擷取完整頁面來找答案，會浪費上下文視窗空間。第二，即使有即時文件可用，模型有時仍會退回訓練資料裡較舊的 SDK 寫法。

為了解決這兩個問題，我們也在 [aistudio.google.com/docs](/docs) 的 **Agents** 分頁下提供了一組代理工具。你可以零設定開始，需要時再逐步加上工具：

* **連接 Gemini Docs MCP 伺服器**：透過 [Gemini Docs MCP 伺服器](/docs/coding-agents#mcp-setup)為你的代理提供即時搜尋與頁面讀取工具，讓它只擷取需要的內容，不會塞滿上下文視窗：

```bash
npx add-mcp "https://gemini-api-docs-mcp.dev"
```

* **安裝 Gemini Agent Skills**：我們 [gemini-skills 儲存庫](https://github.com/google-gemini/gemini-skills)中的開放原始碼技能，為你的代理提供具體指示，讓它能以 `google-genai` SDK 與 Interactions API 撰寫最新程式碼：

```bash
npx skills add google-gemini/gemini-skills --skill gemini-api-dev
```

* **安裝 Gemini API 外掛程式**：在 Antigravity 中，安裝 [Gemini API 外掛程式](https://github.com/google-gemini/gemini-skills)，一次整合 Docs MCP 伺服器與所有官方技能（SDK 技能也已預先安裝在 AI Studio Build 中；本機殼層與 CI 使用時，請另外安裝 [Gemini API CLI](/docs/cli)）：

```bash
agy plugin install https://github.com/google-gemini/gemini-skills
```

* **擷取任何標準文件 URL 或索引**：若要零設定存取，請把任何 Gemini API 文件連結貼給你的代理，即可自動取得 Markdown，或指引它前往 [llms.txt](https://aistudio.google.com/llms.txt)（所有頁面的索引）或 [llms-full.txt](https://aistudio.google.com/llms-full.txt)（單一檔案合集）。

## 為你自己的文件網站著想 {#what-to-consider-for-your-own-docs-site}

你不必明天就重建整個 CMS，也能讓文件更適合代理使用。我們這次重建的四個經驗，幾乎適用於任何文件網站：

1. **優先處理重量級參考頁面，而非教學**。代理很少閱讀入門指南。先讓定價、模型、限制、更新日誌與 API 參考文件結構化且易於擷取。
2. **從單一來源產生人類與代理兩種檢視**。抓取線上網站來建立獨立的代理檔案，每次發佈都會產生漂移。讓撰寫與網頁版面脫鉤，更新才能保持同步，也才能快速支援新格式。
3. **在標準 URL 上自動提供 Markdown**。不要等代理要求 `.md` 端點。預設對 CLI 與代理 user-agent 回傳 Markdown，並在 Markdown 回應頂端與 HTML head 標籤中標示你的 `.md` URL 與 `/llms.txt`。
4. **幫助代理搜尋，而不只是擷取**。把易讀的頁面 URL 搭配 `/llms.txt` 這類輕量索引，以及 MCP 伺服器這類目標明確的搜尋工具，讓代理不用耗費大量上下文 token 就能找到正確的細節。

模型權重永遠會落後於你的最新版本。在上線那天，決定使用者的代理能否真正用你的產品建構、還是卡在撰寫昨天的程式碼的關鍵，就是你的即時文件與周邊工具（從自動 Markdown，到 MCP 伺服器與技能）。分享知識不再只是發佈靜態頁面。從現在起，請開始把你的文件當作 API 來對待。


**給你的程式設計代理即時的 Gemini 上下文**

指引你的代理前往 aistudio.google.com/docs、連接 Gemini Docs MCP 伺服器，或安裝官方技能。

[開啟 Gemini API 文件](/docs)

