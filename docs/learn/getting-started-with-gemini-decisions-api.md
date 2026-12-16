# 開始使用 Gemini Decisions API


**準備好以 Gemini Decision 2 建置了嗎？**

在 Google AI Studio 的免費方案中建立 Gemini API 金鑰。

[取得 API 金鑰](/apikey)


  

**官方資源**

**[Decisions API 文件](/docs/decisions-api/)**

結構描述、條件提示、Python、JS 與 REST


  

**[Gemini Decision 2 模型](/docs/models/gemini-decision-2/)**

功能、計價與速率限制


  

**[Decisions Playground](/apps/bundled/gemini-decisions-api-playground?fullscreenApplet=true)**

以互動方式測試問題並匯出程式碼


  

**[動態工具擷取](/learn/dynamic-tool-retrieval-gemini-api/)**

以 Decision 2 在用戶端篩選工具


[Gemini Decisions API](/docs/decisions-api/) 由 [Gemini Decision 2](/docs/models/gemini-decision-2/) 驅動，可在單次前向傳遞中評估具型別的問題，並直接回傳經過校準的機率與信心分數。

透過 Decisions API，您可以：

* 將支援工單、查詢或代理回合路由到正確的佇列、模型或工具。
* 針對單一輸入，並行執行數十項安全、合規或政策檢查。
* 依據評分量表為相片、PDF、音訊或影片評分，無需另外執行 OCR 或轉錄步驟。

## 運作方式 {#how-it-works}

每個請求會傳送一個共用的 `input`，以及最多 1,000 個獨立 `questions` 的對映。共用輸入採用與 [Interactions API](/docs/interactions-overview/) 相同的內容區塊格式，可結合文字、序列化 JSON、PDF、圖片、音訊與影片，最高達 262,144 個 token。

