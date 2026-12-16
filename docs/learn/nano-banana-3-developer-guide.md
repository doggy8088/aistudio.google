# Nano Banana 3：開發者指南


**試試 Nano Banana 3**

在 Google AI Studio 中測試 RGBA 透明度、圖層、8K 生成與編輯。

[開啟 AI Studio](/prompts/new_chat?model=gemini-nano-banana-3)


### 模型 {#model}

  * `gemini-nano-banana-3` (`gemini-nano-banana-3`) - 透過 Interactions API 提供統一的圖像生成、編輯與可提示視覺感知（付費層級）。

### 你需要的東西 {#what-you-need}

  * 一個 Google AI Studio 帳號
  * 付費層級的 Gemini API 金鑰
  * `google-genai >= 3.8.0` SDK

  

**相關資源**

**[圖像生成文件](/docs/image-generation/)**

完整的 Python、JS、Go、Java 與 REST 參考文件


  

**[可提示視覺感知](/learn/visual-perception-with-nano-banana-3/)**

遮罩、度量深度與 3D 表面法線


  

**[Nano Banana 3 Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb)**

可執行的 Colab 筆記本，附 11 個額外範例


  

**[定價與速率限制](/docs/pricing/#gemini-nano-banana-3)**

token 費率、每張圖像成本與 Batch 節省額度


**Nano Banana 3**（`gemini-nano-banana-3`）是 Google 的圖像生成、編輯與視覺感知模型，可在 [Google AI Studio](/prompts/new_chat?model=gemini-nano-banana-3) 與 [Gemini Interactions API](/docs/interactions-overview/) 使用，價格與 Nano Banana 2.1 完全相同。

Nano Banana 3 以真正的 RGBA 透明度、像素對齊圖層、像素鎖定硬遮罩與直接放大為核心，同時在同一個端點新增可編輯的分層 SVG 輸出，以及可提示的密集 3D 視覺感知。本指南涵蓋圖像生成、編輯與理解的每一項新能力，並附可直接執行的 Python 與 JavaScript 程式碼片段。

![Nano Banana 3 一覽：原生 RGBA 透明度、多圖層生成、可編輯分層 SVG、8K 微距細節、像素鎖定硬遮罩，以及密集 3D 視覺感知](https://www.gstatic.com/cloud-cms/b169b5b17ac3d3de0a6e98e2eefd9683.webp)

## 定價與規格 {#pricing-and-specifications}

Nano Banana 3 的 token 費率與 Nano Banana 2.1 完全相同：輸入 tokens 每 1M 為 `$1.50`，文字與思考輸出 tokens 每 1M 為 `$7.50`，圖像輸出 tokens 每 1M 為 `$30.00`。原生 `8K`、`task="upscale"` 與 `task="svg_layering"` 全都適用相同的 token 費率。


| 解析度 | 尺寸（1:1 / 16:9） | 標準價格 | Batch API（-50%） |
| --- | --- | --- | --- |
| **1K**（API 預設） | `1024×1024` / `1344×756` | `~$0.034` | `~$0.017` |
| **2K**（AI Studio 預設） | `2048×2048` / `2720×1530` | `~$0.050` | `~$0.025` |
| **4K** | `4096×4096` / `5440×3060` | `~$0.113` | `~$0.057` |
| **8K**（新推出） | `8192×8192` / `10880×6120` | `~$0.340` | `~$0.170` |


![Nano Banana 3 定價與解析度圖表：1K 每張約 $0.034、2K 約 $0.050、4K 約 $0.113，新推出的 8K 約 $0.340，透過 Batch API 可享五折](https://www.gstatic.com/cloud-cms/75470a10dcceef849075a6827380b65b.webp)

* **模型 ID**：`gemini-nano-banana-3`（僅限付費層級；請參閱[定價](/docs/pricing/#gemini-nano-banana-3)與[速率限制](/docs/rate-limits/#gemini-nano-banana-3)）。
* **思考等級**：`"minimal"` 延遲最低，`"medium"` 為預設，`"high"` 適用於多圖層版面、硬遮罩與密集視覺感知。


!!! info "以 Batch API 省下 50%"

      將非同步產品目錄、大量資產、sprite sheet 或離線標註透過 [Batch API](/docs/batch-api/) 處理，即可讓每張圖像的價格減半。


## 快速設定 {#quick-setup}

安裝最新版 SDK（`google-genai >= 3.8.0` 或 `@google/genai >= 3.8.0`），並在用戶端上一次性固定 `api_version="v1beta"`，搭配 `300_000` 毫秒的逾時，讓負載較重的 `8K`、多圖層與分層 SVG 請求能可靠完成。新參數（`background`、`mime_type="image/png"`、`"8K"`、`image_config.task` 與硬遮罩 `annotations`）都在 `v1beta` 上運行。


=== "Python"

      ```python
      # pip install -U "google-genai>=3.8.0" pillow numpy
      import base64
      import os
      from google import genai

      client = genai.Client(
          api_key=os.environ["GEMINI_API_KEY"],
          http_options={"api_version": "v1beta", "timeout": 300_000},
      )
      ```

=== "JavaScript"

      ```javascript
      // npm install @google/genai@^3.8.0
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({
        apiKey: process.env.GEMINI_API_KEY,
        httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
      });
      ```


!!! info "以互動方式執行每個範例"

      在 [Nano Banana 3 Colab Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) 中執行這些工作流程，以及另外 11 個範例。


## 第一部分：圖像生成 {#part-1-image-generation}

### 原生透明度（4 通道 RGBA PNG） {#native-transparency}

在 `response_format` 中傳入 `"background": "transparent"` 與 `"mime_type": "image/png"`，即可直接生成真正的 **4 通道 RGBA PNG**。你會得到邊緣俐落的輪廓，不需要事後去背工具，也不會有畫出來的棋盤格偽影。


=== "Python"

      ```python
      compass = client.interactions.create(
          model="gemini-nano-banana-3",
          input=(
              "A brass steampunk compass game icon with crisp silhouette edges, "
              "zero white outline, zero outer glow, and zero drop shadow."
          ),
          response_format={
              "type": "image",
              "background": "transparent",
              "mime_type": "image/png",
              "aspect_ratio": "1:1",
              "image_size": "2K",
          },
      )

      with open("compass_brass.png", "wb") as f:
          f.write(base64.b64decode(compass.output_image.data))
      ```

=== "JavaScript"

      ```javascript
      import * as fs from "node:fs";

      const compass = await ai.interactions.create({
        model: "gemini-nano-banana-3",
        input:
          "A brass steampunk compass game icon with crisp silhouette edges, " +
          "zero white outline, zero outer glow, and zero drop shadow.",
        response_format: {
          type: "image",
          background: "transparent",
          mime_type: "image/png",
          aspect_ratio: "1:1",
          image_size: "2K",
        },
      });

      if (compass.output_image?.data) {
        fs.writeFileSync(
          "compass_brass.png",
          Buffer.from(compass.output_image.data, "base64"),
        );
      }
      ```


![以原生 4 通道 RGBA 透明 PNG 生成的黃銅蒸汽龐克指南針圖示](https://www.gstatic.com/cloud-cms/d04f99bf4bdc3d1f456ce6ed91036245.webp)

Nano Banana 3 也能產生真正的**半透明**效果，alpha 值以 `0` 到 `255` 分級。半透明玻璃、薄霧與柔和煙霧能透過 `Image.alpha_composite`，讓後方的場景自然透出來。

![單只半透明水晶酒杯 RGBA PNG，顯示於棋盤格上，並合成到暖色與冷色背景上](https://www.gstatic.com/cloud-cms/290a1b36164628120c385087f02311b8.webp)

製作 2D 遊戲時，傳入一張 `3×2` 對齊格線參考圖，並指示模型移除格線，即可得到置中、透明、可直接以程式切割的 sprite sheet（[在 Colab 開啟 sprite sheet 切割工具](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb#scrollTo=4514ab10c256)）。

![以原生 RGBA 透明度生成的 6 影格蒸汽龐克發條騎士跑步循環 sprite sheet](https://www.gstatic.com/cloud-cms/eb34098bb9b4c9430ee8284ff4f8cdbd.webp)

!!! warning "避免在提示詞中使用棋盤格字眼"

      當 `background` 為 `"transparent"` 時，切勿寫入 `"checkerboard"` 或 `"white background"`；切勿將透明背景與 `image/jpeg` 搭配；切割 sprite 時，將 `alpha < 16` 視為空白。


### 原生多圖層生成 {#native-multi-layer-generation}

在單一請求中生成 **3 到 6 個全畫布、像素對齊的點陣圖層**。要求 Layer 0 為不透明背景，Layers 1..N 為透明 RGBA 前景元素，並鎖定在確切的畫布座標上。不要設定 `response_format.background`（維持 `"auto"`），同時設定 `mime_type="image/png"`，這樣 Layer 0 會保持不透明，前景圖層則以透明形式回傳。

```python
layers_resp = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "Generate a vintage Kyoto travel poster as 4 full-canvas pixel-registered "
        "PNG layers, keeping every element at its EXACT canvas coordinates and scale "
        "(do not re-center, enlarge, or crop any layer): "
        "(1) Layer 0: clean cherry-blossom garden, pagoda, and stone path backdrop; "
        "(2) Layer 1: ONLY the vermilion torii gate and stone lanterns on transparency; "
        "(3) Layer 2: ONLY the sitting white cat and fallen petals on transparency; "
        "(4) Layer 3: ONLY the cream poster border and 'KYOTO JAPAN' title on transparency."
    ),
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "aspect_ratio": "2:3",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

layer_idx = 0
for step in layers_resp.steps or []:
    if step.type != "model_output":
        continue
    for block in step.content or []:
        if block.type == "image" and block.data:
            with open(f"kyoto_layer_{layer_idx}.png", "wb") as f:
                f.write(base64.b64decode(block.data))
            layer_idx += 1
```

![以 4 個全畫布像素對齊 PNG 圖層生成的京都旅遊海報：背景、鳥居、白貓與標題字體排印](https://www.gstatic.com/cloud-cms/2515627e93c89c2fb7d89f98db88bcb5.webp)

### 可編輯的分層 SVG {#editable-layered-svg}

當圖形需要即時編輯文字、在地化、更換品牌色票，或無限向量縮放時，在同一個 Interactions 端點傳入 `image_config={"task": "svg_layering"}`。Nano Banana 3 會回傳自包含的 **`image/svg+xml`**，內含具名的 `<g>` 群組、即時 `<text>` 節點與向量路徑，並在 `interaction.steps` 中附上一張扁平化的 PNG 預覽圖。

```python
svg_resp = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "A minimalist mid-century modern poster for a jazz festival in Paris, "
        "bold geometric saxophone silhouette, warm terracotta, navy, and cream "
        "palette, clean title 'PARIS JAZZ 2026'."
    ),
    generation_config={
        "image_config": {"task": "svg_layering"},
        "thinking_level": "medium",
    },
    response_format={
        "type": "image",
        "aspect_ratio": "3:4",
        "image_size": "2K",
    },
)

for step in svg_resp.steps or []:
    if step.type != "model_output":
        continue
    for item in step.content or []:
        if item.type == "image" and item.data:
            ext = "svg" if "svg" in str(item.mime_type or "") else "png"
            with open(f"poster.{ext}", "wb") as f:
                f.write(base64.b64decode(item.data))
```

![以可編輯分層 SVG 生成的 PARIS JAZZ 2026 中世紀現代海報](https://www.gstatic.com/cloud-cms/f33b5543fa27ddd1a56a7ab61483acc4.webp)

對於較密集的構圖，美術圖形、幾何圓環、徽章與標題會組織成具名的 `<g>` 群組，可直接在 Figma、Illustrator 或 VS Code 中使用。直接檢視 `ORBITAL EXPO 2026` 海報生成的原始 SVG：[nano_banana_3_orbital_expo_layered.svg](https://storage.googleapis.com/generativeai-downloads/images/nano_banana_3_orbital_expo_layered.svg)。

![ORBITAL EXPO 2026 復古未來主義海報，含六個可編輯 SVG 群組與即時文字節點](https://www.gstatic.com/cloud-cms/b06fc4cc65b011aa8a0aa39bbf9dd525.webp)

!!! info "SVG 分層為單輪操作"

      省略 `previous_interaction_id`，不要將 `task="svg_layering"` 與搜尋或程式碼執行工具組合，並保持用戶端逾時為 `300_000` 毫秒。


### 原生 8K 解析度 {#native-8k-resolution}

傳入 `"image_size": "8K"`（大寫的 `"K"`），即可在 `16:9` 生成最高 **`10880×6120`**，或在 `3:2` 生成 **`9984×6656`**（約 66.5 MP）。除了印刷等級的細節，肖像也會呈現自然的臉部表情、逼真的皮膚紋理與細緻的布料織紋。

```python
portrait = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "Candid medium close-up portrait near a sunlit studio window, shot on "
        "medium-format camera. Natural, warm expression with unretouched skin "
        "texture, pores, and laugh lines; washed charcoal heavyweight slub-cotton "
        "t-shirt with coarse knit weave and tiny stray cotton threads catching "
        "the rim light along the shoulder seam."
    ),
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "aspect_ratio": "3:2",
        "image_size": "8K",
        "mime_type": "image/png",
    },
)

with open("portrait_8k.png", "wb") as f:
    f.write(base64.b64decode(portrait.output_image.data))
```

![完整 8K 肖像（9984x6656），旁邊是未經處理的 1:1 原生像素裁切，顯示皮膚毛孔、眼睛中的窗戶倒影，以及一根散出的棉線](https://www.gstatic.com/cloud-cms/caee212ae9346c7272afb41b812e7e7e.webp)![從 1 倍逐步放大到 4 倍、10 倍，深入 8K 高級訂製禮服，解析出個別的薄紗網格與金線刺繡](https://www.gstatic.com/cloud-cms/593e007b71a4843e7972df1478fcab76.webp)

### 以 `previous_interaction_id` 直接放大 {#direct-upscaling}

**直接放大**（`image_config={"task": "upscale"}`）能在保留構圖、姿勢與光線的同時，放大並銳利化圖像。先以 `1K`（`~$0.034`）製作原型，再傳入 `previous_interaction_id`，不需輸入文字、也不必重新上傳圖像，即可直接放大到 `"2K"`、`"4K"` 或 `"8K"`。若要改為放大本機檔案，請省略 `previous_interaction_id`，直接在 `input` 中傳入 1 到 14 張圖像。

```python
# Step 1: Prototype fast at 1K (~$0.034)
draft = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "Editorial studio portrait of a crimson velvet couture gown with "
        "detailed gold brocade embroidery and sheer tulle collar."
    ),
    response_format={"type": "image", "image_size": "1K", "mime_type": "image/png"},
)

# Step 2: Direct upscale from previous_interaction_id (no re-upload, no text)
upscaled = client.interactions.create(
    model="gemini-nano-banana-3",
    previous_interaction_id=draft.id,
    generation_config={"image_config": {"task": "upscale"}},
    response_format={"type": "image", "image_size": "4K", "mime_type": "image/png"},
)

with open("gown_4k.png", "wb") as f:
    f.write(base64.b64decode(upscaled.output_image.data))
```

![並排的 1:1 裁切比較，左為 1K 來源草稿，右為其 4K 直接放大版本，姿勢與布料摺痕保持鎖定](https://www.gstatic.com/cloud-cms/6ccaab088ffc638b33a4510285ce97d3.webp)

!!! warning "直接放大的限制"

      在放大回合中不要傳入任何文字提示詞，省略 `aspect_ratio` 以鎖定來源比例，並在放大到 `8K` 之前使用 `2K` 或更大的輸入圖像。


## 第二部分：圖像編輯 {#part-2-image-editing}

### 保留 alpha 的多輪編輯 {#alpha-preserving-edits}

透過 `previous_interaction_id`，將有狀態的編輯串接到透明 RGBA 資產上。保持 `"background": "transparent"` 與 `"mime_type": "image/png"`，讓 alpha 輪廓在各輪之間保持完整。

```python
verdigris = client.interactions.create(
    model="gemini-nano-banana-3",
    previous_interaction_id=compass.id,
    input=(
        "Turn the brass into weathered verdigris copper. "
        "Keep the exact silhouette and transparency intact."
    ),
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

with open("compass_verdigris.png", "wb") as f:
    f.write(base64.b64decode(verdigris.output_image.data))
```

![有狀態的多輪編輯，將透明黃銅指南針變成風化的銅綠銅材，同時保持 RGBA alpha 通道完整](https://www.gstatic.com/cloud-cms/cd20786c76153773834076e93a8c2525.webp)

### 像素鎖定硬遮罩編輯 {#hard-mask-editing}

當未遮罩區域必須保持像素鎖定時，用 `annotations` 為兩張圖像加上標記（`reference_type="base_image"` 與 `"mask"`）。白色像素（`> 127`）可編輯，黑色像素（`<= 127`）保持不變，即使是非矩形、多區域的遮罩，內含未遮罩的孤島也一樣。

```python
with open("cardboard_box.png", "rb") as f:
    base_b64 = base64.b64encode(f.read()).decode("utf-8")
with open("wet_spots_mask.png", "rb") as f:
    mask_b64 = base64.b64encode(f.read()).decode("utf-8")

masked = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {
            "type": "image",
            "mime_type": "image/png",
            "data": base_b64,
            "annotations": [
                {"type": "image_metadata", "reference_type": "base_image"}
            ],
        },
        {
            "type": "image",
            "mime_type": "image/png",
            "data": mask_b64,
            "annotations": [
                {"type": "image_metadata", "reference_type": "mask"}
            ],
        },
        {
            "type": "text",
            "text": (
                "Make the corrugated cardboard strictly inside the white masked "
                "areas heavily soaked and stained dark brown with fresh spilled water. "
                "Leave everything outside the mask completely dry and untouched."
            ),
        },
    ],
    generation_config={"thinking_level": "medium"},
    response_format={"type": "image", "mime_type": "image/png", "image_size": "2K"},
)

with open("wet_cardboard_result.png", "wb") as f:
    f.write(base64.b64decode(masked.output_image.data))
```

![三格硬遮罩比較：乾淨乾燥的紙箱底圖照片、含三塊有機形狀區塊與一處乾燥孤島孔洞的二值 PNG 遮罩，以及沾濕紙箱的輸出結果](https://www.gstatic.com/cloud-cms/caafbf26229b0096b3b9c5e10e5d0e4d.webp)

!!! warning "避免硬遮罩的 HTTP 400 錯誤"

      傳送一張無損 PNG 遮罩，尺寸須與 EXIF 旋轉後的 `base_image` 一致；至少包含一個白色像素（`> 127`）；並讓 `base_image` 介於 `512×512` 與 `2K` 之間（長寬比上限 `8:1`）。


## 第三部分：圖像理解 {#part-3-image-understanding}

Nano Banana 3 也能在同一個端點反向運作：將物件擷取到透明背景上、把現有相片拆成圖層、遵循視覺標記，以及生成像素對齊的密集感知圖譜。

### 單一與多物件擷取 {#object-extraction}

傳入任何雜亂的相片，並設定 `"background": "transparent"` 與 `"mime_type": "image/png"`，即可將一個或多個指定物件隔離成乾淨的 RGBA 去背圖，同時保留可透視的內部開口。

```python
with open("kitchen_counter.png", "rb") as f:
    photo_b64 = base64.b64encode(f.read()).decode("utf-8")

cutout = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": photo_b64},
        {
            "type": "text",
            "text": (
                "Extract ONLY the espresso coffee machine (including its "
                "portafilter and steam wand) from this image onto a clean "
                "transparent background. Keep crisp edges with zero drop shadow."
            ),
        },
    ],
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "aspect_ratio": "3:2",
        "image_size": "2K",
    },
)

with open("coffee_machine_cutout.png", "wb") as f:
    f.write(base64.b64decode(cutout.output_image.data))
```

![雜亂的陽光廚房檯面，以及擷取出的透明 RGBA 義式濃縮咖啡機，頂部欄杆可透視](https://www.gstatic.com/cloud-cms/99ef25c61ef45c4843308c2284130bc3.webp)

你也可以在單一 API 呼叫中，將多個不同的物件擷取成各自獨立的透明 PNG 檔案。

![單次呼叫的多物件擷取，將一桌九個杯子蛋糕變成三張各自獨立的透明 RGBA PNG 去背圖](https://www.gstatic.com/cloud-cms/1b4418388ef99ad791d4c0bdade027c7.webp)

### 將相片分解成圖層 {#photo-to-layers}

傳入一張現有相片，要求模型生成一張經修補的乾淨背景（`Layer 0`），並附上全畫布的透明前景圖層（`Layers 1..N`）。

![現有的 Cappadocia 日出相片，分解成乾淨修補過的山谷 Layer 0 與兩層透明 RGBA 熱氣球圖層](https://www.gstatic.com/cloud-cms/a53fe349b5eb7ce6e5ea1b9c32030941.webp)

### 視覺標記選取 {#visual-markup}

當相似的物件並排在一起時，在相片副本上畫一個粗紅框，並同時傳入乾淨的原圖（Image 1）與標記過的副本（Image 2），這樣紅色墨跡就不會滲到去背圖上。

```javascript
import * as fs from "node:fs";

const cleanB64 = fs.readFileSync("shelf_clean.png", { encoding: "base64" });
const markedB64 = fs.readFileSync("shelf_marked.png", { encoding: "base64" });

const interaction = await ai.interactions.create({
  model: "gemini-nano-banana-3",
  input: [
    { type: "image", mime_type: "image/png", data: cleanB64 },
    { type: "image", mime_type: "image/png", data: markedB64 },
    {
      type: "text",
      text:
        "Image 1 is the clean original photo. Image 2 has a red box around " +
        "one bottle. Extract ONLY that bottle from Image 1 onto a transparent " +
        "background, keeping its exact position and highlights. Remove the red box.",
    },
  ],
  response_format: {
    type: "image",
    background: "transparent",
    mime_type: "image/png",
    image_size: "2K",
  },
});

if (interaction.output_image?.data) {
  fs.writeFileSync(
    "selected_bottle.png",
    Buffer.from(interaction.output_image.data, "base64"),
  );
}
```

![五瓶並排的架子上以紅框做視覺標記，以及擷取出的中央瓶子透明 RGBA 去背圖](https://www.gstatic.com/cloud-cms/46a70433095b6e48dfaf0565a7d3266e.webp)

!!! info "快速的非正式編輯遮罩"

      在副本上以紅色圈選一個區域，同時傳入乾淨與標記過的相片，即可快速試作局部編輯。只要正式環境需要嚴格的像素鎖定邊界，就改用[像素鎖定硬遮罩](/learn/nano-banana-3-developer-guide/#hard-mask-editing)。


### 可提示的密集視覺感知 {#promptable-dense-visual-perception}

延續 Google DeepMind 的 [Vision Banana](https://vision-banana.github.io/) 研究，Nano Banana 3 透過描述性提示詞，以零樣本方式執行 **2D 分割、度量深度估計與相機空間 3D 表面法線**，不需另外的 API task 參數。在提示詞中指定 RGB 輸出約定，要求無損的 `image/png`，再以 NumPy 以確定性方式解碼。

全部 15 項基準測試、可引導的 3D 幾何控制項，以及完整的純 NumPy 解碼器，請參閱配套的[可提示視覺感知指南](/learn/visual-perception-with-nano-banana-3/)，並開啟[視覺感知 Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb)。

* **密集實例分割**：在 DIS-VD 上以零樣本達到 `88.7%` mBIoU，在 ReasonSeg 上達到 `81.9%` gIoU。

![原始溫室長椅上有 9 盆重疊的盆栽，以及解碼出的密集實例分割遮罩 #1 到 #9](https://www.gstatic.com/cloud-cms/cb208b086541ae89fa865e3cc5c7b403.webp)

* **可引導的度量深度**：沿著連續的 RGB 曲線編碼以公尺為單位的真實世界物理距離，可依提示詞穿透玻璃，或停在玻璃表面。

![原始的陽光維多利亞式玻璃溫室走廊，以及解碼出的度量深度熱圖，範圍從 1.4 公尺處的澆水壺到 13.5 公尺處的門口](https://www.gstatic.com/cloud-cms/4f7043d2b26336d42139dab744aed8fa.webp)

* **相機空間 3D 表面法線**：將像素對齊的 OpenGL 表面方向向量直接對應到 RGB 通道，同時去除光線、陰影與表面紋理。

```python
from io import BytesIO
import numpy as np
from PIL import Image

orig = Image.open("studio_sculptures.png").convert("RGB")
with open("studio_sculptures.png", "rb") as f:
    photo_b64 = base64.b64encode(f.read()).decode("utf-8")

prompt = (
    "Generate a camera-space 3D surface normal map aligned 1:1 with every "
    "pixel of this image (+x right, +y up, +z toward viewer; "
    "R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): "
    "camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is "
    "pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), "
    "upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) "
    "is purple (128, 0, 128), blending smoothly across curves while stripping "
    "away all lighting, shadows, and textures."
)

resp = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": photo_b64},
        {"type": "text", "text": prompt},
    ],
    generation_config={"thinking_level": "high"},
    response_format={"type": "image", "mime_type": "image/png", "image_size": "2K"},
)

rgb_map = Image.open(BytesIO(base64.b64decode(resp.output_image.data))).convert("RGB")
rgb = np.asarray(rgb_map.resize(orig.size, Image.Resampling.BILINEAR), dtype=np.float32)
v = (rgb / 255.0) * 2.0 - 1.0
v /= np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6)
normals = np.stack([-v[..., 0], v[..., 1], v[..., 2]], axis=-1)
```

![原始雕塑工作室桌面場景，以及解碼出的相機空間 3D 表面法線圖](https://www.gstatic.com/cloud-cms/0914220fb72d2bfe5cb4c61a07b12f25.webp)

## 後續步驟 {#next-steps}

由於密集視覺感知運行在前沿生成模型上，它非常適合離線管線、3D 與遊戲資產工具、自動化資料集標註與開放式查詢，而不是即時的 60 FPS 影片串流。

* **Google AI Studio**：直接在 [Google AI Studio](/prompts/new_chat?model=gemini-nano-banana-3) 中測試提示詞。
* **API 文件**：探索[圖像生成](/docs/image-generation/)、[定價](/docs/pricing/#gemini-nano-banana-3)與[速率限制](/docs/rate-limits/#gemini-nano-banana-3)的完整 SDK 參考文件。
* **互動式 Cookbook**：在 Colab 中執行 [Get Started with Nano-Banana](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) 與 [Promptable Visual Perception](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb)。
* **代理技能**：以 `npx skills add google-gemini/gemini-skills --skill gemini-api-dev` 安裝 `gemini-api-dev`，讓你的程式設計代理自動使用 Nano Banana 3 的 `v1beta` Interactions API 參數。


**準備好以 Nano Banana 3 開始創作了嗎？**

在 Google AI Studio 中互動式實驗，或在 Colab Cookbook 中完整執行每段程式碼片段。

[開啟 AI Studio](/prompts/new_chat?model=gemini-nano-banana-3)


![六個色彩繽紛的 Nano Banana 角色在創意研究實驗室中協作，代表透明度、圖層與 SVG、8K 微距細節、硬遮罩、密集 3D 視覺感知，以及物件擷取](https://www.gstatic.com/cloud-cms/9927702265f8a05234a6c621902d7669.webp)

