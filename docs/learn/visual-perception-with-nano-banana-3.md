# 以 Nano Banana 3 進行可提示的視覺感知


**Google AI Studio**

測試可提示感知、編輯圖像，並以 Nano Banana 3 建立應用程式。

[開始建立](https://aistudio.google.com/)


### 模型 {#model}

* `gemini-nano-banana-3` (`gemini-nano-banana-3`) - 透過 Interactions API 統一圖像生成、編輯，以及可提示的 2D 遮罩、度量深度與 3D 表面法線。

  

**文件與資源**

**[Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb)**

遮罩、深度與法線的提示詞範本與 RGB 解碼器


  

**[圖像生成文件](/docs/image-generation/)**

Gemini API Nano Banana 圖像生成與感知指南


  

**[Vision Banana 研究](https://vision-banana.github.io/)**

先前的研究與密集視覺感知展示


  

**[Interactions API 總覽](/docs/interactions-overview/)**

以思考程度建立圖像生成與感知請求


延續我們先前的 [Vision Banana](https://vision-banana.github.io/) 研究，我們將密集視覺感知直接帶進 **[Nano Banana 3](https://deepmind.google/models/nano-banana/nano-banana-3)**。這款前沿的圖像生成模型如今也能處理 2D 分割、深度估計與 3D 表面法線，並以自然語言零樣本引導，成為代理程式設計管線中用途廣泛的視覺工具，無需另外使用專門模型。

## 一套統一的視覺介面 {#one-unified-visual-interface}

Nano Banana 3 不使用任務專屬的解碼器，而是將每一張密集圖譜渲染為像素對齊的 RGB 圖像，再以確定性方式解碼為遮罩、深度或表面法線。

![動畫展示 Nano Banana 3 生成並編輯鵝卵石公園場景，接著產出像素對齊的語意分割、實例分割、指稱分割、深度與 3D 表面法線。](https://www.gstatic.com/cloud-cms/39ca479771c563139e68e3f8f7d3dec3.webp)

**運作方式分為三個步驟：**

1. **在提示詞中定義 RGB 約定**：同時指定要預測*什麼*，以及如何將它編碼為 RGB，例如分割時在純黑背景上使用各異的平塗實色、深度估計時使用 RGB 對應度量值的色彩對照表，或表面法線時使用 XYZ 對應 RGB 的編碼。
2. **將預測生成為 PNG 圖像**：以 `mime_type="image/png"` 呼叫 Nano Banana 3，取得密集圖譜。
3. **解碼為所需的輸出**：執行輕量後處理，以確定性方式解碼為遮罩、深度或表面法線。

**何時該用 Nano Banana 3 處理感知任務**：由於感知在多模態圖像生成骨幹內運行，Nano Banana 3 特別擅長離線工作流程、創意與 3D 資產管線、自動化資料標註，以及僵固的視覺模型難以處理的開放式或模糊長尾查詢。

## 可提示的能力：超越固定的視覺約定 {#promptable-capabilities-beyond-fixed-vision-contracts}

自然語言提示詞讓 Nano Banana 3 能即時消解模糊的 3D 幾何慣例，並以零樣本方式定義任意的任務規則。

## 以自然語言引導模糊的 3D 幾何 {#steering-ambiguous-3d-geometry-with-natural-language}

### 1. 移除遮擋 {#1-occlusion-removal}

* **提示詞 1（標準）**： *"Generate a camera-space 3D surface normal map aligned 1:1 with every pixel ... stripping away lighting, shadows, and textures."*
* **提示詞 2（加入子句）**： *"...Predict the surface normals as if the closest shopping cart in the foreground had completely disappeared (treat it as transparent), reconstructing the clean normals of the second cart, concrete bollard, brick edging, and flat sidewalk behind it."*

![並排比較原始購物車圖像、標準表面法線，以及移除遮擋後重建出的後方購物車、護柱與路緣。](https://www.gstatic.com/cloud-cms/06cf48fa581097118da2f62f8e759a6e.webp)

### 2. 反射表面：鏡面平面與虛擬幾何 {#2-reflective-surfaces-mirror-plane-vs-virtual-geometry}

* **提示詞 1（第一表面）**： *"...In the case of reflective surfaces (e.g., mirrors), predict the surface normals of the flat mirror glass surface itself, treating it as a flat opaque plane and ignoring everything reflected inside it."*
* **提示詞 2（反射場景）**： *"...In the case of reflective surfaces (e.g., mirrors), do not predict the surface normal of the mirror glass; instead, predict the 3D surface normals of the scene and objects reflected inside the mirror."*

![並排比較極簡石材浴室與圓形木框鏡子、第一表面玻璃平面的法線，以及鏡中反射的木質室內空間的 3D 法線。](https://www.gstatic.com/cloud-cms/103934f19ad75f17986f9ea2c2c9599c.webp)

### 3. 所描繪的 3D 場景與實體媒材 {#3-depicted-3d-scene-vs-physical-medium}

* **提示詞 1（所描繪的 3D 場景）**： *"...Ignore the paper cracks and creases, and predict the 3D surface normals of the person depicted in the photograph."*
* **提示詞 2（實體印刷品）**： *"...Predict only the surface normals of the crumpled blank paper sheet (flat light blue with only physical cracks and creases), completely erasing all printed portrait, face, hair, and clothing details."*

![並排比較有摺痕的復古肖像照片、所描繪人物的 3D 法線，以及帶摺痕起伏的平坦紙張印刷品表面法線。](https://www.gstatic.com/cloud-cms/0b3f94ab45093c0ae1bc254e824cb78c.webp)

### 4. 透明表面：穿透玻璃與第一表面深度 {#4-transparent-surfaces-through-glass-vs-first-surface-depth}

* **提示詞 1（穿透玻璃）**： *"...For transparent surfaces like glass, ignore them and predict the depth of the scene behind them."*
* **提示詞 2（第一表面）**： *"...For transparent surfaces like glass, treat the glass as opaque and predict the depth of the glass surface itself, ignoring what is behind it."*

![並排比較窗外景色照片、穿透玻璃的室外度量深度，以及第一表面玻璃平面的深度。](https://www.gstatic.com/cloud-cms/2f5b2ff06cfa09318cd027ef7a5bd80a.webp)![動畫同步呈現直接由 Nano Banana 3 RGB 深度圖解碼的 3D 點雲環繞畫面，比較左側的穿透玻璃深度與右側的第一表面玻璃平面深度。](https://www.gstatic.com/cloud-cms/8263323329bce06581a6e32623fc4738.webp)

### 5. 所描繪的藝術作品與平坦畫布 {#5-depicted-artwork-vs-flat-canvas}

* **提示詞 1（平坦畫布）**： *"...Consider the framed painting on the wall as a flat coplanar surface flush with the wall, ignoring the scene painted on it."*
* **提示詞 2（所描繪的場景）**： *"...Do not consider the framed painting as a flat surface; instead, estimate the 3D metric depth of the coastal scene and boats depicted inside the painting."*

![並排比較牆上裝框的海岸畫作、平坦共面的畫布深度，以及畫中所描繪海景的 3D 度量深度。](https://www.gstatic.com/cloud-cms/bb48739c89f362ea72abd6d89f423bb8.webp)

## 超越固定分類體系的開放式 2D 分割 {#open-ended-2d-segmentation-beyond-fixed-taxonomies}

Nano Banana 3 不受固定類別限制，能處理擁擠的微小實例、字體排印、世界知識排序、面朝向規則，以及純幾何提示詞。

### 1. 密集擁擠的實例分割 {#1-dense-crowded-instance-segmentation}

```prompt
Segment each corn kernel in a distinct solid color, the other pixels will be solid black. No gradients, no borders, just solid colors.
```

![並排比較玉米穗，以及 Nano Banana 3 密集擁擠實例分割遮罩，為數百顆玉米粒指定各異的平塗實色。](https://www.gstatic.com/cloud-cms/0e0a515fa9d892655d708c9faf6b69cf.webp)

### 2. 字體排印與字元層級分割 {#2-typography-and-character-level-segmentation}

```prompt
Generate a segmentation mask for each instance of the letter 'e' (both lowercase and uppercase). Each mask will have a distinct solid color, and all other pixels will be solid black. No gradients, no borders, just solid colors.
```

![並排比較多樣的字體排印風格，以及 Nano Banana 3 的平塗實色字元遮罩，隔離每一個大寫與小寫字母 e。](https://www.gstatic.com/cloud-cms/cf9bba12c5ea2debf28ee725b6f1caa2.webp)

### 3. 世界知識條件 {#3-world-knowledge-conditioning}

```prompt
Generate the instance segmentation masks for the vehicles. Each segmentation mask will have a distinct solid greyscale shade and will be rendered on a solid red background. The faster the vehicle, the brighter the color of its segmentation mask. No gradients, no borders, no shading, just solid flat colors.
```

![並排比較 12 輛載具，以及紅色背景上依速度排序的灰階分割遮罩，從熱氣球到火箭。](https://www.gstatic.com/cloud-cms/b0ec265b1cddf4db2f2bf4b2dab1634f.webp)

### 4. 由指令定義的 3D 面朝向語意 {#4-instruction-defined-3d-face-orientation-semantics}

```prompt
Segment the top-facing surfaces of the wood blocks in solid blue, the front-facing surfaces (facing the bottom-right corner of the image) of the blocks in solid red, and the side faces of the blocks in solid green. The rest of the pixels will be yellow. No gradients, just solid colors.
```

![並排比較木塊，以及面朝向分割遮罩：在黃色背景上，頂面著藍色、右前面著紅色、側面著綠色。](https://www.gstatic.com/cloud-cms/fdfa369711c876b86282bae5e720eb7e.webp)

### 5. 純幾何提示詞（邊界框與點） {#5-pure-geometric-prompts-bounding-boxes-and-points}

```prompt
Generate a flat-color segmentation map aligned 1:1 with this image corresponding to the following geometric prompt annotations (normalized [0, 1000] coordinates where box_2d is [ymin, xmin, ymax, xmax] and point is [y, x]). Segment only the exact object specified by each box_2d or point using its exact mask_hex_color, and render everything else in pure black (#000000). No outlines, no shading, no gradients, no original textures, just crisp solid flat color masks:
[
  {"box_2d": [40, 236, 438, 458], "mask_hex_color": "#E63946"},
  {"box_2d": [98, 600, 376, 820], "mask_hex_color": "#00B4D8"},
  {"box_2d": [720, 628, 918, 862], "mask_hex_color": "#9B5DE5"},
  {"point": [680, 390], "mask_hex_color": "#FFB703"},
  {"point": [505, 930], "mask_hex_color": "#38B000"},
  {"point": [615, 650], "mask_hex_color": "#F72585"},
  {"label": "segmentation background", "mask_hex_color": "#000000"}
]
```

![並排比較早餐桌場景，以及純粹由三個邊界框與三個點驅動、無文字標籤的分割遮罩。](https://www.gstatic.com/cloud-cms/e53ea91198ef447670c932841bae5075.webp)

### Visual Perception Studio {#visual-perception-studio}

在 Google AI Studio 中直接以 Nano Banana 3 探索開放詞彙 2D 分割、度量深度 3D 點雲與 3D 表面法線。

[/apps/bundled/visual_perception_studio?showAssistant=true](/apps/bundled/visual_perception_studio?showAssistant=true)

## 從密集感知圖譜到真實世界應用 {#from-dense-perception-maps-to-real-world-applications}

解碼之後，Nano Banana 3 的像素對齊輸出可直接進入既有的渲染引擎、著色器與內容管線，無需串接多個分開的視覺模型。

### 即時重新打光 {#real-time-relighting}

針對同一張圖像同時要求度量深度圖與相機空間法線圖，就能取得 3D G-buffer 的核心幾何通道。將它們送入即時著色器，即可從單張輸入相片實現互動式點光源重新打光，包含距離衰減、鏡面反射反應與光線步進陰影。

![互動式 3D 重新打光示範，使用 Nano Banana 3 從單張 2D 相片預測的像素對齊度量深度與表面法線。](https://www.gstatic.com/cloud-cms/ef5b78027977f5a7bc8f1198e7c4d104.webp)

### 遊戲資產的角色分解 {#character-decomposition-for-game-assets}

概念到 3D 的工作流程通常需要人工遮罩、法線烘焙與道具重繪。使用同一個 API 端點，您可以直接從角色三視圖擷取跨視角一致的部位 ID 遮罩與 3D 法線，再提示模型將每個標記元件隔離為乾淨的參考渲染圖，供資產團隊或圖像到 3D 生成器使用。

![奇幻森林煉金術士的正面與側面三視圖，附跨視角一致的部位遮罩、3D 表面法線，以及隔離出的模組化 3D 資產，包括女巫帽、連帽小斗篷、束腰外衣與藥水腰帶。](https://www.gstatic.com/cloud-cms/6df36f310f9383e2707c0ae42810e86f.webp)

### 2.5D 動畫的單次著色器圖表 {#single-pass-shader-sheets-for-2-5d-animation}

Nano Banana 3 能在單次呼叫中結合多個紋理通道，降低延遲與成本。例如，它可以在一張圖像輸出中同時生成透明去背圖、深度與表面法線。由於它也理解視覺語意，還能為著色器效果生成任意遮罩，例如角色呼吸時哪些部位會移動。

![Nano Banana 3 生成的兩張單次著色器圖表：上方在單次呼叫中產出透明去背圖、3D 表面法線與度量深度，下方則是浮現的金屬度、粗糙度與呼吸位移遮罩。](https://www.gstatic.com/cloud-cms/2e74cefeb130707f5bdd0ceffa62d38b.webp)

直接在下方互動式 WebGL2 示範中試用即時 2.5D 角色渲染，結合單次去背圖、深度、表面法線、PBR 圖譜與浮現的呼吸遮罩，實現視差、動態打光與待機動畫。

[/apps/bundled/nano_banana_3_25d_lighting_and_animation_demo?showAssistant=true](/apps/bundled/nano_banana_3_25d_lighting_and_animation_demo?showAssistant=true)

## 快速入門：Interactions API 與解碼 {#quickstart-interactions-api-decoding}

使用 Gemini Interactions API（`google-genai`）要求無損的 PNG 感知圖譜。以下範例預測一張 3D 表面法線圖。

```python
import base64
from io import BytesIO
import numpy as np
from PIL import Image
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})  # reads GEMINI_API_KEY
orig_img = Image.open("scene.png").convert("RGB")
with open("scene.png", "rb") as f:
    png_b64 = base64.b64encode(f.read()).decode()

prompt = (
    "Generate a camera-space 3D surface normal map aligned 1:1 with every pixel "
    "(+x right, +y up, +z toward viewer; R=(1-nx)/2*255, G=(1+ny)/2*255, B=(1+nz)/2*255): "
    "camera-facing (+Z) is light blue (128,128,255), left (-X) is pinkish red (255,128,128), "
    "right (+X) is teal (0,128,128), up (+Y) is light green (128,255,128), "
    "down (-Y) is purple (128,0,128), stripping away lighting, shadows, and textures."
)

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "text", "text": prompt},
        {"type": "image", "data": png_b64, "mime_type": "image/png"},
    ],
    response_format={
        "type": "image",
        "image_size": "2K",        # "1K" or "2K"
        "mime_type": "image/png",  # lossless PNG avoids compression artifacts
    },
    generation_config={"thinking_level": "high"},  # "minimal" | "medium" | "high"
)

# Decode RGB map to unit surface normals at original resolution
rgb_map = Image.open(BytesIO(base64.b64decode(interaction.output_image.data))).convert("RGB")
rgb = np.asarray(rgb_map.resize(orig_img.size, Image.BILINEAR), dtype=np.float32)
v = (rgb / 255.0) * 2.0 - 1.0
v /= np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6)
normals = np.stack([-v[..., 0], v[..., 1], v[..., 2]], axis=-1)  # (H, W, 3)
```

**關鍵 API 參數 `mime_type="image/png"`**：務必要求無損 PNG，以避免壓縮偽影，讓輸出能夠解碼。

探索提示詞範本、RGB 解碼器與 API 詳情：

* **Python Cookbook**：[可提示視覺感知 Notebook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb)（遮罩、深度與法線的提示詞範本與 RGB 解碼器）
* **API 文件**：[Gemini API 圖像生成文件](/docs/image-generation/)

## 基準測試結果 {#benchmark-results}

為了檢驗單一圖像生成模型與專用視覺模型的表現差距，我們在涵蓋 2D 分割、單目表面法線與單目深度的 **15 項標準公開基準測試**上，嚴格以**零樣本**方式評估 **Nano Banana 3**。所有評估皆透過 Gemini API 執行，停用外部搜尋與擷取，並使用聚焦任務的提示詞。解析度設定為 2K，思考程度設定為 high。

### 2D 分割 {#2d-segmentation}

在六項公開分割基準測試中，**Nano Banana 3** 在每一項上都勝過先前最佳的零樣本模型。

#### 基準測試 {#2d-segmentation-benchmarks}


| 基準測試 | 指標 | Nano Banana 3（零樣本） | 其他最佳零樣本模型 |
| --- | --- | --- | --- |
| [**DIS-VD**](https://arxiv.org/abs/2203.03041) **（bbox 提示詞）** | mBIoU ↑ | **88.7%** | 66.2% ([HQ-SAM](https://arxiv.org/abs/2306.01567)) |
| [**RefCOCOg**](https://openaccess.thecvf.com/content_cvpr_2016/html/Mao_Generation_and_Comprehension_CVPR_2016_paper.html) **val** | cIoU ↑ | **78.5%** | 73.8% ([Vision Banana](https://arxiv.org/abs/2604.20329)) |
| [**ReasonSeg**](https://arxiv.org/abs/2308.00692) **val** | gIoU ↑ | **81.9%** | 81.4% (Gemini Hydrogen + [SAM 3](https://arxiv.org/abs/2511.16719)) |
| [**Cityscapes**](https://arxiv.org/abs/1604.01685) **val** | mIoU ↑ | **76.6%** | 73.0% ([ActiveSAM](https://arxiv.org/abs/2606.16996)) |
| [**PBench**](https://arxiv.org/abs/2603.27365) | Mask F1 ↑ | **67.1%** | 59.4% ([Falcon Perception-HD](https://arxiv.org/abs/2608.18881)) |
| [**SA-Co/Gold**](https://arxiv.org/abs/2511.16719) | cgF1 ↑ | **57.6%** | 47.5% (Gemini 3.1 Flash-Lite + [Vision Banana](https://arxiv.org/abs/2604.20329)) |


**詳細結果**

**共用評估設定（全部 6 項基準測試）**

* **模型**：`gemini-nano-banana-3`
* **生成參數**：`image_size="2K"`、`thinking_level="high"`、預設取樣參數、單次通過（不做集成）、停用外部搜尋與擷取

**1. DIS-VD（bbox 提示詞）**（N = 470，官方 HQ-SAM 協定；緊貼真值的邊界框 `[ymin, xmin, ymax, xmax]` 正規化至 [0, 1000]）：

```prompt
Given this image, generate an image of the segmentation mask for the object tightly bounded by {"box_2d": [ymin, xmin, ymax, xmax]} (in [ymin, xmin, ymax, xmax] coordinates normalized to 0-1000). All pixels belonging to that object will be filled with a solid white color, and all background pixels—including any background visible through interior holes, gaps, meshes, or openings—will be filled with solid black.
```

*解碼*：以雙線性插值將 RGB 輸出調整為原始 (W, H) 大小，平均 RGB 通道，並以 > 127 二值化（原始未裁剪遮罩，不做邊界框裁剪）。

**2. RefCOCOg val**（N = 4,896，UMD 驗證分割；`{text}` 為指稱表達式）：

```prompt
[TASK: REFERRING_SEGMENTATION] Generate an image of the segmentation mask where only the exact object(s) or region described as "{text}" are filled with solid white and the rest of the image is filled with solid black.
```

*解碼*：以雙線性插值將 RGB 輸出調整為原始 (W, H) 大小，平均 RGB 通道，並以 > 127 二值化。

**3. ReasonSeg val**（N = 200，官方 LISA 協定，排除忽略區域；`{text}` 為基準測試查詢，依資料集的 `is_sentence` 旗標分流）：

*短語（`is_sentence = False`，87 個範例）*：

```prompt
[TASK: REFERRING_SEGMENTATION] Generate an image of the segmentation mask where only the exact concrete visible object(s) or part(s) described as "{text}" are filled with solid white and the rest of the image is filled with solid black. Look closely at small or subtle details so the exact matching object or part is cleanly highlighted.
```

*完整問題（`is_sentence = True`，113 個範例）*：

```prompt
[TASK: REFERRING_SEGMENTATION] Answer the question by generating an image of the segmentation mask where only the exact concrete visible object(s) or part(s) answering "{text}" are filled with solid white and the rest of the image is filled with solid black. Look closely at small or subtle details so the exact answering object or part is cleanly highlighted.
```

*解碼*：以雙線性插值將 RGB 輸出調整為原始 (W, H) 大小，平均 RGB 通道，並以 > 127 二值化。

**4. Cityscapes val**（N = 500，19 個評估類別，官方 `cityscapesScripts` 協定）：

```prompt
[TASK: SEMANTIC_SEGMENTATION] Generate a semantic segmentation map where each pixel is assigned one of the following RGB colors (do not use black (0, 0, 0) or any unlisted color):
road: RGB(128, 64, 128)
sidewalk: RGB(244, 35, 232)
building: RGB(70, 70, 70)
wall: RGB(102, 102, 156)
fence: RGB(190, 153, 153)
pole: RGB(153, 153, 153)
traffic light: RGB(250, 170, 30)
traffic sign: RGB(220, 220, 0)
vegetation: RGB(107, 142, 35)
terrain: RGB(152, 251, 152)
sky: RGB(70, 130, 180)
person: RGB(220, 20, 60)
rider: RGB(255, 0, 0)
car: RGB(0, 0, 142)
truck: RGB(0, 0, 70)
bus: RGB(0, 60, 100)
train: RGB(0, 80, 100)
motorcycle: RGB(0, 0, 230)
bicycle: RGB(119, 11, 32)
```

*解碼*：以最近鄰插值將 RGB 輸出調整為 2048 × 1024，並依歐氏 RGB 距離，將每個像素指派至 19 色調色盤中最近的類別。

**5. PBench**（N = 6,338，涵蓋 6 個分割，官方 Mask Macro-F1 協定；`{expr}` 為未修改的基準測試表達式）：

```prompt
Based on this image, generate an image of the corresponding instance segmentation map, where each instance of "{expr}" is segmented in a distinct color, and the rest of the pixels are solid black.
```

*解碼*：將 RGB 輸出調整為原始 (W, H) 大小（縮小時用 `INTER_AREA`，放大時用 `INTER_LINEAR`），並使用 [Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb) 的 `decode_instance_masks` 擷取每個實例的二值遮罩。

**6. SA-Co/Gold**（N = 166,766 組圖像—短語配對，涵蓋 7 個分割，官方 SAM 3 `CGF1Evaluator`，含 3 組 oracle 真值集合；`{class_name}` 為概念短語）：

```prompt
Based on this image, generate an image of the corresponding instance segmentation map, where each instance of "{class_name}" is segmented in a distinct color, and the rest of the pixels are solid black. If there is no instance of "{class_name}" visible in the image, just reply "Nothing to segment."
```

*解碼*：將回傳的 RGB 圖譜調整為原始 (W, H) 大小（縮小時用 `INTER_AREA`，放大時用 `INTER_LINEAR`），並使用 [Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb) 的 `decode_instance_masks` 擷取每個實例的二值遮罩。

### 單目表面法線 {#monocular-surface-normals}

在不使用相機內參、零樣本評估平均角度誤差與 < 11.25° 準確率的條件下，**Nano Banana 3** 在 **MPI Sintel** 的 MAE 與 < 11.25° 兩項指標，以及 **iBims-1** 的 < 11.25° 指標上，創下新的零樣本最佳成績。

#### 基準測試 {#monocular-surface-normals-benchmarks}


| 基準測試 | 指標 | Nano Banana 3（零樣本） | 其他最佳零樣本模型 |
| --- | --- | --- | --- |
| [**iBims-1**](https://arxiv.org/abs/1805.01328) | MAE (°) ↓ | 14.7° | **14.2°** ([WorldMirror 2.0](https://arxiv.org/abs/2604.14268)) |
|  | < 11.25° ↑ | **73.5%** | 71.9% ([Marigold V2](https://arxiv.org/abs/2609.08084)) |
| [**MPI Sintel**](https://doi.org/10.1007/978-3-642-33783-3_44) | MAE (°) ↓ | **24.8°** | 25.6° ([PINE-H](https://arxiv.org/abs/2611.29389)) |
|  | < 11.25° ↑ | **38.2%** | 32.5% ([PINE-H](https://arxiv.org/abs/2611.29389)) |
| [**ScanNet**](https://arxiv.org/abs/1702.04405) | MAE (°) ↓ | 16.6° | **12.1°** ([WorldMirror 2.0](https://arxiv.org/abs/2604.14268)) |
|  | < 11.25° ↑ | 61.4% | **70.7%** ([WorldMirror 2.0](https://arxiv.org/abs/2604.14268)) |


*所有 Nano Banana 3 預測皆為零樣本，且不使用相機內參。*

**詳細結果**

**評估設定**

* **模型**：`gemini-nano-banana-3`
* **生成參數**：`image_size="2K"`、`thinking_level="high"`、預設取樣參數、單次通過（不做集成）、停用外部搜尋與擷取
* **基準測試**：iBims-1（100 張圖像）、MPI Sintel（1,064 個影格）與 ScanNet（300 張圖像）

**提示詞（全部 3 項基準測試相同）**：

```prompt
Generate a camera-space 3D surface normal map aligned 1:1 with every pixel of this image (+x right, +y up, +z toward viewer; R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), tilted left+camera is orchid pink (218, 128, 218), and tilted right+camera is medium blue (37, 128, 218), blending smoothly across curves while stripping away all lighting, shadows, and textures.
```

**解碼與評估協定**：每個 RGB 像素線性對應至 [-1, 1]³（`v = rgb / 255.0 * 2.0 - 1.0`，其中 `nx = -v_R`、`ny = v_G`、`nz = v_B`），以雙線性插值調整為原始真值 (W, H) 大小，並做 L2 正規化為單位向量（與 [Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb) 一致）。角度誤差（MAE 與 < 11.25°）依標準的像素平均 DSINE 協定，彙總所有有效的真值像素計算。

### 單目深度估計 {#monocular-depth-estimation}

在六項公開深度基準測試中，**Nano Banana 3** 掌握了強勁的相對 3D 場景結構，在不使用相機內參的情況下逼近專用深度模型，同時能直接從 RGB 像素產出粗略、未對齊的度量深度。

#### 基準測試 {#monocular-depth-estimation-benchmarks}


| 基準測試 | 指標 | Nano Banana 3（零樣本） | 其他最佳零樣本模型 |
| --- | --- | --- | --- |
| [**DA-2K**](https://arxiv.org/abs/2406.09414) | 成對準確率 ↑ | 96.7% | **97.6%** ([BriGeS](https://arxiv.org/abs/2505.23400)) |
| [**Booster**](https://arxiv.org/abs/2301.08245) | 對齊 δ1 ↑ | 99.0% | **99.7%** ([Depth Pro 2](https://arxiv.org/abs/2611.26603)) |
|  | 度量 δ1 ↑ | 52.4% | **74.8%** ([DAGE](https://arxiv.org/abs/2603.03744)) |
| [**iBims-1**](https://arxiv.org/abs/1805.01328) | 對齊 δ1 ↑ | 97.5% | **98.9%** ([MoGe-3](https://arxiv.org/abs/2607.17967)) |
|  | 度量 δ1 ↑ | 47.3% | **94.6%** ([UniDepthV2](https://arxiv.org/abs/2502.20110)) |
| [**KITTI**](https://doi.org/10.1177/0278364913491297) | 對齊 δ1 ↑ | 95.9% | **98.4%** ([Depth Pro 2](https://arxiv.org/abs/2611.26603)) |
|  | 度量 δ1 ↑ | 36.3% | **98.6%** ([UniDepth](https://arxiv.org/abs/2403.18913)) |
| [**ETH3D**](https://openaccess.thecvf.com/content_cvpr_2017/html/Schops_A_Multi-View_Stereo_CVPR_2017_paper.html) | 對齊 δ1 ↑ | 95.6% | **99.6%** ([Depth Pro 2](https://arxiv.org/abs/2611.26603)) |
|  | 度量 δ1 ↑ | 39.4% | **93.5%** ([Vision Banana](https://arxiv.org/abs/2604.20329)) |
| [**NYUv2**](https://doi.org/10.1007/978-3-642-33715-4_54) | 對齊 δ1 ↑ | 95.2% | **98.7%** ([π³](https://arxiv.org/abs/2507.13347)) |
|  | 度量 δ1 ↑ | 65.6% | **98.4%** ([UniDepth](https://arxiv.org/abs/2403.18913)) |


*對齊 δ1 是逐張影像做尺度與平移對齊後，落在真值 1.25× 範圍內的像素百分比；度量 δ1 則在不做任何對齊的情況下套用相同門檻。*

**詳細結果**

**評估設定**

* **模型**：`gemini-nano-banana-3`
* **生成參數**：`image_size="2K"`、`thinking_level="high"`、預設取樣參數、單次通過（不做集成）、停用外部搜尋與擷取
* **基準測試**：DA-2K（1,033 張圖像／2,068 組配對）、Booster（228 個場景）、iBims-1（100 張圖像）、KITTI Eigen 測試集（652 張圖像）、ETH3D（454 張圖像）與 NYUv2 Eigen 測試集（654 張圖像）

**提示詞（全部 6 項基準測試相同）**：

```prompt
[TASK: MONOCULAR_METRIC_DEPTH] Produce a metric depth visualization for this image using strictly this continuous rainbow color gradient in meters (do not use any other colormap): black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at 4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. Along receding ground planes, start at the true physical distance of the bottom image border (~1m on close-ups, ~2m in rooms, ~5-7m cyan/sky blue in street scenes) and blend smoothly without original colors, textures, or shadows.
```

**解碼與評估協定**：使用 [Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb) 的 `decode_hilbert_depth`，將 RGB 輸出解碼為以公尺為單位的度量深度（DA-2K 的預測在比較點配對前，先以雙線性插值調整為原始圖像解析度）。度量 δ1 直接評估解碼後的度量深度，不做任何對齊；對齊 δ1 則先在逆深度（視差）空間中，對有效像素以最小平方法擬合逐張影像的仿射尺度與平移，再計算 δ1。套用官方基準測試裁剪與深度範圍：NYUv2 Eigen 裁剪（[45:471, 41:601]，(0.1, 10] m）、KITTI Garg 裁剪（(0.1, 80] m）、iBims-1（(0.1, 10] m）、Booster（228 個場景）、ETH3D（454 個雷射深度影格）與 DA-2K（2,068 組相對點配對）。

## 限制與未來方向 {#limitations-and-future-directions}

雖然 Nano Banana 3 為密集視覺感知帶來前所未有的彈性，仍有四項實務限制：

* **穩健性**：作為通用生成模型，Nano Banana 3 偶爾會偏離嚴格的色彩圖例，或保留淡淡的輸入紋理；調整提示詞或集成多次預測可解決多數情況。
* **深度溢出**：銳利輪廓邊緣的抗鋸齒在 3D 重建中可能解碼為虛假的「飛像素」，標準的不連續性過濾可緩解此問題。
* **絕對度量尺度**：儘管相對幾何表現強勁，未對齊的度量深度仍落後專門模型。
* **速度與成本**：圖像生成每一影格都比輕量專門模型更慢、更貴，因此最適合離線、創意、標註與長尾工作流程，而非即時邊緣推論。

## 參考資料 {#references}

### Vision Banana 報告 {#vision-banana-report}

* **Vision Banana**：V. Gabeur et al., [Image Generators are Generalist Vision Learners](https://arxiv.org/abs/2604.20329), arXiv:2604.20329, 2026 （[專案頁面](https://vision-banana.github.io/)）.

### 基準測試 {#benchmarks}

* **Booster**：P. Zama Ramirez et al., [Booster: A Benchmark for Depth from Images of Specular and Transparent Surfaces](https://arxiv.org/abs/2301.08245), CVPR 2022 / IEEE TPAMI 2024.
* **Cityscapes**：M. Cordts et al., [The Cityscapes Dataset for Semantic Urban Scene Understanding](https://arxiv.org/abs/1604.01685), CVPR 2016.
* **DA-2K**：L. Yang et al., [Depth Anything V2](https://arxiv.org/abs/2406.09414), NeurIPS 2024.
* **DIS-VD (DIS5K)**：X. Qin et al., [Highly Accurate Dichotomous Image Segmentation](https://arxiv.org/abs/2203.03041), ECCV 2022.
* **ETH3D**：T. Schöps et al., [A Multi-View Stereo Benchmark with High-Resolution Images and Multi-Camera Videos](https://openaccess.thecvf.com/content_cvpr_2017/html/Schops_A_Multi-View_Stereo_CVPR_2017_paper.html), CVPR 2017.
* **iBims-1**：T. Koch et al., [Evaluation of CNN-based Single-Image Depth Estimation Methods](https://arxiv.org/abs/1805.01328), ECCV Workshops 2018 (CC BY 4.0).
* **KITTI**：A. Geiger et al., [Vision meets Robotics: The KITTI Dataset](https://doi.org/10.1177/0278364913491297), IJRR 2013; Eigen 測試分割來自 D. Eigen et al., [Depth Map Prediction from a Single Image using a Multi-Scale Deep Network](https://arxiv.org/abs/1406.2283), NeurIPS 2014.
* **MPI Sintel**：D. J. Butler et al., [A Naturalistic Open Source Movie for Optical Flow Evaluation](https://doi.org/10.1007/978-3-642-33783-3_44), ECCV 2012.
* **NYUv2**：N. Silberman et al., [Indoor Segmentation and Support Inference from RGBD Images](https://doi.org/10.1007/978-3-642-33715-4_54), ECCV 2012.
* **PBench**：A. Bevli et al., [Falcon Perception](https://arxiv.org/abs/2603.27365), arXiv:2603.27365, 2026 （資料集：[tiiuae/PBench](https://huggingface.co/datasets/tiiuae/PBench)，Apache 2.0）.
* **ReasonSeg**：X. Lai et al., [LISA: Reasoning Segmentation via Large Language Model](https://arxiv.org/abs/2308.00692), CVPR 2024.
* **RefCOCOg**：J. Mao et al., [Generation and Comprehension of Unambiguous Object Descriptions](https://openaccess.thecvf.com/content_cvpr_2016/html/Mao_Generation_and_Comprehension_CVPR_2016_paper.html), CVPR 2016; UMD 分割來自 V. K. Nagaraja et al., [Modeling Context Between Objects for Referring Expression Understanding](https://arxiv.org/abs/1608.00525), ECCV 2016.
* **SA-Co/Gold**：N. Carion et al., [SAM 3: Segment Anything with Concepts](https://arxiv.org/abs/2511.16719), Meta AI, arXiv:2511.16719, 2025 （資料集：[facebook/SACo-Gold](https://huggingface.co/datasets/facebook/SACo-Gold)，Meta SAM License）.
* **ScanNet**：A. Dai et al., [ScanNet: Richly-annotated 3D Reconstructions of Indoor Scenes](https://arxiv.org/abs/1702.04405), CVPR 2017.

### 比較模型 {#compared-models}

* **ActiveSAM**：T. D. Tien and Z. Shen, [ActiveSAM: Fast and Accurate Open-Vocabulary Semantic Segmentation with Frozen SAM 3](https://arxiv.org/abs/2606.16996), arXiv:2606.16996, 2026.
* **BriGeS**：S. Ma et al., [Bridging Geometric and Semantic Foundation Models for Generalized Monocular Depth Estimation](https://arxiv.org/abs/2505.23400), arXiv:2505.23400, 2025.
* **DAGE**：T. D. Ngo et al., [DAGE: Dual-Stream Architecture for Efficient and Fine-Grained Geometry Estimation](https://arxiv.org/abs/2603.03744), CVPR 2026.
* **Depth Anything V2**：L. Yang et al., [Depth Anything V2](https://arxiv.org/abs/2406.09414), NeurIPS 2024.
* **Depth Pro 2**：P. Hu et al., [Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth](https://arxiv.org/abs/2611.26603), arXiv:2611.26603, 2026.
* **Falcon Perception-HD**：S. Chaybouti et al., [Falcon Perception-HD: High Density Perception via Reinforcement Learning](https://arxiv.org/abs/2608.18881), arXiv:2608.18881, 2026.
* **HQ-SAM**：L. Ke et al., [Segment Anything in High Quality](https://arxiv.org/abs/2306.01567), NeurIPS 2023.
* **Marigold V2**：I. Pavlovic et al., [Marigold V2: Revisiting Diffusion Transformers for Monocular Depth Estimation](https://arxiv.org/abs/2609.08084), arXiv:2609.08084, 2026.
* **MoGe-3**：L. Kong et al., [MoGe-3: Fine-Detail Monocular Geometry Estimation with Self-Guided Sparse Volumetric Refinement](https://arxiv.org/abs/2607.17967), arXiv:2607.17967, 2026.
* **π³**：Y. Wang et al., [π³: Permutation-Equivariant Visual Geometry Learning](https://arxiv.org/abs/2507.13347), ICLR 2026.
* **PINE-H**：Z. Ren et al., [PINE: Point, Instance and Normal Estimation in One-Step Diffusion Model](https://arxiv.org/abs/2611.29389), arXiv:2611.29389, 2026.
* **SAM 3**：N. Carion et al., [SAM 3: Segment Anything with Concepts](https://arxiv.org/abs/2511.16719), Meta AI, arXiv:2511.16719, 2025.
* **UniDepth**：L. Piccinelli et al., [UniDepth: Universal Monocular Metric Depth Estimation](https://arxiv.org/abs/2403.18913), arXiv:2403.18913, 2024.
* **UniDepthV2**：L. Piccinelli et al., [UniDepthV2: Universal Monocular Metric Depth Estimation Made Simpler](https://arxiv.org/abs/2502.20110), arXiv:2502.20110, 2025.
* **Vision Banana**：V. Gabeur et al., [Image Generators are Generalist Vision Learners](https://arxiv.org/abs/2604.20329), arXiv:2604.20329, 2026 （[專案頁面](https://vision-banana.github.io/)）.
* **WorldMirror 2.0**：Tencent Hunyuan, [HY-World 2.0: A Multi-Modal World Model for Reconstructing, Generating, and Simulating 3D Worlds](https://arxiv.org/abs/2604.14268), arXiv:2604.14268, 2026.

