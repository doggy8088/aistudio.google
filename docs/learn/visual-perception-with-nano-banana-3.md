# 以 Nano Banana 3 進行可提示的視覺感知


**Google AI Studio**

測試可提示感知、編輯圖像，並以 Nano Banana 3 建立應用程式。

[開始建立](https://aistudio.google.com/)


### 模型 {#model}

  * gemini-nano-banana-3 (`gemini-nano-banana-3`) - 透過 Interactions API 統一圖像生成、編輯，以及可提示的 2D 遮罩、度量深度與 3D 表面法線。

  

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

![動畫展示 Nano Banana 3 生成並編輯鵝卵石公園場景，接著產出像素對齊的語意分割、實例分割、指稱分割、深度與 3D 表面法線。](https://www.gstatic.com/cloud-cms/39ca479771c563139e68e3f8f7d3dec3.webp)**運作方式分為三個步驟：**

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

![並排比較原始購物車圖像、標準表面法線，以及移除遮擋後重建出的後方購物車、護柱與路緣。](https://www.gstatic.com/cloud-cms/06cf48fa581097118da2f62f8e759a6e.webp)### 2. 反射表面：鏡面平面與虛擬幾何  

* **提示詞 1（第一表面）**： *"...In the case of reflective surfaces (e.g., mirrors), predict the surface normals of the flat mirror glass surface itself, treating it as a flat opaque plane and ignoring everything reflected inside it."*
* **提示詞 2（反射場景）**： *"...In the case of reflective surfaces (e.g., mirrors), do not predict the surface normal of the mirror glass; instead, predict the 3D surface normals of the scene and objects reflected inside the mirror."*

![並排比較極簡石材浴室與圓形木框鏡子、第一表面玻璃平面的法線，以及鏡中反射的木質室內空間的 3D 法線。](https://www.gstatic.com/cloud-cms/103934f19ad75f17986f9ea2c2c9599c.webp)### 3. 所描繪的 3D 場景與實體媒材  

* **提示詞 1（所描繪的 3D 場景）**： *"...Ignore the paper cracks and creases, and predict the 3D surface normals of the person depicted in the photograph."*
* **提示詞 2（實體印刷品）**： *"...Predict only the surface normals of the crumpled blank paper sheet (flat light blue with only physical cracks and creases), completely erasing all printed portrait, face, hair, and clothing details."*

![並排比較有摺痕的復古肖像照片、所描繪人物的 3D 法線，以及帶摺痕起伏的平坦紙張印刷品表面法線。](https://www.gstatic.com/cloud-cms/0b3f94ab45093c0ae1bc254e824cb78c.webp)### 4. 透明表面：穿透玻璃與第一表面深度  

* **提示詞 1（穿透玻璃）**： *"...For transparent surfaces like glass, ignore them and predict the depth of the scene behind them."*
* **提示詞 2（第一表面）**： *"...For transparent surfaces like glass, treat the glass as opaque and predict the depth of the glass surface itself, ignoring what is behind it."*

![並排比較窗外景色照片、穿透玻璃的室外度量深度，以及第一表面玻璃平面的深度。](https://www.gstatic.com/cloud-cms/2f5b2ff06cfa09318cd027ef7a5bd80a.webp)![動畫同步呈現直接由 Nano Banana 3 RGB 深度圖解碼的 3D 點雲環繞畫面，比較左側的穿透玻璃深度與右側的第一表面玻璃平面深度。](https://www.gstatic.com/cloud-cms/8263323329bce06581a6e32623fc4738.webp)### 5. 所描繪的藝術作品與平坦畫布  

* **提示詞 1（平坦畫布）**： *"...Consider the framed painting on the wall as a flat coplanar surface flush with the wall, ignoring the scene painted on it."*
* **提示詞 2（所描繪的場景）**： *"...Do not consider the framed painting as a flat surface; instead, estimate the 3D metric depth of the coastal scene and boats depicted inside the painting."*

![並排比較牆上裝框的海岸畫作、平坦共面的畫布深度，以及畫中所描繪海景的 3D 度量深度。](https://www.gstatic.com/cloud-cms/bb48739c89f362ea72abd6d89f423bb8.webp)## 超越固定分類體系的開放式 2D 分割  

Nano Banana 3 不受固定類別限制，能處理擁擠的微小實例、字體排印、世界知識排序、面朝向規則，以及純幾何提示詞。

### 1. 密集擁擠的實例分割 {#1-dense-crowded-instance-segmentation}

```prompt
Segment each corn kernel in a distinct solid color, the other pixels will be solid black. No gradients, no borders, just solid colors.
```

![並排比較玉米穗，以及 Nano Banana 3 密集擁擠實例分割遮罩，為數百顆玉米粒指定各異的平塗實色。](https://www.gstatic.com/cloud-cms/0e0a515fa9d892655d708c9faf6b69cf.webp)### 2. 字體排印與字元層級分割  

```prompt
Generate a segmentation mask for each instance of the letter 'e' (both lowercase and uppercase). Each mask will have a distinct solid color, and all other pixels will be solid black. No gradients, no borders, just solid colors.
```

![並排比較多樣的字體排印風格，以及 Nano Banana 3 的平塗實色字元遮罩，隔離每一個大寫與小寫字母 e。](https://www.gstatic.com/cloud-cms/cf9bba12c5ea2debf28ee725b6f1caa2.webp)### 3. 世界知識條件  

```prompt
Generate the instance segmentation masks for the vehicles. Each segmentation mask will have a distinct solid greyscale shade and will be rendered on a solid red background. The faster the vehicle, the brighter the color of its segmentation mask. No gradients, no borders, no shading, just solid flat colors.
```

![並排比較 12 輛載具，以及紅色背景上依速度排序的灰階分割遮罩，從熱氣球到火箭。](https://www.gstatic.com/cloud-cms/b0ec265b1cddf4db2f2bf4b2dab1634f.webp)### 4. 由指令定義的 3D 面朝向語意  

```prompt
Segment the top-facing surfaces of the wood blocks in solid blue, the front-facing surfaces (facing the bottom-right corner of the image) of the blocks in solid red, and the side faces of the blocks in solid green. The rest of the pixels will be yellow. No gradients, just solid colors.
```

![並排比較木塊，以及面朝向分割遮罩：在黃色背景上，頂面著藍色、右前面著紅色、側面著綠色。](https://www.gstatic.com/cloud-cms/fdfa369711c876b86282bae5e720eb7e.webp)### 5. 純幾何提示詞（邊界框與點）  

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

![並排比較早餐桌場景，以及純粹由三個邊界框與三個點驅動、無文字標籤的分割遮罩。](https://www.gstatic.com/cloud-cms/e53ea91198ef447670c932841bae5075.webp)## 從密集感知圖譜到真實世界應用  

解碼之後，Nano Banana 3 的像素對齊輸出可直接進入既有的渲染引擎、著色器與內容管線，無需串接多個分開的視覺模型。

### 即時重新打光 {#real-time-relighting}

針對同一張圖像同時要求度量深度圖與相機空間法線圖，就能取得 3D G-buffer 的核心幾何通道。將它們送入即時著色器，即可從單張輸入相片實現互動式點光源重新打光，包含距離衰減、鏡面反射反應與光線步進陰影。

![互動式 3D 重新打光示範，使用 Nano Banana 3 從單張 2D 相片預測的像素對齊度量深度與表面法線。](https://www.gstatic.com/cloud-cms/ef5b78027977f5a7bc8f1198e7c4d104.webp)### 遊戲資產的角色分解  

概念到 3D 的工作流程通常需要人工遮罩、法線烘焙與道具重繪。使用同一個 API 端點，您可以直接從角色三視圖擷取跨視角一致的部位 ID 遮罩與 3D 法線，再提示模型將每個標記元件隔離為乾淨的參考渲染圖，供資產團隊或圖像到 3D 生成器使用。

![奇幻森林煉金術士的正面與側面三視圖，附跨視角一致的部位遮罩、3D 表面法線，以及隔離出的模組化 3D 資產，包括女巫帽、連帽小斗篷、束腰外衣與藥水腰帶。](https://www.gstatic.com/cloud-cms/6df36f310f9383e2707c0ae42810e86f.webp)### 2.5D 動畫的單次著色器圖表  

Nano Banana 3 能在單次呼叫中結合多個紋理通道，降低延遲與成本。例如，它可以在一張圖像輸出中同時生成透明去背圖、深度與表面法線。由於它也理解視覺語意，還能為著色器效果生成任意遮罩，例如角色呼吸時哪些部位會移動。

![Nano Banana 3 生成的兩張單次著色器圖表：上方在單次呼叫中產出透明去背圖、3D 表面法線與度量深度，下方則是浮現的金屬度、粗糙度與呼吸位移遮罩。](https://www.gstatic.com/cloud-cms/2e74cefeb130707f5bdd0ceffa62d38b.webp)![動畫呈現 2.5D 角色渲染，結合單次去背圖、深度、表面法線與浮現的呼吸遮罩，實現視差、動態打光與動畫效果。](https://www.gstatic.com/cloud-cms/bf78e36e6d15fe3d80476e9ee8289ee7.webp)## 試用互動式示範  

直接在 Google AI Studio 中探索可提示視覺感知與即時 2.5D 重新打光：

### Visual Perception Studio {#visual-perception-studio}

以 Nano Banana 3 進行可提示視覺感知：開放詞彙 2D 分割、度量深度 3D 點雲與 3D 表面法線。


![Visual Perception Studio 示範，展示以 Nano Banana 3 進行 2D 分割、度量深度與 3D 表面法線](https://www.gstatic.com/aistudio-static/editorial/visual-perception-with-nano-banana-3/b0a0439e.webp)


### Nano Banana 3：2.5D 打光與待機動畫示範 {#nano-banana-3-25d-lighting-and-idle-animation-demo}

Nano Banana 3 打包著色器圖譜（法線、深度、PBR 與呼吸遮罩）的互動式 WebGL2 示範，具備即時重新打光。


![Nano Banana 3 2.5D 打光與待機動畫示範](https://www.gstatic.com/aistudio-static/applets/nano_banana_3_25d_lighting_and_animation_demo/image.png)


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
| [**ReasonSeg**](https://arxiv.org/abs/2308.00692) **val** | gIoU ↑ | **81.9%** | 81.4% (Gemini 4 Hydrogen + [SAM 3](https://arxiv.org/abs/2511.16719)) |
| [**Cityscapes**](https://arxiv.org/abs/1604.01685) **val** | mIoU ↑ | **76.6%** | 73.0% ([ActiveSAM](https://arxiv.org/abs/2606.16996)) |
| [**PBench**](https://arxiv.org/abs/2603.27365) | Mask F1 ↑ | **67.1%** | 59.4% ([Falcon Perception-HD](https://arxiv.org/abs/2608.18881)) |
| [**SA-Co/Gold**](https://arxiv.org/abs/2511.16719) | cgF1 ↑ | **57.6%** | 47.5% (Gemini 3.1 Flash-Lite + [Vision Banana](https://arxiv.org/abs/2604.20329)) |


??? note "**2D 分割詳細基準測試表（6 項基準測試）**"


      Nano Banana 3（透過 Gemini API 以 2K 解析度、高思考程度零樣本評估，停用外部搜尋與擷取，不使用相機內參）與已發表先前研究在官方評估協定下的逐項基準測試完整比較。當基準測試定義了官方訓練分割時，模型分為零樣本與在基準測試分割上訓練兩組。每張表中，Nano Banana 3 列與每個指標欄位的最佳零樣本分數以**粗體**顯示。

      **1. DIS-VD（邊界框提示的二分分割，N = 470）**


    | 模型 | mIoU (%) ↑ | mBIoU (%) ↑ | 來源 |
    | --- | --- | --- | --- |
    | ***零樣本評估（未在 DIS-TR 上訓練）*** |  |  |  |
    | **Nano Banana 3 (2K)** | **91.22** | **88.71** | **本研究（原始、未裁剪）** |
    | Nano Banana 3 (1K) | 90.42 | 87.83 | 本研究（原始、未裁剪） |
    | HQ-SAM (ViT-L, 未使用 DIS) | 74.7 | 66.2 | [HQ-SAM （表 16)](https://arxiv.org/abs/2306.01567) |
    | HQ-SAM (ViT-L, 未使用 DIS 與 ThinObj) | 72.9 | 63.1 | [HQ-SAM （表 16)](https://arxiv.org/abs/2306.01567) |
    | SAM (ViT-L) | 62.0 | 52.8 | [HQ-SAM （表 2)](https://arxiv.org/abs/2306.01567) |
    | EfficientSAM (ViT-Ti) | 61.3 | 52.0 | [RWKV-SAM （表 3)](https://arxiv.org/abs/2406.19369) |
    | SAM 2 (Hiera-L)† | 57.6 | 50.7 | [SAM2Refiner （表 1)](https://arxiv.org/abs/2502.09660) |
    | SAM 2 (Hiera-B+)† | 57.2 | 49.9 | [SAM2Refiner （表 1)](https://arxiv.org/abs/2502.09660) |
    | SAM (ViT-H) | 57.1 | 49.3 | [FSANet （表 II)](https://arxiv.org/abs/2609.16773) |
    | ***在 DIS-TR 上訓練（DIS5K 訓練分割 / HQSeg-44K）*** |  |  |  |
    | ELE-SAM (ViT-L) | 88.0 | 78.0 | [ELE-SAM （表 3)](https://arxiv.org/abs/2505.22105) |
    | SAM2Refiner (Hiera-L)† | 85.2 | 80.6 | [SAM2Refiner （表 1)](https://arxiv.org/abs/2502.09660) |
    | SAM2Refiner (Hiera-B+)† | 83.4 | 78.5 | [SAM2Refiner （表 1)](https://arxiv.org/abs/2502.09660) |
    | PA-SAM (ViT-L) | 81.5 | 73.9 | [PA-SAM （表 1)](https://arxiv.org/abs/2401.13051) |
    | FSANet-H (ViT-H) | 81.4 | 75.0 | [FSANet （表 II)](https://arxiv.org/abs/2609.16773) |
    | VMamba-S + SAM | 81.2 | 76.0 | [RWKV-SAM （表 3)](https://arxiv.org/abs/2406.19369) |
    | RWKV-SAM (19.7M) | 80.5 | 75.2 | [RWKV-SAM （表 3)](https://arxiv.org/abs/2406.19369) |
    | HQ-SAM (ViT-H) | 79.2 | 71.4 | [FSANet （表 II)](https://arxiv.org/abs/2609.16773) |
    | HQ-SAM (ViT-L) | 78.6 | 70.4 | [HQ-SAM （表 2)](https://arxiv.org/abs/2306.01567) |


      *官方 HQ-SAM DIS-VD 協定（470 張圖像、緊密的 GT 邊界框提示詞、原生解析度計分）。Nano Banana 3（2K）另外達到 82.36% b5IoU 與 94.7% 的逐圖 mIoU 中位數（348/470 ≥ 90% mIoU）。† 在 SAM2Refiner 執行器下評估（其中 SAM ViT-L 為 55.5 / 47.9、HQ-SAM ViT-L 為 77.4 / 69.2）。*

      **2. RefCOCOg（UMD 驗證集，N = 4,896）**


    | 模型 | cIoU (%) ↑ | gIoU (%) ↑ | 來源 |
    | --- | --- | --- | --- |
    | ***零樣本評估*** |  |  |  |
    | **Nano Banana 3** | **78.48** | **79.37** | **本研究** |
    | Vision Banana | 73.80 | — | [Open Vision Banana （表 4)](https://arxiv.org/abs/2611.15844) |
    | SAM 3 Agent (Gemini 2.5 Pro) | 73.40 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | SAM 3 Agent (Qwen3-VL 235B Thinking) | 72.10 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | SAM 3 Agent (Qwen2.5-VL 72B) | 68.80 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | LocHeads (LLaVA-1.5 13B) | 67.70 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | Open Vision Banana 9B (ZS) | 57.40 | — | [Open Vision Banana （表 4)](https://arxiv.org/abs/2611.15844) |
    | ReVision | 53.80 | — | [ReVision （表 3)](https://arxiv.org/abs/2610.23533) |
    | HybridGL (ViT-B/32) | 51.30 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | ***在基準測試訓練分割上訓練*** |  |  |  |
    | X-SAM (Phi-3 3.8B) | 83.80 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | SenseNova-Vision | 80.30 | — | [Open Vision Banana （表 4)](https://arxiv.org/abs/2611.15844) |
    | RICE (Qwen2.5-7B) | 79.80 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | Sa2VA-26B | 79.70 | — | [Sa2VA （表 6)](https://arxiv.org/abs/2501.04001) |
    | HyperSeg (Phi-2 2.7B) | 79.40 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | Sa2VA-8B (FT) | 79.30 | — | [Sa2VA （表 11)](https://arxiv.org/abs/2501.04001) |
    | UniLSeg-100 | 79.30 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | EVF-SAM （額外資料） | 78.20 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | GSVA-13B | 75.70 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | GLaMM (Vicuna 7B) | 74.20 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |
    | Open Vision Banana 9B (Non-ZS) | 69.20 | — | [Open Vision Banana （表 4)](https://arxiv.org/abs/2611.15844) |
    | LISA (LLaVA 7B) | 67.90 | — | [SAM 3 （表 41)](https://arxiv.org/abs/2511.16719) |


      *官方 RefCOCOg UMD 驗證分割（N = 4,896）。多數先前研究僅報告累積 IoU（cIoU）；Nano Banana 3 達到 78.48% cIoU 與 79.37% gIoU（逐圖 IoU 平均）。*

      **3. ReasonSeg（驗證集 N = 200、測試集 N = 779）**


    | 模型 | 驗證集 gIoU ↑ | 驗證集 cIoU ↑ | 測試集 gIoU ↑ | 測試集 cIoU ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- |
    | ***零樣本評估（未在 ReasonSeg 訓練集上訓練）*** |  |  |  |  |  |
    | **Nano Banana 3** | **81.88** | **83.81** | **80.83** | **76.54** | **本研究** |
    | SAM 3 Agent (Gemini 4 Hydrogen) | 81.43 | 79.30 | — | — | 我們的評估（SAM 3 Agent） |
    | Vision Banana (+ Gemini 2.5 Pro) | 79.30 | — | — | — | [Open Vision Banana （表 1)](https://arxiv.org/abs/2611.15844) |
    | SAM 3 Agent (Gemini 2.5 Pro) | 77.00 | 66.00 | 74.00 | 72.10 | [SAM 3 （表 39)](https://arxiv.org/abs/2511.16719) |
    | SAM 3 Agent (Qwen3-VL 235B Thinking) | 76.60 | 67.00 | 73.70 | 71.80 | [SAM 3 （表 39)](https://arxiv.org/abs/2511.16719) |
    | StAR + MV (Qwen3-VL 32B)† | — | — | 72.70 | 68.10 | [StAR （表 1)](https://arxiv.org/abs/2603.14382) |
    | StAR (Qwen3-VL 32B)† | — | — | 72.10 | 67.30 | [StAR （表 1)](https://arxiv.org/abs/2603.14382) |
    | SAM 3 Agent (Qwen2.5-VL 72B) | 74.60 | 65.10 | 70.80 | 64.00 | [SAM 3 （表 39)](https://arxiv.org/abs/2511.16719) |
    | SAM 3 Agent (Qwen3-VL 8B Thinking) | 68.50 | 57.40 | 70.20 | 67.30 | [SAM 3 （表 39)](https://arxiv.org/abs/2511.16719) |
    | Open Vision Banana 4B (ZS) + Gemini 3.1 Pro | 69.30 | — | — | — | [Open Vision Banana （表 5)](https://arxiv.org/abs/2611.15844) |
    | Seg-ReSearch-8B （使用網路搜尋）‡ | 73.30 | 72.20 | 67.40 | 59.00 | [Seg-ReSearch （表 2)](https://arxiv.org/abs/2602.04454) |
    | SAM 3 Agent (Llama 4 Maverick) | 68.50 | 61.50 | 67.10 | 60.90 | [SAM 3 （表 39)](https://arxiv.org/abs/2511.16719) |
    | DR2Seg (Qwen2.5-VL 7B + SAM 3) | 69.40 | 66.40 | 66.50 | 61.70 | [DR2Seg （表 10)](https://arxiv.org/abs/2601.09981) |
    | VisionReasoner-7B (Qwen2.5-VL 7B + SAM 2) | 66.30 | 59.80 | 63.60 | 58.20 | [DR2Seg （表 1)](https://arxiv.org/abs/2601.09981) |
    | RSVP (GPT-4o) | 64.70 | 63.10 | 60.30 | 60.00 | [RSVP （表 2)](https://arxiv.org/abs/2506.04277) |
    | WISE-7B | 63.50 | 59.20 | 60.30 | 58.50 | [WISE （表 1)](https://arxiv.org/abs/2604.02040) |
    | Seg-Zero-7B | 62.60 | 62.00 | 57.50 | 52.00 | [Seg-Zero （表 9)](https://arxiv.org/abs/2503.06520) |
    | LISA-13B (LLaVA-1.5, ZS) | 57.70 | 60.30 | 53.80 | 50.80 | [LISA （表 1)](https://arxiv.org/abs/2308.00692) |
    | Gemini Seg (Gemini 2.5 Flash) | 28.30 | 13.30 | 30.60 | 9.20 | [SAM 3 （表 39)](https://arxiv.org/abs/2511.16719) |
    | OVSeg | 28.50 | 18.60 | 26.10 | 20.80 | [LISA （表 1)](https://arxiv.org/abs/2308.00692) |
    | Grounded-SAM | 26.00 | 14.50 | 21.30 | 16.40 | [LISA （表 1)](https://arxiv.org/abs/2308.00692) |
    | ***在基準測試訓練分割上訓練（ReasonSeg 訓練集，N = 239）*** |  |  |  |  |  |
    | Open Vision Banana 4B (Non-ZS) + Gemma 4 31B | 74.60 | — | — | — | [Open Vision Banana （表 1)](https://arxiv.org/abs/2611.15844) |
    | AnchorSeg-13B (LLaVA-1.5, FT) | 67.90 | 73.00 | 67.70 | 68.10 | [AnchorSeg （表 1)](https://arxiv.org/abs/2604.18562) |
    | DR2Seg* (Qwen2.5-VL 7B, FT) | 68.50 | 65.80 | 66.10 | 63.60 | [DR2Seg （表 1)](https://arxiv.org/abs/2601.09981) |
    | CoReS-13B (LLaVA-1.5, FT) | 68.10 | — | 65.50 | — | [CoReS （表 1)](https://arxiv.org/abs/2404.05673) |
    | AnchorSeg-7B (LLaVA-1.5, FT) | 68.30 | 75.90 | 64.60 | 65.90 | [AnchorSeg （表 1)](https://arxiv.org/abs/2604.18562) |
    | READ-13B (LLaVA-1.5, FT) | — | — | 62.20 | 62.80 | [READ （表 3)](https://arxiv.org/abs/2412.17741) |
    | LISA-13B (LLaVA-1.5, FT) | 65.00 | 72.90 | 61.30 | 62.20 | [LISA （表 1)](https://arxiv.org/abs/2308.00692) |
    | X-SAM (Phi-3 3.8B) | 56.60 | 32.90 | 57.80 | 41.00 | [SAM 3 （表 39)](https://arxiv.org/abs/2511.16719) |
    | LISA-7B (LLaVA-1.5, FT) | 61.30 | 62.90 | 55.60 | 56.90 | [LISA （表 1)](https://arxiv.org/abs/2308.00692) |


      *官方 LISA 評估協定（排除 ignore 多邊形）。在查詢複雜度分割上，Nano Banana 3 達到 82.89% gIoU / 86.67% cIoU（驗證集短查詢，N = 87）、81.10% / 82.59%（驗證集長查詢，N = 113）、84.07% / 82.80%（測試集短查詢，N = 189）與 79.80% / 75.21%（測試集長查詢，N = 590），相較之下 SAM 3 Agent（Gemini 2.5 Pro）為 75.8% / 67.5%（測試集短查詢）與 73.4% / 73.2%（測試集長查詢）。† StAR 在 ReasonSeg-X（240 個樣本）上執行第二階段 RL；+ MV 彙整 32 個測試時樣本。‡ Seg-ReSearch-8B 在推論時使用即時網路搜尋。*

      **4. Cityscapes（驗證集，N = 500，19 個類別）**


    | 模型 | mIoU ↑ | iIoU ↑ | mIoU_cat ↑ | iIoU_cat ↑ | pAcc ↑ | mAcc ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- | --- | --- |
    | ***零樣本評估*** |  |  |  |  |  |  |  |
    | **Nano Banana 3 （標準色盤）** | **76.56** | **60.21** | **90.18** | **81.07** | **95.81** | **86.77** | **本研究** |
    | ActiveSAM | 73.04 | — | — | — | — | — | [ActiveSAM （表 1)](https://arxiv.org/abs/2606.16996) |
    | Nano Banana 3 （隨機色盤，1K） | 71.43 | 54.37 | 87.49 | 72.58 | 95.15 | 86.46 | 本研究 |
    | Vision Banana （標準色盤） | 69.90 | — | — | — | — | — | [Vision Banana （表 2)](https://arxiv.org/abs/2604.20329) |
    | SAM 3 （官方重現） | 66.28 | 51.74 | 88.17 | 78.80 | 94.50 | 76.50 | [我們的重現（論文：65.20）](https://arxiv.org/abs/2511.16719) |
    | Open Vision Banana 9B (ZS, R=1)† | 65.60 | — | — | — | — | — | [Open Vision Banana （表 1)](https://arxiv.org/abs/2611.15844) |
    | GiT-H universal (756M) | 61.80 | — | — | — | — | — | [GiT （表 5)](https://arxiv.org/abs/2403.09394) |
    | FC-CLIP (ConvNeXt-L) | 56.29 | — | — | — | 78.46 | 65.42 | [FC-CLIP / RINO-Zero](https://arxiv.org/abs/2308.02487) |
    | X-Decoder (L, COCO+ITP) | 52.00 | — | — | — | — | — | [X-Decoder （表 8)](https://arxiv.org/abs/2212.11270) |
    | CorrCLIP (ViT-L/14, 免訓練) | 51.10 | — | — | — | — | — | [CorrCLIP （表 1)](https://arxiv.org/abs/2411.10086) |
    | RADSeg+ (Base, 免訓練) | 50.96 | — | — | — | — | — | [RADSeg （表 1)](https://arxiv.org/abs/2511.19704) |
    | OpenSeeD (Swin-L, COCO+O365) | 47.80 | — | — | — | — | — | [OpenSeeD （表 2)](https://arxiv.org/abs/2303.08131) |
    | CAT-Seg (ViT-L, COCO) | 47.56 | — | — | — | — | — | [VocAlign （表 1)](https://arxiv.org/abs/2509.15225) |
    | Grounded-SAM | 47.41 | — | — | — | — | — | [arXiv:2605.17630 （表 2)](https://arxiv.org/abs/2605.17630) |
    | DINOv3 dino.txt (ViT-L) | 36.90 | — | — | — | — | — | [DINOv3 （表 16)](https://arxiv.org/abs/2508.10104) |
    | Qwen-Image-Edit (ZS) | 25.70 | — | 49.50 | — | 55.40 | — | [arXiv:2605.04566 （表 1)](https://arxiv.org/abs/2605.04566) |
    | RINO-Zero (Qwen-Image-Edit) | 24.30 | — | — | — | 66.59 | 44.38 | [RINO-Zero （表 4)](https://arxiv.org/abs/2607.12450) |
    | ***非零樣本（在 Cityscapes 訓練分割或 19 類駕駛本體上訓練）*** |  |  |  |  |  |  |  |
    | Mask2Former + ViT-P (InternImage-H) | 86.80 | — | — | — | — | — | [ViT-P （表 4)](https://arxiv.org/abs/2505.19795) |
    | DINOv3 （7B 凍結 + Mask2Former） | 86.10 | — | — | — | — | — | [DINOv3 （表 24)](https://arxiv.org/abs/2508.10104) |
    | OneFormer (InternImage-H) | 85.10 | — | — | — | — | — | [ViT-P （表 4)](https://arxiv.org/abs/2505.19795) |
    | EoMT (ViT-L DINOv2) | 84.20 | — | — | — | — | — | [EoMT （表 4)](https://arxiv.org/abs/2503.19108) |
    | Mask2Former (Swin-L) | 83.30 | — | — | — | — | — | [Mask2Former （表 6)](https://arxiv.org/abs/2112.01527) |
    | SegFormer (MiT-B5) | 82.40 | — | — | — | — | — | [SegFormer （表 1)](https://arxiv.org/abs/2105.15203) |
    | Rein++ (DINOv3-7B, 合成 19 類 DG) | 80.02 | — | — | — | — | — | [Rein++ (TPAMI 2026)](https://arxiv.org/abs/2508.01667) |
    | Rein (DINOv2-L, 合成 19 類 DG) | 78.40 | — | — | — | — | — | [Rein （表 5/11)](https://arxiv.org/abs/2312.04265) |
    | Open Vision Banana 4B (Non-ZS, R=20) | 76.40 | — | — | — | — | — | [Open Vision Banana （表 1)](https://arxiv.org/abs/2611.15844) |
    | SenseNova-Vision (CS 3.0K) | 71.20 | — | — | — | — | — | [SenseNova-Vision （表 4)](https://arxiv.org/abs/2607.06560) |


      *官方 cityscapesScripts 評估，涵蓋 19 個類別、7 個超類別（mIoU_cat、iIoU_cat）與 8 個 thing 類別（iIoU）。† Open Vision Banana（ZS，R=1）排除 Cityscapes 訓練集，但使用另外七個共用 Cityscapes 19 類本體的駕駛資料集訓練；此處顯示單次 R=1（20 次集成的 R=20 分數因不可比較而省略）。*

      **5. PBench（組合式與擁擠指稱分割，N = 6,338）**


    | 模型 | L0 (1,930) | L1 (1,108) | L2 OCR (969) | L3 空間（1,089） | L4 關係（861） | 密集（381） | 平均 ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | ***零樣本評估*** |  |  |  |  |  |  |  |  |
    | **Nano Banana 3** | **66.41** | **67.64** | **69.00** | **61.40** | **57.53** | **80.35** | **67.06** | **本研究** |
    | Falcon Perception-HD (0.63B, RL) | 64.9 | 64.2 | 40.4 | 54.7 | 51.8 | **80.5** | 59.4 | [Falcon Perc.-HD （表 1)](https://arxiv.org/abs/2608.18881) |
    | Falcon Perception (0.63B) | 65.1 | 63.6 | 38.0 | 53.5 | 49.1 | 72.6 | 57.0 | [Falcon Perc. （表 7)](https://arxiv.org/abs/2603.27365) |
    | Qwen3-VL-30B + SAM | **69.2** | **68.8** | 61.2 | 52.9 | 55.2 | 8.9 | 52.7 | [Falcon Perc.-HD （表 1)](https://arxiv.org/abs/2608.18881) |
    | Moondream3-9B + SAM | 63.2 | 59.6 | 41.8 | 45.4 | 42.3 | 12.9 | 50.5 | [Falcon Perc.-HD （表 1)](https://arxiv.org/abs/2608.18881) |
    | Qwen3-VL-4B + SAM | 67.3 | 63.9 | 58.2 | 49.0 | 48.3 | 8.4 | 49.2 | [Falcon Perc.-HD （表 1)](https://arxiv.org/abs/2608.18881) |
    | Qwen3-VL-8B + SAM | 65.6 | 65.6 | 58.2 | 49.1 | 50.9 | 4.7 | 49.0 | [Falcon Perc.-HD （表 1)](https://arxiv.org/abs/2608.18881) |
    | Moondream2-2B + SAM | 68.0 | 58.4 | 46.6 | 43.8 | 36.9 | 14.2 | 44.7 | [Falcon Perc.-HD （表 1)](https://arxiv.org/abs/2608.18881) |
    | SAM 3 （0.9B，原生遮罩） | 64.3 | 54.4 | 24.6 | 31.6 | 33.3 | 58.4 | 44.4 | [Falcon Perc.-HD （表 1)](https://arxiv.org/abs/2608.18881) |
    | Qwen3-VL-2B + SAM | 54.1 | 50.1 | 41.2 | 35.1 | 36.7 | 4.6 | 37.0 | [Falcon Perc.-HD （表 1)](https://arxiv.org/abs/2608.18881) |


      *官方 Mask Macro-F1（%），IoU 範圍 0.50:0.05:0.95（Level 0–4）與 IoU 0.50（Dense）。Nano Banana 3 另外達到 67.25% 的 6 分割 Box Macro-F1（L0 69.04%、L1 69.12%、L2 66.45%、L3 62.07%、L4 58.47%、Dense Box F1@0.5 78.36%，相較 Falcon Perception-HD 73.9%、Rex-Omni-3B 37.4%、LocateAnything-3B 36.6%），以及 72.1% 的未加權 9 組物件數量縮放平均（相較 Falcon Perception-HD 69.1%、Falcon Perception 63.7%）。*

      **6. SA-Co/Gold（開放詞彙概念分割，7 個分割集，N = 166,766）**


    | 模型 | 平均 cgF1 ↑ | IL_MCC ↑ | pmF1 ↑ | MetaCLIP | SA-1B | 擁擠 | 食物 | 運動 | 屬性 | Common1K |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | ***零樣本評估*** |  |  |  |  |  |  |  |  |  |  |
    | **Nano Banana 3** | **57.6** | **0.86** | **67.0** | **49.7** | **49.3** | **50.1** | **63.7** | **71.8** | **64.6** | **53.7** |
    | Vision Banana + Gemini 3.1 Flash-Lite | 47.5 | 0.84 | 56.0 | 38.0 | 33.5 | 34.4 | 57.2 | 63.0 | 58.8 | 47.4 |
    | Falcon Perception-HD (0.6B, RL)† | 39.6 | 0.62 | 63.9 | 37.2 | 37.7 | 39.7 | 42.4 | 53.9 | 42.7 | 23.4 |
    | Falcon Perception (0.6B)† | 39.2 | 0.64 | 62.1 | 35.6 | 37.8 | 39.4 | 40.4 | 53.5 | 43.3 | 24.4 |
    | OWLv2 | 24.6 | 0.57 | 42.0 | 17.7 | 13.3 | 15.8 | 32.0 | 36.0 | 35.6 | 21.7 |
    | DINO-X | 21.3 | 0.38 | 55.2 | 17.2 | 19.7 | 12.9 | 30.1 | 28.4 | 31.0 | 9.7 |
    | APE-D | 16.4 | 0.40 | 36.9 | 12.6 | 2.2 | 7.2 | 22.7 | 31.8 | 26.7 | 11.6 |
    | Gemini 2.5 | 13.0 | 0.29 | 46.1 | 9.9 | 13.1 | 8.2 | 19.6 | 15.1 | 18.8 | 6.5 |
    | LLMDet-L | 6.5 | 0.21 | 27.3 | 4.5 | 5.3 | 2.4 | 5.5 | 4.4 | 22.2 | 1.2 |
    | gDino-T | 3.3 | 0.15 | 16.2 | 2.9 | 3.1 | 0.28 | 0.96 | 1.1 | 13.8 | 0.70 |
    | ***在 SA-Co 上訓練*** |  |  |  |  |  |  |  |  |  |  |
    | SAM 3 + Llama 3.2 (FT) | 61.2 | 0.86 | 70.8 | 54.2 | 56.0 | 61.3 | 67.6 | 67.5 | 71.1 | 51.1 |
    | SAM 3 | 54.1 | 0.82 | 66.1 | 47.3 | 53.7 | 61.1 | 53.4 | 65.5 | 54.9 | 42.5 |


      *各分割欄位顯示以官方 SAM 3 CGF1Evaluator 在全部 166,766 組窮舉圖像–片語配對（3 個 oracle GT）上評估的 cgF1（%）。Nano Banana 3 精確到小數點後 2 位的平均：cgF1 = 57.57%、IL_MCC = 0.859、pmF1 = 67.02%、正類 macro-F1 = 76.89%。基線來自 SAM 3（表 30）、Falcon Perception、Falcon Perception-HD 與 Vision Banana。† Falcon Perception 模型依其已發表協定報告 cgF1 = pmF1 × IL_MCC。*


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


??? note "**單目表面法線詳細基準測試表（3 項基準測試）**"


      在像素平均 DSINE 協定（零樣本、不使用相機內參）下的逐項表面法線完整比較。Nano Banana 3 列與每個指標欄位的最佳零樣本分數以**粗體**顯示。

      **7. iBims-1（表面法線，N = 100）**


    | 模型 | 平均（°） ↓ | 中位數（°） ↓ | < 11.25° ↑ | < 22.5° ↑ | < 30° ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- | --- |
    | **Nano Banana 3** | **14.68** | **5.39** | **73.52** | **83.91** | **86.61** | **本研究（無 K）** |
    | Marigold V2 （DSINE 評估） | 15.20 | — | 71.90 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | PINE-H (no K) | 15.10 | — | 71.80 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | Edit2Perceive | 15.10 | — | 71.10 | — | — | [TransNormal-2 （表 1)](https://arxiv.org/abs/2609.06665) |
    | WorldMirror 2.0 | **14.16** | **5.33** | 70.90 | 82.55 | 86.08 | [HY-World 2.0 （我們的評估）](https://arxiv.org/abs/2604.14268) |
    | TransNormal-2 | 14.70 | — | 70.60 | — | — | [TransNormal-2 （表 1)](https://arxiv.org/abs/2609.06665) |
    | FE2E | 15.10 | — | 70.60 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | MoGe-2 | 14.70 | — | 70.40 | — | — | [TransNormal-2 （表 1)](https://arxiv.org/abs/2609.06665) |
    | Lotus-2 | 15.40 | — | 70.40 | — | — | [Lotus-2 （表 II)](https://arxiv.org/abs/2512.01030) |
    | MoGe-3 | 14.80 | — | 70.10 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | Metric3D v2 ViT-g (GT K) | 19.60 | 5.70 | 69.70 | 76.20 | 78.80 | [Metric3D v2 （表 II)](https://arxiv.org/abs/2404.15506) |
    | NormalCrafter | 16.10 | 5.90 | 68.90 | 80.40 | 83.70 | [NormalCrafter （表 1)](https://arxiv.org/abs/2504.11427) |
    | DSINE | 17.10 | 6.10 | 67.40 | 79.00 | 82.30 | [DSINE （表 1)](https://arxiv.org/abs/2403.00712) |
    | Open Vision Banana 9B (ZS) | 16.66 | — | 67.00 | — | — | [Open Vision Banana （表 25)](https://arxiv.org/abs/2611.15844) |
    | StableNormal | 17.25 | 8.06 | 66.66 | 81.13 | 84.63 | [StableNormal （表 2)](https://arxiv.org/abs/2406.16864) |


      *嚴格保留的零樣本基準測試（無官方訓練分割）；像素平均 DSINE 協定。Nano Banana 3 另外達到 RMSE = 28.10°、< 5° = 46.64%、< 7.5° = 62.69%。*

      **8. MPI Sintel（表面法線，N = 1,064）**


    | 模型 | 平均（°） ↓ | 中位數（°） ↓ | < 11.25° ↑ | < 22.5° ↑ | < 30° ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- | --- |
    | **Nano Banana 3 (all 1,064)** | **24.81** | **15.69** | **38.17** | **63.05** | **72.67** | **本研究（無 K）** |
    | PINE-H (no K) | 25.60 | — | 32.50 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | WorldMirror 2.0 | 27.30 | 20.10 | 30.84 | 54.36 | 65.89 | [HY-World 2.0 （我們的評估）](https://arxiv.org/abs/2604.14268) |
    | MoGe-3 | 26.40 | — | 29.10 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | Open Vision Banana 9B (ZS, 627-fr.) | 29.88 | — | 28.50 | — | — | [Open Vision Banana （表 25)](https://arxiv.org/abs/2611.15844) |
    | Marigold V2 | 28.70 | — | 27.60 | — | — | [Marigold V2 （表 9)](https://arxiv.org/abs/2609.08084) |
    | Lotus-2 | 30.30 | — | 27.60 | — | — | [Lotus-2 （表 II)](https://arxiv.org/abs/2512.01030) |
    | TransNormal-2 | 29.20 | — | 27.50 | — | — | [TransNormal-2 （表 1)](https://arxiv.org/abs/2609.06665) |
    | MoGe-2 | 29.30 | — | 24.80 | — | — | [Lotus-2 （表 II)](https://arxiv.org/abs/2512.01030) |
    | GenCeption (WAN 2.1-14B) | 29.30 | — | — | — | — | [GenCeption （表 1)](https://arxiv.org/abs/2607.09024) |
    | NormalCrafter (Video) | 30.70 | 23.90 | 23.50 | 47.50 | 60.10 | [NormalCrafter （表 1)](https://arxiv.org/abs/2504.11427) |
    | FE2E | 31.20 | — | 22.30 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | DSINE | 34.90 | 28.10 | 21.50 | 41.50 | 52.70 | [DSINE （表 1)](https://arxiv.org/abs/2403.00712) |
    | StableNormal | 36.70 | — | 14.10 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | GeoWizard | 40.30 | — | 12.30 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |


      *嚴格保留的零樣本基準測試（無官方訓練分割）；在全部 1,064 個影格上採像素平均 DSINE 協定。Nano Banana 3 另外達到 RMSE = 35.54°、< 5° = 15.73%、< 7.5° = 25.62%。*

      **9. ScanNet（表面法線，N = 300）**


    | 模型 | 平均（°） ↓ | 中位數（°） ↓ | < 11.25° ↑ | < 22.5° ↑ | < 30° ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- | --- |
    | ***零樣本評估*** |  |  |  |  |  |  |
    | WorldMirror 2.0 | **12.07** | **5.77** | **70.69** | **84.82** | **89.44** | [HY-World 2.0 （我們的評估）](https://arxiv.org/abs/2604.14268) |
    | TransNormal-2 | 12.70 | — | 69.20 | — | — | [TransNormal-2 （表 1)](https://arxiv.org/abs/2609.06665) |
    | PINE-H (no K) | 13.30 | — | 69.20 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | MoGe-3 | 12.80 | — | 68.90 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | MoGe-2 | 12.80 | — | 68.40 | — | — | [TransNormal-2 （表 1)](https://arxiv.org/abs/2609.06665) |
    | Marigold V2 （DSINE 評估） | 13.80 | — | 67.90 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | FE2E | 13.80 | — | 67.20 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | Lotus-2 | 14.20 | — | 66.80 | — | — | [Lotus-2 （表 II)](https://arxiv.org/abs/2512.01030) |
    | **Nano Banana 3** | **16.57** | **7.96** | **61.44** | **77.52** | **83.38** | **本研究（無 K）** |
    | Edit2Perceive | 14.00 | — | 66.60 | — | — | [TransNormal-2 （表 1)](https://arxiv.org/abs/2609.06665) |
    | ReVision | 13.49 | 6.64 | — | — | — | [ReVision （表 5)](https://arxiv.org/abs/2610.23533) |
    | Lotus-D | 14.70 | — | 64.00 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | DSINE | 16.20 | 8.30 | 61.00 | 78.70 | 84.40 | [DSINE （表 1)](https://arxiv.org/abs/2403.00712) |
    | Vision Banana | 15.05 | 7.47 | — | — | — | [ReVision （表 5)](https://arxiv.org/abs/2610.23533) |
    | StableNormal | 17.10 | — | 57.40 | — | — | [PINE （表 2)](https://arxiv.org/abs/2611.29389) |
    | Open Vision Banana 9B (ZS) | 19.07 | — | 45.50 | — | — | [Open Vision Banana （表 25)](https://arxiv.org/abs/2611.15844) |
    | ***在基準測試訓練分割上訓練*** |  |  |  |  |  |  |
    | Metric3D v2 ViT-g (GT K) | 9.20 | 5.00 | 77.80 | 90.10 | 93.50 | [Metric3D v2 （表 II)](https://arxiv.org/abs/2404.15506) |
    | Bae et al. (EESNU) | 11.80 | 5.70 | 71.30 | 85.50 | 89.90 | [DSINE （表 1)](https://arxiv.org/abs/2403.00712) |
    | SenseNova-Vision | 12.80 | — | — | — | — | [ReVision （表 5)](https://arxiv.org/abs/2610.23533) |
    | Open Vision Banana 9B (Non-ZS) | 19.86 | — | 40.70 | — | — | [Open Vision Banana （表 25)](https://arxiv.org/abs/2611.15844) |


      *ScanNet 上的像素平均 DSINE 協定（N = 300）。Nano Banana 3 另外達到 RMSE = 26.60°、< 5° = 30.93%、< 7.5° = 47.74%。*


### 單目深度估計 {#monocular-depth-estimation}

在六項公開深度基準測試中，**Nano Banana 3** 掌握了強勁的相對 3D 場景結構，在不使用相機內參的情況下逼近專用深度模型，同時能直接從 RGB 像素產出粗略、未對齊的度量深度。對齊 δ1 是逐張影像做尺度與平移對齊後，落在真值 1.25× 範圍內的像素百分比；度量 δ1 則在不做任何對齊的情況下套用相同門檻。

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


??? note "**單目深度估計詳細基準測試表（6 項基準測試）**"


      逐項單目深度完整比較（零樣本、不使用相機內參）。Nano Banana 3 列與每個指標欄位的最佳零樣本分數以**粗體**顯示。

      **10. DA-2K（相對深度排序，N = 1,033 張圖像 / 2,068 組）**


    | 模型 | 成對準確率（%） ↑ | 來源 |
    | --- | --- | --- |
    | BriGeS (DA-V2-L) | **97.60** | [BriGeS （表 II)](https://arxiv.org/abs/2505.23400) |
    | Depth Anything V2 (ViT-G) | 97.40 | [Depth Anything V2 （表 3)](https://arxiv.org/abs/2406.09414) |
    | Depth Anything V2 (ViT-L) | 97.10 | [Depth Anything V2 （表 3)](https://arxiv.org/abs/2406.09414) |
    | Depth Anything V2 (ViT-B) | 97.00 | [Depth Anything V2 （表 3)](https://arxiv.org/abs/2406.09414) |
    | **Nano Banana 3** | **96.66** | **本研究（1,999 / 2,068 組）** |
    | Depth Anything V2 (ViT-S) | 95.30 | [Depth Anything V2 （表 3)](https://arxiv.org/abs/2406.09414) |
    | WorldMirror 2.0 | 93.09 | [HY-World 2.0 （我們的評估）](https://arxiv.org/abs/2604.14268) |
    | Depth Anything V1 (ViT-L) | 88.50 | [Depth Anything V2 （表 3)](https://arxiv.org/abs/2406.09414) |
    | GeoWizard | 88.10 | [Depth Anything V2 （表 3)](https://arxiv.org/abs/2406.09414) |
    | Marigold (v1) | 86.80 | [Depth Anything V2 （表 3)](https://arxiv.org/abs/2406.09414) |
    | DepthFM | 85.80 | [Depth Anything V2 （表 3)](https://arxiv.org/abs/2406.09414) |


      *嚴格保留的零樣本基準測試（無官方訓練分割）。Nano Banana 3 在原生圖像解析度達到 96.66%（1,999 / 2,068）（雙線性；最近鄰 96.71%），在 2K 輸出解析度達到 96.76%（2,001 / 2,068）。*

      **11. Booster（鏡面與透明表面深度，N = 228）**


    | 模型 | 度量 AbsRel ↓ | 度量 δ1 ↑ | 對齊 AbsRel ↓ | 對齊 δ1 ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- |
    | Depth Pro 2-H+ (pred K) | 67.50 | 43.10 | — | **99.70** | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | WorldMirror 2.0 | — | — | **1.82** | 99.64 | [HY-World 2.0 （我們的評估）](https://arxiv.org/abs/2604.14268) |
    | Depth Pro (pred K) | 28.90 | 59.00 | — | 99.50 | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | MoGe-2-L (pred K) | 24.20 | 43.90 | — | 99.50 | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | PRO （DA2 + 圖塊精修器） | — | — | 3.04 | 99.40 | [PRO （表 1)](https://arxiv.org/abs/2503.22351) |
    | Depth Anything V2-L （PRO 評估） | — | — | 3.07 | 99.30 | [PRO （表 1)](https://arxiv.org/abs/2503.22351) |
    | DA3-NGL (pred K) | 20.10 | 72.00 | — | 99.10 | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | UniK3D-L (pred K) | **19.40** | 73.80 | — | 99.00 | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | MoGe-3-G (pred K) | 28.40 | 43.80 | — | 99.00 | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | **Nano Banana 3 (All 228)** | **29.11** | **52.36** | **3.03** | **99.04** | **本研究（無 K）** |
    | UniDepthV2-L (pred K) | 20.00 | 66.80 | — | 98.90 | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | DAGE (pred K) | 26.30 | **74.80** | — | 98.50 | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | PINE-H (no K, 38-img 512² sub.)† | — | — | 1.80 | 99.88 | [PINE （表 19)](https://arxiv.org/abs/2611.29389) |


      *所有比較的單目模型皆在 228 個已標註 Booster 場景上零樣本評估。† PINE-H 在 38 張圖像（每場景 1 張）、512×512 中央裁剪子集上評估，不列入完整 228 欄位的醒目標示。在 Booster 材質子集（全域對齊）上，Nano Banana 3 在不透明表面為 2.89% AbsRel / 99.07% δ1，在透明／鏡面（ToM）為 4.72% / 96.14%，在清透玻璃為 5.19% / 95.75%。Nano Banana 3 完整 228 的其他指標：對齊 δ2 = 99.88%、δ3 = 99.93%、RMSE = 0.056 m、SI-Log = 3.96；度量 δ2 = 82.91%、δ3 = 96.83%、RMSE = 0.358 m、SI-Log = 9.88；僅尺度對齊 δ1 中位數 = 93.67%。*

      **12. iBims-1（單目深度，N = 100）**


    | 模型 | 度量 AbsRel ↓ | 度量 δ1 ↑ | 對齊 AbsRel ↓ | 對齊 δ1 ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- |
    | MoGe-3-G (pred K) | 15.10 | 72.80 | **2.08** | **98.90** | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | MoGe-2-L (pred K) | 13.80 | 77.80 | 2.37 | **98.90** | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | Marigold V2 | — | — | 2.89 | 98.84 | [PINE （表 19)](https://arxiv.org/abs/2611.29389) |
    | PINE-H (no K) | — | — | 2.35 | 98.83 | [PINE （表 19)](https://arxiv.org/abs/2611.29389) |
    | Depth Pro 2-H+ (pred K) | 11.00 | 86.60 | — | 98.60 | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | UniDepthV2-L (pred K) | 8.50 | **94.60** | 2.64 | 98.40 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | UniK3D-L (pred K) | 8.40 | 94.40 | 2.54 | 98.40 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | Depth Pro (pred K) | 16.50 | 82.90 | 3.23 | 98.30 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | DA3-NGL (pred K) | 10.20 | 86.40 | 2.87 | 98.20 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | ReVision | — | — | 3.90 | 98.00 | [ReVision （表 4)](https://arxiv.org/abs/2610.23533) |
    | WorldMirror 2.0 | — | — | 3.25 | 97.74 | [HY-World 2.0 （我們的評估）](https://arxiv.org/abs/2604.14268) |
    | **Nano Banana 3** | **21.84** | **47.26** | **4.10** | **97.46** | **本研究（無 K）** |
    | Vision Banana | **7.80** | 93.40 | — | — | [ReVision （表 4)](https://arxiv.org/abs/2610.23533) |
    | ZoeDepth-M12-N | 16.90 | 65.80 | — | — | [ZoeDepth （表 3)](https://arxiv.org/abs/2302.12288) |


      *嚴格保留的零樣本基準測試（0.1–10 m]；無官方訓練分割）。Nano Banana 3 的其他指標：對齊 δ2 = 99.35%、δ3 = 99.78%、RMSE = 0.271 m、SI-Log = 6.93；度量 δ2 = 85.87%、δ3 = 99.06%、RMSE = 0.785 m、SI-Log = 10.46；僅尺度對齊 δ1 中位數 = 94.12%。*

      **13. KITTI（Eigen 測試分割，N = 652）**


    | 模型 | 度量 AbsRel ↓ | 度量 δ1 ↑ | 度量 RMSE ↓ | 對齊 AbsRel ↓ | 對齊 δ1 ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- | --- |
    | ***零樣本評估*** |  |  |  |  |  |  |
    | Depth Pro 2-H+ (pred K) | 10.60 | 87.90 | — | — | **98.40** | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | MoGe-3-G | 10.70 | 85.90 | — | **3.42** | **98.40** | [MoGe-3 （表 C.1)](https://arxiv.org/abs/2607.17967) |
    | UniDepthV2-L (pred K) | **6.70** | **97.60** | — | 3.85 | 98.10 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | UniK3D-L (pred K) | 9.10 | 97.00 | — | 3.81 | 98.10 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | MoGe-2-L | 17.60 | 64.70 | — | 3.74 | 98.10 | [MoGe-3 （表 C.1)](https://arxiv.org/abs/2607.17967) |
    | PINE-H (no K) | — | — | — | 4.00 | 97.85 | [PINE （表 19)](https://arxiv.org/abs/2611.29389) |
    | Marigold V2 | — | — | — | 5.40 | 97.40 | [Marigold V2 （表 1)](https://arxiv.org/abs/2609.08084) |
    | PPD (MoGe-2 VFM) | — | — | — | 5.30 | 97.00 | [PPVG （表 I)](https://arxiv.org/abs/2601.05246) |
    | Depth Pro (pred K) | 14.20 | 82.70 | — | 5.12 | 96.80 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | **Nano Banana 3** | **23.47** | **36.33** | **5.552** | **6.12** | **95.91** | **本研究（無 K）** |
    | WorldMirror 2.0 | — | — | — | 5.48 | 95.58 | [HY-World 2.0 （我們的評估）](https://arxiv.org/abs/2604.14268) |
    | Open Vision Banana 9B (ZS) | — | — | — | 6.56 | 95.30 | [Open Vision Banana （表 24)](https://arxiv.org/abs/2611.15844) |
    | Depth Anything V2-G | — | — | — | 7.50 | 94.80 | [Depth Anything V2 （表 2)](https://arxiv.org/abs/2406.09414) |
    | Lotus-2 | — | — | — | 6.70 | 94.10 | [Marigold V2 （表 1)](https://arxiv.org/abs/2609.08084) |
    | ReVision | — | — | — | 9.10 | 93.20 | [ReVision （表 4)](https://arxiv.org/abs/2610.23533) |
    | ***在基準測試訓練分割上訓練*** |  |  |  |  |  |  |
    | UniDepthV2-L (FT) | 3.73 | 98.90 | 1.710 | — | — | [UniDepthV2 （表 VI)](https://arxiv.org/abs/2502.20110) |
    | Depth Anything V2-L (FT) | 4.50 | 98.30 | 1.861 | — | — | [Depth Anything V2 （表 4)](https://arxiv.org/abs/2406.09414) |
    | ZoeDepth-M12-K | 5.76 | 96.50 | 2.392 | — | — | [UniDepthV2 （表 VI)](https://arxiv.org/abs/2502.20110) |
    | AdaBins | 5.80 | 96.40 | 2.360 | — | — | [Depth Anything V2 （表 4)](https://arxiv.org/abs/2406.09414) |


      *KITTI Eigen 測試分割（N = 652，Garg 裁剪，≤ 80 m；RMSE 單位為公尺）。Nano Banana 3 的其他指標：對齊 δ2 = 99.08%、δ3 = 99.69%、RMSE = 3.416 m、SI-Log = 10.04；度量 δ2 = 90.36%、δ3 = 99.04%、SI-Log = 10.33；僅尺度對齊 δ1 中位數 = 95.67%。*

      **14. ETH3D（高解析度雷射深度，N = 454）**


    | 模型 | 度量 AbsRel ↓ | 度量 δ1 ↑ | 對齊 AbsRel ↓ | 對齊 δ1 ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- |
    | Depth Pro 2-H+ (pred K) | 11.60 | 91.80 | — | **99.60** | [Depth Pro 2 （表 2/8/10)](https://arxiv.org/abs/2611.26603) |
    | MoGe-3-G (pred K) | 13.70 | 80.30 | **2.03** | 99.50 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | Marigold V2 | — | — | 2.80 | 99.20 | [Marigold V2 （表 1)](https://arxiv.org/abs/2609.08084) |
    | MoGe-2-L (pred K) | **10.10** | 90.90 | 2.80 | 99.10 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | PPD (MoGe-2 VFM) | — | — | 3.00 | 99.10 | [PPVG （表 I)](https://arxiv.org/abs/2601.05246) |
    | PINE-H (no K) | — | — | 2.41 | 99.06 | [PINE （表 19)](https://arxiv.org/abs/2611.29389) |
    | WorldMirror 2.0 | — | — | 3.01 | 98.74 | [HY-World 2.0 （我們的評估）](https://arxiv.org/abs/2604.14268) |
    | UniK3D-L (pred K) | 14.20 | 84.90 | 2.98 | 98.60 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | Lotus-2 | — | — | 4.10 | 98.60 | [Marigold V2 （表 1)](https://arxiv.org/abs/2609.08084) |
    | UniDepthV2-L (pred K) | 18.90 | 73.90 | 2.94 | 98.50 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | Open Vision Banana 9B (ZS) | — | — | 4.38 | 98.20 | [Open Vision Banana （表 24)](https://arxiv.org/abs/2611.15844) |
    | ReVision | — | — | 3.70 | 98.10 | [ReVision （表 4)](https://arxiv.org/abs/2610.23533) |
    | Depth Pro (pred K) | 32.00 | 41.00 | 4.97 | 96.40 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | DA3-NGL (pred K) | 14.20 | 80.20 | 4.11 | 96.20 | [Depth Pro 2 / MoGe-3](https://arxiv.org/abs/2611.26603) |
    | **Nano Banana 3** | **26.46** | **39.43** | **5.85** | **95.57** | **本研究（無 K）** |
    | Depth Anything V2-G | — | — | 13.20 | 86.20 | [Depth Anything V2 （表 2)](https://arxiv.org/abs/2406.09414) |
    | Vision Banana | 10.30 | **93.50** | — | — | [ReVision （表 4)](https://arxiv.org/abs/2610.23533) |
    | DA3-metric | 10.40 | 91.70 | — | — | [DA3 （表 11)](https://arxiv.org/abs/2511.10647) |


      *嚴格保留的零樣本基準測試（N = 454 個具雷射深度的 DSLR 影格；無官方訓練分割）。Nano Banana 3 的其他指標：對齊 δ2 = 98.43%、δ3 = 99.34%、RMSE = 1.023 m、SI-Log = 8.36；度量 δ2 = 74.92%、δ3 = 94.97%、RMSE = 2.282 m、SI-Log = 12.01；僅尺度對齊 δ1 中位數 = 90.97%。*

      **15. NYUv2（室內 RGB-D 深度，Eigen 測試，N = 654）**


    | 模型 | 度量 AbsRel ↓ | 度量 δ1 ↑ | 度量 RMSE ↓ | 對齊 AbsRel ↓ | 對齊 δ1 ↑ | 來源 |
    | --- | --- | --- | --- | --- | --- | --- |
    | ***零樣本評估*** |  |  |  |  |  |  |
    | MoGe-3-G† | 10.50 | 94.10 | — | **2.62** | **98.70** | [MoGe-3 （表 C.1)](https://arxiv.org/abs/2607.17967) |
    | UniK3D-L† | 9.88 | 92.80 | — | 2.81 | 98.60 | [MoGe-3 （表 C.1)](https://arxiv.org/abs/2607.17967) |
    | MoGe-2-L† | **6.90** | **96.70** | — | 2.88 | 98.60 | [MoGe-3 （表 C.1)](https://arxiv.org/abs/2607.17967) |
    | UniDepthV2-L† | 10.60 | 92.80 | — | 2.96 | 98.60 | [MoGe-3 （表 C.1)](https://arxiv.org/abs/2607.17967) |
    | PINE-H (no K)† | — | — | — | 2.80 | 98.57 | [PINE （表 19)](https://arxiv.org/abs/2611.29389) |
    | Depth Pro† | 10.70 | 91.90 | — | 3.67 | 98.20 | [MoGe-3 （表 C.1)](https://arxiv.org/abs/2607.17967) |
    | PPD (MoGe-2 VFM) | — | — | — | 3.30 | 98.20 | [PPVG （表 I)](https://arxiv.org/abs/2601.05246) |
    | Marigold V2 | — | — | — | 3.60 | 98.00 | [Marigold V2 （表 1)](https://arxiv.org/abs/2609.08084) |
    | Depth Anything V2-G | — | — | — | 4.40 | 97.90 | [Depth Anything V2 （表 2)](https://arxiv.org/abs/2406.09414) |
    | Lotus-2 | — | — | — | 3.70 | 97.60 | [Marigold V2 （表 1)](https://arxiv.org/abs/2609.08084) |
    | ReVision | — | — | — | 4.00 | 97.50 | [ReVision （表 4)](https://arxiv.org/abs/2610.23533) |
    | Open Vision Banana 9B (ZS) | — | — | — | 5.82 | 97.40 | [Open Vision Banana （表 24)](https://arxiv.org/abs/2611.15844) |
    | WorldMirror 2.0 | — | — | — | 4.48 | 96.83 | [HY-World 2.0 （我們的評估）](https://arxiv.org/abs/2604.14268) |
    | **Nano Banana 3** | **17.85** | **65.59** | **0.600** | **6.13** | **95.23** | **本研究（無 K）** |
    | Vision Banana | 8.10 | 94.80 | — | — | — | [ReVision （表 4)](https://arxiv.org/abs/2610.23533) |
    | ***在基準測試訓練分割上訓練*** |  |  |  |  |  |  |
    | UniDepthV2-L (FT) | 4.68 | 98.80 | 0.180 | — | — | [UniDepthV2 （表 V)](https://arxiv.org/abs/2502.20110) |
    | Depth Anything V2-L (FT) | 5.60 | 98.40 | 0.206 | — | — | [Depth Anything V2 （表 4)](https://arxiv.org/abs/2406.09414) |
    | ZoeDepth-M12-N | 7.50 | 95.50 | 0.270 | — | — | [ZoeDepth （表 1)](https://arxiv.org/abs/2302.12288) |
    | AdaBins | 10.30 | 90.30 | 0.364 | — | — | [ZoeDepth （表 1)](https://arxiv.org/abs/2302.12288) |
    | Open Vision Banana 9B (Non-ZS) | — | — | — | 3.23 | 99.00 | [Open Vision Banana （表 24)](https://arxiv.org/abs/2611.15844) |


      *標準 Eigen 測試裁剪（0.1–10 m]，N = 654；RMSE 單位為公尺）。† 來自 MoGe-3 表 C.1 / PINE 表 19 的列在 MoGe 篩選過的 NYUv2 遮罩（≤ 5 m，移除 Kinect 邊界邊緣與鏡面／玻璃）上以加權 L1 深度對齊評估；在 Nano Banana 3 使用的標準（0.1–10 m] Eigen 裁剪上，MoGe-2 達到 98.4%、Marigold V2 達到 98.0%（Marigold V2，表 1）。Nano Banana 3 的其他指標：對齊 δ2 = 98.84%、δ3 = 99.66%、RMSE = 0.309 m、SI-Log = 9.40；度量 δ2 = 94.21%、δ3 = 98.60%、SI-Log = 14.55；僅尺度對齊 δ1 中位數 = 89.53%。*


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