![動畫圖表：多模態輸入與具型別的問題流入 Gemini Decision，並以零輸出 token 回傳經過校準的答案](https://www.gstatic.com/cloud-cms/dd687a7da9f24e5567d8d87c8ea1cb33.gif)
* 問題會在單次前向傳遞中並行執行且彼此隔離，輸出 token 為零。
* 每個答案都會回傳一個值與 0 到 1 之間的 `confidence` 分數。請用該值選擇行動，並用 `confidence` 決定自動處理或升級處理。
* 請讓每個問題保持原子性，並在程式碼中以一般的 `if` 陳述式組合答案。


| 問題類型 | 目標 | 主要輸出 | 限制 |
| --- | --- | --- | --- |
| `noul`（是非） | 檢查某項陳述是否成立 | `noul`（0 至 1）、`confidence` | 可選的 true 與 false 條件 |
| `choice` | 從固定清單中選擇一個選項 | `choice`、`probabilities`、`confidence` | 2 至 255 個選項 |
| `score` | 依有序評分量表為輸入評分 | `score`、`probabilities`、`legend`、`confidence` | 2 至 255 個等級（建議 2 至 10 個） |


## 三種問題類型 {#the-three-question-types}

以下每個範例顯示的，都是使用 `gemini-decision-2` 呼叫 `POST /v1beta/decisions` 的校準機率與請求結構描述。

### 是非題（noul） {#yes-or-no-noul}

使用 `noul` 處理二元判斷，例如損壞檢查、語音情緒升級或代理確認檢查。


=== "機器手臂"

      *問題：*機器人有乾淨俐落地放好馬克杯嗎？


    **是 · noul 0.95**

    放置成功：機器人把陶瓷馬克杯放到軟木杯墊上，並乾淨俐落地收回。

    ![機器手臂平順地把鈷藍色陶瓷馬克杯放到軟木杯墊上並乾淨俐落地收回](https://www.gstatic.com/cloud-cms/39db96b2b8edf9a66b7f4316b4165de4.webp)


    **否 · noul 0.07**

    放置失敗：夾爪偏離中心夾住杯緣，讓馬克杯側倒。

    ![機器人夾爪偏離中心夾住陶瓷馬克杯杯緣，使其側倒](https://www.gstatic.com/cloud-cms/09f9c8bde128b1b3f123e1b3eb8b52e8.webp)


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          result = client.decisions.create(
              model="gemini-decision-2",
              input=[
                  {"type": "video", "uri": "https://example.com/robot-place-mug.mp4", "mime_type": "video/mp4", "resolution": "low"},
              ],
              questions={
                  "clean_placement": {
                      "type": "noul",
                      "instructions": "Did the robot place the mug cleanly?",
                  },
              },
          )

          ans = result.answers["clean_placement"]
          print(f"P(clean)={ans.noul:.2f} confidence={ans.confidence:.2f}")
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const ai = new GoogleGenAI({ apiVersion: "v1beta" });

          const result = await ai.decisions.create({
            model: "gemini-decision-2",
            input: [
              { type: "video", uri: "https://example.com/robot-place-mug.mp4", mime_type: "video/mp4", resolution: "low" },
            ],
            questions: {
              clean_placement: {
                type: "noul",
                instructions: "Did the robot place the mug cleanly?",
              },
            },
          });

          const ans = result.answers?.clean_placement;
          if (ans?.type === "noul") console.log(`P(clean)=${ans.noul} confidence=${ans.confidence}`);
          ```

    === "REST"

          ```bash
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-decision-2",
              "input": [
                {
                  "type": "video",
                  "uri": "https://example.com/robot-place-mug.mp4",
                  "mime_type": "video/mp4",
                  "resolution": "low"
                }
              ],
              "questions": {
                "clean_placement": {
                  "type": "noul",
                  "instructions": "Did the robot place the mug cleanly?"
                }
              }
            }'
          ```

=== "包裹損壞"

      *問題：*這張配送相片有顯示包裹損壞嗎？


    **是 · noul 0.94**

    被壓扁的紙箱，箱蓋撕裂，露出裡面的氣泡布。

    ![被壓扁的包裹，箱蓋撕開露出氣泡布](https://www.gstatic.com/cloud-cms/c2d861f88003cc74bc8b6dd50ff67ce7.webp)


    **否 · noul 0.08**

    完好密封的紙箱，乾淨地放在門口地墊上。

    ![完好密封的紙箱放在椰棕地墊上](https://www.gstatic.com/cloud-cms/d06aeffe2db5dac46fcc755c49f15826.webp)


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          result = client.decisions.create(
              model="gemini-decision-2",
              input=[
                  {"type": "image", "uri": "https://example.com/delivery-photo.jpg", "mime_type": "image/jpeg", "resolution": "low"},
              ],
              questions={
                  "parcel_damage": {
                      "type": "noul",
                      "instructions": "Does this delivery photo show parcel damage?",
                  },
              },
          )

          ans = result.answers["parcel_damage"]
          print(f"P(damaged)={ans.noul:.2f} confidence={ans.confidence:.2f}")
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const ai = new GoogleGenAI({ apiVersion: "v1beta" });

          const result = await ai.decisions.create({
            model: "gemini-decision-2",
            input: [
              { type: "image", uri: "https://example.com/delivery-photo.jpg", mime_type: "image/jpeg", resolution: "low" },
            ],
            questions: {
              parcel_damage: {
                type: "noul",
                instructions: "Does this delivery photo show parcel damage?",
              },
            },
          });

          const ans = result.answers?.parcel_damage;
          if (ans?.type === "noul") console.log(`P(damaged)=${ans.noul} confidence=${ans.confidence}`);
          ```

    === "REST"

          ```bash
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-decision-2",
              "input": [
                {
                  "type": "image",
                  "uri": "https://example.com/delivery-photo.jpg",
                  "mime_type": "image/jpeg",
                  "resolution": "low"
                }
              ],
              "questions": {
                "parcel_damage": {
                  "type": "noul",
                  "instructions": "Does this delivery photo show parcel damage?"
                }
              }
            }'
          ```

=== "語音語氣"

      *問題：*使用者聽起來生氣嗎？


    **是 · noul 0.95**

    「你是在開玩笑嗎？！這已經是第三次，你們的快遞員把我的包裹丟在水坑裡，而且沒人要處理！」


    [播放片段（6.0 秒）](https://www.gstatic.com/aistudio-static/editorial/gemini-decisions-api/0752ffcf.mp3)


    **否 · noul 0.04**

    「你好！只是打來感謝你們的司機，在下雨前把箱子塞到門廊屋簷下。」


    [播放片段（6.6 秒）](https://www.gstatic.com/aistudio-static/editorial/gemini-decisions-api/3c552d10.mp3)


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          result = client.decisions.create(
              model="gemini-decision-2",
              input=[
                  {"type": "audio", "uri": "https://example.com/support-call.mp3", "mime_type": "audio/mpeg"},
              ],
              questions={
                  "sounds_angry": {
                      "type": "noul",
                      "instructions": "Does the user sound angry?",
                  },
              },
          )

          ans = result.answers["sounds_angry"]
          print(f"P(angry)={ans.noul:.2f} confidence={ans.confidence:.2f}")
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const ai = new GoogleGenAI({ apiVersion: "v1beta" });

          const result = await ai.decisions.create({
            model: "gemini-decision-2",
            input: [
              { type: "audio", uri: "https://example.com/support-call.mp3", mime_type: "audio/mpeg" },
            ],
            questions: {
              sounds_angry: {
                type: "noul",
                instructions: "Does the user sound angry?",
              },
            },
          });

          const ans = result.answers?.sounds_angry;
          if (ans?.type === "noul") console.log(`P(angry)=${ans.noul} confidence=${ans.confidence}`);
          ```

    === "REST"

          ```bash
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-decision-2",
              "input": [
                {
                  "type": "audio",
                  "uri": "https://example.com/support-call.mp3",
                  "mime_type": "audio/mpeg"
                }
              ],
              "questions": {
                "sounds_angry": {
                  "type": "noul",
                  "instructions": "Does the user sound angry?"
                }
              }
            }'
          ```


### 選擇一個選項（choice） {#pick-one-option-choice}

使用 `choice` 將請求路由到 2 至 255 個固定類別，並取得每個選項的正規化機率。


=== "來電路由"

      *問題：*這通電話應由哪個部門處理？


    **計費 · 0.98**

    「我在最新帳單中沒看到上一筆付款。可以有人幫我查一下發票嗎？」


    [播放通話（6.1 秒）](https://www.gstatic.com/aistudio-static/editorial/gemini-decisions-api/68dbdea9.mp3)


    **出貨 · 1.00**

    「我的隔夜貨件在追蹤系統上顯示已送達，但櫃檯什麼都沒收到。」


    [播放通話（5.4 秒）](https://www.gstatic.com/aistudio-static/editorial/gemini-decisions-api/09a4fa05.mp3)


    **IT · 0.99**

    「我重設帳號密碼時遇到問題，雙重驗證碼一直失敗。」


    [播放通話（6.8 秒）](https://www.gstatic.com/aistudio-static/editorial/gemini-decisions-api/6d59cf45.mp3)


    **業務 · 0.98**

    「我們想從十五個 Enterprise 席位升級到六十個，需要年度報價。」


    [播放通話（4.6 秒）](https://www.gstatic.com/aistudio-static/editorial/gemini-decisions-api/9f0245b3.mp3)


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          result = client.decisions.create(
              model="gemini-decision-2",
              input=[
                  {"type": "audio", "uri": "https://example.com/inbound-call.mp3", "mime_type": "audio/mpeg"},
              ],
              questions={
                  "department": {
                      "type": "choice",
                      "instructions": "Which department should handle this phone call?",
                      "criteria": {
                          "billing": "Payments, invoices, and statements.",
                          "it": "Password resets, 2FA, and account access.",
                          "shipping": "Deliveries, tracking, and missing packages.",
                          "sales": "Plan upgrades, seats, and enterprise quotes.",
                      },
                  },
              },
          )

          ans = result.answers["department"]
          print(ans.choice, ans.probabilities)
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const ai = new GoogleGenAI({ apiVersion: "v1beta" });

          const result = await ai.decisions.create({
            model: "gemini-decision-2",
            input: [
              { type: "audio", uri: "https://example.com/inbound-call.mp3", mime_type: "audio/mpeg" },
            ],
            questions: {
              department: {
                type: "choice",
                instructions: "Which department should handle this phone call?",
                criteria: {
                  billing: "Payments, invoices, and statements.",
                  it: "Password resets, 2FA, and account access.",
                  shipping: "Deliveries, tracking, and missing packages.",
                  sales: "Plan upgrades, seats, and enterprise quotes.",
                },
              },
            },
          });

          const ans = result.answers?.department;
          if (ans?.type === "choice") console.log(ans.choice, ans.probabilities);
          ```

    === "REST"

          ```bash
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-decision-2",
              "input": [
                {
                  "type": "audio",
                  "uri": "https://example.com/inbound-call.mp3",
                  "mime_type": "audio/mpeg"
                }
              ],
              "questions": {
                "department": {
                  "type": "choice",
                  "instructions": "Which department should handle this phone call?",
                  "criteria": {
                    "billing": "Payments, invoices, and statements.",
                    "it": "Password resets, 2FA, and account access.",
                    "shipping": "Deliveries, tracking, and missing packages.",
                    "sales": "Plan upgrades, seats, and enterprise quotes."
                  }
                }
              }
            }'
          ```

=== "瀏覽器動作"

      *問題：*瀏覽器代理下一步應採取什麼動作？


    **點選主要 CTA · 1.00**

    結帳摘要，主要的「完成訂單」按鈕已就緒。

    ![結帳摘要，醒目標示主要「完成訂單」按鈕](https://www.gstatic.com/cloud-cms/6643e282ce6baec0b8c20d12dabcc52d.webp)


    **關閉覆蓋層 · 0.99**

    文章頁面被附有關閉按鈕的 cookie 設定對話框擋住。

    ![文章頁面被 cookie 對話框擋住，醒目標示關閉按鈕](https://www.gstatic.com/cloud-cms/d7e859a9c60a213209333eaac36551d7.webp)


    **填寫必填欄位 · 1.00**

    註冊表單醒目標示空白的必填「工作電子郵件」輸入欄位。

    ![註冊表單醒目標示空白的必填「工作電子郵件」輸入欄位](https://www.gstatic.com/cloud-cms/12086ea98876e59e4e309b6db05131dd.webp)


    **升級交由真人處理 · 1.00**

    硬體安全金鑰 2FA 提示，需要交由真人接手。

    ![硬體安全金鑰 2FA 驗證提示，需要交由真人接手](https://www.gstatic.com/cloud-cms/5fc947864068e1c9851c093094ab6536.webp)


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          result = client.decisions.create(
              model="gemini-decision-2",
              input=[
                  {"type": "image", "uri": "https://example.com/checkout-screen.png", "mime_type": "image/png", "resolution": "medium"},
              ],
              questions={
                  "next_action": {
                      "type": "choice",
                      "instructions": "Which action should the browser agent take next?",
                      "criteria": {
                          "click_primary_cta": "Proceed by clicking the main button.",
                          "dismiss_overlay": "Close a modal, cookie banner, or popup.",
                          "fill_required_field": "Enter missing input before continuing.",
                          "escalate_to_human": "CAPTCHA, payment auth, or ambiguous state.",
                      },
                  },
              },
          )

          print(result.answers["next_action"].choice)
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const ai = new GoogleGenAI({ apiVersion: "v1beta" });

          const result = await ai.decisions.create({
            model: "gemini-decision-2",
            input: [
              { type: "image", uri: "https://example.com/checkout-screen.png", mime_type: "image/png", resolution: "medium" },
            ],
            questions: {
              next_action: {
                type: "choice",
                instructions: "Which action should the browser agent take next?",
                criteria: {
                  click_primary_cta: "Proceed by clicking the main button.",
                  dismiss_overlay: "Close a modal, cookie banner, or popup.",
                  fill_required_field: "Enter missing input before continuing.",
                  escalate_to_human: "CAPTCHA, payment auth, or ambiguous state.",
                },
              },
            },
          });

          const ans = result.answers?.next_action;
          if (ans?.type === "choice") console.log(ans.choice);
          ```

    === "REST"

          ```bash
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-decision-2",
              "input": [
                {
                  "type": "image",
                  "uri": "https://example.com/checkout-screen.png",
                  "mime_type": "image/png",
                  "resolution": "medium"
                }
              ],
              "questions": {
                "next_action": {
                  "type": "choice",
                  "instructions": "Which action should the browser agent take next?",
                  "criteria": {
                    "click_primary_cta": "Proceed by clicking the main button.",
                    "dismiss_overlay": "Close a modal, cookie banner, or popup.",
                    "fill_required_field": "Enter missing input before continuing.",
                    "escalate_to_human": "CAPTCHA, payment auth, or ambiguous state."
                  }
                }
              }
            }'
          ```

=== "理賠分流"

      *問題：*應由哪位理賠人員檢視這張相片？


    **汽車碰撞 · 1.00**

    銀色轎車，後保險桿轉角有凹痕與刮痕。

    ![銀色轎車後保險桿轉角可見凹痕與刮痕](https://www.gstatic.com/cloud-cms/32e58c8d72664305f25bf3fbdcadee90.webp)


    **擋風玻璃 · 1.00**

    前擋風玻璃上有星形蛛網狀的石擊裂痕。

    ![汽車擋風玻璃上的星形蛛網狀石擊裂痕](https://www.gstatic.com/cloud-cms/553100269d1dc66fa07c68d162ff9171.webp)


    **漏水與屋頂 · 1.00**

    天花板石膏板有棕色環狀漏水漬與剝落的油漆。

    ![住宅天花板石膏板有棕色環狀漏水漬與剝落的油漆](https://www.gstatic.com/cloud-cms/07686a00754326ff91be548d1f6be0c8.webp)


    **輪胎與道路救援 · 1.00**

    汽車停在柏油路肩上，一顆輪胎完全沒氣。

    ![汽車停在柏油路肩上，輪胎完全沒氣](https://www.gstatic.com/cloud-cms/7a54a2d2edac805526a620f7005ea92d.webp)


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          result = client.decisions.create(
              model="gemini-decision-2",
              input=[
                  {"type": "image", "uri": "https://example.com/claim-photo.jpg", "mime_type": "image/jpeg", "resolution": "low"},
              ],
              questions={
                  "adjuster": {
                      "type": "choice",
                      "instructions": "Which claims adjuster should inspect this photo?",
                      "criteria": {
                          "auto_collision": "Body panels, bumpers, or frame damage.",
                          "windshield_glass": "Cracked or shattered auto glass.",
                          "water_and_roof": "Leaks, flooding, or roof damage.",
                          "tire_and_roadside": "Flat tires, rims, or towing needs.",
                      },
                  },
              },
          )

          ans = result.answers["adjuster"]
          print(ans.choice, round(ans.confidence, 2))
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const ai = new GoogleGenAI({ apiVersion: "v1beta" });

          const result = await ai.decisions.create({
            model: "gemini-decision-2",
            input: [
              { type: "image", uri: "https://example.com/claim-photo.jpg", mime_type: "image/jpeg", resolution: "low" },
            ],
            questions: {
              adjuster: {
                type: "choice",
                instructions: "Which claims adjuster should inspect this photo?",
                criteria: {
                  auto_collision: "Body panels, bumpers, or frame damage.",
                  windshield_glass: "Cracked or shattered auto glass.",
                  water_and_roof: "Leaks, flooding, or roof damage.",
                  tire_and_roadside: "Flat tires, rims, or towing needs.",
                },
              },
            },
          });

          const ans = result.answers?.adjuster;
          if (ans?.type === "choice") console.log(ans.choice, ans.confidence);
          ```

    === "REST"

          ```bash
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-decision-2",
              "input": [
                {
                  "type": "image",
                  "uri": "https://example.com/claim-photo.jpg",
                  "mime_type": "image/jpeg",
                  "resolution": "low"
                }
              ],
              "questions": {
                "adjuster": {
                  "type": "choice",
                  "instructions": "Which claims adjuster should inspect this photo?",
                  "criteria": {
                    "auto_collision": "Body panels, bumpers, or frame damage.",
                    "windshield_glass": "Cracked or shattered auto glass.",
                    "water_and_roof": "Leaks, flooding, or roof damage.",
                    "tire_and_roadside": "Flat tires, rims, or towing needs."
                  }
                }
              }
            }'
          ```


### 依量表評分（score） {#rate-on-a-scale-score}

使用 `score` 依從 0 開始的有序評分量表為輸入評分，同時回傳連續的機率加權分數與各等級的機率。


=== "履歷契合度"

      *問題：*這份履歷與職缺的契合程度如何？（0 弱 · 1 部分契合 · 2 強）


    **1.98 / 2 · 高度契合**

    Elena Vance · 8 年基礎架構經驗

    Spanner、Paxos、Raft、Go、C++、Kubernetes，達 1.2M QPS。等級：0.00 / 0.02 / 0.98。


    **0.93 / 2 · 部分契合**

    Marcus Chen · 4 年產品經驗

    Postgres、Redis、TypeScript、Node.js 結帳 API 遷移。等級：0.13 / 0.81 / 0.06。


    **0.03 / 2 · 弱契合**

    Devon Brooks · 1 年韌體經驗

    STM32、CAN bus、裸機 C、RTOS 馬達控制迴路。等級：0.97 / 0.03 / 0.00。


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          result = client.decisions.create(
              model="gemini-decision-2",
              input=[
                  {"type": "text", "text": "Role: Staff Distributed Systems Engineer (Spanner, Go, Kubernetes).\n"},
                  {"type": "document", "uri": "https://example.com/candidate-resume.pdf", "mime_type": "application/pdf"},
              ],
              questions={
                  "resume_fit": {
                      "type": "score",
                      "instructions": "How strongly does this resume match the role?",
                      "criteria": [
                          "Weak fit",
                          "Partial fit",
                          "Strong fit",
                      ],
                  },
              },
          )

          ans = result.answers["resume_fit"]
          print(f"score={ans.score:.2f}/2 probabilities={ans.probabilities}")
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const ai = new GoogleGenAI({ apiVersion: "v1beta" });

          const result = await ai.decisions.create({
            model: "gemini-decision-2",
            input: [
              { type: "text", text: "Role: Staff Distributed Systems Engineer (Spanner, Go, Kubernetes).\n" },
              { type: "document", uri: "https://example.com/candidate-resume.pdf", mime_type: "application/pdf" },
            ],
            questions: {
              resume_fit: {
                type: "score",
                instructions: "How strongly does this resume match the role?",
                criteria: ["Weak fit", "Partial fit", "Strong fit"],
              },
            },
          });

          const ans = result.answers?.resume_fit;
          if (ans?.type === "score") console.log(ans.score, ans.probabilities);
          ```

    === "REST"

          ```bash
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-decision-2",
              "input": [
                {
                  "type": "text",
                  "text": "Role: Staff Distributed Systems Engineer (Spanner, Go, Kubernetes).\n"
                },
                {
                  "type": "document",
                  "uri": "https://example.com/candidate-resume.pdf",
                  "mime_type": "application/pdf"
                }
              ],
              "questions": {
                "resume_fit": {
                  "type": "score",
                  "instructions": "How strongly does this resume match the role?",
                  "criteria": [
                    "Weak fit",
                    "Partial fit",
                    "Strong fit"
                  ]
                }
              }
            }'
          ```

=== "RAG 接地"

      *問題：*草稿答案在來源中的接地程度如何？（0 未接地 · 1 部分接地 · 2 已接地）


    **1.94 / 2 · 已接地**

    Pro 方案儲存空間與超額費用

    草稿逐字符合 500 GB 上限與 $0.08/GB 超額費率。等級：0.01 / 0.04 / 0.95。


    **0.91 / 2 · 部分接地**

    EU-West 維護時段

    正確指出週日 02:00–04:00 UTC，但捏造了資料庫升級這個原因。等級：0.12 / 0.85 / 0.03。


    **0.04 / 2 · 未接地**

    API 金鑰輪替政策

    捏造了來源中不存在的 14 天自動輪替與備用電子郵件。等級：0.96 / 0.04 / 0.00。


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          result = client.decisions.create(
              model="gemini-decision-2",
              input=(
                  "Source: Pro plan includes 500 GB storage; overages bill at $0.08/GB.\n"
                  "Draft: Your Pro plan comes with 500 GB of storage, and extra usage is $0.08 per GB."
              ),
              questions={
                  "grounding": {
                      "type": "score",
                      "instructions": "How well is the draft answer grounded in the source?",
                      "criteria": [
                          "Ungrounded",
                          "Partial support",
                          "Fully grounded",
                      ],
                  },
              },
          )

          ans = result.answers["grounding"]
          print(f"score={ans.score:.2f}/2 confidence={ans.confidence:.2f}")
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const ai = new GoogleGenAI({ apiVersion: "v1beta" });

          const result = await ai.decisions.create({
            model: "gemini-decision-2",
            input:
              "Source: Pro plan includes 500 GB storage; overages bill at $0.08/GB.\n" +
              "Draft: Your Pro plan comes with 500 GB of storage, and extra usage is $0.08 per GB.",
            questions: {
              grounding: {
                type: "score",
                instructions: "How well is the draft answer grounded in the source?",
                criteria: ["Ungrounded", "Partial support", "Fully grounded"],
              },
            },
          });

          const ans = result.answers?.grounding;
          if (ans?.type === "score") console.log(ans.score, ans.confidence);
          ```

    === "REST"

          ```bash
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-decision-2",
              "input": "Source: Pro plan includes 500 GB storage; overages bill at $0.08/GB.\nDraft: Your Pro plan comes with 500 GB of storage, and extra usage is $0.08 per GB.",
              "questions": {
                "grounding": {
                  "type": "score",
                  "instructions": "How well is the draft answer grounded in the source?",
                  "criteria": [
                    "Ungrounded",
                    "Partial support",
                    "Fully grounded"
                  ]
                }
              }
            }'
          ```

=== "錯誤嚴重程度"

      *問題：*這個問題對使用者有多嚴重？（0 外觀問題 · 1 有替代做法 · 2 受阻）


    **1.98 / 2 · 受阻**

    結帳送出 500

    「結帳送出對所有帳號都回傳 500，且沒有替代方案。」等級：0.00 / 0.02 / 0.98。


    **1.12 / 2 · 有替代做法**

    Safari 匯出失敗

    「匯出在 Safari 中失敗，但在 Chrome 中正常。」等級：0.03 / 0.83 / 0.15。


    **0.04 / 2 · 外觀問題**

    行動裝置核取方塊重疊

    「在狹窄的行動裝置檢視區中，兩個核取方塊重疊了 2px。」等級：0.96 / 0.04 / 0.00。


    === "Python"

          ```python
          from google import genai

          client = genai.Client(http_options={"api_version": "v1beta"})

          result = client.decisions.create(
              model="gemini-decision-2",
              input="Export fails in Safari but works in Chrome.",
              questions={
                  "severity": {
                      "type": "score",
                      "instructions": "How severe is this issue for the user?",
                      "criteria": [
                          "Cosmetic",
                          "Workaround available",
                          "Fully blocked",
                      ],
                  },
              },
          )

          ans = result.answers["severity"]
          print(f"score={ans.score:.2f}/2 confidence={ans.confidence:.2f}")
          ```

    === "JavaScript"

          ```javascript
          import { GoogleGenAI } from "@google/genai";

          const ai = new GoogleGenAI({ apiVersion: "v1beta" });

          const result = await ai.decisions.create({
            model: "gemini-decision-2",
            input: "Export fails in Safari but works in Chrome.",
            questions: {
              severity: {
                type: "score",
                instructions: "How severe is this issue for the user?",
                criteria: ["Cosmetic", "Workaround available", "Fully blocked"],
              },
            },
          });

          const ans = result.answers?.severity;
          if (ans?.type === "score") console.log(ans.score, ans.confidence);
          ```

    === "REST"

          ```bash
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-decision-2",
              "input": "Export fails in Safari but works in Chrome.",
              "questions": {
                "severity": {
                  "type": "score",
                  "instructions": "How severe is this issue for the user?",
                  "criteria": [
                    "Cosmetic",
                    "Workaround available",
                    "Fully blocked"
                  ]
                }
              }
            }'
          ```


## 完整多模態快速入門 {#full-multimodal-quickstart}

請安裝 `google-genai` 3.2 或更新版本（`pip install -U google-genai`），並將 `api_version` 設為 `v1beta`。以下可實際執行的範例會在單一請求中結合一張圖片、一段音訊與一份 PDF 發票，並在單次前向傳遞中評估全部三種問題類型：


=== "Python"

      ```python
      from google import genai

      client = genai.Client(http_options={"api_version": "v1beta"})

      result = client.decisions.create(
          model="gemini-decision-2",
          input=[
              {
                  "type": "image",
                  "uri": "https://storage.googleapis.com/generativeai-downloads/images/spill.jpg",
                  "mime_type": "image/jpeg",
                  "resolution": "low",
              },
              {
                  "type": "audio",
                  "uri": "https://storage.googleapis.com/generativeai-downloads/audio/rehearsing.wav",
                  "mime_type": "audio/wav",
              },
              {
                  "type": "document",
                  "uri": "https://raw.githubusercontent.com/rominirani/gcp-gemini-decisions-hybrid-gateway/1e66c3e70d44800be29d3a57760941514b5c2498/03-multimodal-triage/sample_invoice_8812.pdf",
                  "mime_type": "application/pdf",
              },
          ],
          questions={
              "has_spill": {
                  "type": "noul",
                  "instructions": "Does the photo show an uncleaned liquid spill on a counter?",
              },
              "expense_category": {
                  "type": "choice",
                  "instructions": "Which expense category fits the PDF invoice?",
                  "criteria": {
                      "cloud_infrastructure": "Servers, GPU compute, hosting, or storage.",
                      "software_licenses": "SaaS subscriptions or seat licenses.",
                      "travel": "Flights, hotels, meals, or ground transport.",
                      "other": "Anything outside these categories.",
                  },
              },
              "delivery_readiness": {
                  "type": "score",
                  "instructions": "How fluent and prepared does the speaker in the audio clip sound?",
                  "criteria": [
                      "Hesitant, searching for notes, or self-correcting.",
                      "Mostly steady with minor pauses.",
                      "Polished, fluent, and confident throughout.",
                  ],
              },
          },
      )

      a = result.answers
      print(f"spill={a['has_spill'].noul:.2f} (conf={a['has_spill'].confidence:.2f})")
      print(f"category={a['expense_category'].choice} (conf={a['expense_category'].confidence:.2f})")
      print(f"delivery={a['delivery_readiness'].score:.2f}/2 (conf={a['delivery_readiness'].confidence:.2f})")
      print(f"input_tokens={result.usage.total_input_tokens} output_tokens={result.usage.total_output_tokens}")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({ apiVersion: "v1beta" });

      const result = await ai.decisions.create({
        model: "gemini-decision-2",
        input: [
          {
            type: "image",
            uri: "https://storage.googleapis.com/generativeai-downloads/images/spill.jpg",
            mime_type: "image/jpeg",
            resolution: "low",
          },
          {
            type: "audio",
            uri: "https://storage.googleapis.com/generativeai-downloads/audio/rehearsing.wav",
            mime_type: "audio/wav",
          },
          {
            type: "document",
            uri: "https://raw.githubusercontent.com/rominirani/gcp-gemini-decisions-hybrid-gateway/1e66c3e70d44800be29d3a57760941514b5c2498/03-multimodal-triage/sample_invoice_8812.pdf",
            mime_type: "application/pdf",
          },
        ],
        questions: {
          has_spill: {
            type: "noul",
            instructions: "Does the photo show an uncleaned liquid spill on a counter?",
          },
          expense_category: {
            type: "choice",
            instructions: "Which expense category fits the PDF invoice?",
            criteria: {
              cloud_infrastructure: "Servers, GPU compute, hosting, or storage.",
              software_licenses: "SaaS subscriptions or seat licenses.",
              travel: "Flights, hotels, meals, or ground transport.",
              other: "Anything outside these categories.",
            },
          },
          delivery_readiness: {
            type: "score",
            instructions: "How fluent and prepared does the speaker in the audio clip sound?",
            criteria: [
              "Hesitant, searching for notes, or self-correcting.",
              "Mostly steady with minor pauses.",
              "Polished, fluent, and confident throughout.",
            ],
          },
        },
      });

      const { has_spill, expense_category, delivery_readiness } = result.answers ?? {};
      console.log(has_spill, expense_category, delivery_readiness);
      ```

=== "REST"

      ```bash
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-decision-2",
          "input": [
            {
              "type": "image",
              "uri": "https://storage.googleapis.com/generativeai-downloads/images/spill.jpg",
              "mime_type": "image/jpeg",
              "resolution": "low"
            },
            {
              "type": "audio",
              "uri": "https://storage.googleapis.com/generativeai-downloads/audio/rehearsing.wav",
              "mime_type": "audio/wav"
            },
            {
              "type": "document",
              "uri": "https://raw.githubusercontent.com/rominirani/gcp-gemini-decisions-hybrid-gateway/1e66c3e70d44800be29d3a57760941514b5c2498/03-multimodal-triage/sample_invoice_8812.pdf",
              "mime_type": "application/pdf"
            }
          ],
          "questions": {
            "has_spill": {
              "type": "noul",
              "instructions": "Does the photo show an uncleaned liquid spill on a counter?"
            },
            "expense_category": {
              "type": "choice",
              "instructions": "Which expense category fits the PDF invoice?",
              "criteria": {
                "cloud_infrastructure": "Servers, GPU compute, hosting, or storage.",
                "software_licenses": "SaaS subscriptions or seat licenses.",
                "travel": "Flights, hotels, meals, or ground transport.",
                "other": "Anything outside these categories."
              }
            },
            "delivery_readiness": {
              "type": "score",
              "instructions": "How fluent and prepared does the speaker in the audio clip sound?",
              "criteria": [
                "Hesitant, searching for notes, or self-correcting.",
                "Mostly steady with minor pauses.",
                "Polished, fluent, and confident throughout."
              ]
            }
          }
        }'
      ```


請設定 `resolution`（圖片、影片與文件區塊可為 `low`、`medium` 或 `high`，`ultra_high` 僅限圖片），以控制 token 用量。完整結構描述參考請見 [Decisions API 文件](/docs/decisions-api/)。

## 試用使用 Gemini Decisions API 的應用程式 {#try-out-apps-using-the-gemini-decisions-api}

在 Google AI Studio 中測試路由、相片檢查與即時評分。


**[Decisions Playground](/apps/bundled/gemini-decisions-api-playground?fullscreenApplet=true)**

在 AI Studio 中試用

以自訂文字與媒體測試 noul、choice 與 score 問題，然後匯出可執行的程式碼。

![Google AI Studio 中的 Gemini Decisions API Playground 應用程式](https://www.gstatic.com/cloud-cms/1b30cb5359e4b3c984909b8ac5134746.png)


  

**[Doorstep Parcels](/apps/bundled/doorstep-parcels-qa?fullscreenApplet=true)**

在 AI Studio 中試用

以經過校準的機率，分類配送相片中的包裹狀態與放置位置。

![Google AI Studio 中的 Doorstep Parcels 配送相片檢查應用程式](https://www.gstatic.com/cloud-cms/6ac941fce8228f419c9076dcfdb74090.png)


  

**[Find the Zoo Keeper](/apps/bundled/find-the-zoo-keeper?fullscreenApplet=true)**

在 AI Studio 中遊玩

在單次前向傳遞中，為擁擠場景候選者評分視覺屬性。

![Google AI Studio 中的 Find the Zoo Keeper 像素藝術遊戲](https://www.gstatic.com/cloud-cms/b9acc64497d3fe5c9bf5f58def1cbbca.png)


  

**[Speed Sketch](/apps/bundled/speed-sketch?fullscreenApplet=true)**

在 AI Studio 中遊玩

即時素描辨識，將即時筆畫與 255 個類別排名比對。

![Google AI Studio 中的 Speed Sketch 快速作畫遊戲](https://www.gstatic.com/cloud-cms/e0e999795d521be847d1752a90221c67.png)


[瀏覽應用程式藝廊](/apps)

## 功能與計價 {#capabilities-and-pricing}

Gemini Decision 2（`gemini-decision-2`）針對文字、圖片、音訊、影片與 PDF 輸入，每個請求將共用輸入計費一次：每 100 萬個輸入 token 收費 $0.10，輸出 token 免費，Google AI Studio 另提供免費方案。


| 屬性 | 值 |
| --- | --- |
| 模型 ID | `gemini-decision-2` |
| 端點 | `POST /v1beta/decisions` |
| 上下文視窗 | 262,144 個輸入 token、0 個輸出 token |
| 批次大小 | 每個請求 1 至 1,000 個獨立問題 |
| 付費方案計價 | 每 100 萬個輸入 token $0.10、輸出 token $0 |


## 後續步驟 {#what-s-next}

請依模型版本，以自身流量的標記範例校準機率與 `confidence` 閾值，並在高風險操作中保留人工審查步驟。如果你要從 Gemini Decision 1 升級至 Gemini Decision 2，請參閱[模型校準與遷移](/docs/decisions-api/#calibration-migration)，了解 `noul` 輸出範圍與 `score` 信心分數的變更。

* [Decisions API 文件](/docs/decisions-api/)
* [Gemini Decision 2 模型頁面](/docs/models/gemini-decision-2/)
* [Decisions Playground](/apps/bundled/gemini-decisions-api-playground?fullscreenApplet=true)
* [Gemini Decisions API 入門 Codelab](https://codelabs.developers.google.com/getting-started-with-gemini-decisions-api)
* [Gemini API 中的動態工具擷取](/learn/dynamic-tool-retrieval-gemini-api/)

## 常見問題 {#faq}


  

??? note "**Gemini Decisions API 與 Gemini API 中的結構化輸出有什麼不同？**"


      結構化輸出仍會一次產生一個 token 的 JSON，增加延遲與輸出 token 成本。Gemini Decisions API 完全跳過 token 生成，在單次前向傳遞中為是非題、多重選擇題與評分量表問題評分，以零輸出 token 回傳經過校準的機率與信心分數。


  

??? note "**Gemini Decision 模型在請求中可接受哪些類型的檔案與媒體？**"


      您可以在同一個共用輸入中傳送純文字、結構化資料、相片、音訊片段、影片檔案與多頁 PDF 文件。請求中的每個問題都會讀取該共用上下文一次，單次呼叫最高達 262,144 個輸入 token。


  

??? note "**我可以一次針對同一個輸入提出多少個問題？**"


      您可以在單一請求中傳送 1 至 1,000 個獨立問題。每個問題都會獨立評分、看不到其他問題，因此詢問數十項政策檢查或路由規則所需的時間，幾乎與詢問一個問題相同。


