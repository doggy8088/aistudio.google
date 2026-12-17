# 第三方程式設計代理中的 AI Ultra：合作夥伴意願表單

讓使用者以其個人 Google 帳戶登入你的應用程式，並使用其 Google AI Ultra
方案存取 Gemini 模型。當使用者連結其方案後，你的應用程式發出的 Gemini API
要求將從其 Google AI Ultra 訂閱所含的獨立每月額度扣除，而非你的
Google Cloud 專案。



**[一次登入](/docs/google-ai-ultra-coding-agent-interest/#how-it-works)**

使用者直接在你的應用程式中連結與其 Google AI Ultra 方案綁定的個人
Google 帳戶。



**[獨立每月額度](/docs/google-ai-plan-in-other-apps/#plan-limits)**

Google AI Ultra 訂閱者帶來獨立的每月額度，不會影響其 Gemini 應用程式、
Google AI Studio 或 Google Antigravity 的限制。



**使用者掌控**

使用者在 Google 的同意畫面上核准僅限推論的 Gemini 存取權，並可隨時從其
Google 帳戶中斷連結你的應用程式。


## 運作方式 {#how-it-works}

1.  使用者在你的應用程式中選取 **Google AI Ultra plan**，並以其個人
    Google 帳戶登入。
2.  Google 要求使用者核准透過其方案僅限推論地存取 Gemini 模型。
3.  你的應用程式取得一個範圍限於個別使用者 Gemini 推論的 OAuth token。
4.  你的應用程式以該 token 呼叫 Gemini API。用量從使用者供符合資格的
    第三方應用程式使用的獨立每月額度扣除，而非你的 Google Cloud 專案。

## 誰適合申請 {#who-should-apply}

我們先從其使用者已訂閱個人 Google AI Ultra 方案，並希望在第三方程式設計
工具中使用 Gemini 的合作夥伴開始。特別適合的對象包括：

*   程式設計代理、代理 harness 與終端機工具
*   IDE 與編輯器擴充功能
*   以 Gemini 為核心功能的本機桌面應用程式

開放原始碼專案與商業應用程式皆歡迎申請。正在打造其他類型的應用程式？
請在[以下表單](/docs/google-ai-ultra-coding-agent-interest/#register-interest)
登記意願，以協助規劃後續梯次。如果你為其他開發者打造工具，也請參閱
[合作夥伴與程式庫整合](/docs/partner-integration/)。

## 登記意願 {#register-interest}

此功能目前處於有限試辦階段，僅開放給少數合作夥伴。請告訴我們你的應用程式
資訊，若適合，我們會與你聯繫。

[填寫意願表單](https://docs.google.com/forms/d/e/1FAIpQLSeOLBOWff3B8xSp7Gjh-uCxCyU5L6QJpo8mHeF7A_jKvKRZRw/viewform)

## 後續流程 {#what-happens-next}

我們會審查每一份提交資料。如果你的應用程式適合加入試辦，我們會以電子郵件
通知後續步驟，包括合作夥伴條款、品牌規範與整合指南。

獲核准的合作夥伴須同意合作夥伴條款與
[Gemini API Additional Terms of Service for Unpaid Services](/docs/terms/#unpaid-services)。
由於試辦名額有限，我們無法回覆每一份申請。

## 相關資源 {#related-resources}

*   [在符合資格的程式設計代理中使用你的 Google AI Ultra 方案](/docs/google-ai-plan-in-other-apps/)：查看符合資格的應用程式、可用模型，以及獨立每月額度的運作方式。
*   [Google AI 方案](/docs/google-ai-plans/)：瞭解 Google AI Pro 與 Ultra 在
    Google AI Studio 與 Gemini API 中包含哪些內容。
