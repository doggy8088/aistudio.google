# AI Studio 中的 XR Blocks：用 Gemini 把想法變成擴增實境（XR）


**在 AI Studio 中試用 XR Blocks**

用 Gemini 即興編寫互動式 3D 與 Android XR 應用程式，並立即在內建的 WebXR 模擬器中測試。

[開啟 AI Studio](/apps?features=build_xr_blocks_app)


### 重點一覽 {#at-a-glance}

  * Chrome 中的免安裝 WebXR
  * 內建桌面 WebXR 模擬器
  * Android XR 頭戴式裝置與有線眼鏡
  * Three.js + Rapier 3D + LiteRT.js
  * 3D 全息圖技能（付費 API 金鑰）

### 核心功能 {#core-capabilities}

  * **世界網格與物理**：由 Rapier 3D 與深度感測驅動的真實世界桌面與牆面碰撞。
  * **手部追蹤與捏合**：自然的手部射線、捏合手勢，以及手部直接對物件施加的物理衝量。
  * **3D 全息圖技能**：從文字提示詞或 2D 照片生成 360 度轉盤全息圖。

  

**相關資源**

**[XR Blocks 文件](https://xrblocks.github.io/)**

SDK 文件與互動式 WebXR 範例


  

**[XR Blocks GitHub](https://github.com/google/xrblocks)**

開放原始碼 WebXR 與 LiteRT.js 框架


  

**[Vibe Coding XR 研究](https://research.google/blog/vibe-coding-xr-accelerating-ai-xr-prototyping-with-xr-blocks-and-gemini/)**

Google


  

**[Android XR 開發人員入口網站](https://d.android.com/xr)**

為 Android XR 打造空間體驗


為擴增實境（XR）開發，一向意味著在測試簡單的捏合手勢互動之前，必須先串接沉重的 3D 遊戲引擎、低階感知管線與裝置專屬 SDK。今年稍早，我們推出 [Vibe Coding XR](https://research.google/blog/vibe-coding-xr-accelerating-ai-xr-prototyping-with-xr-blocks-and-gemini/)，展示大型語言模型如何將自然語言直接轉換為一次到位的互動式空間體驗。

今天，配合 XREAL [AURA](https://www.xreal.com/us/aura) 的發表，我們把榮獲 [Auggie 獎](https://www.awexr.com/blog/auggie-Award-Winners-at-AWE-USA-2026)的框架 [XR Blocks](https://xrblocks.github.io/) 帶進 **Google AI Studio Build**。在 Gemini 的驅動下，你現在可以用單一提示詞即興編寫完整、具備物理感知的 WebXR 應用程式，無論是直接在有線 XR 眼鏡或 Android XR 驅動的 XR 頭戴式裝置（例如 XREAL [AURA](https://www.xreal.com/us/aura) 與 Samsung [Galaxy XR](https://www.samsung.com/us/xr/galaxy-xr/galaxy-xr/)）上的 Chrome 瀏覽器中，或直接在電腦上使用 XR Blocks 內建的桌面模擬器。


!!! info " "

      **免安裝、即時分享：** 由於整個工作流程都在 Chrome 中透過 WebXR 執行，你可以在 AI Studio 內，從自然語言提示詞一路迭代到即時手部追蹤、真實世界深度網格碰撞、手勢與空間 UI，透過連結分享你的應用程式，並直接透過 AI Studio 發佈。


本指南將說明 Google AI Studio 中的 XR Blocks 框架如何運作、分享組織空間提示詞的最佳做法，並帶你走訪可即時試玩、可混搭的 XR 應用程式，包含建立它們時使用的確切提示詞與空間互動模式。

## 在 AI Studio Build 中選取 XR Blocks 框架 {#select-the-xr-blocks-framework-in-ai-studio-build}

你可以從[這裡](/apps?features=build_xr_blocks_app)開始，在 Google AI Studio 中選取 **“Build an XR Blocks app”** 晶片，或在 Settings 中選擇 **XR Blocks** 框架。接著，你的工作區會自動預先設定最新的 XR Blocks SDK、空間 UI 與全息圖技能，以及相容於 Android XR 的人體工學預設值。在 **Settings** 中，你可以根據 3D 世界的複雜程度，順暢切換不同的 Gemini 模型。

[觀看影片](https://www.youtube.com/watch?v=ZzmWNUtVHB8)

## 組織 XR 提示詞：場景、互動與回饋 {#structuring-an-xr-prompt-stage-interact-and-feedback}

與平面的 2D 網頁應用程式不同，XR 體驗存在於使用者的實體房間內，並回應 6DoF 頭部移動、手部射線與真實世界表面。在 Google AI Studio 中，XR Blocks 引擎會在幕後管理 [WebXR](https://immersiveweb.dev/) 工作階段生命週期、[three.js](https://threejs.org/) 渲染迴圈、[Rapier 3D 物理](https://threejs.org/docs/#RapierPhysics)與 [LiteRT.js](https://ai.google.dev/edge/litert/web) 裝置端機器學習程式庫。

為了獲得最可靠的結果，請把空間提示詞拆成三個清楚的部分：

1. **設定 XR 應用程式的場景與目標。** 定義房間裡有什麼、它們生成在哪裡。例如：*「建立一個桌面骨牌玩具」*。
2. **指定互動與控制方式。** 詳細說明手部射線、手勢與虛擬物件如何與世界互動。例如：*「Spatial Dominoes 讓使用者以手部射線，在感測到的房間表面上放置直立的骨牌。每次射線點按，都會在網格命中處產生一張具備物理特性的骨牌。骨牌一開始穩定直立，接著在使用者的手碰到它時自然反應。」*
3. **設計空間 UI 與使用者旅程。** 描述引導使用者的浮動空間介面，以及使用者互動如何運作。例如：*「一開始沒有任何骨牌，也沒有放置預覽。在有效的水平世界網格表面上點按射線，會以底座靠近射線命中處的方式放置一張骨牌。任一隻使用者的手直接接觸，都必須施加物理衝量，讓骨牌移動並可能倒下。」*

## 場景、互動與回饋 {#stage-interact-and-feedback}

把空間提示詞組織成三個模組化層級，讓 Gemini 乾淨地串接場景幾何、物理碰撞與浮動空間 UI。


  

**[設定場景與目標](/apps?features=build_xr_blocks_app)**

定義


  

**[描述空間機制](/apps?features=build_xr_blocks_app)**

詳細說明手部射線、捏合、雙手縮放，或直接手部碰撞如何對虛擬物件施加物理作用力。


  

**[設計空間 UI 與 HUD](/apps?features=build_xr_blocks_app)**

指定浮動空間卡片、爆炸圖層標示、化學方程式、即時計分板與重設控制項。


此外，你也可以描述引導使用者的浮動抬頭顯示器（HUD）或教學卡片，例如即時計數器、化學方程式、機率徽章與重設控制項。你可以試試我們在 [Vibe Coding XR](https://research.google/blog/vibe-coding-xr-accelerating-ai-xr-prototyping-with-xr-blocks-and-gemini/) 與 GenXR-Bench 中的範例提示詞，從中獲得靈感。

## 今天就能試玩與混搭的即興編寫 XR 應用程式 {#vibe-coded-xr-apps-you-can-try-and-remix-today}

以下每個應用程式，都是在 Google AI Studio 中使用 XR Blocks 框架生成的。點按任一卡片上的 **Launch** 或 **Remix**，即可立即在桌面瀏覽器中試玩（WASD 移動、滑鼠瞄準、按右鍵環顧四周），或在 Android XR 裝置上的 Chrome 中開啟連結並捏合 **“Enter XR”**。


**[Spatial Dominoes](https://ai.studio/apps/b112dea2-35ef-4539-b8a6-4dbd90fe9a8a?showPreview=true&showAssistant=true)**

以三段式的場景／互動／回饋結構提示，並以 Google 色彩設計樣式。在 Android XR 裝置上，使用者以雙手捏合，在感測到的桌面與地板上放置直立的骨牌，接著親手推動第一張骨牌，觸發連鎖反應。

![Google AI Studio 中的 Spatial Dominoes XR Blocks 應用程式](https://www.gstatic.com/aistudio-static/editorial/xr-blocks-in-ai-studio/f6e37568.png)


**[Wall Dart Game](https://ai.studio/apps/e3f37783-475b-4853-8ec8-a665fcc484f1?showPreview=true&showAssistant=true)**

提示詞為：「Wall Darts 讓使用者在感測到的牆面上放置飛鏢靶，並以自然的手部速度投擲虛擬飛鏢。捏合會建立並握住一支飛鏢。張開手掌會將它釋放。命中靶面會黏住並增加分數。重玩會清除飛鏢與分數，不移動靶面。」

![Google AI Studio 中的 Wall Dart Game XR Blocks 應用程式](https://www.gstatic.com/aistudio-static/editorial/xr-blocks-in-ai-studio/1d50f4a4.png)


**[XR Chemistry Lab](https://ai.studio/apps/32eb40d6-42c9-4acf-9368-eb4ee0b6a9e5?showPreview=true&showAssistant=true)**

在你的書桌上安全進行燃燒與凝結實驗，不必面對實體實驗室的危害。使用者捏合點燃甲烷，將冰冷乾燥的燒杯舉在火焰上方，觀察水滴凝結，並檢視平衡的化學方程式。完整提示詞 AS3 見我們的 Vibe Coding XR 論文。

![Google AI Studio 中的 XR Chemistry Lab XR Blocks 應用程式](https://www.gstatic.com/aistudio-static/editorial/xr-blocks-in-ai-studio/f127588e.png)


**[Solar systems](https://ai.studio/apps/9051dd91-9404-4851-9693-59d5269e7e18?showPreview=true&showAssistant=true)**

像「用 3D 教我太陽系」這樣簡單的提示詞，就產生了一個互動式視覺化，帶來沉浸式教學。

![Google AI Studio 中的 Solar systems XR Blocks 應用程式](https://www.gstatic.com/aistudio-static/editorial/xr-blocks-in-ai-studio/48a2ec21.png)


**[Voxel Garden](https://ai.studio/apps/d9db43f1-8961-46c4-85a8-4b2ea62bd45e?showPreview=true&showAssistant=true)**

以程序化生成的體素植物，裝飾你真實的辦公椅、書桌與地板。瞄準任何感測到的房間表面並捏合，就會長出動態的體素向日葵、玫瑰與青草，伴隨音樂鋼琴和弦與嗡嗡作響的體素蜜蜂。完整提示詞 045 見我們的 Vibe Coding XR 論文。

![Google AI Studio 中的 Voxel Garden XR Blocks 應用程式](https://www.gstatic.com/aistudio-static/editorial/xr-blocks-in-ai-studio/ceee6aa9.png)


**[Hologram Museum](https://ai.studio/apps/b528d1a4-65a4-4f92-bdec-e36936f5c281?showPreview=true&showAssistant=true)**

接下來我們介紹兩個「全息圖」範例，技術細節將在下一節說明。這個博物館展覽展示兩座浮動的 3D 全息圖：鑲嵌青金石與凸起象形文字的法老金面具，以及帝王龍鳳花瓶。

![Google AI Studio 中的 Hologram Museum XR Blocks 應用程式](https://www.gstatic.com/aistudio-static/editorial/xr-blocks-in-ai-studio/e5470a6c.png)


**用來在 Google AI Studio 中生成 Hologram Museum 的提示詞**

```prompt
Build an interactive "Hologram Museum: Ancient Royal Treasury" spatial exhibit featuring two 360-degree holograms that visitors can switch between and inspect from all angles:

Exhibit 1  -  Pharaoh's Golden Mask: An ancient Egyptian golden pharaoh funerary mask and royal striped headdress inlaid with deep lapis lazuli, carnelian, and obsidian, with intricate raised hieroglyphs carved across the back of the mask.

Exhibit 2  -  Imperial Dragon & Phoenix Vase: An ornate Ming-dynasty cobalt-blue and white porcelain ceremonial vase adorned with a sculpted golden dragon coiling around the front and gilded bronze phoenix handles and royal seal inscriptions on the back.

Display the active 360-degree hologram floating in air, no other effect. Include a spatial Curator Plaque card on the left where visitors can switch between Exhibit 1 and Exhibit 2 and read historical notes about the front and rear craftsmanship of each artifact, alongside the 360-degree hologram control card on the right for adjusting chroma-key thresholds, despill, frame blending, and auto-spin.
```


**[Hologram Memories](https://ai.studio/apps/73e6014f-f8f3-4fbc-a69b-80dad64b2192?showPreview=true&showAssistant=true)**

把兩張附加的 2D 圖片轉換為浮動的 3D 全息圖，懸浮在你房間的半空中，並附有空間控制面板，可切換回憶並從每個觀看角度檢視。提示詞為：「從附加的兩張圖片生成 360 全息影片。全息圖應懸浮在空中，不加額外效果。允許從控制面板切換兩段回憶。」

![Google AI Studio 中的 Hologram Memories XR Blocks 應用程式](https://www.gstatic.com/aistudio-static/editorial/xr-blocks-in-ai-studio/01b5c48b.png)


**[Schrödinger's Cat](https://ai.studio/apps/186d2a5b-fee2-4ce6-a304-c02fed3f6df0?showPreview=true&showAssistant=true)**

在你的桌面上視覺化量子疊加與波函數塌縮。開啟腔室之前，半透明的雙態機率雲在其中閃爍；捏合開啟會使狀態塌縮，並顯示即時機率讀數卡片。完整提示詞 034 見我們的 Vibe Coding XR 論文。

![Google AI Studio 中的 Schrödinger's Cat XR Blocks 應用程式](https://www.gstatic.com/aistudio-static/editorial/xr-blocks-in-ai-studio/1bd68a77.png)


## XR Blocks 中的全息圖技能 {#holograms-skill-in-xr-blocks}

在 XR Blocks 框架中，你可以直接從輸入的文字提示詞或附加的參考圖片，生成 3D 全息圖（360 度轉盤全息素材），以便在空中從任何角度進行高傳真空間檢視。只要以 `“Generate a 3D hologram for …”` 提示，或如上方 [Hologram Museum](https://ai.studio/apps/b528d1a4-65a4-4f92-bdec-e36936f5c281) 與 [Hologram Memories](https://ai.studio/apps/73e6014f-f8f3-4fbc-a69b-80dad64b2192) 所示附加參考照片即可。


!!! info " "

      **模型與 API 金鑰注意事項：** 3D 全息圖技能會在幕後調度圖片與影片生成模型，這需要在 Google AI Studio 中連結付費的 Gemini API 金鑰。


[影片](https://www.gstatic.com/aistudio-static/editorial/xr-blocks-in-ai-studio/753c7736.mp4)

## 準備好把想法變成擴增實境了嗎？ {#ready-to-turn-your-ideas-into-extended-reality}

你今天就可以在 [Google AI Studio](/apps?features=build_xr_blocks_app) 中開始即興編寫自己的 WebXR 體驗、混搭上方八款精選應用程式，或深入探索開放原始碼的 [XR Blocks GitHub 存放庫](https://github.com/google/xrblocks)、[互動式範例圖庫](https://xrblocks.github.io/docs/samples/)與 [Android XR 開發人員文件](https://d.android.com/xr)，進一步了解裝置端 LiteRT.js 感知、深度感測與 Android XR 開發。


**在 AI Studio 中試用 XR Blocks**

用 Gemini 4 即興編寫互動式 3D 與 Android XR 應用程式，並立即在內建的 WebXR 模擬器中測試。

[開啟 AI Studio](/apps?features=build_xr_blocks_app)

