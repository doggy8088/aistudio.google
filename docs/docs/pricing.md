# Gemini Developer API 定價

先以寬裕的額度免費開始建構，再透過預付與隨用隨付的定價擴展規模，支援您可投入生產環境的應用程式。若要比較各模型的推理深度、速度與成本取捨，請參閱[選擇模型](/docs/choosing-a-model/)。


  

**免費**

適合剛開始使用 Gemini API 的開發人員與小型專案。

  

---


  
  *  僅能有限存取部分模型
  *  免費的輸入與輸出 tokens
  *  可使用 Google AI Studio
  *  內容會用於改善我們的產品[*](/docs/terms/)

  

  
  [免費開始使用](https://aistudio.google.com)


  

**付費**

適合需要更高用量與進階功能的生產應用程式。

  

---


  
  *  生產部署享有更高的速率限制
  *  可使用上下文快取
  *  Batch API（成本降低 50%）
  *  可使用 Google 最先進的模型
  *  內容**不**會用於改善我們的產品[*](/docs/terms/)

  

  
  [升級至付費版](https://aistudio.google.com/api-keys)


  

**企業版**

適合企業部署，由 [Gemini Enterprise Agent Platform](https://cloud.google.com/gemini-enterprise-agent-platform) 驅動。

  

---


  
  *  包含付費版的所有功能，並可額外選用：
  *  專屬支援管道
  *  進階安全性與法規遵循
  *  預配輸送量
  *  依用量提供量價折扣
  *  ML ops、model garden 等更多功能

  

  
  [聯絡銷售團隊](https://cloud.google.com/contact)


!!! warning " "

      自 2027 年 1 月 12 日起，所有 Gemini 4 模型的快取寫入費用為你的服務層級基本輸入費率的 1.25 倍。作為交換，提示詞快取將變得更可預測：95% 讀取折扣（0.05 倍）享有預設至少 5 分鐘的 TTL。你可以事先選擇退出快取寫入。請參閱[即將推出的 Gemini 4 快取與定價變更](/docs/caching/#gemini-4-caching-pricing-changes)。


## Gemini Carbon {#gemini-4-carbon}


  
  *[`gemini-4-carbon`](/docs/models/gemini-4-carbon/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-4-carbon)

  


---


我們能力最強的推理模型，專為複雜的軟體工程、深奧的數學與科學問題求解、高事實準確度、自主多步驟代理，以及最長達 100 萬 tokens 的長解碼生成而打造。


!!! note " "

      Gemini Carbon 不提供免費級。模型處理的每一個 token 都會計算並收費，包括思考 token，以及使用接地時的內部工具系統指令與函式宣告。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $4.00 |
    | 輸出價格（含思考 token） | 不提供 | $20.00 |
    | 上下文快取價格 | 不提供 | $0.20 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $2.00 |
    | 輸出價格（含思考 token） | 不提供 | $10.00 |
    | 上下文快取價格 | 不提供 | $0.10 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $2.00 |
    | 輸出價格（含思考 token） | 不提供 | $10.00 |
    | 上下文快取價格 | 不提供 | $0.10 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $7.20 |
    | 輸出價格（含思考 token） | 不提供 | $36.00 |
    | 上下文快取價格 | 不提供 | $0.36 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

=== "貢獻者"


    !!! note " "

          Gemini API Contributor Tier 僅限受邀者，可享標準 token 費率 5 折。作為交換，Google 可能會使用您在參與模型上的提示詞與回應來改善我們的產品。速度與可靠性與 [Standard Tier 推論](/docs/optimization/) 相同。符合資格的使用者將收到電子郵件邀請，並在 Google AI Studio 中看到橫幅。


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元）* |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $2.00 |
    | 輸出價格（含思考 token） | 不提供 | $10.00 |
    | 上下文快取價格 | 不提供 | $0.10 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | 不提供 | [是](/docs/logs-policy/#contributor-tier) |


      * 折扣與模型供應情況可能變更。


## Gemini Neon {#gemini-4-neon}


  
  *[`gemini-4-neon`](/docs/models/gemini-4-neon/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-4-neon)

  


---


帶來前沿級智慧，端到端任務完成速度快，適用於複雜的軟體工程、知識工作與科學工作流程，並具備統一的 100 萬 tokens 上下文視窗與最高可達 100 萬 tokens 的長解碼生成。


!!! note " "

      Gemini Neon 不提供免費級。模型處理的每一個 token 都會計算並收費，包括思考 token，以及使用接地時的內部工具系統指令與函式宣告。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $3.00 |
    | 輸出價格（含思考 token） | 不提供 | $15.00 |
    | 上下文快取價格 | 不提供 | $0.15 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.50 |
    | 輸出價格（含思考 token） | 不提供 | $7.50 |
    | 上下文快取價格 | 不提供 | $0.075 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.50 |
    | 輸出價格（含思考 token） | 不提供 | $7.50 |
    | 上下文快取價格 | 不提供 | $0.075 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $5.40 |
    | 輸出價格（含思考 token） | 不提供 | $27.00 |
    | 上下文快取價格 | 不提供 | $0.27 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

=== "貢獻者"


    !!! note " "

          Gemini API Contributor Tier 僅限受邀者，可享標準 token 費率 5 折。作為交換，Google 可能會使用您在參與模型上的提示詞與回應來改善我們的產品。速度與可靠性與 [Standard Tier 推論](/docs/optimization/) 相同。符合資格的使用者將收到電子郵件邀請，並在 Google AI Studio 中看到橫幅。


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元）* |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.50 |
    | 輸出價格（含思考 token） | 不提供 | $7.50 |
    | 上下文快取價格 | 不提供 | $0.075 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | 不提供 | [是](/docs/logs-policy/#contributor-tier) |


      * 折扣與模型供應情況可能變更。


## Gemini Helium {#gemini-helium}


  
  *[`gemini-helium`](/docs/models/gemini-helium/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-helium)

  


---


以同級最佳的智慧，兼具速度與效率，適用於大量工作負載、平行子代理與複雜的日常任務，具備統一的 100 萬 tokens 上下文視窗、五種可設定的思考等級，並預設自動處理影片。


!!! note " "

      模型處理的每一個 token 都會計算並收費，包括思考 token，以及使用接地時的內部工具系統指令與函式宣告。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.50 |
    | 輸出價格（含思考 token） | 免費 | $7.50 |
    | 上下文快取價格 | 免費 | $0.075 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.75 |
    | 輸出價格（含思考 token） | 不提供 | $3.75 |
    | 上下文快取價格 | 不提供 | $0.0375 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.75 |
    | 輸出價格（含思考 token） | 不提供 | $3.75 |
    | 上下文快取價格 | 不提供 | $0.0375 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $2.70 |
    | 輸出價格（含思考 token） | 免費 | $13.50 |
    | 上下文快取價格 | 免費 | $0.135 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。


## Gemini Hydrogen {#gemini-4-hydrogen}


  
  *[`gemini-4-hydrogen`](/docs/models/gemini-4-hydrogen/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-4-hydrogen)

  


---


將尖端智慧帶給所有人，為日常程式設計與代理工作流程提供速度與效率，具備統一的 100 萬 tokens 上下文視窗，以及最長達 100 萬 tokens 的長解碼生成。


!!! note " "

      模型處理的每一個 token 都會計算並收費，包括思考 token，以及使用接地時的內部工具系統指令與函式宣告。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.50 |
    | 輸出價格（含思考 token） | 免費 | $7.50 |
    | 上下文快取價格 | 免費 | $0.075 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.75 |
    | 輸出價格（含思考 token） | 不提供 | $3.75 |
    | 上下文快取價格 | 不提供 | $0.0375 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.75 |
    | 輸出價格（含思考 token） | 不提供 | $3.75 |
    | 上下文快取價格 | 不提供 | $0.0375 僅支援隱含快取（不支援明確快取）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $2.70 |
    | 輸出價格（含思考 token） | 免費 | $13.50 |
    | 上下文快取價格 | 免費 | $0.135 僅支援隱含快取（不支援明確快取）。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。


## Gemini Live 1 {#gemini-live-1}


  
  *[`gemini-live-1`](/docs/models/gemini-live-1/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-live-1)

  



---

生產環境的即時對話音訊與影片模型，支援超過 70 種語言與 2,000 多種預設語音，同時在 Live Interactions API（WebRTC 與 WebSocket）與 `BidiGenerateContent` 上提供服務。免費級與付費級皆可使用。


| 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
| --- | --- | --- |
| 輸入價格 | 免費 | $0.75（文字） $3.00 或 $0.005/分鐘（音訊） $1.00 或約 $0.015/分鐘（1 FPS 的圖片/影片） |
| 輸出價格（含思考 token） | 免費 | $4.50（文字） $12.00 或 $0.018/分鐘（音訊） |
| 上下文快取價格 | 免費 | $0.0375（文字） $0.15（音訊） $0.05（圖片/影片）僅支援隱含快取（95% 折扣；不支援明確快取）。 |
| 使用 Google 搜尋接地* | 支援 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## Gemini Live Duplex 1 {#gemini-live-duplex-1}


  
  *[`gemini-live-duplex-1`](/docs/models/gemini-live-duplex-1/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-live-duplex-1)

  



---

全雙工音訊與視覺同儕模型，透過 Live Interactions API（WebRTC 與 WebSocket）在 `v1beta` 上發佈。免費級與付費級皆可使用。


| 功能 | 免費級 | 付費級（美元） |
| --- | --- | --- |
| 工作階段時間：音訊 | 免費 | 每分鐘 $0.09，按秒計費* |
| 工作階段時間：音訊＋影片（1 FPS） | 免費 | 每分鐘 $0.105，按秒計費（音訊 $0.09＋影片 $0.015）* |
| 工作階段時間：待命 | 不提供 | 每分鐘 $0.02（請參閱[待命計費](/docs/models/gemini-live-duplex-1/#standby-billing)） |
| 思考輸入（文字） | 免費 | 每 100 萬 tokens $1.50 |
| 思考輸出（含思考內容與函式呼叫） | 免費 | 每 100 萬 tokens $7.50 |
| 上下文快取（思考輸入） | 免費 | 每 100 萬 tokens $0.075（僅支援隱含快取，95% 折扣） |
| 使用 Google 搜尋接地** | 支援 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* `gemini-live-duplex-1`（在 `v1beta` 上發佈）於免費級與付費級皆可使用，不適合全天候常開的應用程式。並行工作階段上限請參閱[速率限制](/docs/rate-limits/#gemini-live-duplex-1)。

\*\* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

### 計費方式 {#duplex-billing}

`gemini-live-duplex-1` 依兩個計量項目計費：即時對話的**工作階段時間**，以及背景推理與工具呼叫的**思考 tokens**。

*   **工作階段時間：**自工作階段連線起至中斷為止，按秒付費（無條件捨去至整秒）。涵蓋模型聽到、看到與說出的所有內容，包括工作階段開啟期間的沉默。每一秒若有啟用的 1 FPS 影片畫格，則改按音訊＋影片費率計費，而非音訊費率。
*   **思考 tokens：**模型在背景推理或呼叫工具時，該推理以文字輸入、快取輸入與輸出 tokens 計費（含思考內容與函式呼叫）。模型已在工作階段中處理的音訊與影片不會再以 token 重複計費。
*   **使用 Google 搜尋接地：**依上述費率按搜尋查詢計費。

| 情況 | 您支付的費用 |
| --- | --- |
| 已連線，正在交談或沉默 | 音訊（或音訊＋影片）費率，按秒計費 |
| 已結束（`interaction.complete`）或已分離（`interaction.disconnect`） | $0 |
| WebRTC 工作階段結束且無對話 | 最低 15 秒，每個 `interaction.id` 收取一次 |
| WebSocket 工作階段 | 實際整秒數（無最低秒數） |
| 設定失敗（容量、驗證或無效要求） | $0 |

**範例：**10 分鐘的純音訊通話，工作階段時間費用為 $0.90，另加所使用的思考 tokens。

**追蹤用量：**伺服器會在 `interaction.status_update`（約每 15 秒）以及最終的 `interaction.completed` 或 `interaction.cancelled` 事件上，回報累計的 `total_audio_seconds`、`total_audio_video_seconds` 與思考 token 數量。

### 待命計費 {#standby-billing}

待命會以較低的費率（每分鐘 $0.02）為閒置的工作階段計費。若要選擇啟用，請設定 `generation_config.audio_config.standby_config.idle_timeout_seconds`（5 至 60 秒）。對話安靜達該時長後，工作階段會進入待命並發出 `media.standby`。當使用者開口或您的應用程式傳送輸入時，它會自動喚醒並發出 `media.active`。待命已可供 WebRTC 工作階段使用，WebSocket 支援將隨後推出。

若未啟用待命，即使沒有人說話，開啟的工作階段仍按完整工作階段費率計費。若要控制成本，請在對話結束或使用者離開時呼叫 `interaction.complete`（`session.complete()`）（閒置或已分離的 `gemini-live-duplex-1` 工作階段也會在 60 秒的 `session_idle_timeout` 後自動終止）。

## Gemini 4 Live {#gemini-4-live}


  

  *[`gemini-4-live`](/docs/models/gemini-4-live/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-4-live)

  



---


即時多模態音訊模型，具備快速的預設回應、可選的可設定思考層級、超過 2,000 種預設語音，以及主動式影片。


| 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
| --- | --- | --- |
| 輸入價格 | 免費 | $0.75（文字） $3.00 或 $0.005/分鐘 （音訊） $1.00 或 $0.002/分鐘 （圖片/影片） |
| 輸出價格（含思考 token） | 免費 | $4.50（文字） $12.00 或 $0.018/分鐘 （音訊） |
| 使用 Google 搜尋接地* | 支援 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## Gemini 4 Live Translate {#gemini-4-live-translate}


  

  *[`gemini-4-live-translate`](/docs/models/gemini-4-live-translate/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-4-live-translate)

  



---


支援超過 70 種語言的即時語音對語音翻譯，啟動更快，具備即時語音複製與超過 2,000 種預設語音。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $3.50 或 $0.0053/分鐘*（音訊） |
    | 輸出價格 | 免費 | $21.00 或 $0.0315/分鐘*（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 計費依據為輸入與輸出音訊 token 的總消耗量，以每秒音訊 25 個 tokens 的費率計算，相當於每分鐘約 $0.0368 的有效價格。

## Gemini Transcribe 1 {#gemini-transcribe-1}


  
  *[`gemini-transcribe-1`](/docs/models/gemini-transcribe-1/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-transcribe-1)

  


---


適用於最長 8 小時預錄音訊的語音轉文字模型，具備單字級時間戳記、8 位說話者分離、1,000 個自訂詞彙，以及支援多達 93 種語言的 Smart 轉錄。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.25 或 $0.0019/分鐘*（音訊） |
    | 輸出價格 | 免費 | $7.50 或 $0.0013/分鐘*（文字） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 估計價格以輸入每秒 25 個音訊 token、輸出每分鐘 175 個文字 token 計算，Gemini Transcribe 1 的有效混合費率約為每分鐘 $0.0032（每小時 $0.19）。

## Gemini Transcribe Live 1 {#gemini-transcribe-live-1}


  
  *[`gemini-transcribe-live-1`](/docs/models/gemini-transcribe-live-1/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-transcribe-live-1)

  


---


Live API 上的低延遲串流語音轉文字模型，支援 8 kHz 與 16 kHz PCM 音訊、1,000 個自訂詞彙，以及支援 88 種語言的 Smart 轉錄。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $2.50 或 $0.0038/分鐘*（音訊） |
    | 輸出價格 | 免費 | $15.00 或 $0.0026/分鐘*（文字） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 估計價格以輸入每秒 25 個音訊 token、輸出每分鐘 175 個文字 token 計算，Gemini Transcribe Live 1 的有效混合費率約為每分鐘 $0.0064（每小時 $0.38）。

## Gemini 3.8 Flash {#gemini-3.8-flash}


  
  *[`gemini-3.8-flash`](/docs/models/gemini-3.8-flash/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.8-flash)

  


---


我們最具智慧的 Flash 模型，專為長時間軟體工程、自主代理與複雜的企業工作流程打造。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.75 至 2026 年 12 月 31 日止。$1.50 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 免費 | $3.75 至 2026 年 12 月 31 日止。$7.50 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 免費 | $0.075 至 2026 年 12 月 31 日止。$0.15 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供** | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供** | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.375 至 2026 年 12 月 31 日止。$0.75 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 不提供 | $1.875 至 2026 年 12 月 31 日止。$3.75 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 不提供 | $0.0375 至 2026 年 12 月 31 日止。$0.075 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.375 至 2026 年 12 月 31 日止。$0.75 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 不提供 | $1.875 至 2026 年 12 月 31 日止。$3.75 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 不提供 | $0.0375 至 2026 年 12 月 31 日止。$0.075 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.35 至 2026 年 12 月 31 日止。$2.70 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 免費 | $6.75 至 2026 年 12 月 31 日止。$13.50 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 免費 | $0.135 至 2026 年 12 月 31 日止。$0.27 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

\*\* 可在 Google AI Studio 中測試。

## Gemini 3.6 Flash {#gemini-3.6-flash}


  
  *[`gemini-3.6-flash`](/docs/models/gemini-3.6-flash/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.6-flash)

  


---


我們的上一代 Flash 模型，在一般代理與日常任務中兼顧速度與多模態能力。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.75 至 2026 年 12 月 31 日止。$1.50 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 免費 | $3.75 至 2026 年 12 月 31 日止。$7.50 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 免費 | $0.075 至 2026 年 12 月 31 日止。$0.15 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.375 至 2026 年 12 月 31 日止。$0.75 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 不提供 | $1.875 至 2026 年 12 月 31 日止。$3.75 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 不提供 | $0.0375 至 2026 年 12 月 31 日止。$0.075 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.375 至 2026 年 12 月 31 日止。$0.75 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 不提供 | $1.875 至 2026 年 12 月 31 日止。$3.75 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 不提供 | $0.0375 至 2026 年 12 月 31 日止。$0.075 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.35 至 2026 年 12 月 31 日止。$2.70 自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 免費 | $6.75 至 2026 年 12 月 31 日止。$13.50 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 免費 | $0.135 至 2026 年 12 月 31 日止。$0.27 自 2027 年 1 月 1 日起。$0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。$1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

\*\* 可在 Google AI Studio 中測試。

## Gemini 3.5 Transcribe {#gemini-3.5-transcribe}


  
  *[`gemini-3.5-transcribe`](/docs/models/gemini-3.5-transcribe/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com?model=gemini-3.5-transcribe)

  


---


上一代語音轉文字模型。我們建議升級至 [Gemini Transcribe 1](/docs/pricing/#gemini-transcribe-1)。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $2.00 或 $0.003/分鐘* （音訊） |
    | 輸出價格（含思考 token） | 免費 | $12.00 或 $0.002/分鐘* （文字） |
    | 使用 Google 搜尋接地 | 不支援 |  |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 估計價格以輸入每秒 25 個音訊 token、輸出每分鐘 175 個文字 token 計算，Transcribe 的有效混合費率約為每分鐘 $0.005。

## Gemini 3.5 Transcribe Live {#gemini-3.5-transcribe-live}


  
  *[`gemini-3.5-transcribe-live`](/docs/models/gemini-3.5-transcribe/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com?model=gemini-3.5-transcribe-live)

  


---


上一代串流語音轉文字模型。我們建議升級至 [Gemini Transcribe Live 1](/docs/pricing/#gemini-transcribe-live-1)。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $3.50 或 $0.005/分鐘* （音訊） |
    | 輸出價格（含思考 token） | 免費 | $21.00 或 $0.004/分鐘* （文字） |
    | 使用 Google 搜尋接地 | 不支援 |  |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 估計價格以輸入每秒 25 個音訊 token、輸出每分鐘 175 個文字 token 計算，Live Transcribe 的有效混合費率約為每分鐘 $0.009。

## Gemini 3.5 Flash-Lite {#gemini-3.5-flash-lite}


  
  *[`gemini-3.5-flash-lite`](/docs/models/gemini-3.5-flash-lite/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.5-flash-lite)

  


---


具成本效益的模型，針對大量代理任務、翻譯與簡單資料處理最佳化。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.30（文字 / 圖片 / 影片 / 音訊） |
    | 輸出價格（含思考 token） | 免費 | $2.50 |
    | 上下文快取價格 | 不提供 | $0.03 $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

      \*\* 可在 Google AI Studio 中測試。

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.15（文字 / 圖片 / 影片 / 音訊） |
    | 輸出價格（含思考 token） | 免費 | $1.25 |
    | 上下文快取價格 | 不提供 | $0.015 $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

      \*\* 可在 Google AI Studio 中測試。

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.15（文字 / 圖片 / 影片 / 音訊） |
    | 輸出價格（含思考 token） | 不提供 | $1.25 |
    | 上下文快取價格 | 不提供 | $0.02 $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

      \*\* 可在 Google AI Studio 中測試。

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.54（文字 / 圖片 / 影片 / 音訊） |
    | 輸出價格（含思考 token） | 免費 | $4.50 |
    | 上下文快取價格 | 不提供 | $0.05 $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

      \*\* 可在 Google AI Studio 中測試。


## Genie 4 {#genie-4}


  
  *[`genie-4`](/docs/models/genie-4/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/live?model=genie-4)

  


---


我們的即時互動世界生成模型，串流可操控的 24 fps 16:9 影片，並同步 48 kHz 立體聲音訊，於
[Interactions API](/docs/genie/) 上提供，適用於 Gemini API 付費級。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.50（文字 / 參考圖片） |
    | 輸出價格 | 不提供 | $9.00（文字） $17.50（影片，含音訊）* |
    | 上下文快取價格 | 不提供 | 不提供 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


* 計費以實際產生的影片輸出 token 為準，每影格 `240` tokens（`24 fps` 下每秒 `5,760` tokens），`48 kHz`
立體聲音訊已包含在影片 token 費率中。在 Standard 定價（每 100 萬個影片輸出 tokens `$17.50`）下，相當於每秒約
`$0.10` 的有效價格（每分鐘 `~$6.05`）。請務必呼叫 `complete()` 結束進行中的工作階段並停止計費。Genie 4
不支援免費級、Batch API、Flex 推論或優先推論。

## Gemini Omni 1.2 Flash {#gemini-omni-1.2-flash}


  
  *[`gemini-omni-1.2-flash`](/docs/models/gemini-omni-flash/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-omni-1.2-flash)

  


---


我們的次世代影片生成與編輯模型，支援最長 15 秒的影片生成與編輯並內建原生音訊，現已於 Gemini API 付費級正式提供給開發人員。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.50（文字 / 圖片 / 影片） |
    | 輸出價格（含思考 token） | 不提供 | $9.00（文字） $12.00（影片）* |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 計費以輸出 token 總消耗量為準，以每秒 720p 影片 5,792 tokens 計算。在 Standard 定價（每 100 萬 tokens $12.00）下，相當於每秒約 $0.07 的有效價格（10 秒片段約 $0.70，15 秒片段約 $1.04；360p 以 1,931tokens/秒計為 $0.023/秒；1080p 經升頻以 8,688tokens/秒計為 $0.104/秒；4K 經升頻以 17,376tokens/秒計為 $0.209/秒）。

## Gemini 3.8 Live、Gemini 3.8 Live Extended Thinking 與 Gemini 3.1 Flash Live Preview {#gemini-3.8-live}


  

  
  *[`gemini-3.8-live`](/docs/models/gemini-3.8-live/),
    [`gemini-3.8-live-extended-thinking`](/docs/models/gemini-3.8-live-extended-thinking/),
    [`gemini-3.1-flash-live-preview`](/docs/models/gemini-3.1-flash-live-preview/)*

  

  

  
   [在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-3.8-live)

  

  


---


我們的低延遲音訊對音訊模型，針對即時對話最佳化，具備聲學細節偵測、數值精確度與多模態感知。


| 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
| --- | --- | --- |
| 輸入價格 | 免費 | $0.75（文字） $3.00 或 $0.005/分鐘 （音訊） $1.00 或 $0.002/分鐘 （圖片/影片） |
| 輸出價格（含思考 token） | 免費 | $4.50（文字） $12.00 或 $0.018/分鐘 （音訊） |
| 使用 Google 搜尋接地* | 支援 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## Gemini 3.5 Live Translate {#gemini-3.5-live-translate-preview}


  
  *[`gemini-3.5-live-translate-preview`](/docs/models/gemini-3.5-live-translate-preview/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/live?model=gemini-3.5-live-translate-preview)

  


---


我們的低延遲即時語音對語音翻譯模型，支援 70 多種語言。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $3.50 或 $0.0053/分鐘* （音訊） |
    | 輸出價格（含思考 token） | 免費 | $21.00 或 $0.0315/分鐘* （音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 計費以輸入與輸出音訊 token 的總消耗量為準，以每秒音訊 25 tokens 計算，相當於每分鐘約 $0.0368 的有效價格。

## Gemini 3.1 Flash-Lite {#gemini-3.1-flash-lite}


  
  *[`gemini-3.1-flash-lite`](/docs/models/gemini-3.1-flash-lite/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-flash-lite)

  


---


具成本效益的模型，針對大量代理任務、翻譯與簡單資料處理最佳化。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.25（文字 / 圖片 / 影片） $0.50（音訊） |
    | 輸出價格（含思考 token） | 免費 | $1.50 |
    | 上下文快取價格 | 不提供 | $0.025（文字 / 圖片 / 影片） $0.05（音訊） $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.125（文字 / 圖片 / 影片） $0.25（音訊） |
    | 輸出價格（含思考 token） | 免費 | $0.75 |
    | 上下文快取價格 | 不提供 | $0.0125（文字 / 圖片 / 影片） $0.025（音訊） $0.50 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.125（文字 / 圖片 / 影片） $0.25（音訊） |
    | 輸出價格（含思考 token） | 免費 | $0.75 |
    | 上下文快取價格 | 不提供 | $0.0125（文字 / 圖片 / 影片） $0.025（音訊） $0.50 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.45（文字 / 圖片 / 影片） $0.90（音訊） |
    | 輸出價格（含思考 token） | 免費 | $2.70 |
    | 上下文快取價格 | 不提供 | $0.045（文字 / 圖片 / 影片） $0.09（音訊） $1.80 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

\*\* 可在 Google AI Studio 中測試。

## Gemini 3.1 Pro Preview {#gemini-3.1-pro-preview}


  
  *[`gemini-3.1-pro-preview`](/docs/models/gemini-3.1-pro-preview/) 與
    [`gemini-3.1-pro-preview-customtools`](/docs/models/gemini-3.1-pro-preview/#gemini-31-pro-preview-customtools)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-pro-preview)

  


---


我們的第 3 代 Pro 模型，專為多模態理解、代理能力與 vibe-coding 打造。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $2.00, 提示詞 <= 200k token $4.00, 提示詞 > 200k token |
    | 輸出價格（含思考 token） | 不提供 | $12.00, 提示詞 <= 200k token $18.00, 提示詞 > 200k |
    | 上下文快取價格 | 不提供 | $0.20, 提示詞 <= 200k token $0.40, 提示詞 > 200k $4.50 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

      \*\* 可在 Google AI Studio 中測試。

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.00, 提示詞 <= 200k token $2.00, 提示詞 > 200k token |
    | 輸出價格（含思考 token） | 不提供 | $6.00, 提示詞 <= 200k token $9.00, 提示詞 > 200k |
    | 上下文快取價格 | 不提供 | *與 Standard 相同* $0.20, 提示詞 <= 200k token $0.40, 提示詞 > 200k $4.50 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

      \*\* 可在 Google AI Studio 中測試。

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.00, 提示詞 <= 200k token $2.00, 提示詞 > 200k token |
    | 輸出價格（含思考 token） | 不提供 | $6.00, 提示詞 <= 200k token $9.00, 提示詞 > 200k |
    | 上下文快取價格 | 不提供 | *與 Standard 相同* $0.20, 提示詞 <= 200k token $0.40, 提示詞 > 200k $4.50 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

      \*\* 可在 Google AI Studio 中測試。

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $3.60, 提示詞 <= 200k token $7.20, 提示詞 > 200k token |
    | 輸出價格（含思考 token） | 不提供 | $21.60, 提示詞 <= 200k token $32.40, 提示詞 > 200k |
    | 上下文快取價格 | 不提供 | $0.36, 提示詞 <= 200k token $0.72, 提示詞 > 200k $8.10 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


      * 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

      \*\* 可在 Google AI Studio 中測試。


## Gemini Nano Banana 3 🍌 {#gemini-nano-banana-3}


  
  *[`gemini-nano-banana-3`](/docs/models/gemini-nano-banana-3/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-nano-banana-3)

  



---


圖片生成與對話式編輯模型，具備原生 alpha 透明度、圖層分解、物件分割、搜尋接地生成，以及 1K、2K、4K 與 8K 解析度下可設定的思考功能。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.50（文字/圖片/影片） |
    | 輸出價格 | 不提供 | $7.50（文字與思考）$30.00（圖片），相當於每張 1K 圖片 $0.0336、每張 2K 圖片 $0.0504、每張 4K 圖片 $0.113 與每張 8K 圖片 $0.3402。 |
    | 使用 Google 網頁與圖片搜尋接地 | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後文字與圖片接地每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.75（文字/圖片/影片） |
    | 輸出價格 | 不提供 | $3.75（文字與思考）$15.00（圖片），相當於每張 1K 圖片 $0.0168、每張 2K 圖片 $0.0252、每張 4K 圖片 $0.0567 與每張 8K 圖片 $0.1701。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 圖片輸出價格為每 1,000,000 tokens $30（Standard）與每 1,000,000 tokens $15（Batch）。1K（1024x1024px）輸出圖片消耗 1,120 tokens（Standard 每張圖片 $0.0336、Batch 每張圖片 $0.0168）。2K（2048x2048px）輸出圖片消耗 1,680 tokens（Standard 每張圖片 $0.0504、Batch 每張圖片 $0.0252）。4K（4096x4096px）輸出圖片消耗 3,780 tokens（Standard 每張圖片 $0.113、Batch 每張圖片 $0.0567）。8K（8192x8192px）輸出圖片消耗 11,340 tokens（Standard 每張圖片 $0.3402、Batch 每張圖片 $0.1701）。分層 SVG 輸出（`svg_layering` / `SVG_LAYERING`）採用與標準文字（Standard 每 100 萬 $7.50、Batch 每 100 萬 $3.75）及圖片（Standard 每 100 萬 $30.00、Batch 每 100 萬 $15.00）相同的輸出 token 費率，而非另設的定價級距。

\*\* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。使用 Google 搜尋接地提供的取回上下文（文字或圖片）不會以輸入 token 計費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## Gemini Nano Banana 2.1 🍌 {#gemini-nano-banana-2.1}


  
  *[`gemini-nano-banana-2.1`](/docs/models/gemini-nano-banana-2.1/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-nano-banana-2.1)

  


---


Nano Banana 2（Gemini 3.1 Flash Image）的更新版，專為高效率圖片生成與對話式編輯打造，具備更佳的視覺品質、多輪角色一致性、準確的文字渲染，並支援在 1K、2K 與 4K 解析度下進行搜尋接地的生成。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.50（文字/圖片/影片） |
    | 輸出價格 | 不提供 | $7.50（文字與思考）$30.00（圖片），相當於每張 1K 圖片 $0.0336、每張 2K 圖片 $0.0504 與每張 4K 圖片 $0.113*。 |
    | 使用 Google 網頁與圖片搜尋接地 | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後文字與圖片接地每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.75（文字/圖片/影片） |
    | 輸出價格 | 不提供 | $3.75（文字與思考）$15.00（圖片），相當於每張 1K 圖片 $0.0168、每張 2K 圖片 $0.0252 與每張 4K 圖片 $0.0567*。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 圖片輸出價格為每 1,000,000 tokens $30（Standard）與每 1,000,000 tokens $15（Batch）。1K（1024x1024px）輸出圖片消耗 1120 tokens，相當於每張圖片 $0.0336。2K（2048x2048px）輸出圖片消耗 1680 tokens，相當於每張圖片 $0.0504。4K（4096x4096px）輸出圖片消耗 3780 tokens，相當於每張圖片 $0.113。

\*\* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。 透過使用 Google 搜尋接地擷取的上下文（文字或圖片）不計入輸入 tokens 收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## Gemini 3.1 Flash Image (Nano Banana 2) 🍌 {#gemini-3.1-flash-image}


  
  *[`gemini-3.1-flash-image`](/docs/models/gemini-3.1-flash-image/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-flash-image)

  


---


Gemini 3.1 Flash Image 生成模型專為速度與效率設計，能有效提供快速、互動式的回應與高輸送量。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.50（文字/圖片） |
    | 輸出價格 | 不提供 | $3（文字與思考）$60.00（圖片），相當於每張 0.5K 圖片 $0.045、每張 1K 圖片 $0.067、每張 2K 圖片 $0.101 與每張 4K 圖片 $0.151。 |
    | 使用 Google 網頁與圖片搜尋接地 | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後文字與圖片接地每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 圖片輸出價格為每 1,000,000 tokens $60。0.5K（512px）輸出圖片消耗 747 tokens，相當於每張圖片 $0.045。1K（1024x1024px）輸出圖片消耗 1120 tokens，相當於每張圖片 $0.067。2K（2048x2048px）輸出圖片消耗 1680 tokens，相當於每張圖片 $0.101。4K（4096x4096px）輸出圖片消耗 2520 tokens，相當於每張圖片 $0.151。

\*\* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。使用 Google 搜尋接地提供的取回上下文（文字或圖片）不會以輸入 token 計費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

\*\*\* 可在 Google AI Studio 中測試。

## Gemini 3.1 Flash Lite Image (Nano Banana 2 Lite) 🍌 {#gemini-3.1-flash-lite-image}


  
  *[`gemini-3.1-flash-lite-image`](/docs/models/gemini-3.1-flash-lite-image/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-flash-lite-image)

  


---


Gemini 3.1 Flash Lite Image 模型是圖片生成家族中的效率專家，專為超低延遲與具成本效益的圖片生成與編輯設計。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.25（文字/圖片/影片） |
    | 輸出價格 | 不提供 | $1.50（文字與思考）$30.00（圖片），相當於每張 1K 解析度圖片 $0.0336* |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.125（文字/圖片/影片） |
    | 輸出價格 | 不提供 | $0.75（文字與思考）$15.00（圖片），相當於每張 1K 解析度圖片 $0.0168* |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 圖片輸出價格為每 1,000,000 tokens $30。1K（1024x1024px）輸出圖片消耗 1120 tokens，相當於每張圖片 $0.0336。

## Gemini 3.8 Flash TTS {#gemini-3.8-flash-tts}


  
  *[`gemini-3.8-flash-tts`](/docs/models/gemini-3.8-flash-tts/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.8-flash-tts)

  


---


我們的 3.8 Flash 文字轉語音音訊模型，專為錄音室等級的語音逼真度、富有表現力的演繹與長篇內容穩定性打造。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.50（文字）至 2026 年 12 月 31 日止。$1.00（文字）自 2027 年 1 月 1 日起。 |
    | 輸出價格 | 免費 | $9.00（音訊）至 2026 年 12 月 31 日止。$18.00（音訊）自 2027 年 1 月 1 日起。相當於每 10 秒音訊 $0.00225 至 2026 年 12 月 31 日止。相當於每 10 秒音訊 $0.0045 自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.25（文字）至 2026 年 12 月 31 日止。$0.50（文字）自 2027 年 1 月 1 日起。 |
    | 輸出價格 | 不提供 | $4.50（音訊）至 2026 年 12 月 31 日止。$9.00（音訊）自 2027 年 1 月 1 日起。相當於每 10 秒音訊 $0.001125 至 2026 年 12 月 31 日止。相當於每 10 秒音訊 $0.00225 自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.25（文字）至 2026 年 12 月 31 日止。$0.50（文字）自 2027 年 1 月 1 日起。 |
    | 輸出價格 | 不提供 | $4.50（音訊）至 2026 年 12 月 31 日止。$9.00（音訊）自 2027 年 1 月 1 日起。相當於每 10 秒音訊 $0.001125 至 2026 年 12 月 31 日止。相當於每 10 秒音訊 $0.00225 自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.90（文字）至 2026 年 12 月 31 日止。$1.80（文字）自 2027 年 1 月 1 日起。 |
    | 輸出價格 | 免費 | $16.20（音訊）至 2026 年 12 月 31 日止。$32.40（音訊）自 2027 年 1 月 1 日起。相當於每 10 秒音訊 $0.00405 至 2026 年 12 月 31 日止。相當於每 10 秒音訊 $0.0081 自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 音訊 token 以每秒音訊 25 tokens 計算。

## Gemini 3.8 Flash-Lite TTS {#gemini-3.8-flash-lite-tts}


  
  *[`gemini-3.8-flash-lite-tts`](/docs/models/gemini-3.8-flash-lite-tts/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.8-flash-lite-tts)

  


---


我們的 3.8 Flash-Lite 文字轉語音音訊模型，針對高輸送量、低延遲與具成本效益的對話語音最佳化。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.50（文字）至 2026 年 12 月 31 日止。$1.00（文字）自 2027 年 1 月 1 日起。 |
    | 輸出價格 | 免費 | $6.00（音訊）至 2026 年 12 月 31 日止。$12.00（音訊）自 2027 年 1 月 1 日起。相當於每 10 秒音訊 $0.0015 至 2026 年 12 月 31 日止。相當於每 10 秒音訊 $0.003 自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.25（文字）至 2026 年 12 月 31 日止。$0.50（文字）自 2027 年 1 月 1 日起。 |
    | 輸出價格 | 不提供 | $3.00（音訊）至 2026 年 12 月 31 日止。$6.00（音訊）自 2027 年 1 月 1 日起。相當於每 10 秒音訊 $0.00075 至 2026 年 12 月 31 日止。相當於每 10 秒音訊 $0.0015 自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.25（文字）至 2026 年 12 月 31 日止。$0.50（文字）自 2027 年 1 月 1 日起。 |
    | 輸出價格 | 不提供 | $3.00（音訊）至 2026 年 12 月 31 日止。$6.00（音訊）自 2027 年 1 月 1 日起。相當於每 10 秒音訊 $0.00075 至 2026 年 12 月 31 日止。相當於每 10 秒音訊 $0.0015 自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.90（文字）至 2026 年 12 月 31 日止。$1.80（文字）自 2027 年 1 月 1 日起。 |
    | 輸出價格 | 免費 | $10.80（音訊）至 2026 年 12 月 31 日止。$21.60（音訊）自 2027 年 1 月 1 日起。相當於每 10 秒音訊 $0.0027 至 2026 年 12 月 31 日止。相當於每 10 秒音訊 $0.0054 自 2027 年 1 月 1 日起。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 音訊 token 以每秒音訊 25 tokens 計算。

## Gemini 3.1 Flash TTS Preview {#gemini-3.1-flash-tts-preview}


  
  *[`gemini-3.1-flash-tts-preview`](/docs/models/gemini-3.1-flash-tts-preview/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-flash-tts-preview)

  


---


我們的 3.1 Flash 文字轉語音音訊模型，針對性價比、低延遲與可控的語音生成最佳化。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.00（文字） |
    | 輸出價格 | 免費 | $20.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.50（文字） |
    | 輸出價格 | 不提供 | $10.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Gemini 3 Flash Preview {#gemini-3-flash-preview}


  
  *[`gemini-3-flash-preview`](/docs/models/gemini-3-flash-preview/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com?model=gemini-3-flash-preview)

  


---


我們的舊版 Flash 模型，提供基準速度與智慧。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.50（文字 / 圖片 / 影片） $1.00（音訊） |
    | 輸出價格（含思考 token） | 免費 | $3.00 |
    | 上下文快取價格 | 免費 | $0.05（文字 / 圖片 / 影片） $0.10（音訊） $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.25（文字 / 圖片 / 影片） $0.50（音訊） |
    | 輸出價格（含思考 token） | 不提供 | $1.50 |
    | 上下文快取價格 | 不提供 | *與 Standard 相同* $0.05（文字 / 圖片 / 影片） $0.10（音訊） $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.25（文字 / 圖片 / 影片） $0.50（音訊） |
    | 輸出價格（含思考 token） | 不提供 | $1.50 |
    | 上下文快取價格 | 不提供 | *與 Standard 相同* $0.05（文字 / 圖片 / 影片） $0.10（音訊） $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.90（文字 / 圖片 / 影片） $1.80（音訊） |
    | 輸出價格（含思考 token） | 免費 | $5.40 |
    | 上下文快取價格 | 免費 | $0.09（文字 / 圖片 / 影片） $0.18（音訊） $1.80 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 使用 Google 地圖接地 | 不提供 | 每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

\*\* 可在 Google AI Studio 中測試。

## Gemini 3 Pro Image (Nano Banana Pro) 🍌 {#gemini-3-pro-image}


  
  *[`gemini-3-pro-image`](/docs/models/gemini-3-pro-image/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/prompts/new_chat?model=gemini-3-pro-image)

  


---


我們的原生圖片生成模型，針對速度、彈性與上下文理解最佳化。**文字輸入與輸出**的定價與 [Gemini 3.1 Pro](/docs/pricing/#gemini-3.1-pro-preview) 相同。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $2.00（文字/圖片）, 相當於每張圖片 $0.0011* |
    | 輸出價格 | 不提供 | $12.00（文字與思考）$120.00（圖片），相當於每張 1K/2K 圖片 $0.134 與每張 4K 圖片 $0.24 |
    | 使用 Google 搜尋接地 | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 用於改善我們的產品 | N/A | [否](/docs/terms/) |


* 圖片輸入定為 560 tokens，即每張圖片 $0.0011。

\*\* 圖片輸出價格為每 1,000,000 tokens $120。1024x1024px（1K）至 2048x2048px（2K）的輸出圖片消耗 1120 tokens，相當於每張圖片 $0.134。最大 4096x4096px（4K）的輸出圖片消耗 2000 tokens，相當於每張圖片 $0.24。

\*\*\* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

**** 可在 Google AI Studio 中測試。

## Gemini 2.5 Flash-Lite {#gemini-2.5-flash-lite}


  
  *[`gemini-2.5-flash-lite`](/docs/models/gemini-2.5-flash-lite/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com?model=gemini-2.5-flash-lite)

  


---


小型且具成本效益的模型，專為大規模使用打造。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格（文字、圖片、影片） | 免費 | $0.10（文字 / 圖片 / 影片） $0.30（音訊） |
    | 輸出價格（含思考 token） | 免費 | $0.40 |
    | 上下文快取價格 | 不提供 | $0.01（文字 / 圖片 / 影片） $0.03（音訊） $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地 | 免費，最多 500 RPD（與 Flash 共用 RPD 上限） | 1,500 RPD（免費，與 Flash 共用 RPD 上限），其後每 1,000 次接地提示詞 $35 |
    | 使用 Google 地圖接地 | 500 RPD | 1,500 RPD（免費），其後每 1,000 次接地提示詞 $25 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格（文字、圖片、影片） | 不提供 | $0.05（文字 / 圖片 / 影片） $0.15（音訊） |
    | 輸出價格（含思考 token） | 不提供 | $0.20 |
    | 上下文快取價格 | 不提供 | $0.01（文字 / 圖片 / 影片） $0.03（音訊） $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地 | 不提供 | 1,500 RPD（免費，與 Flash 共用 RPD 上限），其後每 1,000 次接地提示詞 $35 |
    | 使用 Google 地圖接地 | 不提供 | 不提供 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格（文字、圖片、影片） | 不提供 | $0.05（文字 / 圖片 / 影片） $0.15（音訊） |
    | 輸出價格（含思考 token） | 不提供 | $0.20 |
    | 上下文快取價格 | 不提供 | $0.01（文字 / 圖片 / 影片） $0.03（音訊） $1.00 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地 | 不提供 | 1,500 RPD（免費，與 Flash 共用 RPD 上限），其後每 1,000 次接地提示詞 $35 |
    | 使用 Google 地圖接地 | 不提供 | 不提供 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格（文字、圖片、影片） | 免費 | $0.18（文字 / 圖片 / 影片） $0.54（音訊） |
    | 輸出價格（含思考 token） | 免費 | $0.72 |
    | 上下文快取價格 | 不提供 | $0.018（文字 / 圖片 / 影片） $0.054（音訊） $1.80 / 1,000,000tokens/小時（儲存價格） |
    | 使用 Google 搜尋接地 | 免費，最多 500 RPD（與 Flash 共用 RPD 上限） | 1,500 RPD（免費，與 Flash 共用 RPD 上限），其後每 1,000 次接地提示詞 $35 |
    | 使用 Google 地圖接地 | 500 RPD | 1,500 RPD（免費），其後每 1,000 次接地提示詞 $25 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Gemini 2.5 Flash Native Audio (Live API) {#gemini-2.5-flash-native-audio}


  
  *[`gemini-2.5-flash-native-audio-preview-12-2025`](/docs/models/gemini-2.5-flash-native-audio-preview-12-2025/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/app/live#gemini-2.5-flash-native-audio-preview-12-2025)

  


---


我們的 [Live API](/docs/live-api/) 原生音訊模型，針對更高品質的音訊輸出最佳化，具備更佳的節奏、語音自然度、詳盡程度與情緒表現。


| 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
| --- | --- | --- |
| 輸入價格 | 免費 | $0.50（文字） $3.00（音訊 / 影片） |
| 輸出價格（含思考 token） | 免費 | $2.00（文字） $12.00（音訊） |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Gemini 2.5 Flash Image (Nano Banana) 🍌 {#gemini-2.5-flash-image}


  
  *[`gemini-2.5-flash-image`](/docs/models/gemini-2.5-flash-image/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com?model=gemini-2.5-flash-image)

  


---


!!! warning " "

       **警告：** Gemini 2.5 Flash Image（`gemini-2.5-flash-image`）已[淘汰](/docs/deprecations/)，將於 2027 年 3 月 15 日關閉；請遷移至 [Gemini 3.1 Flash Lite Image](/docs/models/gemini-3.1-flash-lite-image/)，以避免服務中斷。 


原生圖片生成模型，針對速度、彈性與上下文理解最佳化。

文字輸出的定價為每 100 萬 tokens $2.50（批次與彈性為每 100 萬 tokens $1.25，優先為每 100 萬 tokens $4.50）。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.30（文字 / 圖片） |
    | 輸出價格 | 不提供 | 每張圖片 $0.039* |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.15（文字 / 圖片） |
    | 輸出價格 | 不提供 | 每張圖片 $0.0195* |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "彈性"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.15（文字 / 圖片） |
    | 輸出價格 | 不提供 | 每張圖片 $0.0195* |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "優先"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.54（文字 / 圖片） |
    | 輸出價格 | 不提供 | 每張圖片 $0.0702* |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 圖片輸出價格為每 1,000,000 tokens $30。最大 1024x1024px 的輸出圖片消耗 1290 tokens，相當於每張圖片 $0.039。

## Gemini 2.5 Flash Preview TTS {#gemini-2.5-flash-preview-tts}


  
  *[`gemini-2.5-flash-preview-tts`](/docs/models/gemini-2.5-flash-preview-tts/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/generate-speech)

  


---


我們的 2.5 Flash 文字轉語音音訊模型，針對性價比、低延遲與可控的語音生成最佳化。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.50（文字） |
    | 輸出價格 | 免費 | $10.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.25（文字） |
    | 輸出價格 | 不提供 | $5.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Gemini 2.5 Pro Preview TTS {#gemini-2.5-pro-preview-tts}


  
  *[`gemini-2.5-pro-preview-tts`](/docs/models/gemini-2.5-pro-preview-tts/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com/generate-speech)

  


---


我們的 2.5 Pro 文字轉語音音訊模型，針對強大、低延遲的語音生成最佳化，讓輸出更自然、提示詞更容易引導。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $1.00（文字） |
    | 輸出價格 | 不提供 | $20.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.50（文字） |
    | 輸出價格 | 不提供 | $10.00（音訊） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Lyria 4 {#lyria-4}

*[`lyria-4`](/docs/models/lyria-4/)*

[在 AI Studio 中試用](https://ai.studio/lyria4)


---


Google 的音樂生成與編輯模型，可製作最長 5 分鐘的 48 kHz 立體聲歌曲、純器樂音訊參考，以及反覆進行歌曲與分軌編輯。


| 功能 | 免費級 | 付費級，每次請求（美元） |
| --- | --- | --- |
| Lyria 4（完整歌曲） | 不提供 | 每首歌曲 $0.10* |
| 用於改善我們的產品 | 不提供 | [否](/docs/terms/) |


* 按請求計費，包括每一輪編輯。遭封鎖的請求不計費。請參閱[定價與計費](/docs/music-generation/#billing)。

## Lyria 3.5 {#lyria-3-5}

*[`lyria-3.5`](/docs/models/lyria-3.5/)*


---


Google 的音樂生成模型。


| 功能 | 免費級 | 付費級，每次請求（美元） |
| --- | --- | --- |
| Lyria 3.5（完整歌曲） | 不提供 | 每首歌曲 $0.08 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Lyria 3 {#lyria-3}

*[`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview/) 與
[`lyria-3-pro-preview`](/docs/models/lyria-3-pro-preview/)*


---


Google 的舊版音樂生成模型系列。


| 功能 | 免費級 | 付費級，每次請求（美元） |
| --- | --- | --- |
| Lyria 3 Clip Preview（30 秒） | 不提供 | 每首歌曲 $0.04 |
| Lyria 3 Pro Preview（完整歌曲） | 不提供 | 每首歌曲 $0.08 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Gemini Decision 2 {#gemini-decision-2}


  
  *[`gemini-decision-2`](/docs/models/gemini-decision-2/)*

  

  
  [試用 API](/docs/decisions-api/)

  


---


我們最新的多模態決策模型，透過 [Decisions API](/docs/decisions-api/)，針對文字、圖片、影片、音訊與 PDF 進行是/否、選擇與分數評估。

每個請求不論問題數量多少，共用的輸入 tokens 只計費一次。每個問題會依其自身的指令、標準與格式增加 token，並產生零個輸出 tokens。不支援 [Batch API](/docs/batch-api/)。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格（文字、圖片、影片、音訊、PDF） | 免費 | $0.10 |
    | 輸出價格 | 不適用（0 個輸出 tokens） | 不適用（0 個輸出 tokens） |
    | 上下文快取價格 | 不提供 | 不提供 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Gemini Decision 1 {#gemini-decision}


  
  *[`gemini-decision-1`](/docs/models/gemini-decision-1/)*

  

  
  [試用 API](/docs/decisions-api/)

  


---


我們的多模態決策模型，透過 [Decisions API](/docs/decisions-api/)，針對文字、圖片、影片、音訊與 PDF 進行二元、分類與評分標準評估。

每個請求不論問題數量多少，共用的輸入 tokens 只計費一次。每個問題會依其自身的指令、標準與格式增加 token，並產生零個輸出 tokens。不支援 [Batch API](/docs/batch-api/)。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格（文字、圖片、影片、音訊、PDF） | 免費 | $0.10 |
    | 輸出價格 | 不適用（0 個輸出 tokens） | 不適用（0 個輸出 tokens） |
    | 上下文快取價格 | 不提供 | 不提供 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Gemini Embedding 2 {#gemini-embedding-2}


  
  *[`gemini-embedding-2`](/docs/models/gemini-embedding-2/)*

  

  
  [試用 API](/docs/embeddings/)

  


---


我們的第一個多模態嵌入模型，將文字、圖片、影片、音訊與 PDF 對應到統一的嵌入空間。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 文字輸入價格 | 免費 | $0.20 |
    | 圖片輸入價格 | 免費 | $0.45（每張圖片 $0.00012） |
    | 音訊輸入價格 | 免費 | $6.50（每秒 $0.00016） |
    | 影片輸入價格 | 免費 | $12.00（每影格 $0.00079） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 文字輸入價格 | 不提供 | $0.10 |
    | 圖片輸入價格 | 不提供 | $0.225（每張圖片 $0.00006） |
    | 音訊輸入價格 | 不提供 | $3.25（每秒 $0.00008） |
    | 影片輸入價格 | 不提供 | $6.00（每影格 $0.000395） |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Gemini Embedding {#gemini-embedding}


  
  *[`gemini-embedding-001`](/docs/models/gemini-embedding-001/)*

  

  
  [試用 API](/docs/embeddings/)

  


---


我們的第一個 Gemini 嵌入模型，適用於純文字使用案例。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $0.15 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.075 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## Gemini Robotics ER 2 Preview {#gemini-robotics-er-2}


  
  *[`gemini-robotics-er-2-preview`](/docs/models/gemini-robotics-er-2-preview/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com?model=gemini-robotics-er-2-preview)

  


---


Gemini Robotics ER 2 是 Gemini Robotics Embodied Reasoning 2 的簡稱，是一個視覺語言模型端點，能讓機器人精確理解所處環境，支援機器人的代理編排、影片進度理解、多機器人協作與進階空間推理。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.00（文字 / 圖片 / 影片 / 音訊）至 2026 年 12 月 31 日止。\\ $2.00（文字 / 圖片 / 影片 / 音訊）自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 免費 | $5.00 至 2026 年 12 月 31 日止。\\ $10.00 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 不提供 | $0.10 至 2026 年 12 月 31 日止。\\ $0.20 自 2027 年 1 月 1 日起。\\ $0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。\\ $1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |

=== "批次"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 不提供 | $0.50（文字 / 圖片 / 影片 / 音訊）至 2026 年 12 月 31 日止。\\ $1.00（文字 / 圖片 / 影片 / 音訊）自 2027 年 1 月 1 日起。 |
    | 輸出價格（含思考 token） | 不提供 | $2.50 至 2026 年 12 月 31 日止。\\ $5.00 自 2027 年 1 月 1 日起。 |
    | 上下文快取價格 | 不提供 | $0.05 至 2026 年 12 月 31 日止。\\ $0.10 自 2027 年 1 月 1 日起。\\ $0.50 / 1,000,000tokens/小時（儲存價格）至 2026 年 12 月 31 日止。\\ $1.00 / 1,000,000tokens/小時（儲存價格）自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## Gemini Robotics ER 2 Streaming Preview {#gemini-robotics-er-2-streaming}


  
  *[`gemini-robotics-er-2-streaming-preview`](/docs/models/gemini-robotics-er-2-streaming-preview/)*

  

  
  [在 Google AI Studio 中試用](https://aistudio.google.com?model=gemini-robotics-er-2-streaming-preview)

  


---


Gemini Robotics ER 2 Streaming 是專為機器人設計的視覺語言模型端點，使用 Live API 針對即時文字串流最佳化。它接受文字、圖片、影片與音訊輸入，並支援具函式呼叫的雙向串流。


=== "標準"


    | 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
    | --- | --- | --- |
    | 輸入價格 | 免費 | $1.00（文字 / 圖片 / 影片 / 音訊）至 2026 年 12 月 31 日止。\\ $2.00（文字 / 圖片 / 影片 / 音訊）自 2027 年 1 月 1 日起。 |
    | 輸出價格 | 免費 | $5.00 至 2026 年 12 月 31 日止。\\ $10.00 自 2027 年 1 月 1 日起。 |
    | 使用 Google 搜尋接地* | 不提供 | 每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14（受預設[每日上限](/docs/pricing/#pricing-for-tools)限制，每日 1,500 次接地 API 請求）。 |
    | 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


* 客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。每一次個別搜尋查詢都會向您收費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## [Gemma 4](https://gemma.ai/models/gemma-4/model-card/) {#gemma-4}


---


我們輕量、最先進的開放模型，採用驅動 Gemini 模型的相同技術打造。


| 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
| --- | --- | --- |
| 輸入價格 | 免費 | 不提供 |
| 輸出價格 | 免費 | 不提供 |
| 上下文快取價格 | 免費 | 不提供 |
| 上下文快取（儲存） | 免費 | 不提供 |
| 微調價格 | 不提供 | 不提供 |
| 使用 Google 搜尋接地 | 不提供 | 不提供 |
| 用於改善我們的產品 | [是](/docs/terms/) | [否](/docs/terms/) |


## 工具定價 {#pricing-for-tools}

工具按各自的費率定價，並套用到使用該工具的模型。每個模型可使用哪些工具，請查看[模型](/docs/models/)頁面。


| 功能 | 免費級 | 付費級，每 100 萬 tokens（美元） |
| --- | --- | --- |
| [Google Search](/docs/google-search/#pricing)* | 500 RPD 免費（Flash 與 Flash-Lite 共用上限）。Pro 不提供。 | Gemini 2.5 模型：1,500 RPD 免費（Flash 與 Flash-Lite 共用上限）。其後每 1,000 次接地提示詞 $35。Gemini 3 及更新模型：每月 5,000 次免費搜尋查詢（所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。（受 Gemini Developer API 上每個專案每日 1,500 次接地 API 請求（RPD）的預設每日上限限制。） |
| [Google Maps](/docs/maps-grounding/#pricing-and-rate-limits) | 500 RPD。Pro 不提供。 | Gemini 2.5 模型：1,500 RPD 免費（Flash 與 Flash-Lite 共用上限），Pro 為 10,000 RPD 免費。其後每 1,000 次接地提示詞 $25。Gemini 3 及更新模型：每月 5,000 次請求（免費，所有 Gemini 3 及更新模型共用），其後每 1,000 次搜尋查詢 $14。 |
| [程式碼執行](/docs/code-execution/#billing) | 免費 | 程式碼執行按所選模型的標準 token 費率計費。費用完全取決於工具使用量；工作階段執行時間不收費。產生的程式碼與執行結果在建立時以 **Output tokens** 計費，在模型於迭代推理過程中使用時則以 **Input tokens** 計費。 |
| [URL 上下文](/docs/url-context/#limitations) | 免費 | 依模型定價以輸入 tokens 收費。 |
| [電腦使用](/docs/computer-use/) | 不提供 | 依模型定價以一般 token 收費（例如標準的 [Gemini 3.8 Flash](/docs/pricing/#gemini-3.8-flash) 定價）。 |
| [檔案搜尋](/docs/file-search/#pricing) | 免費 | 嵌入向量按 [Gemini Embedding](/docs/pricing/#gemini-embedding)（$0.15 / 100 萬 tokens）或 [Gemini Embedding 2](/docs/pricing/#gemini-embedding-2) 的費率收費。擷取的文件 token 依模型定價以一般 token 收費。 |
| [工具擷取](/docs/tool-retrieval/#pricing) | 免費 | 不另行收費。延遲載入的工具清單、工具搜尋指示與已載入的工具結構描述，均依模型定價以輸入 tokens 收費。每次伺服器端工具搜尋會額外執行一次模型呼叫，其提示詞會以工具使用 token 的形式回報，並按輸入 token 費率收費。 |
| [Custom Tools 端點（Gemini 3.1 Pro Preview）](/docs/models/gemini-3.1-pro-preview/) | 不提供 | 與 [Gemini 3.1 Pro Preview](/docs/pricing/#gemini-3.1-pro-preview) 定價相同 |


* 對於 Gemini 3 及更新模型，客戶提交給 Gemini 的請求可能會產生一或多個 Google 搜尋查詢。您將依實際執行的每一次個別搜尋查詢付費。請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)。

## 代理定價 {#pricing-for-agents}

代理的使用費用依底層的 token 消耗量與工具使用量計算。


| 功能 | 模型 | 工具 |
| --- | --- | --- |
| [Gemini Deep Research 代理](/docs/deep-research/) | 所有模型推論均按 Gemini 標準牌價收費，包括代理迴圈期間產生的輸入、輸出與中間輸入／推理 token。 | 工具使用費依現行定價結構收取，並維持標準區別：Search Grounding（不含擷取的 token）與 Url_context／File Search（其他所有工具均包含擷取的 token）。 |
| [Gemini API 中的代管代理](/docs/agents/) | 所有模型推論均按 Gemini 標準牌價收費，包括代理迴圈期間產生的輸入、輸出與中間輸入／推理 token。 | 預覽期間不收取環境運算（CPU、記憶體、沙箱執行）費用。 |
| [Antigravity Agent](/docs/antigravity-agent/) | 所有模型推論均按 Gemini 標準牌價收費，包括代理迴圈期間產生的輸入、輸出與中間輸入／推理 token。 | 預覽期間不收取環境運算（CPU、記憶體、沙箱執行）費用。 |


## 備註 {#notes}

*   **代理式影片理解**：使用代理式影片理解時，token 用量會依模型載入的內容而變，而非依完整的影片長度計算。對於長篇影片，這通常可減少多達 88% 的輸入 tokens，不過 token 數量取決於查詢複雜度與動態取樣深度（對於細節豐富的視覺片段，可能超過 1 FPS）。請參閱[代理式影片理解](/docs/video-understanding/#agentic-video-understanding)。

*   **文件 token 計費**：`DOCUMENT` 模態的 token（例如 PDF）按圖片 token 費率計費。在 API 回應中，這些 tokens 會出現在 `DOCUMENT` 模態下，位於 `promptTokensDetails` 內。

*   在所有[可用地區](/docs/available-regions/)，Google AI Studio 皆可免費使用。詳情請參閱[計費常見問題](/docs/billing/)。

*   價格可能與此處列出的價格以及 Gemini Enterprise Agent Platform 提供的價格不同。Gemini Enterprise Agent Platform 的價格請參閱 [Gemini Enterprise Agent Platform 定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform)。

*   如果您使用[動態擷取](/docs/google-search/)來最佳化成本，只有回應中包含至少一個來自網路的接地支援 URL 的請求，才會收取使用 Google 搜尋接地的費用。Gemini 的費用一律適用。速率限制可能變更。

*   **Search Grounding 速率限制與查詢計費**：在 Gemini Developer API 上，Gemini 3 及更新模型的使用 Google 搜尋接地依搜尋查詢計費（請參閱[計算計費的搜尋查詢次數](/docs/google-search/#counting-billed-search-queries)），並在所有付費級中，每個專案受每日 1,500 次接地 API 請求（RPD）的預設每日速率限制約束，於太平洋時間每日午夜重設。對於需要更高每日上限的大量生產工作負載，建議使用 [Vertex AI](https://cloud.google.com/vertex-ai/generative-ai/docs/grounding/grounding-with-google-search#considerations)，其預設配額為每日 1,000,000 次搜尋查詢。
