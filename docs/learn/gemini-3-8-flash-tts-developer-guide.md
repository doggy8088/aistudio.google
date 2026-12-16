# Gemini 3.8 Flash TTS：開發者指南


**試用 Speech Playground**

以你自己的提示詞與標籤，互動式測試 Gemini 3.8 Flash TTS。

[開啟 Playground](/generate-speech?model=gemini-3.8-flash-tts)


### 重點一覽 {#at-a-glance}

  * 2 個新模型（Flash TTS 與 Flash-Lite TTS）
  * Voice Design 與 30 秒複製
  * 獨立的聲音爆發 `<tags>`
  * 雙說話者場景與 |backchanneling|
  * 支援 130 種語言

### 模型 {#models}

  * `gemini-3.8-flash-tts`（`gemini-3.8-flash-tts`）- 最適合錄音室等級的細膩表現、聲音設計、帶附和回應的雙說話者場景，以及長篇敘事的穩定性。
  * `gemini-3.8-flash-lite-tts`（`gemini-3.8-flash-lite-tts`）- 高輸送量，可直接取代 gemini-3.1-flash-tts-preview。針對速度、成本與語音代理最佳化。

  

**相關資源**

**[語音生成指南](/docs/speech-generation/)**

完整的 REST、JS 與 Python API 參考文件


  

**[Voice Design 指南](/docs/voice-design/)**

描述並合成可重複使用的自訂聲音


  

**[聲音複製指南](/docs/voice-replication/)**

以 30 秒參考片段複製聲音


  

**[TTS Colab](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_TTS.ipynb)**

TTS 入門食譜


**Gemini 3.8 Flash TTS**（`gemini-3.8-flash-tts`）與 **Gemini 3.8 Flash-Lite TTS**（`gemini-3.8-flash-lite-tts`）是我們在 Gemini API 中最新的文字轉語音模型。它們讓你用文字描述設計自訂聲音、逐句指導演出的呈現方式，並安排帶有重疊反應的逼真雙說話者對話。我們也新增了聲音複製的支援、將聲音庫從 30 個擴充到 2,000 多個，現在你還能透過提示詞加入笑聲、咳嗽與嘆息等逼真的對話質感。

在本指南中，我們將介紹新模型的運作方式、與 `gemini-3.1-flash-tts-preview` 相比有哪些改變，並分享大量提示詞範例，示範如何駕馭聲音、情緒與時機。

## 我們的全新 TTS 模型說明 {#our-new-tts-models-explained}

兩個模型使用完全相同的 API 結構與提示格式，因此只要更換模型字串就能互相切換。

