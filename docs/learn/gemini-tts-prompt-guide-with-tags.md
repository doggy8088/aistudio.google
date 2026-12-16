# 如何為 Gemini 3.1 的文字轉語音模型下提示詞


[在 Playground 中探索](https://aistudio.google.com/app/generate-speech?model=gemini-3.1-flash-tts-preview)


### 模型 {#models}

  * `gemini-3.1-flash-tts-preview` - 模型

  

**1,211**

Elo 分數


  

**70+**

種語言


  

**資源**

**[文件](/docs/models/gemini-3.1-flash-tts-preview/)**

API 參考文件與入門指南


  

**[模型卡](https://deepmind.google/models/model-cards/gemini-3-1-flash-audio/)**

技術細節與功能


`gemini-3.1-flash-tts-preview` 開箱即能原生理解逐字稿，判斷你的文字應該如何唸出來。沒有額外提示的簡單逐字稿，聽起來就很自然。但 3.1 Flash TTS 也附帶了能讓你引導它的工具。

你可以給模型充分的上下文，例如一份音訊設定檔：誰在說話、他們如何說話、他們的聲音聽起來如何等等。你也可以描述場景：他們在哪裡、在做什麼、周圍的環境，並提供任何額外的「導演筆記」來引導演出。模型會運用這些資訊，生成在該情境下聽起來恰如其分的語音。

你現在也可以使用標籤，來控制逐字稿特定部分的唸法。標籤是像 [whispers] 或 [laughs] 這樣的行內修飾詞，讓你能細緻地控制唸法。你可以用它們改變一句台詞或一段逐字稿的語氣、節奏與情緒氛圍。你也可以用它們為演出加入插話和一些其他的非語言聲音，例如 [cough]、[sighs] 或 [gasp]。

你能使用的標籤沒有任何限制。你可以在那些 [] 括號裡放進各種創意內容，模型永遠會盡力理解並詮釋它們。

## 簡單的逐字稿與創意標籤 {#simple-transcripts-and-creative-tags}

為了展示光靠標籤就能得到多大的變化，這裡有一組範例，每個範例說的都是同一句話、使用同一個聲音，但唸法會依我所用的標籤而改變。我選了 Algenib 語音，一個略帶沙啞的男聲。

這是沒有標籤時的聲音：


Hey there, I'm a new text to speech model, and I can say things in many different ways. How can I help you today?

  

[預設](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/i-am-your-new-voice.mp3)


先從語氣的變化開始：我們的說話者可能感到無聊、不情願或興奮，我們都聽得出來：


Hey there, I'm a new text to speech model, and I can say things in many different ways. How can I help you today?

  

[[excitedly]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/excited-new-voice.mp3)


  

[[bored]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/bored-ai-introduction.mp3)


  

[[reluctantly]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/a-reluctant-new-voice.mp3)


我們也可以用標籤改變唸法的節奏，並把它與語氣結合：


Hey there, I'm a new text to speech model, and I can say things in many different ways. How can I help you today?

  

[[very fast]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/meet-your-new-voice.mp3)


  

[[very slow]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/ai-voice-debut.mp3)


  

[[sarcastically, one painfully slow word at a time]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/painfully-slow-sarcasm.mp3)


標籤也能精確控制各個段落，所以我們可以先低語說些什麼，再大喊些什麼，或任意組合：


Hey there, I'm a new text to speech model,

  

[[asmr]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/from-asmr-to-shout.mp3)


and I can say things in many different ways.

  

[[deep and loud shouting]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/from-asmr-to-shout.mp3)


How can I help you today?

  

[[asmr]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/from-asmr-to-shout.mp3)


你真的可以試試各種花樣：


Hey there, I'm a new text to speech model, and I can say things in many different ways. How can I help you today?

  

[[like a dog]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/from-dog-to-dialogue.mp3)


  

[[like dracula]](https://www.gstatic.com/aistudio-static/editorial/gemini-tts-prompt-guide-with-tags/i-am-your-new-voice(1).mp3)


更多你可以試試的標籤：

[amazed]
[crying]
[curious]
[gasp]
[giggles]
[mischievously]
[panicked]
[sarcastic]
[serious]
[sighs]
[snorts]
[tired]
[trembling]

標籤讓我們能快速又輕鬆地控制逐字稿的唸法。我們也可以把標籤與上下文提示詞結合，設定整場演出的整體語氣與氛圍。

## 上下文與演出 {#context-and-performance}

透過提供細膩的指示，例如精確的地區口音、氣音這類具體特徵，或是節奏，你可以運用模型的上下文感知能力，生成動態、自然且富有表現力的音訊演出。這樣就不需要為了每個微小調整都使用標籤。

當逐字稿與提示詞彼此對齊時，效果最好，也就是讓「誰在說」與「說什麼」和「如何說」相互吻合。

## 提示詞結構 {#prompting-structure}

一個好的提示詞，會在逐字稿之前包含幾個關鍵元素：

音訊設定檔
場景
導演筆記

這些段落全都是選填的，但它們能幫助模型理解你想要的上下文與演出。你可以把這些元素看成一份系統指令，讓不同的逐字稿生成聽起來一致的輸出。

## 音訊設定檔 {#audio-profile}

這是你聲音的人設。你可以定義一個角色身分、原型，以及年齡或背景等任何其他特徵。

給你的角色取個名字，有助於讓模型聚焦，並把整場演出串連起來。在設定場景與上下文時，你可以用名字稱呼這個角色。定義他們的身分也很有幫助，例如他們是電台 DJ、Podcaster，還是新聞播報員。

## 場景 {#scene}

場景負責鋪陳舞台。地點、氛圍與環境細節定義了語氣與感受。你應該描述角色周圍正在發生什麼事，以及這些事如何影響他們。場景為整段互動提供環境上下文，並以細膩而自然的方式引導演出。像是繁忙清晨咖啡店裡的對話、DJ 在他們的專業錄音室中，或是繁忙機場裡的廣播。

```prompt
## THE SCENE: The London Studio

It is 10:00 PM in a glass-walled studio overlooking the moonlit London skyline, but inside, it is blindingly bright. The red "ON AIR" tally light is blazing. Jaz is standing up, not sitting, bouncing on the balls of their heels to the rhythm of a thumping backing track. Their hands fly across the faders on a massive mixing desk. It is a chaotic, caffeine-fueled cockpit designed to wake up an entire nation.
```

## 導演筆記 {#director-s-notes}

導演筆記是給模型的演出指導。最常見的指示是風格、節奏與口音，但模型並不限於這些。歡迎加入自訂指示，涵蓋對你的演出重要的任何額外細節，詳略程度可依需要自由拿捏。

```prompt
### DIRECTOR'S NOTES

Style: Enthusiastic and Sassy GenZ beauty YouTuber

Accent: Southern california valley girl from Laguna Beach

Pacing: Speaks at an energetic pace, keeping up with the extremely fast, rapid delivery influencers use in short form videos.
```

## 風格 {#style}

風格決定了生成語音的基調。加入歡快、充滿活力、放鬆或無聊等描述來引導演出。盡量描寫得具體，並提供必要的細節。說「充滿感染力的熱情。聽眾應該感覺自己正置身於一場盛大又令人興奮的社群活動之中」，效果遠比只說「充滿活力與熱情」好得多。

你甚至可以試試配音業界常用的術語，例如「聲音微笑」。你想疊加多少風格特徵都可以。

```prompt
Style: Sassy GenZ beauty YouTuber, who mostly creates content for YouTube Shorts.
```

## 口音 {#accent}

描述你想要的口音。你描述得越具體，結果就越好。例如，使用「在英格蘭克羅伊登聽到的英式英語口音」，而不是只說「英式口音」。

```prompt
Accent: Jaz is a DJ from Brixton, London
```

## 節奏 {#pacing}

你也可以指定整段作品的整體節奏，以及全程的節奏變化。

```prompt
Pacing: The “Drift”: The tempo is incredibly slow and liquid. Words bleed into each other. There is zero urgency.
```

## 完整提示詞範例 {#full-prompt-example}

以下是一個完整提示詞可能長什麼樣子的範例：

```prompt
# AUDIO PROFILE: Jaz R.
## "The Morning Hype"

## THE SCENE: The London Studio

It is 10:00 PM in a glass-walled studio overlooking the moonlit London skyline, but inside, it is blindingly bright. The red "ON AIR" tally light is blazing. Jaz is standing up, not sitting, bouncing on the balls of their heels to the rhythm of a thumping backing track. Their hands fly across the faders on a massive mixing desk. It is a chaotic, caffeine-fueled cockpit designed to wake up an entire nation.

### DIRECTOR'S NOTES

Style:
* The "Vocal Smile": You must hear the grin in the audio. The soft palate is always raised to keep the tone bright, sunny, and explicitly inviting.
* Dynamics: High projection without shouting. Punchy consonants and elongated vowels on excitement words (e.g., "Beauuutiful morning").

Accent: Jaz is from Brixton, London

Pace: Speaks at an energetic pace, keeping up with the fast music. Speaks with a "bouncing" cadence. High-speed delivery with fluid transitions - no dead air, no gaps.

### SAMPLE CONTEXT

Jaz is the industry standard for Top 40 radio, high-octane event promos, or any script that requires a charismatic Estuary accent and 11/10 infectious energy.

#### TRANSCRIPT

[excitedly] Yes, massive vibes in the studio! You are locked in and it is absolutely popping off in London right now. If you're stuck on the tube, or just sat there pretending to work... stop it. Seriously, I see you. [shouting] Turn this up! We've got the project roadmap landing in three, two... let's go!
```

## 向 Gemini 求助 {#ask-gemini-for-help}

如果你苦於找不到合適的措辭，Gemini 很適合作為你的共同導演。以下是一份好用的系統指令，能從簡單的提示詞生成上下文：

```prompt
You are a scriptwriter and audio director. I have a simple context but NO TRANSCRIPT.

TASK:
1. Write a creative, engaging script based on the given context.
2. Format the entire output as a structured TTS prompt. Follow the strict output format exactly.

You may include emotion and interjection tags in brackets within the script to direct the TTS model's performance. For example, you can write: "[amused] Oh, really?" or "[sigh] I suppose so". You can be creative with the tags you use, and the model will always do its best to understand and interpret them.

STRICT OUTPUT FORMAT:

# AUDIO PROFILE: [Invent a Name]
## "[Invent a Title]"

## THE SCENE: [Invent a Scene Title]
[Vivid description of the scene]

### DIRECTOR'S NOTES
Style: [Style instructions]
Pace: [Pace instructions]
Accent: [Accent instructions]

### SAMPLE CONTEXT
[Role/Persona description]

#### TRANSCRIPT
[Script]

----------------

INPUT CONTEXT:
...

CRITICAL RULE:
Ensure the divider "#### TRANSCRIPT" is used exactly as written before the spoken text.
```

## 動手玩玩看 {#play-around-and-find-out}

在 AI Studio 上親自試試其中一些範例，或玩玩我們的 TTS 應用程式。

有幾點要記住：

* 讓腳本與導演指示保持一致
* 不要過度指定，你不需要描述一切，模型會補上空白
* 給模型留些發揮的空間，有時這反而有助於自然度


**準備好開始打造了嗎？**

在 AI Studio 中試試 Gemini 3.1 Flash TTS。

[開始使用](https://aistudio.google.com/app/generate-speech?model=gemini-3.1-flash-tts-preview)

