# Connect with Gemini 意願表單

讓使用者以自己的 Google 帳戶登入你的應用程式，並使用他們既有的 Google AI Ultra 方案存取 Gemini。當使用者以 Google 登入並連結其方案後，你的應用程式發出的 Gemini API 要求將使用該使用者的 Google AI Ultra 方案執行，而非你的 API 金鑰。


  

**[一次登入](/docs/google-ai-ultra-coding-app-interest/#how-it-works)**

使用者以他們既有的 Google 帳戶登入。無需複製或管理 API 金鑰。


  

**[他們的方案，他們的配額](/docs/google-ai-plans/)**

Google AI Ultra 訂閱者將其方案的 Gemini 配額帶入你的應用程式。


  

**使用者掌控**

使用者可查看你的應用程式能存取哪些內容，並隨時從自己的 Google 帳戶中斷連結。


## 運作方式 {#how-it-works}

1.  使用者在你的應用程式中點選 **Sign in with Google**。
2.  Google 要求使用者核准你的應用程式透過其方案存取 Gemini。
3.  你的應用程式取得一個範圍限於 Gemini API 的 OAuth token。
4.  你的應用程式以該 token 呼叫 Gemini API。用量計入使用者的 Google AI Ultra 方案，而非你的 Google Cloud 專案。

## 誰適合申請 {#who-should-apply}

我們先從其使用者已付費訂閱 Google AI Ultra，並希望在 Google 產品之外使用該方案的合作夥伴開始。特別適合的對象包括：

*   程式設計代理、代理 harness 與終端機工具
*   IDE 與編輯器擴充功能
*   以 Gemini 為核心功能的桌面與網頁應用程式

開放原始碼專案與商業應用程式皆歡迎申請。如果你為其他開發者打造工具，也請參閱[合作夥伴與程式庫整合](/docs/partner-integration/)。

## 登記意願 {#register-interest}

此功能目前處於有限試辦階段，僅開放給少數合作夥伴。請告訴我們你的應用程式資訊，若適合，我們會與你聯繫。

[填寫意願表單](https://docs.google.com/forms/d/e/1FAIpQLSeOLBOWff3B8xSp7Gjh-uCxCyU5L6QJpo8mHeF7A_jKvKRZRw/viewform)

## 後續流程 {#what-happens-next}

我們會審查每一份提交資料。如果你的應用程式適合加入搶先體驗計畫，我們會以電子郵件通知後續步驟，包括計畫條款與設定指南。

搶先體驗計畫的參與者須同意 [Early Access Program 規則](/docs/eap/#program-rules)。由於名額有限，我們無法回覆每一份申請。

## 相關資源 {#related-resources}

*   [Google AI 方案](/docs/google-ai-plans/)：瞭解 Google AI Pro 與 Ultra 在 AI Studio 與 Gemini API 中包含哪些內容。
*   [OAuth 驗證](/docs/oauth/)：在你自己的 Google Cloud 專案中為 Gemini API 設定 OAuth。
*   [Gemini API Early Access Program](/docs/eap/)：瞭解搶先體驗的運作方式。