* **gemini-3.8-flash-tts——適合創意與錄音室工作：** 專為錄音室等級的聲音品質與跨 **130 種語言**的豐富演技打造。它在 [Hume AI 的 Voice Design Benchmark](https://www.hume.ai/rw-voice-eq) 上以 71.4 分拿下整體第一，並在地區口音建模方面領先。適合細膩的情緒演出、自訂聲音設計、地區或少數方言、帶附和回應的雙說話者場景，或需要全程保持聲音穩定的長篇音訊生成。

* **gemini-3.8-flash-lite-tts——快速且具成本效益：** 我們的高輸送量主力，支援 **101 種語言**，也是我們建議從 `gemini-3.1-flash-tts-preview` 直接升級的選擇。它在 Hume AI 的整體品質指數中排名第二、僅次於 Flash TTS，而運作成本更低。適合即時語音代理、客服機器人、朗讀功能與大量配音。


!!! info " "

      **Info：經驗法則**

      一般而言，請將 Gemini 3.8 Flash-Lite TTS 作為 gemini-3.1-flash-tts-preview 的預設直接替代選擇。當你的應用程式需要錄音室等級的演出細膩度、帶附和回應的多說話者對話、方言演出，或長篇敘事的穩定性時，再改用 Gemini 3.8 Flash TTS。


## 將劇本與指導分開 {#separating-the-script-from-the-direction}

如果你用過 `gemini-3.1-flash-tts-preview`，可能習慣在逐字稿正上方寫一大段「Audio Profile」和「Director's Notes」。這種做法雖然彈性十足，但把指示和對話放在同一個字串中有個缺點：只要提示詞稍有歧義，模型可能不小心把舞台指示唸出來（*「Say cheerfully: Hello!」*），或聲音在較長的段落中慢慢走樣。

在 Gemini 3.8 TTS 中，text 欄位被嚴格視為逐字稿。你放進 text 的任何內容都會被唸出來，唯一的例外是 `<angle brackets>` 形式的行內聲音標籤，以及 `|pipes|` 形式的附和回應。

與其把所有東西塞進逐字稿，不如把提示詞乾淨地拆成三個部分：

1. **選角（voice）：** 由誰來說話。你可以從 30 個錄音室聲音中挑選（例如 Puck、Kore 或 Algenib）、在我們的 Extended Voice Library 中搜尋 2,000 多個地區聲音、用一段 30 秒的片段複製聲音，或用文字提示詞透過 **Voice Design** 生成全新的聲音。
2. **指導（`speech_metadata.style`）：** 台詞如何呈現。你可以透過附加在每個回合上的獨立 style 欄位傳入情緒、節奏與語氣（例如「whispered urgently」或「bored and monotone」）。
3. **台詞與標點（text）：** 他們說的話，再加上用尖括號標在確切發生位置的即時非語言聲音，例如 `<sigh>`、`<laugh>`、`<breath>` 或 `<short pause>`。

## 從零設計聲音 {#designing-voices-from-scratch}

**Voice Design**（`POST /v1beta/voices`，搭配 `type="prompted"`）讓你用白話英文描述一個聲音，並將它存成專案中可重複使用的 `voice_...` ID，不必在每次 API 呼叫時重送一長串角色描述。

撰寫新聲音的提示詞時，重點應放在**說話者是誰**（年齡、音色、音高、地區口音與基本說話節奏），而不是一時的情緒。以下是幾個聲音設計提示詞範例，以及讓它們栩栩如生的示範台詞：

**反派貴婦——聲音設計提示詞：**「無聊的貴族反派貴婦，口齒清晰銳利如切割玻璃，冰冷的低音域，拖著長腔說話」


你組織的這場小叛亂還真迷人，真的。`<sigh>` 在把血流滿我的鑲木地板之前，先把靴子擦乾淨。

  

[反派貴婦](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/fb110061.mp3)


**拍賣官——聲音設計提示詞：**「一位 50 多歲中段、資深的肯塔基鄉村拍賣官。靈活、共鳴十足、帶鄉村腔調的男中音，語速快如閃電且節奏分明，音高彈性跳躍，橫膈膜投射力道十足。」


`<breath>` 好，我這邊有兩百五，現在三百，給我三百二十五，後面三百二十五，有沒有三百五——`<short pause>` 成交！賣給那位戴草帽的紳士！

  

[拍賣官](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/2d5d89e0.mp3)


**飛行控制——聲音設計提示詞：**「一位 1969 年休士頓 NASA 的資深飛行主任，40 歲出頭。清晰、堅定的德州中西部男中音，耳機麥克風的中頻聚焦緊密，技術用語精準俐落，在極端壓力下依然鎮定自若。」


`<breath>` 所有飛行控制員，這裡是飛行主任。聽好了。`<short pause>` 導引組，距離動力下降點火還有三十秒。Retro，你們 GO。FIDO，你們 GO。`<short pause>` Eagle，休士頓——你們可以登陸了，完畢。

  

[飛行主任](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/f8bb30d9.mp3)


**1938 年新聞短片播報員——聲音設計提示詞：**「一位 1930 年代中大西洋口音的新聞短片評論員。嘹亮、位置靠前的戲劇化男高音，r 音顫得清晰有力，短促有力的斷奏措辭，帶有老式鋁帶麥克風的中頻投射感。」


「快訊！`<short pause>` 從帝國大廈上空的雲層，到蒙地卡羅閃閃發光的港灣——`<breath>` 明日的流線型時代已經到來！」

  

[1930 年代新聞短片](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/3bfa80e3.mp3)


!!! info " "

      **Info：需要立刻有特定口音嗎？**

      在從零設計聲音之前，我們建議你先瀏覽或篩選 **Extended Voice Library**（`client.voices.list()`），其中包含超過 2,000 個現成聲音，涵蓋墨西哥西班牙語、巴西葡萄牙語、埃及阿拉伯語與蘇格蘭英語等地區變體。


一般來說，我們建議先用空的 style 測試你的逐字稿。大多數請求完全不需要指導，因為 Gemini 3.8 TTS 會讀取標點、上下文與聲音本身的性格。當需要更強烈的情緒與變化時，將 `speech_metadata.style` 與行內 `<tags>` 結合，將徹底改變演出效果。

我們以 Algenib 預建聲音（一個略帶沙啞的男聲）為例，給它完全相同的一句台詞，只改變 style 欄位與行內標籤：

**基準——Style：** *（空）*


「我剛打開信封，我想你不會相信裡面有什麼。」

  

[基準（style 為空）](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/ea827b77.mp3)


設定 `speech_metadata.style` 後，模型會調整整句話的音高、能量與語調：

**狂喜——Style：**「狂喜、喘不過氣的不敢置信，帶著喜悅的聲音微笑」


`<gasp>` 我剛打開信封，`<laugh>` 我想你不會相信裡面有什麼！

  

[狂喜](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/ebabeb01.mp3)


**驚慌——Style：**「驚慌、偏執的耳語，說話速度很快」


`<breath>` 我剛打開信封，`<pause>` 我想你不會相信裡面有什麼

  

[驚慌](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/330f543a.mp3)


**挫敗——Style：**「徹底挫敗、平淡單調、毫無能量」


`<sigh>` 我剛打開信封，`<groan>` 我想你不會相信裡面有什麼。

  

[挫敗](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/0898715c.mp3)


**恐懼——Style：**「恐懼、顫抖的聲音，因害怕而後退」


`<gasp>` 我剛打開信封，`<whimper>` 我想你不會相信裡面有什麼。

  

[恐懼](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/d875f141.mp3)


## 以多段回合在場景中途切換語氣 {#switching-tones-mid-scene-with-multi-part-turns}

由於 `speech_metadata` 是附加在輸入清單的每個部分上，你可以在句子中途改變呈現方式——例如從輕聲耳語轉為大聲喊叫，再回到正常音量——只要把台詞拆成同一位說話者連續的三個部分：

### 多段語氣轉換 {#multi-part-tone-transition}

**第一部分：** *「壓低聲音、充滿敬畏的野生動物紀錄片式耳語」*
「我們必須完全靜止不動……`<breath>` 獅子距離我們不到四英尺……」

**第二部分：** *「大聲、驚慌的尖叫，音量開到最大」*
「`<gasp>` 牠朝我們衝過來了！`<argh>` 快上車！！！！」

**第三部分：** *「喘不過氣，略受驚嚇」*
`<pant>` 當我們在車輛的安全位置觀察時……`<throat-clearing>` 大自然收回了牠的領地。


**野生動物紀錄片語氣轉換示範**

[第一部分：獅子](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/e4d32076.mp3)


  

[第二部分：衝鋒](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/3660ff55.mp3)


  

[第三部分：逃脫](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/ca715062.mp3)


## 以聲音爆發、停頓與發音增添人味質感 {#adding-human-texture-with-vocal-bursts-pauses-and-pronunciation}

行內尖括號標籤（`<...>`）會在你放置的確切字詞位置觸發非語言聲音。與塑造整個回合的 style 不同，行內標籤只發生一次就結束。

### 劇本中值得一試的常用 `<tags>` {#common-tags-to-try-in-your-scripts}

* **呼吸：** `<breath>`、`<heavy breath>`、`<exhales>`、`<pant>`、`<sigh>`
* **笑聲：** `<laugh>`、`<chuckle>`、`<giggle>`、`<snicker>`、`<cackle>`
* **反應：** `<gasp>`、`<cough>`、`<sneeze>`、`<throat-clearing>`、`<snort>`
* **聲音：** `<sob>`、`<cry>`、`<whimper>`、`<groan>`、`<yawn>`
* **停頓：** `<short pause>`、`<long pause>`、`<tsk>`、`<argh>`

以下是行內標籤、大寫字母、標點（`...`）與 `/IPA/` 在實際劇本中如何搭配運作：

**ASMR——Style：**「ASMR，輕聲耳語」


今天我們要開箱我們全新的 Gemini 發表 `<breath>` 我們一起來看看吧，好嗎？

  

[ASMR 耳語](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/99809258.mp3)


**喜劇式挽回——Style：**「沉著、正式的新聞主播，努力忍住不笑」


在地方新聞方面，市長獲獎的豬正式被命名為……`<snicker>` 不好意思，`<throat-clearing><hehe>` ……被命名為 Chris… P… Bacon。`<chuckle>` 抱歉，`<laugh>` 我們來看天氣。

  

[新聞主播失誤](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/1f46373b.mp3)


**以** **國際音標自訂發音**

如果劇本中包含棘手的專有名詞、奇幻名稱或技術縮寫，可以把該字詞替換成國際音標拼寫，或在其後加上以 /斜線/ 包起的國際音標拼寫：


讓我向你介紹我的同事 /niːv/ 和 /ʃɪˈvɔːn/。

  

[國際音標發音](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/ae3a7437.mp3)


!!! info " "

      **Info：行內標籤的語言規則**

      即使生成西班牙語、日語或印地語等非英語語言的語音，也務必讓 `<laugh>` 或 `<sigh>` 等行內標籤保持英文。


## 雙說話者對話與豎線附和回應 {#two-speaker-dialogue-pipe-backchanneling}

使用 `gemini-3.8-flash-tts`，你可以在單一 API 呼叫中安排雙說話者場景，使用 `generation_config.speech_config.speakers`。兩個聲音保持鮮明區別、對彼此的節奏做出反應，並自然地交接回合。

想讓音訊更引人入勝、更逼真，你可以加入**聽者附和回應**，不必把句子切成一小段一小段的回合。當你在說話者 A 的逐字稿中用豎線包起 1–3 個字（`|mhm|`、`|oh really?|`、`|wait|`、`|yeah|`）時，**說話者 B 會同時在背景說出那個反應**，而說話者 A 繼續說話。

### 範例場景：「The Heist」 {#example-scene-the-heist}

**回合 1：Maya**（聲音：`Aoede` · *「密謀般、講故事的 Podcast 主持人」*）
「所以警衛在午夜巡查藝廊 |uh-huh|，而那幅畫還好端端地掛在牆上。」

**回合 2：Liam**（聲音：`Puck` · *「好奇、身體前傾」*）
「等等，所以動態警報從來沒響過？|not once| 那他們是怎麼把畫弄出大樓的？」

**回合 3：Maya**（聲音：`Aoede` · *「覺得好笑、逐步鋪陳到揭曉」*）
「`<chuckle>` 他們不是半夜偷運出去的。|wait, what?| 他們早上九點穿上維修連身服 |no way|，就這樣從正門把畫抬了出去。」


**雙說話者對話：The Heist**

雙說話者對話場景，包含自然的回合交接、重疊的笑聲，以及豎線中的聽者附和回應。

  

[The Heist（Maya 與 Liam）](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/0db3655b.mp3)


你甚至可以在同一句台詞中使用多個豎線區塊，讓兩位說話者互相插話，或齊聲倒數：

「好，數到三 |ready| 一、二、三——|happy birthday!| 生日快樂！」


**重疊附和回應：「Happy Birthday!」**

兩位說話者重疊說話，使用多個豎線區塊齊聲倒數。

  

[Happy Birthday 齊聲](https://www.gstatic.com/aistudio-static/editorial/gemini-3-8-flash-tts-developer-guide/7b7ac424.mp3)


## 開始打造 {#start-building}

準備好在自己的應用程式中試試這些聲音了嗎？你可以在 [Google AI Studio Speech Playground](/generate-speech?model=gemini-3.8-flash-tts) 中互動式地設計自訂聲音並測試多說話者劇本，或前往[語音生成開發者指南](/docs/speech-generation/)查看完整的程式碼範例，以及 [Voice Design](/docs/voice-design/) 和[聲音複製](/docs/voice-replication/)的專屬指南。如果你要將現有應用程式從 `gemini-3.1-flash-tts-preview` 升級，請查看[遷移指南](/docs/speech-generation/#migration)，其中有更新請求的逐步說明：


**開始以 Gemini 3.8 指導語音**

在 Google AI Studio 中設計自訂聲音、混搭行內標籤，或生成逼真的雙說話者對話。

[開啟 Speech Playground](/generate-speech?model=gemini-3.8-flash-tts)



