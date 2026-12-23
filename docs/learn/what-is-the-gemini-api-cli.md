# 什麼是 Gemini API CLI？（以及何時使用它）


**安裝 gemini-api**

一個零相依性的獨立二進位檔。為代理與開發者提供快速的媒體生成。

[GitHub 儲存庫](https://github.com/google-gemini/gemini-api-cli)


  

**相關資源**

**[Gemini API CLI 介紹](/learn/introducing-the-gemini-api-cli/)**

預覽版公告與功能


  

**[基準測試指令碼](https://gist.github.com/jackwotherspoon/b754c3f90d6c45fdc9eca68eef2d8b3b)**

GitHub Gist：在本機執行試驗


  

**[GitHub 上的 Gemini API CLI](https://github.com/google-gemini/gemini-api-cli)**

google-gemini/gemini-api-cli


  

**[Gemini API CLI 文件](/docs/cli/)**

安裝、指令與工作流程


  

**[供代理使用的 Gemini API 技能](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-cli)**

GitHub 上的 gemini-api-cli 技能


  

**[Google GenAI SDK](/docs/libraries/)**

Python、TypeScript、Go、Java 與 C#


## 什麼是 Gemini API CLI？ {#what-is-the-gemini-api-cli}

為什麼還需要另一個 CLI？簡言之：為了讓媒體生成對程式設計代理來說既快速又節省 token。

[Gemini API CLI（`gemini-api`）](/docs/cli/)最近以 beta 版形式推出。本文將說明這個新的 CLI 是什麼、它的設計用途，以及更重要的一點——它不是什麼：**它不是另一個程式設計代理**。

雖然名稱中有「CLI」可能會讓人這樣想，但它實際上是 Gemini API 的包裝，讓人類與代理能更有效率地運用 Gemini 執行特定任務。

它的定位是交給你選擇的代理（Antigravity、Codex、Hermes、Claude Code 等）使用的工具，用來生成圖片、影片、音訊等，而不是取代該代理。

* 📹 **想在 Codex 中生成影片？** → 安裝 Gemini API CLI，現在你就有了 Gemini Omni。
* 🖼️ **想在 Hermes 中建立圖片？** → 安裝 Gemini API CLI，現在你就有了 Nano Banana 🍌。

在一個無相依性的二進位檔中，取得 Gemini API 能做的一切。

## 有什麼不同？ {#how-is-this-different}

難道我以前不能直接請代理*「用 Gemini 的 Nano Banana 建立一張狗的圖片」*嗎？

可以，但如果你在 Claude Code 中這樣做，它大概會做這些事：

**上網搜尋 → 閱讀文件 → 撰寫 Python 指令碼 → 執行程式碼 → 得到一張圖片 🖼️**

上述每一步都會消耗計入配額的 token，也會花費時間。這還是最好的情況——它可能不會搜尋文件，也不知道 Nano Banana 3 已經發布，結果用了過時的模型字串，或需要除錯錯誤。（[`gemini-api-dev`](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-dev) 技能可以用來避免這種情況）。

新的 CLI 是為代理工作流程而打造的，代理本來就很擅長使用 CLI。只要安裝 Gemini API CLI，並在 `AGENTS.md` 中加上一句簡單的 *「Use the gemini-api CLI for all media generation (images, video, audio)」*，流程就變成：

**代理使用 CLI 執行**

```bash
# Step 1: Discover top-level commands locally (0 network calls, compact help)
gemini-api --help || which gemini-api

# Step 2: Inspect flags for `image`
gemini-api image --help

# Step 3: Generate image directly to disk
gemini-api image "a cute dog" --output-mime-type image/jpeg --out dog.jpg
```

## 實際測試 {#putting-it-to-the-test}

這既節省時間也節省 token。Gemini API CLI 還會為最新模型設定合理的預設值，同時提供旗標讓你完全掌控。

為了測試對 token 與延遲的實際影響，我使用 [Gemini Managed Agents](/docs/custom-agents/) 快速建立了一個基準測試。

*注意：同樣的測試可以在任何代理中進行。我選擇受管理代理，是因為它們能快速又輕鬆地在各自獨立的環境中啟動 Antigravity harness。*

我使用了兩個版本的基礎代理，當時預設模型皆為 `gemini-3.8-flash`：

* **代理 1（Gemini API CLI）**：在環境中預先安裝 Gemini API CLI，並在 `AGENTS.md` 中加上一行：*「Use the gemini-api CLI for all media generation (images, video, audio)」*。
* **代理 2（技能＋Python SDK）**：加入 [`gemini-api-dev`](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-dev) 技能，讓代理在撰寫 Python 指令碼時擁有最新的文件與模型字串。

我讓每個代理在全新的沙箱中，用相同的提示詞各執行 10 次：*「Generate me an image of a dog and save it to dog.jpg」*。

兩個代理在每次執行中都選了 Nano Banana 2.1，讓底層的圖片生成呼叫保持一致。（如果我沒有提供技能，情況可能就不一樣了）。

在全部 10 次執行中，Gemini API CLI 每次都勝出，平均使用的 token **減少 85.8%**（50.5k 對 355.9k），速度**提升近 2 倍**（64.9 秒對 126.1 秒）：

![受管理代理執行的總 token 數（CLI 對 SDK）](https://www.gstatic.com/cloud-cms/7a6c1946d7375cc84b12ded37e7dab40.png)![受管理代理執行的花費時間（CLI 對 SDK）](https://www.gstatic.com/cloud-cms/88eee36a70d13efaa759a395d921a935.png)

### Token 與延遲明細 {#token-and-latency-breakdown}

代理使用 CLI 時，不必閱讀技能檔案、透過網路擷取文件、安裝 pillow 等相依性，也不必在每次執行時撰寫一次性的 Python 指令碼；它只需在本機查看 `gemini-api --help`，接著用一個指令生成 `dog.jpg`。

*注意：如果你用不同的代理 harness 執行同樣的測試，兩者之間的差距可能略有不同。由於沙箱中沒有安裝 pillow 等相依性，代理必須先去安裝，而你本機代理的環境可能已經安裝了。*

以下是 20 次試驗中生成的所有 20 隻狗，讓你可以看到輸出品質相同（看來 Nano Banana 真的很喜歡黃金獵犬）：

![20 次試驗中生成的所有 20 隻狗](https://www.gstatic.com/cloud-cms/b012f6251144265d80d027ff7b0f281b.png)

!!! info " "

      這裡有執行基準測試的完整指令碼，歡迎你親自試試。

      [在 GitHub Gist 上查看基準測試指令碼。](https://gist.github.com/jackwotherspoon/b754c3f90d6c45fdc9eca68eef2d8b3b)


## 何時使用 SDK、何時使用 CLI？ {#when-to-use-the-sdk-versus-the-cli}

何時使用 [Google GenAI SDK](/docs/libraries/)、何時使用 [Gemini API CLI](/docs/cli/)，取決於手邊的任務。如果你正在 Gemini API 之上建構軟體、把 Gemini 整合進你的產品或應用程式，請使用 SDK。如果你只是想讓代理為影片快速生成一段配樂，或為部落格文章建立一張主視覺圖片，請使用 CLI。

Gemini API CLI 的使用情境：

* 🎮 - *「為我遊戲中的 Boss 戰加入一段配樂」*
* 📊 - *「為本週的電子報建立一張封面圖片」*
* 📹 - *「為登陸頁面製作一段 10 秒主視覺影片」*

希望這能幫助你理解 Gemini API CLI 帶來的價值。它的目的是透過更有效率地運用 Gemini 提供的所有模型與多模態優勢，來強化你的代理工作流程。

我們非常歡迎任何回饋，因為我們目前仍處於 beta 階段。試試 [Gemini API CLI](https://github.com/google-gemini/gemini-api-cli)，並告訴我們你的想法。我們期待持續改進它，讓它對使用者更有用。

## 常見問題 {#faq}


  

??? note "**Gemini API CLI 與 Antigravity 等程式設計代理或 harness 有何不同？**"


      Gemini API CLI 是一個專注的工具，不是代理 harness 或自主程式設計系統。就像開發者使用 GitHub CLI（gh）從 shell 與 GitHub 互動一樣，代理使用 gemini-api 呼叫 Gemini 的多模態能力（例如 Nano Banana、Gemini Omni 或音訊轉錄），而不取代代理自身的推理與規劃迴圈。


  

??? note "**為什麼提供 CLI，而不是另一個 MCP 伺服器或 Python 程式庫？**"


      每個程式設計代理都原生理解如何呼叫 shell 指令、查看 --help 旗標，並處理標準結束代碼。獨立二進位檔讓你不需執行常駐的背景伺服器程序、撰寫自訂 MCP 結構描述，或在代理的容器內管理套件管理員相依性。


  

??? note "**CLI 支援結構化 JSON 輸出，供自動化代理流程使用嗎？**"


      支援。CLI 在各指令中提供 `--output-format json` 旗標，讓代理與 shell 指令碼能直接解析確定性的 JSON 酬載，不需從供人閱讀的文字表格中擷取資訊。


  

??? note "**CLI 的驗證與計費如何運作？**"


      CLI 使用你標準的 GEMINI_API_KEY 環境變數進行驗證。計費透過標準的 Gemini API 定價處理，包括 Gemini API Free 方案與隨用隨付的 token。它不會扣抵 Google Workspace 或 Google One 消費者訂閱方案，這些方案適用於網頁介面。


  

??? note "**我可以為輕量與繁重任務選擇特定模型嗎？**"


      可以。CLI 會為最新的穩定多模態模型設定合理的預設值（例如圖片使用 Nano Banana 3、影片使用 Gemini Omni 1.2 Flash），但指令也提供明確的 --model 旗標，讓你或你的代理能指定 Gemini 3.5 Flash-Lite 處理快速低成本任務，或指定 Gemini Carbon 處理複雜推理。


**用 Gemini 強化你的程式設計代理**

為你的代理配備 Gemini API CLI，幾秒內即可生成高品質的圖片、影片與音訊。

[取得 Gemini API CLI](https://github.com/google-gemini/gemini-api-cli)
