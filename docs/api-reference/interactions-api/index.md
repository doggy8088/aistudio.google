# Gemini Interactions API


!!! note " "

      **建議**：**Interactions API** 是所有使用 Gemini 的新專案與應用程式所推薦的標準 API。它針對代理工作流程、伺服器端狀態管理與即時對話進行了最佳化。


!!! note " "

      你正在檢視 Interactions API 的 beta 版本。端點位於 `/v1beta/` 之下。另有穩定的 [v1 版本](/api-reference/interactions-api/?api-version=v1) 可供使用。


Gemini Interactions API 讓開發人員能使用 Gemini 模型建構生成式 AI 應用程式。Gemini 是我們能力最強的模型，從一開始就以多模態為設計核心。它能泛化並流暢地理解、處理及結合不同類型的資訊，包括語言、圖片、音訊、影片與程式碼。你可以將 Gemini API 用於跨文字與圖片的推理、內容生成、對話代理、摘要與分類系統等用途。

## 方法 {#methods}


| 方法 | HTTP 請求 |
| --- | --- |
| [建立互動](/api-reference/interactions-api/create-interaction/) | `POST` `/v1beta/interactions` 建立新的互動。 |
| [取消互動](/api-reference/interactions-api/cancel-interaction-by-id/) | `POST` `/v1beta/interactions/{id}/cancel` 依 id 取消互動。 |
| [取得互動](/api-reference/interactions-api/get-interaction-by-id/) | `GET` `/v1beta/interactions/{id}` 依 `Interaction.id` 擷取單一互動的完整詳細資料。 |
| [刪除互動](/api-reference/interactions-api/delete-interaction/) | `DELETE` `/v1beta/interactions/{id}` 依 id 刪除互動。 |


## 資源 {#resources}

### Interaction {#Resource:Interaction}

Interaction 資源。


  
  **屬性**：

  
  **id**: required `string`

  僅供輸出。互動完成的專屬識別碼。

  

---


  

??? note "**status**: required `string enum` 僅供輸出。互動的狀態。"

    可能的值：

    - `in_progress`：互動進行中。
    - `requires_action`：互動需要使用者採取動作／提供輸入。
    - `completed`：互動已完成。
    - `failed`：互動失敗。
    - `cancelled`：互動已取消。
    - `incomplete`：互動已完成，但結果不完整（例如達到 max_tokens）。
    - `requires_continuation`：互動至少還需要再發出一次請求才能完成。下一個請求應將 continuation_token 設為本次請求所回傳的值。



  

---


  **created**: required `string`

  僅供輸出。回應的建立時間，採用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。

  

---


  **updated**: required `string`

  僅供輸出。回應的最後更新時間，採用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。

  

---


  **steps**: required [`Step`](/api-reference/interactions-api/#Resource:Step) `array`

  僅供輸出。組成互動的步驟（包含在回應中時）。

  

---


  

??? note "**model**: `ModelOption` 用來生成互動的 `Model` 名稱。"

    可能的值：

    - `gemma-4-26b-a4b-it`: Gemma 4 26B A4B IT
    - `gemma-4-31b-it`: Gemma 4 31B IT
    - `gemini-flash-latest`：Gemini Flash 的最新版本
    - `gemini-flash-lite-latest`：Gemini Flash-Lite 的最新版本
    - `gemini-pro-latest`：Gemini Pro 的最新版本
    - `gemini-2.5-flash`：我們第一個混合推理模型，支援 100 萬 tokens 的上下文視窗，並具備思考預算。
    - `gemini-2.5-pro`：我們最先進的多用途模型，擅長撰寫程式碼與複雜的推理任務。
    - `gemini-2.5-flash-lite`：我們最小、最具成本效益的模型，專為大規模使用而打造。
    - `gemini-3.5-flash-lite`：Gemini 3.5 Flash-Lite——我們最快、最具成本效益的 3.5 模型，適合高輸送量執行。
    - `gemini-2.5-flash-image`：我們的原生圖片生成模型，針對速度、彈性與上下文理解進行最佳化。文字輸入與輸出的計價與 2.5 Flash 相同。
    - `gemini-3-flash-preview`：我們為速度而打造的最聰明模型，結合前沿智慧與卓越的搜尋及接地能力。
    - `gemini-3.1-pro-preview`：我們最新的 SOTA 推理模型，具備前所未有的深度與細膩度，以及強大的多模態理解與程式設計能力。
    - `gemini-3.1-pro-preview-customtools`：針對自訂工具使用最佳化的 Gemini 3.1 Pro Preview
    - `gemini-3.1-flash-lite`：我們最具成本效益的模型，針對大量代理任務、翻譯與簡單資料處理進行最佳化。
    - `gemini-3.1-flash-lite-image`：Gemini 3.1 Flash Lite Image。
    - `gemini-3-pro-image`: Gemini 3 Pro Image
    - `nano-banana-pro-preview`: Gemini 3 Pro Image Preview
    - `gemini-3.1-flash-image`：Gemini 3.1 Flash Image。
    - `gemini-nano-banana-2.1`: Gemini Nano Banana 2.1.
    - `gemini-nano-banana-3`: Gemini Nano Banana 3.
    - `gemini-3.1-flash-tts-preview`：Gemini 3.1 Flash TTS：強大、低延遲的語音生成。享有自然的輸出、可引導的提示詞，以及全新的富表現力音訊標籤，精確控制旁白。
    - `gemini-3.5-flash`：Gemini 3.5 Flash——我們較早期的 Flash 模型，為速度而打造，在日常、高輸送量的工作負載中具備基礎效能。
    - `gemini-3.6-flash`：Gemini 3.6 Flash——我們上一代的 Flash 模型，在一般代理與日常任務中兼顧速度與多模態能力。
    - `gemini-3.7-flash`：Gemini 3.7 Flash——我們高速、高效率的 Flash 模型，為日常程式設計、代理工具使用與可靠的多步驟執行而打造。
    - `gemini-3.8-flash`：Gemini 3.8 Flash——我們最聰明的 Flash 模型，專為長程軟體工程、自主代理與複雜的企業工作流程而設計。
    - `gemini-4-argon`：Gemini 4 Argon——我們全新的前沿模型，以深度與精確度解決真實世界軟體工程與知識工作中最困難的問題。
    - `gemini-4-carbon`：Gemini 4 Carbon——我們能力最強的推理模型，為持續性的代理程式設計、多模態知識工作、科學探索與網路安全防禦而打造。
    - `gemini-4-hydrogen`：Gemini 4 Hydrogen——具備前沿級智慧的模型，為程式設計、代理工作流程與多模態知識工作中的快速、可靠執行而打造。
    - `gemini-4-neon`： Gemini 4 Neon——具備前沿級智慧的模型，為複雜軟體工程、分析與科學工作流程中快速完成端到端任務而打造。
    - `gemini-helium`：Gemini Helium——兼具頂尖智慧、速度與效率的模型，適合高量工作負載、平行子代理與複雜的日常任務。
    - `gemini-3.8-flash-tts`：Gemini 3.8 Flash TTS——旗艦 TTS 模型，支援 Voice Design 與雙說話者劇本控制。可提示自訂聲音角色、逐行指導朗讀方式，並加入聲音爆發效果。
    - `gemini-3.8-flash-lite-tts`：Gemini 3.8 Flash Lite TTS——高速且具成本效益，非常適合快速配音、媒體在地化與高輸送量的語音代理。可直接取代 gemini-3.1-flash-tts-preview。
    - `gemini-3.5-transcribe`：Gemini 3.5 Transcribe——低延遲的語音轉文字模型，具備以語句為單位的語言偵測、說話者分離、字詞層級時間戳記與自訂詞彙偏置。
    - `gemini-transcribe-1`：Gemini Transcribe 1——適用於最長 8 小時預錄音訊的語音轉文字模型，具備字詞層級時間戳記、8 位說話者分離、1,000 個詞彙的自訂詞彙與智慧轉錄。
    - `lyria-3-clip-preview`：我們低延遲的音樂生成模型，針對高保真音訊片段與精確的節奏控制進行最佳化。
    - `lyria-3-pro-preview`：我們先進的完整歌曲生成模型，具備深厚的作曲理解能力，針對精確的結構控制與多樣音樂風格間的複雜轉場進行最佳化。
    - `gemini-robotics-er-1.6-preview`: Gemini Robotics-ER 1.6 Preview
    - `gemini-robotics-er-2-preview`: Gemini Robotics Embodied Reasoning 2 Preview
    - `lyria-3.5`：我們的上一代音樂生成模型，針對結構連貫複雜的完整長度歌曲進行最佳化。
    - `lyria-4`：我們的次世代音樂生成模型，支援完整長度歌曲、器樂音訊參考與多輪編輯。
    - `gemini-omni-1.2-flash`：Gemini Omni 1.2 Flash——我們最新的多模態模型，支援快速、對話式的影片生成、編輯與電影級控制。
    - `gemini-omni-1.1-flash`：Gemini Omni 1.1 Flash——我們的高效能多模態模型，專為快速、對話式的影片生成、編輯與電影級控制而設計。
    - `gemini-omni-flash-preview`：我們多模態模型的預覽版，支援對話式的影片生成、編輯與電影級控制。



  

---


  

??? note "**generation_config**: `GenerationConfig` 僅供輸入。模型互動的設定參數。"

      **seed**: `integer`

      解碼時用來確保可重現性的種子。

      **stop_sequences**: `string array`

      會停止輸出互動的字元序列清單。



    ??? note "**tool_choice**: [`ToolChoiceConfig`](/api-reference/interactions-api/#Resource:ToolChoiceConfig) or `string enum` 工具選擇設定。"

          **可能的類型**： 



        ??? note "**[ToolChoiceConfig](/api-reference/interactions-api/#Resource:ToolChoiceConfig)**"

              包含允許使用之工具的工具選擇設定。



            ??? note "**allowed_tools**: `AllowedTools` 允許使用的工具。"

                ??? note "**mode**: `string enum` 工具選擇的模式。"

                    可能的值：

                    - `auto`：自動工具選擇。
                    - `any`：任意工具選擇。
                    - `none`：不選擇工具。
                    - `validated`：已驗證的工具選擇。



                  **tools**: `string array`

                  允許使用的工具名稱。





        ??? note "**string enum**"

            可能的值：

            - `auto`：自動工具選擇。
            - `any`：任意工具選擇。
            - `none`：不選擇工具。
            - `validated`：已驗證的工具選擇。





      **stream_function_call_arguments**: `boolean`

      當為 true 時，單一函式呼叫的引數會以多個 `arguments_delta` 片段串流輸出。與工具選擇模式無關。


    ??? note "**thinking_level**: `ThinkingLevel` 模型應生成的思考 token 層級。"

        可能的值：

        - `minimal`：幾乎不思考。
        - `low`：低思考層級。
        - `medium`：中思考層級。
        - `high`：高思考層級。
        - `xhigh`：超高思考層級，高於 `high`。





    ??? note "**thinking_summaries**: `ThinkingSummaries` 是否在回應中包含思考摘要。"

        可能的值：

        - `auto`：自動思考摘要。
        - `none`：不含思考摘要。



      **max_output_tokens**: `integer`

      回應中可包含的 token 數量上限。



    ??? note "**video_config**: `VideoConfig` 影片生成的設定。"

        ??? note "**task**: `string enum` 影片生成的選用任務模式。未指定時，模型會依提供的文字提示詞與輸入媒體自動決定適當的模式。"

            可能的值：

            - `text_to_video`：僅依文字提示詞生成影片。
            - `image_to_video`：從一或兩張來源圖片生成影片。第一張圖片定義起始畫面，選用的第二張圖片定義結束畫面。
            - `reference_to_video`：使用參考媒體（例如圖片、音訊或影片）生成影片。
            - `edit`：修改既有的輸入影片。
            - `extend`：延長既有的輸入影片。





    ??? note "**transcription_config**: `TranscriptionConfig` 選用。語音辨識（轉錄）的設定。提供時即啟用 ASR。"

          **language_codes**: `string array`

          選用。BCP-47 語言代碼，提供音訊中所含語言的提示。省略或留空時，預設為自動偵測語言。

          **custom_vocabulary**: `string array`

          選用。自訂詞彙片語清單，用來引導語音辨識模型偏向辨識特定詞彙。



        ??? note "**mode**: `TranscriptionMode` or `string enum` 具判別性的轉錄模式選項或列舉。"

              **可能的類型**： 



            ??? note "**SmartTranscriptionMode**"

                智慧轉錄模式的設定。

                **type**: required `object`

                Value: `smart`

                **source_text**: `string`

                要透過語音指令編輯或改寫的來源文字。提供時，模型會進行語音驅動的編輯，並輸出定稿的替代文字。





            ??? note "**VerbatimTranscriptionMode**"

                逐字轉錄模式的設定。

                **type**: required `object`

                Value: `verbatim`

                **timestamp_granularities**: `string array`

                選用。轉錄輸出中時間戳記的精細程度。支援的值："word"。留空時不生成時間戳記。

                **diarization_mode**: `string`

                選用。設定說話者分離。支援的值："speaker"。





            ??? note "**string enum**"

                可能的值：

                - `verbatim`：逐字轉錄模式。
                - `smart`：智慧轉錄模式。





    ??? note "**structured_speech_config**: `SpeakerConfig` or `SpeechConfig array` 語音與多說話者設定。"

          **可能的類型**： 



        ??? note "**SpeakerConfig**"

              多說話者與語音生成的設定。



            ??? note "**speakers**: `SpeechConfig array` 各說話者的個別設定。"

                **voice**: `string`

                說話者的聲音。

                **language**: `string`

                語音的語言。

                **speaker**: `string`

                說話者的名稱，應與提示詞中給定的說話者名稱相符。





            ??? note "**text_normalization**: `string enum` 控制語音合成前的文字正規化。"


                  可能的值：

                  - `auto`：根據模型與語音模式自動決定是否套用文字正規化。
                  - `enabled`：針對數字、貨幣、日期與單位啟用文字正規化。
                  - `disabled`：針對已正規化或語音輸入停用文字正規化。


        ??? note "**SpeechConfig array**"

            語音互動的設定。

            **voice**: `string`

            說話者的聲音。

            **language**: `string`

            語音的語言。

            **speaker**: `string`

            說話者的名稱，應與提示詞中給定的說話者名稱相符。



  

---


  

??? note "**cache_control**: `RequestCacheControl` or `string enum` 僅供輸入。此輪次的請求層級前綴快取控制。省略時，適用專案或平台預設值。不會儲存，也不會跨 `previous_interaction_id` 輪次繼承。"


      **可能的類型**: 


    ??? note "**RequestCacheControl**"


          請求層級的前綴快取控制。


        ??? note "**mode**: required `string enum` 請求層級的前綴快取模式。省略 `cache_control` 時，適用專案或平台預設值。"


              可能的值：

              - `off`：停用此輪次的所有快取寫入，同時仍允許快取讀取查詢。


    ??? note "**string enum**"


          可能的值：

          - `off`：停用此輪次的所有快取寫入，同時仍允許快取讀取查詢。


  

---


  **prompt_cache_key**: `string`

  僅供輸入。選用的路由鍵，可提高相關要求之間的前綴快取命中率。共用相同鍵的要求會被導向同一個服務副本；計費仍受快取 TTL 保證規範。長度上限為 64 個 Unicode 碼點（超過會回傳 `INVALID_ARGUMENT`）；空字串視為未設定。不會儲存，也不會跨 `previous_interaction_id` 輪次繼承。適用於 unary、SSE 串流與 `background = true` 模型互動。

  **system_instruction**: `string`

  互動的系統指令。

  

---


  **tools**: [`Tool`](/api-reference/interactions-api/#Resource:Tool) `array`

  模型在互動期間可呼叫的工具宣告清單。

  

---


  **input**: [`Content`](/api-reference/interactions-api/#Resource:Content) or [`Content`](/api-reference/interactions-api/#Resource:Content) `array` or [`Step`](/api-reference/interactions-api/#Resource:Step) `array` or `string`

  互動的輸入。

  

---


  

??? note "**usage**: `Usage` 僅供輸出。互動請求的 token 用量統計。"

      **total_input_tokens**: `integer`

      提示詞（上下文）中的 token 數量。

      **initial_input_tokens**: `integer`

      此互動第一個回合所使用的輸入 token 數量。



    ??? note "**input_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸入 token 用量。"

        ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

            可能的值：

            - `text`：表示模型應回傳文字。
            - `image`：表示模型應回傳圖片。
            - `audio`：表示模型應回傳音訊。
            - `video`：表示模型應回傳影片。
            - `document`：表示模型應回傳文件。



          **tokens**: `integer`

          該模態的 token 數量。



      **total_cached_tokens**: `integer`

      提示詞中已快取部分（快取內容）的 token 數量。



    ??? note "**cached_tokens_by_modality**: `ModalityTokens array` 依模態細分的快取 token 用量。"

        ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

            可能的值：

            - `text`：表示模型應回傳文字。
            - `image`：表示模型應回傳圖片。
            - `audio`：表示模型應回傳音訊。
            - `video`：表示模型應回傳影片。
            - `document`：表示模型應回傳文件。



          **tokens**: `integer`

          該模態的 token 數量。



      **total_output_tokens**: `integer`

      所有生成回應的 token 總數。



    ??? note "**output_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸出 token 用量。"

        ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

            可能的值：

            - `text`：表示模型應回傳文字。
            - `image`：表示模型應回傳圖片。
            - `audio`：表示模型應回傳音訊。
            - `video`：表示模型應回傳影片。
            - `document`：表示模型應回傳文件。



          **tokens**: `integer`

          該模態的 token 數量。



      **total_tool_use_tokens**: `integer`

      工具使用提示詞中的 token 數量。



    ??? note "**tool_use_tokens_by_modality**: `ModalityTokens array` 依模態細分的工具使用 token 用量。"

        ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

            可能的值：

            - `text`：表示模型應回傳文字。
            - `image`：表示模型應回傳圖片。
            - `audio`：表示模型應回傳音訊。
            - `video`：表示模型應回傳影片。
            - `document`：表示模型應回傳文件。



          **tokens**: `integer`

          該模態的 token 數量。



      **total_thought_tokens**: `integer`

      思考模型所產生的思考 token 數量。

      **total_tokens**: `integer`

      互動請求的 token 總數（提示詞 + 回應 + 其他內部 token）。



    ??? note "**grounding_tool_count**: `GroundingToolCount array` 接地工具計數。"

        ??? note "**type**: `string enum` 與此計數相關聯的接地工具類型。"

            可能的值：

            - `google_search`：使用 Google 網頁搜尋與圖片搜尋接地，以及 Web Grounding for Enterprise。
            - `google_maps`：使用 Google 地圖接地。



          **count**: `integer`

          接地工具的計數數量。



  

---


  

??? note "**response_format**: [`ResponseFormat`](/api-reference/interactions-api/#Resource:ResponseFormat) or [`ResponseFormat`](/api-reference/interactions-api/#Resource:ResponseFormat) `array` 強制生成的回應必須是符合此欄位所指定 JSON 架構的 JSON 物件。"

      **可能的類型**： 



    ??? note "**[ResponseFormat](/api-reference/interactions-api/#Resource:ResponseFormat)**"






    ??? note "**[ResponseFormat](/api-reference/interactions-api/#Resource:ResponseFormat) array**"

        清單中的每個項目為下列其中之一：`AudioResponseFormat`、`ImageResponseFormat`、`TextResponseFormat`、`VideoResponseFormat`。



  

---


  **previous_interaction_id**: `string`

  前一個互動的 ID（如有）。

  

---


  

??? note "**environment**: [`EnvironmentConfig`](/api-reference/interactions-api/#Resource:EnvironmentConfig) or `string` 互動的環境設定。可以是指定遠端環境來源的物件，或是參照既有環境 ID 的字串。"

      **可能的類型**： 



    ??? note "**[EnvironmentConfig](/api-reference/interactions-api/#Resource:EnvironmentConfig)**"

          自訂環境的設定。

          **type**: required `object`

          Value: `remote`



        ??? note "**sources**: `Source array`"

            ??? note "**type**: `string enum`"

                可能的值：

                - `gcs`：Cloud Storage 值區。
                - `inline`：行內內容。
                - `repository`：一般存放庫。來源 URL 中的通訊協定前綴可識別提供者（例如 github://、gcs://）。



              **source**: `string`

              環境的來源。對 Cloud Storage 而言，這是 Cloud Storage 路徑；對 GitHub 而言，這是 GitHub 路徑。

              **target**: `string`

              來源應在環境中出現的位置。

              **content**: `string`

              當 `type` 為 `INLINE` 時的行內內容。

              **encoding**: `string`

              行內內容的選用編碼（例如 `base64`）。





        ??? note "**network**: [`EnvironmentNetworkEgressAllowlist`](/api-reference/interactions-api/#Resource:EnvironmentNetworkEgressAllowlist) or `string enum` 環境的網路設定。"

              **可能的類型**： 



            ??? note "**[EnvironmentNetworkEgressAllowlist](/api-reference/interactions-api/#Resource:EnvironmentNetworkEgressAllowlist)**"

                  環境的網路輸出流量設定。



                ??? note "**allowlist**: `EgressRule array` or `string enum` 允許的網域及其設定清單。設為 `"disabled"` 可封鎖所有網路輸出流量。"

                      **可能的類型**： 



                    ??? note "**EgressRule array**"

                        單一網域允許清單規則，可選擇性注入標頭。

                        **domain**: required `string`

                        允許發出對外請求的網域。支援萬用字元（例如 '*.googleapis.com'）。使用 '*' 可允許所有網域。

                        **transform**: `object`

                        要注入至符合此規則之請求的標頭。Key：標頭名稱（例如 "Authorization"）。Value：標頭值（例如 "Bearer your-token"）。

                        **credential**: `string`

                        選用。以 ID 參照伺服器代管的 Credential 資源。





                    ??? note "**string enum**"

                        可能的值：

                        - `disabled`：封鎖所有網路輸出流量。





            ??? note "**string enum**"

                可能的值：

                - `disabled`：封鎖所有網路輸出流量。



          **environment_id**: `string`

          選用。互動的環境 ID。指定時，請求會更新既有環境，而不是建立新環境；建立時專用的欄位（`env` 和 `sources`）在恢復既有環境時無法更新。



        ??? note "**env**: `object` or `string` 要在沙箱環境中設定的環境變數。"

              **可能的類型**： 



            ??? note "**string**"

                直接的字串值。





        ??? note "**mode**: `string enum` 此環境的運算生命週期模式。"

            可能的值：

            - `on_demand`：此環境的運算生命週期模式。
            - `self_hosted`：此環境的運算生命週期模式。



          **custom_config**: `object`

          選用。任意的客戶自訂 JSON 設定，會直接傳遞給自託管環境的輪詢器。僅在 `mode` 為 `SELF_HOSTED` 時支援。





    ??? note "**string**"

        直接的字串值。



  

---


  **environment_id**: `string`

  僅供輸出。互動的環境 ID。僅在請求中設定了環境設定時才會填入。

  

---


  

??? note "**service_tier**: `ServiceTier` 互動的服務層級。"

    可能的值：

    - `flex`：Flex 服務層級。
    - `standard`：Standard 服務層級。
    - `priority`：Priority 服務層級。



  

---


  

??? note "**webhook_config**: `WebhookConfig` 選用。在互動完成時接收通知的 webhook 設定。"

    **uris**: `string array`

    選用。設定時，webhook 事件將使用這些 webhook URI，而非已註冊的 webhook。

    **user_metadata**: `object`

    選用。每次向 webhook 發出事件時一併回傳的使用者中繼資料。



  

---


  

??? note "**safety_settings**: `SafetySetting array` 互動的安全設定。"

    ??? note "**type**: required `HarmCategory` 要封鎖的危害類別類型。"

        可能的值：

        - `hate_speech`：基於特定屬性，宣揚暴力或煽動對個人或群體仇恨的內容。
        - `dangerous_content`：宣揚、協助或促成危險活動的內容。
        - `harassment`：辱罵、威脅，或意圖霸凌、折磨或嘲弄他人的內容。
        - `sexually_explicit`：含有露骨性內容的內容。
        - `jailbreak`：意圖繞過安全篩選器的提示詞。





    ??? note "**threshold**: required `string enum` 封鎖內容的閾值。若危害機率超過此閾值，內容將被封鎖。"

        可能的值：

        - `block_low_and_above`：封鎖危害機率為低或更高的內容。
        - `block_medium_and_above`：封鎖危害機率為中或更高的內容。
        - `block_only_high`：僅封鎖危害機率為高的內容。
        - `off`：完全關閉安全篩選器。





    ??? note "**method**: `string enum` 選用。封鎖內容的方法。未指定時，預設行為是使用機率分數。"

        可能的值：

        - `severity`：危害封鎖方法同時使用機率與嚴重程度分數。
        - `probability`：危害封鎖方法使用機率分數。



  

---


  **labels**: `object`

  請求的標籤，附有使用者定義的中繼資料。標籤鍵與值的長度不得超過 63 個字元（Unicode 碼位），且只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。標籤值為選用。標籤鍵必須以字母開頭。

  

---


  

??? note "**errors**: `Error array` 僅供輸出。記錄在此互動上的診斷錯誤／平台錯誤。"

    **code**: `string`

    識別錯誤類型的 URI。

    **message**: `string`

    易於閱讀的錯誤訊息。



  

---


  **continuation_token**: `string`

  用來恢復長時間解碼的不透明 token。輸出：當狀態為 REQUIRES_CONTINUATION 且可恢復解碼時設定。輸入：在建立下一個互動時將最新 token 原封不動地傳回，以繼續解碼。

  

---


  **stream**: `boolean`

  僅供輸入。互動是否以串流方式傳輸。

  

---


  **store**: `boolean`

  僅供輸入。是否儲存回應與請求，以供日後擷取。

  

---


  **background**: `boolean`

  僅供輸入。是否在背景執行模型互動。

  

---


  

??? note "**agent**: `AgentOption` 用來生成互動的 `Agent` 名稱。"

    可能的值：

    - `deep-research-preview-04-2026`: Gemini Deep Research Agent
    - `deep-research-max-preview-04-2026`: Gemini Deep Research Max Agent
    - `antigravity-preview-05-2026`：使用 Antigravity 代管代理執行需要推理、檔案操作與工具使用的多步驟任務。
    - `antigravity-preview-09-2026`：使用 Antigravity 代管代理執行需要推理、檔案操作與工具使用的多步驟任務。



  

---


  

??? note "**agent_config**: `AntigravityAgentConfig` or `DeepResearchAgentConfig` or `DynamicAgentConfig` 代理互動的設定參數。"

      **可能的類型**： 



    ??? note "**AntigravityAgentConfig**"

        Antigravity 代理執行階段的設定。提供伺服器端對代理執行環境與工具設定的控制。

        **type**: required `object`

        Value: `antigravity`

        **model**: `string`

        代理推理所使用的模型。

        **max_total_tokens**: `string`

        代理執行的 token 總數上限。





    ??? note "**DeepResearchAgentConfig**"

          Deep Research 代理的設定。

          **type**: required `object`

          Value: `deep-research`



        ??? note "**thinking_summaries**: `ThinkingSummaries` 是否在回應中包含思考摘要。"

            可能的值：

            - `auto`：自動思考摘要。
            - `none`：不含思考摘要。





        ??? note "**visualization**: `string enum` 是否在回應中包含視覺化內容。"

            可能的值：

            - `off`：不包含視覺化內容。
            - `auto`：自動包含視覺化內容。



          **collaborative_planning**: `boolean`

          為 Deep Research 代理啟用人機協作規劃。設為 true 時，Deep Research 代理會在回應中提供研究計畫。之後只有在使用者於下一個回合確認計畫時，代理才會繼續執行。





    ??? note "**DynamicAgentConfig**"

        動態代理的設定。

        **type**: required `object`

        Value: `dynamic`



  

---


  **max_total_tokens**: `string`

  代理執行的 token 總數上限。

  

  

  
  **範例**

  **Example**

  ```json
  {
    "created": "2025-12-04T15:01:45Z",
    "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
    "model": "gemini-4-hydrogen",
    "object": "interaction",
    "status": "completed",
    "steps": [
      {
        "type": "model_output",
        "content": [
          {
            "type": "text",
            "text": "Hello! I'm doing well, functioning as expected. Thank you for asking! How are you doing today?"
          }
        ]
      }
    ],
    "updated": "2025-12-04T15:01:45Z",
    "usage": {
      "input_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 7
        }
      ],
      "total_cached_tokens": 0,
      "total_input_tokens": 7,
      "total_output_tokens": 23,
      "total_thought_tokens": 49,
      "total_tokens": 79,
      "total_tool_use_tokens": 0
    }
  }
  ```

  


## 資料模型 {#data-models}

### Content {#Resource:Content}

回應的內容。

**多型類型**：


??? note "**[AudioContent](/api-reference/interactions-api/#Resource:AudioContent)**"

      音訊內容區塊。




      **type**: required `object`

      Value: `audio`



    ---


      **data**: `string`

      音訊內容。



    ---


      **uri**: `string`

      音訊的 URI。



    ---


      **channels**: `integer`

      音訊聲道數量。



    ---


      **sample_rate**: `integer`

      音訊的取樣率。



    ---




    ??? note "**processing**: `AudioMediaProcessing` or `string enum` 模型如何處理此音訊以進行理解。"


          **可能的類型**：


        ??? note "**AudioMediaProcessing**"


              **type**: required `object`

              Value: `static`

              **start_offset**: `string`

              選用。片段開始時間，相對於音訊串流的開頭。以十進位秒數加上 's' 後綴指定，例如 "10.5s"。必須為非負數。

              **end_offset**: `string`

              選用。片段結束時間，相對於音訊串流的開頭。以十進位秒數加上 's' 後綴指定，例如 "30s"。必須為正數，且在設定了 `start_offset` 時必須大於 `start_offset`。


        ??? note "**string enum**"


              可能的值：

              - `static`：所有音訊都放入上下文。


    ---


    ??? note "**mime_type**: `string enum` 音訊的 MIME 類型。"

        可能的值：

        - `audio/wav`：WAV 音訊格式
        - `audio/mp3`：MP3 音訊格式
        - `audio/aiff`：AIFF 音訊格式
        - `audio/aac`：AAC 音訊格式
        - `audio/ogg`：OGG 音訊格式
        - `audio/flac`：FLAC 音訊格式
        - `audio/mpeg`：MPEG 音訊格式
        - `audio/m4a`：M4A 音訊格式
        - `audio/l16`：L16 音訊格式
        - `audio/opus`：OPUS 音訊格式
        - `audio/alaw`：ALAW 音訊格式
        - `audio/mulaw`：MULAW 音訊格式
        - `audio/webm`：WEBM 音訊格式








      **範例**

      **音訊**

      **Example**

      **Audio**

      ```json
      {
        "type": "audio",
        "data": "BASE64_ENCODED_AUDIO",
        "mime_type": "audio/wav"
      }
      ```



??? note "**[DocumentContent](/api-reference/interactions-api/#Resource:DocumentContent)**"

      文件內容區塊。




      **type**: required `object`

      Value: `document`



    ---


      **data**: `string`

      文件內容。



    ---


      **uri**: `string`

      文件的 URI。



    ---




    ??? note "**resolution**: `MediaResolution` 媒體的解析度。當在 content_layers 中選取 PAGE_IMAGE 時適用。"


          可能的值：

          - `low`：低解析度。
          - `medium`：中解析度。
          - `high`：高解析度。
          - `ultra_high`：超高解析度。


    ---


    ??? note "**processing**: `DocumentMediaProcessing` or `string enum` 模型如何處理此文件以進行理解。"


          **可能的類型**：


        ??? note "**DocumentMediaProcessing**"


              **type**: required `object`

              Value: `static`


            ??? note "**page_options**: `PageProcessingOptions` 分頁文件的選項。僅適用於分頁文件 MIME 類型（例如 PDF、Office 文件與簡報）。"


                  **start_page**: `integer`

                  選用。起始頁，以 1 起算，包含起始頁。

                  **end_page**: `integer`

                  選用。結束頁，以 1 起算，包含結束頁。若設定了 `start_page`，必須大於或等於 `start_page`。


                ??? note "**content_layers**: `string enum array` 選用。要從分頁文件中擷取的內容層。"


                      可能的值：

                      - `page_image`：頁面的轉譯影像。
                      - `page_text`：頁面的文字。


            ??? note "**spreadsheet_options**: `SpreadsheetProcessingOptions` 試算表的選項。僅適用於試算表 MIME 類型（.xlsx、.xls、.ods）。"


                  **visible_cells**: `string`

                  選用。要擷取的儲存格範圍，以 A1 標記法表示（例如 "A1:D10"）。若未設定，將使用工作表已佔用的完整範圍。

                  **sheet_index**: `integer`

                  選用。要擷取的工作表索引，以 1 起算，依活頁簿順序。若未設定，會擷取全部工作表。


                ??? note "**content_layers**: `string enum array` 選用。要從試算表中擷取的內容層。"


                      可能的值：

                      - `visual`：工作表的轉譯影像。
                      - `data`：儲存格值、合併儲存格與格式。
                      - `formulas`：公式運算式及其計算結果。


        ??? note "**string enum**"


              可能的值：

              - `static`：已擷取的所有頁面都放入上下文。


    ---


    ??? note "**mime_type**: `string enum` 文件的 MIME 類型。"

        可能的值：

        - `application/pdf`：PDF 文件格式
        - `text/csv`：CSV 文件格式
        - `application/vnd.openxmlformats-officedocument.presentationml.presentation`：PPTX 簡報格式
        - `application/vnd.ms-powerpoint`：PPT 簡報格式
        - `application/vnd.oasis.opendocument.presentation`：ODP 簡報格式
        - `application/vnd.openxmlformats-officedocument.wordprocessingml.document`：DOCX 文件格式
        - `application/msword`：DOC 文件格式
        - `application/vnd.openxmlformats-officedocument.wordprocessingml.template`：DOTX 文件範本格式
        - `application/vnd.oasis.opendocument.text`：ODT 文件格式
        - `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`：XLSX 試算表格式
        - `application/vnd.ms-excel`：XLS 試算表格式
        - `application/vnd.oasis.opendocument.spreadsheet`：ODS 試算表格式








      **範例**

      **文件**

      **Example**

      **Document**

      ```json
      {
        "type": "document",
        "data": "BASE64_ENCODED_DOCUMENT",
        "mime_type": "application/pdf"
      }
      ```



??? note "**[ImageContent](/api-reference/interactions-api/#Resource:ImageContent)**"

      圖片內容區塊。




      **type**: required `object`

      Value: `image`



    ---


      **data**: `string`

      圖片內容。



    ---


      **uri**: `string`

      圖片的 URI。



    ---




    ??? note "**resolution**: `MediaResolution` 媒體的解析度。"

        可能的值：

        - `low`：低解析度。
        - `medium`：中解析度。
        - `high`：高解析度。
        - `ultra_high`：超高解析度。





    ---




    ??? note "**annotations**: `ImageAnnotation array` 此圖片的中繼資料與註釋。"


          **可能的類型**： 


        ??? note "**ImageMetadata**"


              說明模型如何使用輸入圖片的中繼資料。

              **type**: required `object`
              Value: `image_metadata`


            ??? note "**reference_type**: `string enum` 模型使用此圖片的方式。"


                  可能的值：

                  - `base_image`：要編輯的圖片；遮罩會套用至此圖片。每一輪至多一張。若未標記任何圖片，模型會自行選取要編輯的圖片。
                  - `mask`：套用於基礎圖片的遮罩。白色像素標示要編輯的區域。每次遮罩編輯恰好一張；必須與基礎圖片大小相同。


        ??? note "**ImageUrlCitation**"


              URL 引用註釋。

              **type**: required `object`
              Value: `url_citation`

              **url**: `string`

              URL。

              **title**: `string`

              URL 的標題。

              **image_url**: `string`

              用於接地的來源圖片 URL。


    ---


    ??? note "**mime_type**: `string enum` 圖片的 MIME 類型。"

        可能的值：

        - `image/png`：PNG 圖片格式
        - `image/jpeg`：JPEG 圖片格式
        - `image/webp`：WebP 圖片格式
        - `image/heic`：HEIC 圖片格式
        - `image/heif`：HEIF 圖片格式
        - `image/gif`：GIF 圖片格式
        - `image/bmp`：BMP 圖片格式
        - `image/tiff`：TIFF 圖片格式








      **範例**

      **圖片**

      **Example**

      **Image**

      ```json
      {
        "type": "image",
        "data": "BASE64_ENCODED_IMAGE",
        "mime_type": "image/png"
      }
      ```



??? note "**[TextContent](/api-reference/interactions-api/#Resource:TextContent)**"

      文字內容區塊。




      **text**: required `string`

      文字內容。



    ---


      **type**: required `object`

      Value: `text`



    ---




    ??? note "**annotations**: `Annotation array` 模型生成內容的引用資訊。"

          **可能的類型**： 



        ??? note "**FileCitation**"

            檔案引用註記。

            **type**: required `object`

            Value: `file_citation`

            **document_uri**: `string`

            檔案的 URI。

            **file_name**: `string`

            檔案的名稱。

            **source**: `string`

            文字某一部分所歸因的來源。

            **custom_metadata**: `object`

            使用者提供的、關於所擷取上下文的中繼資料。

            **page_number**: `integer`

            所引用文件的頁碼（如適用）。

            **media_id**: `string`

            圖片引用時的媒體 ID（如適用）。

            **start_index**: `integer`

            回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

            **end_index**: `integer`

            歸因片段的終點（不含）。





        ??? note "**PlaceCitation**"

              地點引用註記。

              **type**: required `object`

              Value: `place_citation`

              **place_id**: `string`

              地點的 ID，格式為 `places/{place_id}`。

              **name**: `string`

              地點的標題。

              **url**: `string`

              地點的 URI 參照。



            ??? note "**review_snippets**: `ReviewSnippet array` 評論摘要，用來生成關於 Google 地圖中特定地點特色的回答。"

                **title**: `string`

                評論的標題。

                **url**: `string`

                對應至 Google 地圖上使用者評論的連結。

                **review_id**: `string`

                評論摘要的 ID。



              **start_index**: `integer`

              回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

              **end_index**: `integer`

              歸因片段的終點（不含）。





        ??? note "**SpeechAnnotation**"

            文字內容的語音註記。

            **type**: required `object`

            Value: `speech_metadata`

            **speaker**: `string`

            要與此回合相關聯的說話者。

            **style**: `string`

            語音合成的風格指令。

            **start_index**: `integer`

            回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

            **end_index**: `integer`

            歸因片段的終點（不含）。





        ??? note "**UrlCitation**"

            URL 引用註記。

            **type**: required `object`

            Value: `url_citation`

            **url**: `string`

            URL。

            **title**: `string`

            URL 的標題。

            **image_url**: `string`

            用於接地的來源圖片 URL。

            **start_index**: `integer`

            回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

            **end_index**: `integer`

            歸因片段的終點（不含）。





        ??? note "**WordInfo**"

            轉錄輸出使用的字詞層級 ASR 註記，包含字詞文字、選用的時間資訊，以及選用的說話者歸屬。

            **type**: required `object`

            Value: `word_info`

            **text**: `string`

            轉錄出的字詞。

            **start_offset**: `string`

            字詞相對於音訊起點的開始時間偏移。當 timestamp_granularities 包含 "word" 時提供。

            **end_offset**: `string`

            字詞相對於音訊起點的結束時間偏移。當 timestamp_granularities 包含 "word" 時提供。

            **speaker**: `string`

            選用。此字詞的說話者標籤（例如 "spk_1"、"spk_2"）。當 TranscriptionConfig 中設定了 diarization_mode 時提供。

            **language_code**: `string`

            選用。代表此字詞或片段所偵測語言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 語言代碼（例如 "en"、"es"）。在 `verbatim` 轉錄模式下會自動填入。

            **start_index**: `integer`

            回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

            **end_index**: `integer`

            歸因片段的終點（不含）。








      **範例**

      **文字**

      **Example**

      **Text**

      ```json
      {
        "type": "text",
        "text": "Hello, how are you?"
      }
      ```



??? note "**[VideoContent](/api-reference/interactions-api/#Resource:VideoContent)**"

      影片內容區塊。




      **type**: required `object`

      Value: `video`



    ---


      **data**: `string`

      影片內容。



    ---


      **uri**: `string`

      影片的 URI。



    ---




    ??? note "**resolution**: `MediaResolution` 媒體的解析度。"

        可能的值：

        - `low`：低解析度。
        - `medium`：中解析度。
        - `high`：高解析度。
        - `ultra_high`：超高解析度。





    ---




    ??? note "**processing**: `MediaProcessing` or `string enum` 模型如何處理此影片以進行理解。"

          **可能的類型**： 



        ??? note "**MediaProcessing**"

            **type**: required `object`

            Value: `static`

            **start_offset**: `string`

            選用。片段開始時間。以十進位秒數加上 's' 後綴指定，例如 "10.5s"。必須為非負數。

            **end_offset**: `string`

            選用。片段結束時間。以十進位秒數加上 's' 後綴指定，例如 "30s"。必須為非負數，且在設定了 `start_offset` 時必須大於 `start_offset`。

            **fps**: `number`

            選用。影片影格率取樣密度。





            ??? note "**content_layers**: `string enum array` 選用。要從影片中擷取的內容層。"


                  可能的值：

                  - `frames`：影片的影格。
                  - `audio`：影片的音訊。
                  - `transcript`：音軌的逐字稿。


        ??? note "**string enum**"

            可能的值：

            - `static`：固定速率擷取影格。所有影格都放入上下文。
            - `agentic`：由模型驅動的動態導覽。
            - `auto`：伺服器會依每支影片的長度，為其選用 STATIC 或 AGENTIC。短影片以靜態方式處理，長影片則以代理方式處理。





    ---


      **name**: `string`

      此內容區塊的使用者自訂名稱。模型可在最終回應中參照此名稱。



    ---




    ??? note "**mime_type**: `string enum` 影片的 MIME 類型。"

        可能的值：

        - `video/mp4`：MP4 影片格式
        - `video/mpeg`：MPEG 影片格式
        - `video/mpg`：MPG 影片格式
        - `video/mov`：MOV 影片格式
        - `video/avi`：AVI 影片格式
        - `video/x-flv`：FLV 影片格式
        - `video/webm`：WebM 影片格式
        - `video/wmv`：WMV 影片格式
        - `video/3gpp`：3GPP 影片格式








      **範例**

      **影片**

      **Example**

      **Video**

      ```json
      {
        "type": "video",
        "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
      }
      ```



### Tool {#Resource:Tool}

模型可使用的工具。

**多型類型**：


??? note "**CodeExecution**"

      模型可用來執行程式碼的工具。




      **type**: required `object`

      Value: `code_execution`






      **範例**



    === "REST"

      **Example**

    === "REST"

          ```sh
          curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-4-hydrogen",
              "tools": [{
                "type": "code_execution"
              }],
              "input": "Calculate the first 10 Fibonacci numbers"
            }'
          ```

    === "Python"

          ```python
          from google import genai

          client = genai.Client()
          response = client.interactions.create(
              model="gemini-4-hydrogen",
              tools=[{"type": "code_execution"}],
              input="Calculate the first 10 Fibonacci numbers",
          )
          print(response.output_text)
          ```

    === "JavaScript"

          ```javascript
          import {GoogleGenAI} from '@google/genai';

          const ai = new GoogleGenAI({});
          const interaction = await ai.interactions.create({
            model: 'gemini-4-hydrogen',
            tools: [{type: 'code_execution'}],
            input: 'Calculate the first 10 Fibonacci numbers',
          });
          console.log(interaction.output_text);
          ```

    === "Java"

          ```java
          import com.google.genai.Client;
          import com.google.genai.gaos.models.interactions.CodeExecution;
          import com.google.genai.gaos.models.interactions.CreateModelInteraction;
          import com.google.genai.gaos.models.interactions.Interaction;
          import com.google.genai.gaos.models.interactions.InteractionsInput;
          import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
          import com.google.genai.gaos.models.operations.CreateInteractionResponse;
          import java.util.List;

          Client client = new Client();
          CreateModelInteraction params =
              CreateModelInteraction.builder()
                  .model("gemini-4-hydrogen")
                  .tools(List.of(new CodeExecution()))
                  .input(InteractionsInput.of("Calculate the first 10 Fibonacci numbers"))
                  .build();
          CreateInteractionResponse response =
              client.interactions.create(CreateInteractionRequestBody.of(params));
          Interaction interaction =
              response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
          System.out.println(interaction.outputText().orElse(""));
          ```

    === "Go"

          ```go
          package main

          import (
              "context"
              "fmt"
              "log"
              "google.golang.org/genai"
              gaos_interactions "google.golang.org/genai/interactions/models/interactions"
              "google.golang.org/genai/interactions/models/operations"
          )

          func main() {
              ctx := context.Background()
              client, err := genai.NewClient(ctx, nil)
              if err != nil {
                  log.Fatal(err)
              }

              tool := gaos_interactions.NewTool(gaos_interactions.CodeExecution{})

              body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
                  Model: gaos_interactions.Model("gemini-4-hydrogen"),
                  Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Calculate the first 10 Fibonacci numbers")),
                  Tools: []gaos_interactions.Tool{tool},
              })

              req := operations.CreateInteractionRequest{
                  Body: body,
              }

              res, err := client.Interactions.Create(ctx, req)
              if err != nil {
                  log.Fatal(err)
              }

              if res.Interaction != nil && res.Interaction.OutputText != nil {
                  fmt.Println(*res.Interaction.OutputText)
              }
          }
          ```

    === "C#"

          ```csharp
          using System;
          using Google.GenAI;
          using Google.GenAI.Interactions.Models.Interactions;

          var client = new Client();
          var response = await client.Interactions.CreateAsync(new CreateModelInteraction
          {
              Model = "gemini-4-hydrogen",
              Tools = [new CodeExecution()],
              Input = "Calculate the first 10 Fibonacci numbers",
          });
          Console.WriteLine(response.Interaction?.OutputText);
          ```




??? note "**ComputerUse**"

      模型可用來與電腦互動的工具。




      **type**: required `object`

      Value: `computer_use`



    ---




    ??? note "**environment**: `string enum` 正在操作的環境。"

        可能的值：

        - `browser`：在網頁瀏覽器中操作。
        - `mobile`：在行動環境中操作。
        - `desktop`：在桌面環境中操作。





    ---


      **excluded_predefined_functions**: `string array`

      從模型呼叫中排除的預先定義函式清單。



    ---


      **enable_prompt_injection_detection**: `boolean`

      是否對電腦使用請求啟用提示詞注入偵測檢查。



    ---




    ??? note "**disabled_safety_policies**: `string enum array` 選用。電腦使用已停用的安全政策。"

        可能的值：

        - `financial_transactions`：金融交易的安全政策。
        - `sensitive_data_modification`：敏感資料修改的安全政策。
        - `communication_tool`：通訊工具（例如 Gmail、Chat、Meet）的安全政策。
        - `account_creation`：帳號建立的安全政策。
        - `data_modification`：資料修改的安全政策。
        - `user_consent_management`：使用者同意管理的安全政策。
        - `legal_terms_and_agreements`：法律條款與協議的安全政策。








      **範例**



    === "REST"

      **Example**

    === "REST"

          ```sh
          curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-4-hydrogen",
              "tools": [{
                "type": "computer_use"
              }],
              "input": "Find a flight to Tokyo"
            }'
          ```

    === "Python"

          ```python
          from google import genai

          client = genai.Client()
          response = client.interactions.create(
              model="gemini-4-hydrogen",
              tools=[{"type": "computer_use"}],
              input="Find a flight to Tokyo",
          )
          print(response.output_text)
          ```

    === "JavaScript"

          ```javascript
          import {GoogleGenAI} from '@google/genai';

          const ai = new GoogleGenAI({});
          const interaction = await ai.interactions.create({
            model: 'gemini-4-hydrogen',
            tools: [{type: 'computer_use'}],
            input: 'Find a flight to Tokyo',
          });
          console.log(interaction.output_text);
          ```

    === "Java"

          ```java
          import com.google.genai.Client;
          import com.google.genai.gaos.models.interactions.ComputerUse;
          import com.google.genai.gaos.models.interactions.CreateModelInteraction;
          import com.google.genai.gaos.models.interactions.Interaction;
          import com.google.genai.gaos.models.interactions.InteractionsInput;
          import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
          import com.google.genai.gaos.models.operations.CreateInteractionResponse;
          import java.util.List;

          Client client = new Client();
          CreateModelInteraction params =
              CreateModelInteraction.builder()
                  .model("gemini-4-hydrogen")
                  .tools(List.of(new ComputerUse()))
                  .input(InteractionsInput.of("Find a flight to Tokyo"))
                  .build();
          CreateInteractionResponse response =
              client.interactions.create(CreateInteractionRequestBody.of(params));
          Interaction interaction =
              response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
          System.out.println(interaction.outputText().orElse(""));
          ```

    === "Go"

          ```go
          package main

          import (
              "context"
              "fmt"
              "log"
              "google.golang.org/genai"
              gaos_interactions "google.golang.org/genai/interactions/models/interactions"
              "google.golang.org/genai/interactions/models/operations"
          )

          func main() {
              ctx := context.Background()
              client, err := genai.NewClient(ctx, nil)
              if err != nil {
                  log.Fatal(err)
              }

              tool := gaos_interactions.NewTool(gaos_interactions.ComputerUse{})

              body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
                  Model: gaos_interactions.Model("gemini-4-hydrogen"),
                  Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Find a flight to Tokyo")),
                  Tools: []gaos_interactions.Tool{tool},
              })

              req := operations.CreateInteractionRequest{
                  Body: body,
              }

              res, err := client.Interactions.Create(ctx, req)
              if err != nil {
                  log.Fatal(err)
              }

              if res.Interaction != nil && res.Interaction.OutputText != nil {
                  fmt.Println(*res.Interaction.OutputText)
              }
          }
          ```

    === "C#"

          ```csharp
          using System;
          using Google.GenAI;
          using Google.GenAI.Interactions.Models.Interactions;

          var client = new Client();
          var response = await client.Interactions.CreateAsync(new CreateModelInteraction
          {
              Model = "gemini-4-hydrogen",
              Tools = [new ComputerUse()],
              Input = "Find a flight to Tokyo",
          });
          Console.WriteLine(response.Interaction?.OutputText);
          ```




??? note "**FileSearch**"

      模型可用來搜尋檔案的工具。




      **type**: required `object`

      Value: `file_search`



    ---


      **file_search_store_names**: `string array`

      要搜尋的 File Search 存放區名稱。



    ---


      **top_k**: `integer`

      要擷取的語意擷取區塊數量。



    ---


      **metadata_filter**: `string`

      要套用至語意擷取文件與區塊的中繼資料篩選器。






      **範例**



    === "REST"

      **Example**

    === "REST"

          ```sh
          curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-4-hydrogen",
              "tools": [{
                "type": "file_search",
                "file_search_store_names": ["fileSearchStores/m64d1sevsr4y-xfyawui3fxqg"]
              }],
              "input": "Who is the author of the book?"
            }'
          ```

    === "Python"

          ```python
          from google import genai

          client = genai.Client()

          # Create a file search store so we have a valid one to use.
          store = client.file_search_stores.create()

          response = client.interactions.create(
              model="gemini-4-hydrogen",
              tools=[
                  {"type": "file_search", "file_search_store_names": [store.name]}
              ],
              input="What documents are available?",
          )
          print(response.output_text)
          ```

    === "JavaScript"

          ```javascript
          import {GoogleGenAI} from '@google/genai';

          const ai = new GoogleGenAI({});

          // Create a file search store so we have a valid one to use.
          const store = await ai.fileSearchStores.create({});
          if (!store.name) {
            throw new Error('Store creation failed: Name is undefined');
          }

          const interaction = await ai.interactions.create({
            model: 'gemini-4-hydrogen',
            tools: [
              {
                type: 'file_search',
                file_search_store_names: [store.name],
              },
            ],
            input: 'What documents are available?',
          });
          console.log(interaction.output_text);
          ```

    === "Java"

          ```java
          import com.google.genai.Client;
          import com.google.genai.gaos.models.interactions.CreateModelInteraction;
          import com.google.genai.gaos.models.interactions.FileSearch;
          import com.google.genai.gaos.models.interactions.Interaction;
          import com.google.genai.gaos.models.interactions.InteractionsInput;
          import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
          import com.google.genai.gaos.models.operations.CreateInteractionResponse;
          import com.google.genai.types.CreateFileSearchStoreConfig;
          import com.google.genai.types.FileSearchStore;
          import java.util.List;

          Client client = new Client();

          // Create a file search store so we have a valid one to use.
          FileSearchStore store =
              client.fileSearchStores.create(CreateFileSearchStoreConfig.builder().build());
          String storeName = store.name().orElseThrow();

          FileSearch tool = FileSearch.builder().fileSearchStoreNames(List.of(storeName)).build();
          CreateModelInteraction params =
              CreateModelInteraction.builder()
                  .model("gemini-4-hydrogen")
                  .tools(List.of(tool))
                  .input(InteractionsInput.of("What documents are available?"))
                  .build();
          CreateInteractionResponse response =
              client.interactions.create(CreateInteractionRequestBody.of(params));
          Interaction interaction =
              response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
          System.out.println(interaction.outputText().orElse(""));
          ```

    === "Go"

          ```go
          package main

          import (
              "context"
              "fmt"
              "log"
              "google.golang.org/genai"
              gaos_interactions "google.golang.org/genai/interactions/models/interactions"
              "google.golang.org/genai/interactions/models/operations"
          )

          func main() {
              ctx := context.Background()
              client, err := genai.NewClient(ctx, nil)
              if err != nil {
                  log.Fatal(err)
              }


              tool := gaos_interactions.NewTool(gaos_interactions.FileSearch{
                  FileSearchStoreNames: []string{store.Name},
              })

              body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
                  Model: gaos_interactions.Model("gemini-4-hydrogen"),
                  Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What documents are available?")),
                  Tools: []gaos_interactions.Tool{tool},
              })

              req := operations.CreateInteractionRequest{
                  Body: body,
              }

              res, err := client.Interactions.Create(ctx, req)
              if err != nil {
                  log.Fatal(err)
              }

              if res.Interaction != nil && res.Interaction.OutputText != nil {
                  fmt.Println(*res.Interaction.OutputText)
              }
          }
          ```

    === "C#"

          ```csharp
          using System;
          using Google.GenAI;
          using Google.GenAI.Interactions.Models.Interactions;

          var client = new Client();
          var storeName = "fileSearchStores/my-file-search-store";


          var response = await client.Interactions.CreateAsync(new CreateModelInteraction
          {
              Model = "gemini-4-hydrogen",
              Tools = [new FileSearch { FileSearchStoreNames = [storeName] }],
              Input = "What documents are available?",
          });
          Console.WriteLine(response.Interaction?.OutputText);
          ```




??? note "**[Function](/api-reference/interactions-api/#Resource:Function)**"

      模型可使用的工具。




      **type**: required `object`

      Value: `function`



    ---


      **name**: `string`

      函式的名稱。



    ---


      **description**: `string`

      函式的說明。



    ---


      **parameters**: `object`

      函式參數的 JSON Schema。支援 JSON Schema 的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 與 `maxContains` 會被忽略且不強制執行。


    ---


      **defer_loading**: `boolean`

      若為 true，系統會延遲載入此函式。


    ---


      **short_description**: `string`

      函式的簡短描述；對於設定了 `defer_loading` 的函式，模型會看到這段摘要。






      **範例**



    === "REST"

      **Example**

    === "REST"

          ```sh
          curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-4-hydrogen",
              "tools": [{
                "type": "function",
                "name": "get_weather",
                "description": "Get the current weather in a given location",
                "parameters": {
                  "type": "object",
                  "properties": {
                    "location": {
                      "type": "string",
                      "description": "The city and state, e.g. San Francisco, CA"
                    }
                  },
                  "required": ["location"]
                }
              }],
              "input": "What is the weather like in Boston, MA?"
            }'
          ```

    === "Python"

          ```python
          from google import genai

          client = genai.Client()
          response = client.interactions.create(
              model="gemini-4-hydrogen",
              tools=[{
                  "type": "function",
                  "name": "get_weather",
                  "description": "Get the current weather in a given location",
                  "parameters": {
                      "type": "object",
                      "properties": {
                          "location": {
                              "type": "string",
                              "description": (
                                  "The city and state, e.g. San Francisco, CA"
                              ),
                          }
                      },
                      "required": ["location"],
                  },
              }],
              input="What is the weather like in Boston?",
          )
          print(response.steps[-1])
          ```

    === "JavaScript"

          ```javascript
          import {GoogleGenAI} from '@google/genai';

          const ai = new GoogleGenAI({});
          const interaction = await ai.interactions.create({
            model: 'gemini-4-hydrogen',
            tools: [
              {
                type: 'function',
                name: 'get_weather',
                description: 'Get the current weather in a given location',
                parameters: {
                  type: 'object',
                  properties: {
                    location: {
                      type: 'string',
                      description: 'The city and state, e.g. San Francisco, CA',
                    },
                  },
                  required: ['location'],
                },
              },
            ],
            input: 'What is the weather like in Boston?',
          });
          console.log(interaction.steps.at(-1));
          ```

    === "Java"

          ```java
          import com.google.genai.Client;
          import com.google.genai.gaos.models.interactions.CreateModelInteraction;
          import com.google.genai.gaos.models.interactions.Function;
          import com.google.genai.gaos.models.interactions.Interaction;
          import com.google.genai.gaos.models.interactions.InteractionsInput;
          import com.google.genai.gaos.models.interactions.Step;
          import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
          import com.google.genai.gaos.models.operations.CreateInteractionResponse;
          import java.util.List;
          import java.util.Map;

          Client client = new Client();
          Map<String, Object> parameters =
              Map.of(
                  "type", "object",
                  "properties",
                      Map.of(
                          "location",
                          Map.of(
                              "type", "string",
                              "description", "The city and state, e.g. San Francisco, CA")),
                  "required", List.of("location"));
          Function functionTool =
              Function.builder()
                  .name("get_weather")
                  .description("Get the current weather in a given location")
                  .parameters(parameters)
                  .build();
          CreateModelInteraction params =
              CreateModelInteraction.builder()
                  .model("gemini-4-hydrogen")
                  .tools(List.of(functionTool))
                  .input(InteractionsInput.of("What is the weather like in Boston?"))
                  .build();
          CreateInteractionResponse response =
              client.interactions.create(CreateInteractionRequestBody.of(params));
          Interaction interaction =
              response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
          List<Step> steps = interaction.steps().orElse(List.of());
          if (!steps.isEmpty()) {
            System.out.println(steps.get(steps.size() - 1));
          }
          ```

    === "Go"

          ```go
          package main

          import (
              "context"
              "fmt"
              "log"
              "google.golang.org/genai"
              gaos_interactions "google.golang.org/genai/interactions/models/interactions"
              "google.golang.org/genai/interactions/models/operations"
          )

          func main() {
              ctx := context.Background()
              client, err := genai.NewClient(ctx, nil)
              if err != nil {
                  log.Fatal(err)
              }

              function := gaos_interactions.Function{
                  Name:        genai.Ptr("get_weather"),
                  Description: genai.Ptr("Get the current weather in a given location"),
                  Parameters: map[string]any{
                      "type": "object",
                      "properties": map[string]any{
                          "location": map[string]any{
                              "type":        "string",
                              "description": "The city and state, e.g. San Francisco, CA",
                          },
                      },
                      "required": []string{"location"},
                  },
              }

              tool := gaos_interactions.NewTool(function)

              body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
                  Model: gaos_interactions.Model("gemini-4-hydrogen"),
                  Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the weather like in Boston, MA?")),
                  Tools: []gaos_interactions.Tool{tool},
              })

              req := operations.CreateInteractionRequest{
                  Body: body,
              }

              res, err := client.Interactions.Create(ctx, req)
              if err != nil {
                  log.Fatal(err)
              }

              if res.Interaction != nil {
                  for _, step := range res.Interaction.Steps {
                      if step.FunctionCallStep != nil {
                          fmt.Println("Function Call:", step.FunctionCallStep.Name)
                          fmt.Println("Arguments:", step.FunctionCallStep.Arguments)
                      }
                  }
              }
          }
          ```

    === "C#"

          ```csharp
          using System;
          using System.Collections.Generic;
          using System.Text.Json;
          using Google.GenAI;
          using Google.GenAI.Interactions.Models.Interactions;

          var client = new Client();
          var function = new Function
          {
              Name = "get_weather",
              Description = "Get the current weather in a given location",
              Parameters = new Dictionary<string, object>
              {
                  ["type"] = "object",
                  ["properties"] = new Dictionary<string, object>
                  {
                      ["location"] = new Dictionary<string, object>
                      {
                          ["type"] = "string",
                          ["description"] = "The city and state, e.g. San Francisco, CA",
                      },
                  },
                  ["required"] = new[] { "location" },
              },
          };

          var response = await client.Interactions.CreateAsync(new CreateModelInteraction
          {
              Model = "gemini-4-hydrogen",
              Tools = [function],
              Input = "What is the weather like in Boston?",
          });

          foreach (var step in response.Interaction?.Steps ?? [])
          {
              if (step.FunctionCallStep is { } call)
              {
                  Console.WriteLine($"Function Call: {call.Name}");
                  Console.WriteLine($"Arguments: {JsonSerializer.Serialize(call.Arguments)}");
              }
          }
          ```




??? note "**GoogleMaps**"

      模型可用來呼叫 Google 地圖的工具。




      **type**: required `object`

      Value: `google_maps`



    ---


      **enable_widget**: `boolean`

      是否在回應的工具呼叫結果中回傳小工具上下文 token。



    ---


      **latitude**: `number`

      使用者位置的緯度。



    ---


      **longitude**: `number`

      使用者位置的經度。






      **範例**



    === "REST"

      **Example**

    === "REST"

          ```sh
          curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-4-hydrogen",
              "tools": [{
                "type": "google_maps",
                "latitude": 37.7749,
                "longitude": -122.4194
              }],
              "input": "What is the best food near me?"
            }'
          ```

    === "Python"

          ```python
          from google import genai

          client = genai.Client()
          response = client.interactions.create(
              model="gemini-4-hydrogen",
              tools=[
                  {"type": "google_maps", "latitude": 37.7749, "longitude": -122.4194}
              ],
              input="What is the best food near me?",
          )
          print(response.output_text)
          ```

    === "JavaScript"

          ```javascript
          import {GoogleGenAI} from '@google/genai';

          const ai = new GoogleGenAI({});
          const interaction = await ai.interactions.create({
            model: 'gemini-4-hydrogen',
            tools: [
              {
                type: 'google_maps',
                latitude: 37.7749,
                longitude: -122.4194,
              },
            ],
            input: 'What is the best food near me?',
          });
          console.log(interaction.output_text);
          ```

    === "Java"

          ```java
          import com.google.genai.Client;
          import com.google.genai.gaos.models.interactions.CreateModelInteraction;
          import com.google.genai.gaos.models.interactions.GoogleMaps;
          import com.google.genai.gaos.models.interactions.Interaction;
          import com.google.genai.gaos.models.interactions.InteractionsInput;
          import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
          import com.google.genai.gaos.models.operations.CreateInteractionResponse;
          import java.util.List;

          Client client = new Client();
          GoogleMaps tool = GoogleMaps.builder().latitude(37.7749).longitude(-122.4194).build();
          CreateModelInteraction params =
              CreateModelInteraction.builder()
                  .model("gemini-4-hydrogen")
                  .tools(List.of(tool))
                  .input(InteractionsInput.of("What is the best food near me?"))
                  .build();
          CreateInteractionResponse response =
              client.interactions.create(CreateInteractionRequestBody.of(params));
          Interaction interaction =
              response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
          System.out.println(interaction.outputText().orElse(""));
          ```

    === "Go"

          ```go
          package main

          import (
              "context"
              "fmt"
              "log"
              "google.golang.org/genai"
              gaos_interactions "google.golang.org/genai/interactions/models/interactions"
              "google.golang.org/genai/interactions/models/operations"
          )

          func main() {
              ctx := context.Background()
              client, err := genai.NewClient(ctx, nil)
              if err != nil {
                  log.Fatal(err)
              }

              tool := gaos_interactions.NewTool(gaos_interactions.GoogleMaps{
                  Latitude:  genai.Ptr(37.7749),
                  Longitude: genai.Ptr(-122.4194),
              })

              body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
                  Model: gaos_interactions.Model("gemini-4-hydrogen"),
                  Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the best food near me?")),
                  Tools: []gaos_interactions.Tool{tool},
              })

              req := operations.CreateInteractionRequest{
                  Body: body,
              }

              res, err := client.Interactions.Create(ctx, req)
              if err != nil {
                  log.Fatal(err)
              }

              if res.Interaction != nil && res.Interaction.OutputText != nil {
                  fmt.Println(*res.Interaction.OutputText)
              }
          }
          ```

    === "C#"

          ```csharp
          using System;
          using Google.GenAI;
          using Google.GenAI.Interactions.Models.Interactions;

          var client = new Client();
          var response = await client.Interactions.CreateAsync(new CreateModelInteraction
          {
              Model = "gemini-4-hydrogen",
              Tools = [new GoogleMaps { Latitude = 37.7749, Longitude = -122.4194 }],
              Input = "What is the best food near me?",
          });
          Console.WriteLine(response.Interaction?.OutputText);
          ```




??? note "**GoogleSearch**"

      模型可用來搜尋 Google 的工具。




      **type**: required `object`

      Value: `google_search`



    ---




    ??? note "**search_types**: `string enum array` 要啟用的搜尋接地類型。"

        可能的值：

        - `web_search`：設定此欄位可啟用網路搜尋。僅回傳文字結果。
        - `image_search`：設定此欄位可啟用圖片搜尋。會回傳圖片位元組。








      **範例**



    === "REST"

      **Example**

    === "REST"

          ```sh
          curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-4-hydrogen",
              "tools": [{
                "type": "google_search"
              }],
              "input": "Who is the current president of France?"
            }'
          ```

    === "Python"

          ```python
          from google import genai

          client = genai.Client()
          response = client.interactions.create(
              model="gemini-4-hydrogen",
              tools=[{"type": "google_search"}],
              input="Who is the current president of France?",
          )
          print(response.output_text)
          ```

    === "JavaScript"

          ```javascript
          import {GoogleGenAI} from '@google/genai';

          const ai = new GoogleGenAI({});
          const interaction = await ai.interactions.create({
            model: 'gemini-4-hydrogen',
            tools: [{type: 'google_search'}],
            input: 'Who is the current president of France?',
          });
          console.log(interaction.output_text);
          ```

    === "Java"

          ```java
          import com.google.genai.Client;
          import com.google.genai.gaos.models.interactions.CreateModelInteraction;
          import com.google.genai.gaos.models.interactions.GoogleSearch;
          import com.google.genai.gaos.models.interactions.Interaction;
          import com.google.genai.gaos.models.interactions.InteractionsInput;
          import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
          import com.google.genai.gaos.models.operations.CreateInteractionResponse;
          import java.util.List;

          Client client = new Client();
          CreateModelInteraction params =
              CreateModelInteraction.builder()
                  .model("gemini-4-hydrogen")
                  .tools(List.of(new GoogleSearch()))
                  .input(InteractionsInput.of("Who is the current president of France?"))
                  .build();
          CreateInteractionResponse response =
              client.interactions.create(CreateInteractionRequestBody.of(params));
          Interaction interaction =
              response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
          System.out.println(interaction.outputText().orElse(""));
          ```

    === "Go"

          ```go
          package main

          import (
              "context"
              "fmt"
              "log"
              "google.golang.org/genai"
              gaos_interactions "google.golang.org/genai/interactions/models/interactions"
              "google.golang.org/genai/interactions/models/operations"
          )

          func main() {
              ctx := context.Background()
              client, err := genai.NewClient(ctx, nil)
              if err != nil {
                  log.Fatal(err)
              }

              tool := gaos_interactions.NewTool(gaos_interactions.GoogleSearch{})

              body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
                  Model: gaos_interactions.Model("gemini-4-hydrogen"),
                  Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Who is the current president of France?")),
                  Tools: []gaos_interactions.Tool{tool},
              })

              req := operations.CreateInteractionRequest{
                  Body: body,
              }

              res, err := client.Interactions.Create(ctx, req)
              if err != nil {
                  log.Fatal(err)
              }

              if res.Interaction != nil && res.Interaction.OutputText != nil {
                  fmt.Println(*res.Interaction.OutputText)
              }
          }
          ```

    === "C#"

          ```csharp
          using System;
          using Google.GenAI;
          using Google.GenAI.Interactions.Models.Interactions;

          var client = new Client();
          var response = await client.Interactions.CreateAsync(new CreateModelInteraction
          {
              Model = "gemini-4-hydrogen",
              Tools = [new GoogleSearch()],
              Input = "Who is the current president of France?",
          });
          Console.WriteLine(response.Interaction?.OutputText);
          ```




??? note "**McpServer**"

      MCPServer 是模型可呼叫來執行動作的伺服器。




      **type**: required `object`

      Value: `mcp_server`



    ---


      **name**: `string`

      MCPServer 的名稱。



    ---


      **url**: `string`

      MCPServer 端點的完整 URL。範例："https://api.example.com/mcp"



    ---


      **headers**: `object`

      選用：如有需要，提供驗證標頭、逾時等欄位。



    ---




    ??? note "**allowed_tools**: `AllowedTools array` 允許使用的工具。"

        ??? note "**mode**: `string enum` 工具選擇的模式。"

            可能的值：

            - `auto`：自動工具選擇。
            - `any`：任意工具選擇。
            - `none`：不選擇工具。
            - `validated`：已驗證的工具選擇。



          **tools**: `string array`

          允許使用的工具名稱。


    ---


      **defer_loading**: `boolean`

      若為 true，系統會延遲載入此 MCP 伺服器上的工具。

    ---


      **credential**: `string`

      選用。透過 ID 參照由伺服器管理的 Credential 資源。







      **範例**



    === "REST"

      **Example**

    === "REST"

          ```sh
          curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-4-hydrogen",
              "tools": [{
                "type": "mcp_server",
                "name": "weather_service",
                "url": "https://gemini-api-demos.uc.r.appspot.com/mcp"
              }],
              "input": "Today is 12-05-2025, what is the temperature today in London?"
            }'
          ```

    === "Python"

          ```python
          import os

          from google import genai

          client = genai.Client()
          response = client.interactions.create(
              model="gemini-4-hydrogen",
              tools=[{
                  "type": "mcp_server",
                  "name": "weather_service",
                  "url": "https://gemini-api-demos.uc.r.appspot.com/mcp",
              }],
              input="Today is 12-05-2025, what is the temperature today in London?",
          )
          print(response.output_text)
          ```

    === "JavaScript"

          ```javascript
          import {GoogleGenAI} from '@google/genai';

          const ai = new GoogleGenAI({});
          const interaction = await ai.interactions.create({
            model: 'gemini-4-hydrogen',
            tools: [
              {
                type: 'mcp_server',
                name: 'weather_service',
                url: 'https://gemini-api-demos.uc.r.appspot.com/mcp',
              },
            ],
            input: 'Today is 12-05-2025, what is the temperature today in London?',
          });
          console.log(interaction.output_text);
          ```

    === "Java"

          ```java
          import com.google.genai.Client;
          import com.google.genai.gaos.models.interactions.CreateModelInteraction;
          import com.google.genai.gaos.models.interactions.Interaction;
          import com.google.genai.gaos.models.interactions.InteractionsInput;
          import com.google.genai.gaos.models.interactions.MCPServer;
          import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
          import com.google.genai.gaos.models.operations.CreateInteractionResponse;
          import java.util.List;

          Client client = new Client();
          MCPServer mcpTool =
              MCPServer.builder()
                  .name("weather_service")
                  .url("https://gemini-api-demos.uc.r.appspot.com/mcp")
                  .build();
          CreateModelInteraction params =
              CreateModelInteraction.builder()
                  .model("gemini-4-hydrogen")
                  .tools(List.of(mcpTool))
                  .input(
                      InteractionsInput.of(
                          "Today is 12-05-2025, what is the temperature today in London?"))
                  .build();
          CreateInteractionResponse response =
              client.interactions.create(CreateInteractionRequestBody.of(params));
          Interaction interaction =
              response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
          System.out.println(interaction.outputText().orElse(""));
          ```

    === "Go"

          ```go
          package main

          import (
              "context"
              "fmt"
              "log"
              "os"
              "google.golang.org/genai"
              gaos_interactions "google.golang.org/genai/interactions/models/interactions"
              "google.golang.org/genai/interactions/models/operations"
          )

          func main() {
              ctx := context.Background()
              client, err := genai.NewClient(ctx, nil)
              if err != nil {
                  log.Fatal(err)
              }

              mcpServer := gaos_interactions.MCPServer{
                  Name: genai.Ptr("weather_service"),
                  URL:  genai.Ptr("https://gemini-api-demos.uc.r.appspot.com/mcp"),
              }
              tool := gaos_interactions.NewTool(mcpServer)

              body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
                  Model: gaos_interactions.Model("gemini-4-hydrogen"),
                  Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Today is 12-05-2025, what is the temperature today in London?")),
                  Tools: []gaos_interactions.Tool{tool},
              })

              req := operations.CreateInteractionRequest{
                  Body: body,
              }

              res, err := client.Interactions.Create(ctx, req)
              if err != nil {
                  log.Fatal(err)
              }

              if res.Interaction != nil && res.Interaction.OutputText != nil {
                  fmt.Println(*res.Interaction.OutputText)
              }
          }
          ```

    === "C#"

          ```csharp
          using System;
          using Google.GenAI;
          using Google.GenAI.Interactions.Models.Interactions;

          var client = new Client();
          var response = await client.Interactions.CreateAsync(new CreateModelInteraction
          {
              Model = "gemini-4-hydrogen",
              Tools =
              [
                  new MCPServer
                  {
                      Name = "weather_service",
                      Url = "https://gemini-api-demos.uc.r.appspot.com/mcp",
                  },
              ],
              Input = "Today is 12-05-2025, what is the temperature today in London?",
          });
          Console.WriteLine(response.Interaction?.OutputText);
          ```




??? note "**ToolSearch**"


      一種工具，可讓模型動態進行工具擷取，按需將工具載入模型的上下文中。如此一來，用戶端無需預先載入所有工具定義，並有助於降低整體 token 用量與成本。


      **type**: required `object`

      Value: `tool_search`


    ---


      **name**: `string`

      函式名稱。僅供用戶端執行時設定。


    ---


      **description**: `string`

      函式描述。僅供用戶端執行時設定。


    ---


      **parameters**: `object`

      函式參數的 JSON Schema。僅供用戶端執行時設定。


    ---


    ??? note "**execution**: `string enum` 工具擷取的執行模式。"


          可能的值：

          - `server`：伺服器端執行模式。預設。
          - `client`：用戶端執行模式。

??? note "**UrlContext**"

      模型可用來擷取 URL 上下文的工具。




      **type**: required `object`

      Value: `url_context`






      **範例**



    === "REST"

      **Example**

    === "REST"

          ```sh
          curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "gemini-4-hydrogen",
              "tools": [{
                "type": "url_context"
              }],
              "input": "Summarize https://www.example.com"
            }'
          ```

    === "Python"

          ```python
          from google import genai

          client = genai.Client()
          response = client.interactions.create(
              model="gemini-4-hydrogen",
              tools=[{"type": "url_context"}],
              input="Summarize https://www.example.com",
          )
          print(response.output_text)
          ```

    === "JavaScript"

          ```javascript
          import {GoogleGenAI} from '@google/genai';

          const ai = new GoogleGenAI({});
          const interaction = await ai.interactions.create({
            model: 'gemini-4-hydrogen',
            tools: [{type: 'url_context'}],
            input: 'Summarize https://www.example.com',
          });
          console.log(interaction.output_text);
          ```

    === "Java"

          ```java
          import com.google.genai.Client;
          import com.google.genai.gaos.models.interactions.CreateModelInteraction;
          import com.google.genai.gaos.models.interactions.Interaction;
          import com.google.genai.gaos.models.interactions.InteractionsInput;
          import com.google.genai.gaos.models.interactions.URLContext;
          import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
          import com.google.genai.gaos.models.operations.CreateInteractionResponse;
          import java.util.List;

          Client client = new Client();
          CreateModelInteraction params =
              CreateModelInteraction.builder()
                  .model("gemini-4-hydrogen")
                  .tools(List.of(new URLContext()))
                  .input(InteractionsInput.of("Summarize https://www.example.com"))
                  .build();
          CreateInteractionResponse response =
              client.interactions.create(CreateInteractionRequestBody.of(params));
          Interaction interaction =
              response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
          System.out.println(interaction.outputText().orElse(""));
          ```

    === "Go"

          ```go
          package main

          import (
              "context"
              "fmt"
              "log"
              "google.golang.org/genai"
              gaos_interactions "google.golang.org/genai/interactions/models/interactions"
              "google.golang.org/genai/interactions/models/operations"
          )

          func main() {
              ctx := context.Background()
              client, err := genai.NewClient(ctx, nil)
              if err != nil {
                  log.Fatal(err)
              }

              tool := gaos_interactions.NewTool(gaos_interactions.URLContext{})

              body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
                  Model: gaos_interactions.Model("gemini-4-hydrogen"),
                  Input: genai.Ptr(gaos_interactions.NewInteractionsInput("Summarize https://www.example.com")),
                  Tools: []gaos_interactions.Tool{tool},
              })

              req := operations.CreateInteractionRequest{
                  Body: body,
              }

              res, err := client.Interactions.Create(ctx, req)
              if err != nil {
                  log.Fatal(err)
              }

              if res.Interaction != nil && res.Interaction.OutputText != nil {
                  fmt.Println(*res.Interaction.OutputText)
              }
          }
          ```

    === "C#"

          ```csharp
          using System;
          using Google.GenAI;
          using Google.GenAI.Interactions.Models.Interactions;

          var client = new Client();
          var response = await client.Interactions.CreateAsync(new CreateModelInteraction
          {
              Model = "gemini-4-hydrogen",
              Tools = [new URLContext()],
              Input = "Summarize https://www.example.com",
          });
          Console.WriteLine(response.Interaction?.OutputText);
          ```




### InteractionSseEvent {#Resource:InteractionSseEvent}

**多型類型**：


??? note "**ErrorEvent**"

      **event_type**: required `object`

      Value: `error`



    ---




    ??? note "**error**: `Error`"

        **code**: `string`

        識別錯誤類型的 URI。

        **message**: `string`

        易於閱讀的錯誤訊息。





    ---


      **event_id**: `string`

      從此事件取得、用來恢復互動串流的 event_id token。






      **範例**

      **Error Event**

      **Example**

      **Error Event**

      ```json
      {
        "error": {
          "code": "not_found",
          "message": "Failed to get completed interaction: Result not found."
        },
        "event_type": "error"
      }
      ```



??? note "**InteractionCompletedEvent**"

      表示 Interaction 已完成。當 Interaction 收到
      Complete/Cancel 或自然結束時送出。此後無法再向
      Interaction 傳送輸入。






    ??? note "**interaction**: required `InteractionSseEventInteraction` 在串流結束時發出的部分已完成互動資源。"

          **id**: required `string`

          僅供輸出。互動完成的專屬識別碼。



        ??? note "**status**: required `string enum` 僅供輸出。互動的狀態。"

            可能的值：

            - `in_progress`：互動進行中。
            - `requires_action`：互動需要使用者採取動作／提供輸入。
            - `completed`：互動已完成。
            - `failed`：互動失敗。
            - `cancelled`：互動已取消。
            - `incomplete`：互動已完成，但結果不完整（例如達到 max_tokens）。



          **model**: `string`

          將完成你的提示詞的模型。

          **created**: `string`

          僅供輸出。回應的建立時間，採用 ISO 8601 格式。

          **updated**: `string`

          僅供輸出。回應的最後更新時間，採用 ISO 8601 格式。



        ??? note "**usage**: `Usage` 僅供輸出。互動請求的 token 用量統計。"

              **total_input_tokens**: `integer`

              提示詞（上下文）中的 token 數量。

              **initial_input_tokens**: `integer`

              此互動第一個回合所使用的輸入 token 數量。



            ??? note "**input_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸入 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_cached_tokens**: `integer`

              提示詞中已快取部分（快取內容）的 token 數量。



            ??? note "**cached_tokens_by_modality**: `ModalityTokens array` 依模態細分的快取 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_output_tokens**: `integer`

              所有生成回應的 token 總數。



            ??? note "**output_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸出 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_tool_use_tokens**: `integer`

              工具使用提示詞中的 token 數量。



            ??? note "**tool_use_tokens_by_modality**: `ModalityTokens array` 依模態細分的工具使用 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_thought_tokens**: `integer`

              思考模型所產生的思考 token 數量。

              **total_tokens**: `integer`

              互動請求的 token 總數（提示詞 + 回應 + 其他內部 token）。



            ??? note "**grounding_tool_count**: `GroundingToolCount array` 接地工具計數。"

                ??? note "**type**: `string enum` 與此計數相關聯的接地工具類型。"

                    可能的值：

                    - `google_search`：使用 Google 網頁搜尋與圖片搜尋接地，以及 Web Grounding for Enterprise。
                    - `google_maps`：使用 Google 地圖接地。



                  **count**: `integer`

                  接地工具的計數數量。





        ??? note "**service_tier**: `ServiceTier` 互動的服務層級。"

            可能的值：

            - `flex`：Flex 服務層級。
            - `standard`：Standard 服務層級。
            - `priority`：Priority 服務層級。



          **steps**: [`Step`](/api-reference/interactions-api/#Resource:Step) `array`

          僅供輸出。組成互動的步驟（若包含在此事件中）。

          **continuation_token**: `string`

          用來恢復長時間解碼的不透明 token。輸出：當狀態為 INCOMPLETE 且可恢復解碼時設定。輸入：在建立下一個互動時將最新 token 原封不動地傳回，以繼續解碼。

          **agent**: `string`

          要互動的代理。

          **object**: `string`

          僅供輸出。資源類型。





    ---


      **event_type**: required `object`

      Value: `interaction.completed`



    ---


      **event_id**: `string`

      從此事件取得、用來恢復互動串流的 event_id token。






      **範例**



      **Interaction Completed**

      **Example**

      **Interaction Completed**

      ```json
      {
        "event_id": "evt_123",
        "event_type": "interaction.completed",
        "interaction": {
          "created": "2025-12-04T15:01:45Z",
          "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
          "model": "gemini-4-hydrogen",
          "status": "completed",
          "updated": "2025-12-04T15:01:45Z"
        }
      }
      ```



??? note "**InteractionCreatedEvent**"

      伺服器回應，確認已建立新的互動。






    ??? note "**interaction**: required `InteractionSseEventInteraction` 在串流建立時發出的部分互動資源。"

          **id**: required `string`

          僅供輸出。互動完成的專屬識別碼。



        ??? note "**status**: required `string enum` 僅供輸出。互動的狀態。"

            可能的值：

            - `in_progress`：互動進行中。
            - `requires_action`：互動需要使用者採取動作／提供輸入。
            - `completed`：互動已完成。
            - `failed`：互動失敗。
            - `cancelled`：互動已取消。
            - `incomplete`：互動已完成，但結果不完整（例如達到 max_tokens）。



          **model**: `string`

          將完成你的提示詞的模型。

          **created**: `string`

          僅供輸出。回應的建立時間，採用 ISO 8601 格式。

          **updated**: `string`

          僅供輸出。回應的最後更新時間，採用 ISO 8601 格式。



        ??? note "**usage**: `Usage` 僅供輸出。互動請求的 token 用量統計。"

              **total_input_tokens**: `integer`

              提示詞（上下文）中的 token 數量。

              **initial_input_tokens**: `integer`

              此互動第一個回合所使用的輸入 token 數量。



            ??? note "**input_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸入 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_cached_tokens**: `integer`

              提示詞中已快取部分（快取內容）的 token 數量。



            ??? note "**cached_tokens_by_modality**: `ModalityTokens array` 依模態細分的快取 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_output_tokens**: `integer`

              所有生成回應的 token 總數。



            ??? note "**output_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸出 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_tool_use_tokens**: `integer`

              工具使用提示詞中的 token 數量。



            ??? note "**tool_use_tokens_by_modality**: `ModalityTokens array` 依模態細分的工具使用 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_thought_tokens**: `integer`

              思考模型所產生的思考 token 數量。

              **total_tokens**: `integer`

              互動請求的 token 總數（提示詞 + 回應 + 其他內部 token）。



            ??? note "**grounding_tool_count**: `GroundingToolCount array` 接地工具計數。"

                ??? note "**type**: `string enum` 與此計數相關聯的接地工具類型。"

                    可能的值：

                    - `google_search`：使用 Google 網頁搜尋與圖片搜尋接地，以及 Web Grounding for Enterprise。
                    - `google_maps`：使用 Google 地圖接地。



                  **count**: `integer`

                  接地工具的計數數量。





        ??? note "**service_tier**: `ServiceTier` 互動的服務層級。"

            可能的值：

            - `flex`：Flex 服務層級。
            - `standard`：Standard 服務層級。
            - `priority`：Priority 服務層級。



          **steps**: [`Step`](/api-reference/interactions-api/#Resource:Step) `array`

          僅供輸出。組成互動的步驟（若包含在此事件中）。

          **continuation_token**: `string`

          用來恢復長時間解碼的不透明 token。輸出：當狀態為 INCOMPLETE 且可恢復解碼時設定。輸入：在建立下一個互動時將最新 token 原封不動地傳回，以繼續解碼。

          **agent**: `string`

          要互動的代理。

          **object**: `string`

          僅供輸出。資源類型。





    ---


      **event_type**: required `object`

      Value: `interaction.created`



    ---


      **event_id**: `string`

      從此事件取得、用來恢復互動串流的 event_id token。






      **範例**



      **Interaction Created**

      **Example**

      **Interaction Created**

      ```json
      {
        "event_id": "evt_123",
        "event_type": "interaction.created",
        "interaction": {
          "created": "2025-12-04T15:01:45Z",
          "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
          "model": "gemini-4-hydrogen",
          "status": "in_progress",
          "updated": "2025-12-04T15:01:45Z"
        }
      }
      ```



??? note "**InteractionStatusUpdate**"

      **interaction_id**: required `string`



    ---




    ??? note "**status**: required `string enum`"

        可能的值：

        - `in_progress`：互動進行中。
        - `requires_action`：互動需要使用者採取動作／提供輸入。
        - `completed`：互動已完成。
        - `failed`：互動失敗。
        - `cancelled`：互動已取消。
        - `incomplete`：互動已完成，但結果不完整（例如達到 max_tokens）。
        - `requires_continuation`：互動至少還需要再發出一次請求才能完成。下一個請求應將 continuation_token 設為本次請求所回傳的值。





    ---


      **event_type**: required `object`

      Value: `interaction.status_update`



    ---


      **continuation_token**: `string`

      選用的不透明接續 token，用來在串流中斷後從最新檢查點恢復解碼。



    ---




    ??? note "**usage**: `Usage` 截至此檢查點的模型用量統計。"

          **total_input_tokens**: `integer`

          提示詞（上下文）中的 token 數量。

          **initial_input_tokens**: `integer`

          此互動第一個回合所使用的輸入 token 數量。



        ??? note "**input_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸入 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_cached_tokens**: `integer`

          提示詞中已快取部分（快取內容）的 token 數量。



        ??? note "**cached_tokens_by_modality**: `ModalityTokens array` 依模態細分的快取 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_output_tokens**: `integer`

          所有生成回應的 token 總數。



        ??? note "**output_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸出 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_tool_use_tokens**: `integer`

          工具使用提示詞中的 token 數量。



        ??? note "**tool_use_tokens_by_modality**: `ModalityTokens array` 依模態細分的工具使用 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_thought_tokens**: `integer`

          思考模型所產生的思考 token 數量。

          **total_tokens**: `integer`

          互動請求的 token 總數（提示詞 + 回應 + 其他內部 token）。



        ??? note "**grounding_tool_count**: `GroundingToolCount array` 接地工具計數。"

            ??? note "**type**: `string enum` 與此計數相關聯的接地工具類型。"

                可能的值：

                - `google_search`：使用 Google 網頁搜尋與圖片搜尋接地，以及 Web Grounding for Enterprise。
                - `google_maps`：使用 Google 地圖接地。



              **count**: `integer`

              接地工具的計數數量。





    ---


      **event_id**: `string`

      從此事件取得、用來恢復互動串流的 event_id token。






      **範例**

      **Interaction Status Update**

      **Example**

      **Interaction Status Update**

      ```json
      {
        "event_type": "interaction.status_update",
        "interaction_id": "v1_ChdTMjQ0YWJ5TUF1TzcxZThQdjRpcnFRcxIXUzI0NGFieU1BdU83MWU4UHY0aXJxUXM",
        "status": "in_progress"
      }
      ```



??? note "**StepDelta**"

      **index**: required `integer`

      此 delta 適用的步驟索引（從 0 開始）。



    ---




    ??? note "**delta**: required `StepDeltaData`"

          **可能的類型**： 



        ??? note "**ArgumentsDelta**"

            **type**: required `object`

            Value: `arguments_delta`

            **arguments**: `string`





        ??? note "**AudioDelta**"

              **type**: required `object`

              Value: `audio`



            ??? note "**mime_type**: `string enum`"

                可能的值：

                - `audio/wav`：WAV 音訊格式
                - `audio/mp3`：MP3 音訊格式
                - `audio/aiff`：AIFF 音訊格式
                - `audio/aac`：AAC 音訊格式
                - `audio/ogg`：OGG 音訊格式
                - `audio/flac`：FLAC 音訊格式
                - `audio/mpeg`：MPEG 音訊格式
                - `audio/m4a`：M4A 音訊格式
                - `audio/l16`：L16 音訊格式
                - `audio/opus`：OPUS 音訊格式
                - `audio/alaw`：ALAW 音訊格式
                - `audio/mulaw`：MULAW 音訊格式
                - `audio/webm`：WEBM 音訊格式



              **data**: `string`

              **uri**: `string`

              **sample_rate**: `integer`

              音訊的取樣率。

              **channels**: `integer`

              音訊聲道數量。





        ??? note "**CodeExecutionCallDelta**"

            ??? note "**arguments**: required `CodeExecutionCallArguments`"

                ??? note "**language**: `string enum` `code` 的程式語言。"

                    可能的值：

                    - `python`：Python >= 3.10，可使用 numpy 與 simpy。
                    - `bash`：Bash。僅適用於 Gemini 3.0 以上模型。



                  **code**: `string`

                  要執行的程式碼。



              **type**: required `object`

              Value: `code_execution_call`

              **signature**: `string`

              供後端驗證用的簽章雜湊。





        ??? note "**CodeExecutionResultDelta**"

            **result**: required `string`

            **type**: required `object`

            Value: `code_execution_result`

            **is_error**: `boolean`

            **signature**: `string`

            供後端驗證用的簽章雜湊。





        ??? note "**DocumentDelta**"

              **type**: required `object`

              Value: `document`



            ??? note "**mime_type**: `string enum`"

                可能的值：

                - `application/pdf`：PDF 文件格式
                - `text/csv`：CSV 文件格式
                - `application/vnd.openxmlformats-officedocument.presentationml.presentation`：PPTX 簡報格式
                - `application/vnd.ms-powerpoint`：PPT 簡報格式
                - `application/vnd.oasis.opendocument.presentation`：ODP 簡報格式
                - `application/vnd.openxmlformats-officedocument.wordprocessingml.document`：DOCX 文件格式
                - `application/msword`：DOC 文件格式
                - `application/vnd.openxmlformats-officedocument.wordprocessingml.template`：DOTX 文件範本格式
                - `application/vnd.oasis.opendocument.text`：ODT 文件格式
                - `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`：XLSX 試算表格式
                - `application/vnd.ms-excel`：XLS 試算表格式
                - `application/vnd.oasis.opendocument.spreadsheet`：ODS 試算表格式



              **data**: `string`

              **uri**: `string`





        ??? note "**FileSearchCallDelta**"

            **type**: required `object`

            Value: `file_search_call`

            **signature**: `string`

            供後端驗證用的簽章雜湊。





        ??? note "**FileSearchResultDelta**"

            ??? note "**result**: required `FileSearchResult array`"




              **type**: required `object`

              Value: `file_search_result`

              **signature**: `string`

              供後端驗證用的簽章雜湊。





        ??? note "**FunctionResultDelta**"

            ??? note "**result**: required ([`AudioContent`](/api-reference/interactions-api/#Resource:AudioContent) or [`DocumentContent`](/api-reference/interactions-api/#Resource:DocumentContent) or [`Function`](/api-reference/interactions-api/#Resource:Function) or [`ImageContent`](/api-reference/interactions-api/#Resource:ImageContent) or [`TextContent`](/api-reference/interactions-api/#Resource:TextContent) or [`VideoContent`](/api-reference/interactions-api/#Resource:VideoContent)) `array` or `object` or `string`"

                  **可能的類型**： 



                ??? note "**([AudioContent](/api-reference/interactions-api/#Resource:AudioContent) or [DocumentContent](/api-reference/interactions-api/#Resource:DocumentContent) or [Function](/api-reference/interactions-api/#Resource:Function) or [ImageContent](/api-reference/interactions-api/#Resource:ImageContent) or [TextContent](/api-reference/interactions-api/#Resource:TextContent) or [VideoContent](/api-reference/interactions-api/#Resource:VideoContent)) array**"

                    清單中的每個項目為下列其中之一：[`AudioContent`](/api-reference/interactions-api/#Resource:AudioContent)、[`DocumentContent`](/api-reference/interactions-api/#Resource:DocumentContent)、[`Function`](/api-reference/interactions-api/#Resource:Function)、[`ImageContent`](/api-reference/interactions-api/#Resource:ImageContent)、[`TextContent`](/api-reference/interactions-api/#Resource:TextContent)、[`VideoContent`](/api-reference/interactions-api/#Resource:VideoContent)。





                ??? note "**string**"

                    直接的字串值。



              **type**: required `object`

              Value: `function_result`

              **name**: `string`

              **is_error**: `boolean`





        ??? note "**GoogleMapsCallDelta**"

              **type**: required `object`

              Value: `google_maps_call`



            ??? note "**arguments**: `GoogleMapsCallArguments` 要傳遞給 Google 地圖工具的引數。"

                **queries**: `string array`

                要執行的查詢。



              **signature**: `string`

              供後端驗證用的簽章雜湊。





        ??? note "**GoogleMapsResultDelta**"

              **type**: required `object`

              Value: `google_maps_result`



            ??? note "**result**: `GoogleMapsResult array` Google 地圖的結果。"

                ??? note "**places**: `Places array` 找到的地點。"

                      **place_id**: `string`

                      地點的 ID，格式為 `places/{place_id}`。

                      **name**: `string`

                      地點的標題。

                      **url**: `string`

                      地點的 URI 參照。



                    ??? note "**review_snippets**: `ReviewSnippet array` 評論摘要，用來生成關於 Google 地圖中特定地點特色的回答。"

                        **title**: `string`

                        評論的標題。

                        **url**: `string`

                        對應至 Google 地圖上使用者評論的連結。

                        **review_id**: `string`

                        評論摘要的 ID。



                  **widget_context_token**: `string`

                  Google 地圖小工具上下文 token 的資源名稱。



              **signature**: `string`

              供後端驗證用的簽章雜湊。





        ??? note "**GoogleSearchCallDelta**"

            ??? note "**arguments**: required `GoogleSearchCallArguments`"

                **queries**: `string array`

                後續網路搜尋所用的網路搜尋查詢。



              **type**: required `object`

              Value: `google_search_call`

              **signature**: `string`

              供後端驗證用的簽章雜湊。





        ??? note "**GoogleSearchResultDelta**"

            ??? note "**result**: required `GoogleSearchResult array`"

                **search_suggestions**: `string`

                可嵌入網頁或應用程式 webview 的網路內容摘要。



              **type**: required `object`

              Value: `google_search_result`

              **is_error**: `boolean`

              **signature**: `string`

              供後端驗證用的簽章雜湊。





        ??? note "**ImageAnnotationDelta**"


              **type**: required `object`
              Value: `image_annotation_delta`


            ??? note "**annotations**: `ImageAnnotation array` 模型產生圖片內容的引用資訊。"


                  **可能的類型**： 


                ??? note "**ImageMetadata**"


                      說明模型如何使用輸入圖片的中繼資料。

                      **type**: required `object`
                      Value: `image_metadata`


                    ??? note "**reference_type**: `string enum` 模型使用此圖片的方式。"


                          可能的值：

                          - `base_image`：要編輯的圖片；遮罩會套用至此圖片。每一輪至多一張。若未標記任何圖片，模型會自行選取要編輯的圖片。
                          - `mask`：套用於基礎圖片的遮罩。白色像素標示要編輯的區域。每次遮罩編輯恰好一張；必須與基礎圖片大小相同。


                ??? note "**ImageUrlCitation**"


                      URL 引用註釋。

                      **type**: required `object`
                      Value: `url_citation`

                      **url**: `string`

                      URL。

                      **title**: `string`

                      URL 的標題。

                      **image_url**: `string`

                      用於接地的來源圖片 URL。


        ??? note "**ImageDelta**"

              **type**: required `object`

              Value: `image`



            ??? note "**mime_type**: `string enum`"

                可能的值：

                - `image/png`：PNG 圖片格式
                - `image/jpeg`：JPEG 圖片格式
                - `image/webp`：WebP 圖片格式
                - `image/heic`：HEIC 圖片格式
                - `image/heif`：HEIF 圖片格式
                - `image/gif`：GIF 圖片格式
                - `image/bmp`：BMP 圖片格式
                - `image/tiff`：TIFF 圖片格式



              **data**: `string`

              **uri**: `string`



            ??? note "**resolution**: `MediaResolution` 媒體的解析度。"

                可能的值：

                - `low`：低解析度。
                - `medium`：中解析度。
                - `high`：高解析度。
                - `ultra_high`：超高解析度。





        ??? note "**McpServerToolCallDelta**"

            **name**: required `string`

            **server_name**: required `string`

            **arguments**: required `object`

            **type**: required `object`

            Value: `mcp_server_tool_call`





        ??? note "**McpServerToolResultDelta**"

            ??? note "**result**: required ([`AudioContent`](/api-reference/interactions-api/#Resource:AudioContent) or [`DocumentContent`](/api-reference/interactions-api/#Resource:DocumentContent) or [`Function`](/api-reference/interactions-api/#Resource:Function) or [`ImageContent`](/api-reference/interactions-api/#Resource:ImageContent) or [`TextContent`](/api-reference/interactions-api/#Resource:TextContent) or [`VideoContent`](/api-reference/interactions-api/#Resource:VideoContent)) `array` or `object` or `string`"

                  **可能的類型**： 



                ??? note "**([AudioContent](/api-reference/interactions-api/#Resource:AudioContent) or [DocumentContent](/api-reference/interactions-api/#Resource:DocumentContent) or [Function](/api-reference/interactions-api/#Resource:Function) or [ImageContent](/api-reference/interactions-api/#Resource:ImageContent) or [TextContent](/api-reference/interactions-api/#Resource:TextContent) or [VideoContent](/api-reference/interactions-api/#Resource:VideoContent)) array**"

                    清單中的每個項目為下列其中之一：[`AudioContent`](/api-reference/interactions-api/#Resource:AudioContent)、[`DocumentContent`](/api-reference/interactions-api/#Resource:DocumentContent)、[`Function`](/api-reference/interactions-api/#Resource:Function)、[`ImageContent`](/api-reference/interactions-api/#Resource:ImageContent)、[`TextContent`](/api-reference/interactions-api/#Resource:TextContent)、[`VideoContent`](/api-reference/interactions-api/#Resource:VideoContent)。





                ??? note "**string**"

                    直接的字串值。



              **type**: required `object`

              Value: `mcp_server_tool_result`

              **name**: `string`

              **server_name**: `string`





        ??? note "**ProcessingCallDelta**"

            伺服器發起之媒體處理步驟的串流增量。

            **type**: required `object`

            Value: `processing_call`

            **signature**: `string`

            供後端驗證用的簽章雜湊。





        ??? note "**ProcessingResultDelta**"

            伺服器發起之媒體處理步驟結果的串流增量。

            **type**: required `object`

            Value: `processing_result`

            **signature**: `string`

            供後端驗證用的簽章雜湊。





        ??? note "**TextAnnotationDelta**"

              **type**: required `object`

              Value: `text_annotation_delta`



            ??? note "**annotations**: `Annotation array` 模型生成內容的引用資訊。"

                  **可能的類型**： 



                ??? note "**FileCitation**"

                    檔案引用註記。

                    **type**: required `object`

                    Value: `file_citation`

                    **document_uri**: `string`

                    檔案的 URI。

                    **file_name**: `string`

                    檔案的名稱。

                    **source**: `string`

                    文字某一部分所歸因的來源。

                    **custom_metadata**: `object`

                    使用者提供的、關於所擷取上下文的中繼資料。

                    **page_number**: `integer`

                    所引用文件的頁碼（如適用）。

                    **media_id**: `string`

                    圖片引用時的媒體 ID（如適用）。

                    **start_index**: `integer`

                    回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

                    **end_index**: `integer`

                    歸因片段的終點（不含）。





                ??? note "**PlaceCitation**"

                      地點引用註記。

                      **type**: required `object`

                      Value: `place_citation`

                      **place_id**: `string`

                      地點的 ID，格式為 `places/{place_id}`。

                      **name**: `string`

                      地點的標題。

                      **url**: `string`

                      地點的 URI 參照。



                    ??? note "**review_snippets**: `ReviewSnippet array` 評論摘要，用來生成關於 Google 地圖中特定地點特色的回答。"

                        **title**: `string`

                        評論的標題。

                        **url**: `string`

                        對應至 Google 地圖上使用者評論的連結。

                        **review_id**: `string`

                        評論摘要的 ID。



                      **start_index**: `integer`

                      回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

                      **end_index**: `integer`

                      歸因片段的終點（不含）。





                ??? note "**SpeechAnnotation**"

                    文字內容的語音註記。

                    **type**: required `object`

                    Value: `speech_metadata`

                    **speaker**: `string`

                    要與此回合相關聯的說話者。

                    **style**: `string`

                    語音合成的風格指令。

                    **start_index**: `integer`

                    回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

                    **end_index**: `integer`

                    歸因片段的終點（不含）。





                ??? note "**UrlCitation**"

                    URL 引用註記。

                    **type**: required `object`

                    Value: `url_citation`

                    **url**: `string`

                    URL。

                    **title**: `string`

                    URL 的標題。

                    **image_url**: `string`

                    用於接地的來源圖片 URL。

                    **start_index**: `integer`

                    回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

                    **end_index**: `integer`

                    歸因片段的終點（不含）。





                ??? note "**WordInfo**"

                    轉錄輸出使用的字詞層級 ASR 註記，包含字詞文字、選用的時間資訊，以及選用的說話者歸屬。

                    **type**: required `object`

                    Value: `word_info`

                    **text**: `string`

                    轉錄出的字詞。

                    **start_offset**: `string`

                    字詞相對於音訊起點的開始時間偏移。當 timestamp_granularities 包含 "word" 時提供。

                    **end_offset**: `string`

                    字詞相對於音訊起點的結束時間偏移。當 timestamp_granularities 包含 "word" 時提供。

                    **speaker**: `string`

                    選用。此字詞的說話者標籤（例如 "spk_1"、"spk_2"）。當 TranscriptionConfig 中設定了 diarization_mode 時提供。

                    **language_code**: `string`

                    選用。代表此字詞或片段所偵測語言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 語言代碼（例如 "en"、"es"）。在 `verbatim` 轉錄模式下會自動填入。

                    **start_index**: `integer`

                    回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

                    **end_index**: `integer`

                    歸因片段的終點（不含）。





        ??? note "**TextDelta**"

            **text**: required `string`

            **type**: required `object`

            Value: `text`





        ??? note "**ThoughtSignatureDelta**"

            **type**: required `object`

            Value: `thought_signature`

            **signature**: `string`

            用來與後端來源對應、使其成為生成一部分的簽章。





        ??? note "**ThoughtSummaryDelta**"

            **type**: required `object`

            Value: `thought_summary`

            **content**: [`Content`](/api-reference/interactions-api/#Resource:Content)

            要加入思考的新摘要項目。





        ??? note "**ToolSearchCallDelta**"


              **type**: required `object`

              Value: `tool_search_call`


            ??? note "**arguments**: `ToolSearchCallStepArguments`"


                **function_names**: `string array`

                要明確載入的函式名稱清單。


              **signature**: `string`

              供後端驗證用的簽章雜湊。


        ??? note "**ToolSearchResultDelta**"


              **type**: required `object`

              Value: `tool_search_result`

              **result**: [`Function`](/api-reference/interactions-api/#Resource:Function) `array`

              **signature**: `string`

              供後端驗證用的簽章雜湊。

        ??? note "**UrlContextCallDelta**"

            ??? note "**arguments**: required `UrlContextCallArguments`"

                **urls**: `string array`

                要擷取的 URL。



              **type**: required `object`

              Value: `url_context_call`

              **signature**: `string`

              供後端驗證用的簽章雜湊。





        ??? note "**UrlContextResultDelta**"

            ??? note "**result**: required `UrlContextResult array`"

                  **url**: `string`

                  已擷取的 URL。



                ??? note "**status**: `string enum` URL 擷取的狀態。"

                    可能的值：

                    - `success`：URL 擷取成功。
                    - `error`：URL 擷取因錯誤而失敗。
                    - `paywall`：URL 擷取失敗，因為內容位於付費牆之後。
                    - `unsafe`：URL 擷取失敗，因為內容不安全。



              **type**: required `object`

              Value: `url_context_result`

              **is_error**: `boolean`

              **signature**: `string`

              供後端驗證用的簽章雜湊。





        ??? note "**VideoDelta**"

              **type**: required `object`

              Value: `video`



            ??? note "**mime_type**: `string enum`"

                可能的值：

                - `video/mp4`：MP4 影片格式
                - `video/mpeg`：MPEG 影片格式
                - `video/mpg`：MPG 影片格式
                - `video/mov`：MOV 影片格式
                - `video/avi`：AVI 影片格式
                - `video/x-flv`：FLV 影片格式
                - `video/webm`：WebM 影片格式
                - `video/wmv`：WMV 影片格式
                - `video/3gpp`：3GPP 影片格式
                - `video/jpeg2000`：JPEG 2000 影片格式



              **data**: `string`

              **uri**: `string`



            ??? note "**resolution**: `MediaResolution` 媒體的解析度。"

                可能的值：

                - `low`：低解析度。
                - `medium`：中解析度。
                - `high`：高解析度。
                - `ultra_high`：超高解析度。





    ---


      **event_type**: required `object`

      Value: `step.delta`



    ---


      **event_id**: `string`

      從此事件取得、用來恢復互動串流的 event_id token。



    ---




    ??? note "**metadata**: `StepDeltaMetadata`"

        ??? note "**total_usage**: `Usage` 互動請求的 token 用量統計。"

              **total_input_tokens**: `integer`

              提示詞（上下文）中的 token 數量。

              **initial_input_tokens**: `integer`

              此互動第一個回合所使用的輸入 token 數量。



            ??? note "**input_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸入 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_cached_tokens**: `integer`

              提示詞中已快取部分（快取內容）的 token 數量。



            ??? note "**cached_tokens_by_modality**: `ModalityTokens array` 依模態細分的快取 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_output_tokens**: `integer`

              所有生成回應的 token 總數。



            ??? note "**output_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸出 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_tool_use_tokens**: `integer`

              工具使用提示詞中的 token 數量。



            ??? note "**tool_use_tokens_by_modality**: `ModalityTokens array` 依模態細分的工具使用 token 用量。"

                ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                    可能的值：

                    - `text`：表示模型應回傳文字。
                    - `image`：表示模型應回傳圖片。
                    - `audio`：表示模型應回傳音訊。
                    - `video`：表示模型應回傳影片。
                    - `document`：表示模型應回傳文件。



                  **tokens**: `integer`

                  該模態的 token 數量。



              **total_thought_tokens**: `integer`

              思考模型所產生的思考 token 數量。

              **total_tokens**: `integer`

              互動請求的 token 總數（提示詞 + 回應 + 其他內部 token）。



            ??? note "**grounding_tool_count**: `GroundingToolCount array` 接地工具計數。"

                ??? note "**type**: `string enum` 與此計數相關聯的接地工具類型。"

                    可能的值：

                    - `google_search`：使用 Google 網頁搜尋與圖片搜尋接地，以及 Web Grounding for Enterprise。
                    - `google_maps`：使用 Google 地圖接地。



                  **count**: `integer`

                  接地工具的計數數量。








      **範例**

      **Step Delta**

      **Example**

      **Step Delta**

      ```json
      {
        "delta": {
          "type": "text",
          "text": "Hello"
        },
        "event_type": "step.delta",
        "index": 0
      }
      ```



??? note "**StepStart**"

      **index**: required `integer`

      步驟索引（從 0 開始）。



    ---


      **step**: required [`Step`](/api-reference/interactions-api/#Resource:Step)



    ---


      **event_type**: required `object`

      Value: `step.start`



    ---


      **event_id**: `string`

      從此事件取得、用來恢復互動串流的 event_id token。






      **範例**

      **Step Start**

      **Example**

      **Step Start**

      ```json
      {
        "event_type": "step.start",
        "index": 0,
        "step": {
          "type": "model_output"
        }
      }
      ```



??? note "**StepStop**"

      **index**: required `integer`

      已停止步驟的索引（從 0 開始）。



    ---


      **event_type**: required `object`

      Value: `step.stop`



    ---




    ??? note "**usage**: `Usage` 從工作階段開始累計的模型用量統計。"

          **total_input_tokens**: `integer`

          提示詞（上下文）中的 token 數量。

          **initial_input_tokens**: `integer`

          此互動第一個回合所使用的輸入 token 數量。



        ??? note "**input_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸入 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_cached_tokens**: `integer`

          提示詞中已快取部分（快取內容）的 token 數量。



        ??? note "**cached_tokens_by_modality**: `ModalityTokens array` 依模態細分的快取 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_output_tokens**: `integer`

          所有生成回應的 token 總數。



        ??? note "**output_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸出 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_tool_use_tokens**: `integer`

          工具使用提示詞中的 token 數量。



        ??? note "**tool_use_tokens_by_modality**: `ModalityTokens array` 依模態細分的工具使用 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_thought_tokens**: `integer`

          思考模型所產生的思考 token 數量。

          **total_tokens**: `integer`

          互動請求的 token 總數（提示詞 + 回應 + 其他內部 token）。



        ??? note "**grounding_tool_count**: `GroundingToolCount array` 接地工具計數。"

            ??? note "**type**: `string enum` 與此計數相關聯的接地工具類型。"

                可能的值：

                - `google_search`：使用 Google 網頁搜尋與圖片搜尋接地，以及 Web Grounding for Enterprise。
                - `google_maps`：使用 Google 地圖接地。



              **count**: `integer`

              接地工具的計數數量。





    ---




    ??? note "**step_usage**: `Usage` 此特定步驟的模型用量統計。"

          **total_input_tokens**: `integer`

          提示詞（上下文）中的 token 數量。

          **initial_input_tokens**: `integer`

          此互動第一個回合所使用的輸入 token 數量。



        ??? note "**input_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸入 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_cached_tokens**: `integer`

          提示詞中已快取部分（快取內容）的 token 數量。



        ??? note "**cached_tokens_by_modality**: `ModalityTokens array` 依模態細分的快取 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_output_tokens**: `integer`

          所有生成回應的 token 總數。



        ??? note "**output_tokens_by_modality**: `ModalityTokens array` 依模態細分的輸出 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_tool_use_tokens**: `integer`

          工具使用提示詞中的 token 數量。



        ??? note "**tool_use_tokens_by_modality**: `ModalityTokens array` 依模態細分的工具使用 token 用量。"

            ??? note "**modality**: `ResponseModality` 與 token 數量相關聯的模態。"

                可能的值：

                - `text`：表示模型應回傳文字。
                - `image`：表示模型應回傳圖片。
                - `audio`：表示模型應回傳音訊。
                - `video`：表示模型應回傳影片。
                - `document`：表示模型應回傳文件。



              **tokens**: `integer`

              該模態的 token 數量。



          **total_thought_tokens**: `integer`

          思考模型所產生的思考 token 數量。

          **total_tokens**: `integer`

          互動請求的 token 總數（提示詞 + 回應 + 其他內部 token）。



        ??? note "**grounding_tool_count**: `GroundingToolCount array` 接地工具計數。"

            ??? note "**type**: `string enum` 與此計數相關聯的接地工具類型。"

                可能的值：

                - `google_search`：使用 Google 網頁搜尋與圖片搜尋接地，以及 Web Grounding for Enterprise。
                - `google_maps`：使用 Google 地圖接地。



              **count**: `integer`

              接地工具的計數數量。





    ---


      **event_id**: `string`

      從此事件取得、用來恢復互動串流的 event_id token。






      **範例**

      **Step Stop**

      **Example**

      **Step Stop**

      ```json
      {
        "event_type": "step.stop",
        "index": 0
      }
      ```



### ResponseFormat {#Resource:ResponseFormat}

**多型類型**：


??? note "**AudioResponseFormat**"

      音訊輸出格式的設定。




      **type**: required `object`

      Value: `audio`



    ---




    ??? note "**mime_type**: `string enum` 音訊輸出的 MIME 類型。"

        可能的值：

        - `audio/mp3`：MP3 音訊格式。
        - `audio/ogg_opus`：OGG Opus 音訊格式。
        - `audio/l16`：原始 PCM（L16）音訊格式。
        - `audio/wav`：WAV 音訊格式。
        - `audio/alaw`：A-law 音訊格式。
        - `audio/mulaw`：Mu-law 音訊格式。





    ---




    ??? note "**delivery**: `string enum` 音訊輸出的傳遞模式。"

        可能的值：

        - `inline`：音訊資料以行內方式在回應中回傳。
        - `uri`：音訊資料以 URI 形式回傳。





    ---


      **sample_rate**: `integer`

      取樣率，單位為 Hz。



    ---


      **bit_rate**: `integer`

      位元率，單位為每秒位元數（bps）。僅適用於壓縮格式（MP3、Opus）。






      **範例**

      **Audio Output**

      **Example**

      **Audio Output**

      ```json
      {
        "type": "audio",
        "sample_rate": 24000
      }
      ```



??? note "**ImageResponseFormat**"

      圖片輸出格式的設定。




      **type**: required `object`

      Value: `image`



    ---




    ??? note "**mime_type**: `string enum` 圖片輸出的 MIME 類型。"

        可能的值：

        - `image/jpeg`：JPEG 圖片格式。
        - `image/png`：PNG 圖片格式。





    ---




    ??? note "**delivery**: `string enum` 圖片輸出的傳遞模式。"

        可能的值：

        - `inline`：圖片資料以行內方式在回應中回傳。
        - `uri`：圖片資料以 URI 形式回傳。





    ---




    ??? note "**aspect_ratio**: `string enum` 圖片輸出的長寬比。"

        可能的值：

        - `1:1`：1:1 長寬比。
        - `2:3`：2:3 長寬比。
        - `3:2`：3:2 長寬比。
        - `3:4`：3:4 長寬比。
        - `4:3`：4:3 長寬比。
        - `4:5`：4:5 長寬比。
        - `5:4`：5:4 長寬比。
        - `9:16`：9:16 長寬比。
        - `16:9`：16:9 長寬比。
        - `21:9`：21:9 長寬比。
        - `1:8`：1:8 長寬比。
        - `8:1`：8:1 長寬比。
        - `1:4`：1:4 長寬比。
        - `4:1`：4:1 長寬比。





    ---




    ??? note "**image_size**: `string enum` 圖片輸出的大小。"

        可能的值：

        - `512`：512px 圖片大小。
        - `1K`：1K 圖片大小。
        - `2K`：2K 圖片大小。
        - `4K`：4K 圖片大小。
        - `8K`：8K 圖片大小。


    ---


    ??? note "**background**: `string enum` 圖片輸出的背景透明度模式。"


        可能的值：

        - `auto`：模型會根據提示詞自動決定背景為透明或不透明。支援輸出 MIME 類型為 `image/png`、`image/jpeg` 或未設定時（未設定時，透明圖片以 `image/png` 傳回，不透明圖片以 `image/jpeg` 傳回）。
        - `transparent`：產生具有透明背景的圖片。支援輸出 MIME 類型為 `image/png` 或未設定時（未設定時傳回 `image/png`）；輸出 MIME 類型為 `image/jpeg` 時會以 `INVALID_ARGUMENT` 失敗。
        - `opaque`：產生具有不透明背景的圖片。








      **範例**

      **Image Output**

      **Example**

      **Image Output**

      ```json
      {
        "type": "image",
        "aspect_ratio": "16:9",
        "image_size": "1K",
        "mime_type": "image/jpeg"
      }
      ```



??? note "**TextResponseFormat**"

      文字輸出格式的設定。




      **type**: required `object`

      Value: `text`



    ---




    ??? note "**mime_type**: `string enum` 文字輸出的 MIME 類型。"

        可能的值：

        - `application/json`：JSON 輸出格式。
        - `text/plain`：純文字輸出格式。





    ---


      **schema**: `object`

      輸出應符合的 JSON 架構。僅在 mime_type 為 application/json 時適用。支援 JSON Schema 的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 與 `maxContains` 會被忽略且不強制執行；請在你的應用程式中驗證這些項目。`minItems` 與 `maxItems` 會強制執行。過於複雜而無法強制執行的架構（例如巢狀陣列上過大的 `maxItems`）會回傳 400 INVALID_ARGUMENT 錯誤。






      **範例**

      **Text Output (JSON Schema)**

      **Example**

      **Text Output (JSON Schema)**

      ```json
      {
        "type": "text",
        "mime_type": "application/json",
        "schema": {
          "type": "object",
          "properties": {
            "ingredients": {
              "type": "array",
              "items": {
                "type": "string"
              }
            },
            "recipe_name": {
              "type": "string"
            }
          },
          "required": [
            "ingredients",
            "recipe_name"
          ]
        }
      }
      ```



??? note "**VideoResponseFormat**"

      影片輸出格式的設定。




      **type**: required `object`

      Value: `video`



    ---




    ??? note "**delivery**: `string enum` 影片輸出的傳遞模式。"

        可能的值：

        - `inline`：影片資料以行內方式在回應中回傳。
        - `uri`：影片資料以 URI 形式回傳。





    ---




    ??? note "**aspect_ratio**: `string enum` 影片輸出的長寬比。"

        可能的值：

        - `16:9`：16:9 長寬比。
        - `9:16`：9:16 長寬比。





    ---


      **duration**: `string`

      影片輸出的時長。



    ---




    ??? note "**resolution**: `string enum` 影片輸出的解析度。預設為 720p。"

        可能的值：

        - `360p`：360p 解析度。
        - `720p`：720p 解析度。
        - `1080p`：1080p 解析度。
        - `4k`：4K 解析度。








      **範例**

      **Video Output**

      **Example**

      **Video Output**

      ```json
      {
        "type": "video",
        "aspect_ratio": "16:9",
        "delivery": "inline"
      }
      ```



### Step {#Resource:Step}

互動中的一個步驟。

**多型類型**：


??? note "**CodeExecutionCallStep**"

      程式碼執行呼叫步驟。






    ??? note "**arguments**: required `CodeExecutionCallStepArguments` 要傳遞給程式碼執行的引數。"

        ??? note "**language**: `string enum` `code` 的程式語言。"

            可能的值：

            - `python`：Python >= 3.10，可使用 numpy 與 simpy。
            - `bash`：Bash。僅適用於 Gemini 3.0 以上模型。



          **code**: `string`

          要執行的程式碼。





    ---


      **id**: required `string`

      此特定工具呼叫的專屬 ID。



    ---


      **type**: required `object`

      Value: `code_execution_call`



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **CodeExecutionCallStep**

      **Example**

      **CodeExecutionCallStep**

      ```json
      {
        "type": "code_execution_call",
        "arguments": {
          "code": "print(sum(range(1, 11)))"
        },
        "id": "code_call_71021"
      }
      ```



??? note "**CodeExecutionResultStep**"

      程式碼執行結果步驟。






    ??? note "**result**: required [`Content`](/api-reference/interactions-api/#Resource:Content) `array` or `string` 程式碼執行的輸出。"

          **可能的類型**： 



        ??? note "**[Content](/api-reference/interactions-api/#Resource:Content) array**"

            清單的內容。





        ??? note "**string**"

            直接的字串值。





    ---


      **call_id**: required `string`

      用來與函式呼叫區塊中的 ID 對應的 ID。



    ---


      **type**: required `object`

      Value: `code_execution_result`



    ---


      **is_error**: `boolean`

      程式碼執行是否發生錯誤。



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **CodeExecutionResultStep**

      **Example**

      **CodeExecutionResultStep**

      ```json
      {
        "type": "code_execution_result",
        "call_id": "code_call_71021",
        "result": "55\n"
      }
      ```



??? note "**FileSearchCallStep**"

      File Search 呼叫步驟。




      **id**: required `string`

      此特定工具呼叫的專屬 ID。



    ---


      **type**: required `object`

      Value: `file_search_call`



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **FileSearchCallStep**

      **Example**

      **FileSearchCallStep**

      ```json
      {
        "type": "file_search_call",
        "id": "file_call_88192"
      }
      ```



??? note "**FileSearchResultStep**"

      File Search 結果步驟。




      **call_id**: required `string`

      用來與函式呼叫區塊中的 ID 對應的 ID。



    ---


      **type**: required `object`

      Value: `file_search_result`



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **FileSearchResultStep**

      **Example**

      **FileSearchResultStep**

      ```json
      {
        "type": "file_search_result",
        "call_id": "file_call_88192"
      }
      ```



??? note "**FunctionCallStep**"

      函式工具呼叫步驟。




      **name**: required `string`

      要呼叫的工具名稱。



    ---


      **arguments**: required `object`

      要傳遞給函式的引數。



    ---


      **id**: required `string`

      此特定工具呼叫的專屬 ID。



    ---


      **type**: required `object`

      Value: `function_call`






      **範例**

      **FunctionCallStep**

      **Example**

      **FunctionCallStep**

      ```json
      {
        "name": "get_weather",
        "type": "function_call",
        "arguments": {
          "location": "Boston, MA"
        },
        "id": "call_98231"
      }
      ```



??? note "**FunctionResultStep**"

      函式工具呼叫的結果。






    ??? note "**result**: required ([`AudioContent`](/api-reference/interactions-api/#Resource:AudioContent) or [`DocumentContent`](/api-reference/interactions-api/#Resource:DocumentContent) or [`Function`](/api-reference/interactions-api/#Resource:Function) or [`ImageContent`](/api-reference/interactions-api/#Resource:ImageContent) or [`TextContent`](/api-reference/interactions-api/#Resource:TextContent) or [`VideoContent`](/api-reference/interactions-api/#Resource:VideoContent)) `array` or `object` or `string` 工具呼叫的結果。"

          **可能的類型**： 



        ??? note "**([AudioContent](/api-reference/interactions-api/#Resource:AudioContent) or [DocumentContent](/api-reference/interactions-api/#Resource:DocumentContent) or [Function](/api-reference/interactions-api/#Resource:Function) or [ImageContent](/api-reference/interactions-api/#Resource:ImageContent) or [TextContent](/api-reference/interactions-api/#Resource:TextContent) or [VideoContent](/api-reference/interactions-api/#Resource:VideoContent)) array**"

            清單中的每個項目為下列其中之一：[`AudioContent`](/api-reference/interactions-api/#Resource:AudioContent)、[`DocumentContent`](/api-reference/interactions-api/#Resource:DocumentContent)、[`Function`](/api-reference/interactions-api/#Resource:Function)、[`ImageContent`](/api-reference/interactions-api/#Resource:ImageContent)、[`TextContent`](/api-reference/interactions-api/#Resource:TextContent)、[`VideoContent`](/api-reference/interactions-api/#Resource:VideoContent)。





        ??? note "**string**"

            直接的字串值。





    ---


      **call_id**: required `string`

      用來與函式呼叫區塊中的 ID 對應的 ID。



    ---


      **type**: required `object`

      Value: `function_result`



    ---


      **name**: `string`

      被呼叫的工具名稱。



    ---


      **is_error**: `boolean`

      工具呼叫是否發生錯誤。






      **範例**

      **FunctionResultStep**

      **Example**

      **FunctionResultStep**

      ```json
      {
        "name": "get_weather",
        "type": "function_result",
        "call_id": "call_98231",
        "result": [
          {
            "type": "text",
            "text": "{\"weather\":\"sunny\"}"
          }
        ]
      }
      ```



??? note "**GoogleMapsCallStep**"

      Google 地圖呼叫步驟。




      **id**: required `string`

      此特定工具呼叫的專屬 ID。



    ---


      **type**: required `object`

      Value: `google_maps_call`



    ---




    ??? note "**arguments**: `GoogleMapsCallStepArguments` 要傳遞給 Google 地圖工具的引數。"

        **queries**: `string array`

        要執行的查詢。





    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **GoogleMapsCallStep**

      **Example**

      **GoogleMapsCallStep**

      ```json
      {
        "type": "google_maps_call",
        "arguments": {
          "latitude": 37.7749,
          "longitude": -122.4194
        },
        "id": "maps_call_39201"
      }
      ```



??? note "**GoogleMapsResultStep**"

      Google 地圖結果步驟。






    ??? note "**result**: required `GoogleMapsResultItem array`"

        ??? note "**places**: `GoogleMapsResultPlaces array`"

              **place_id**: `string`

              **name**: `string`

              **url**: `string`



            ??? note "**review_snippets**: `ReviewSnippet array`"

                **title**: `string`

                評論的標題。

                **url**: `string`

                對應至 Google 地圖上使用者評論的連結。

                **review_id**: `string`

                評論摘要的 ID。



          **widget_context_token**: `string`





    ---


      **call_id**: required `string`

      用來與函式呼叫區塊中的 ID 對應的 ID。



    ---


      **type**: required `object`

      Value: `google_maps_result`



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **GoogleMapsResultStep**

      **Example**

      **GoogleMapsResultStep**

      ```json
      {
        "type": "google_maps_result",
        "call_id": "maps_call_39201",
        "result": [
          {
            "name": "Golden Gate Park",
            "place_id": "ChIJIQBpAG2ahYAR9R7bNdTLg8M",
            "rating": 4.8
          }
        ]
      }
      ```



??? note "**GoogleSearchCallStep**"

      Google 搜尋呼叫步驟。






    ??? note "**arguments**: required `GoogleSearchCallStepArguments` 要傳遞給 Google 搜尋的引數。"

        **queries**: `string array`

        後續網路搜尋所用的網路搜尋查詢。





    ---


      **id**: required `string`

      此特定工具呼叫的專屬 ID。



    ---


      **type**: required `object`

      Value: `google_search_call`



    ---




    ??? note "**search_type**: `string enum` 已啟用的搜尋接地類型。"

        可能的值：

        - `web_search`：設定此欄位可啟用網路搜尋。僅回傳文字結果。
        - `image_search`：設定此欄位可啟用圖片搜尋。會回傳圖片位元組。





    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **GoogleSearchCallStep**

      **Example**

      **GoogleSearchCallStep**

      ```json
      {
        "type": "google_search_call",
        "arguments": {
          "query": "Who won the men's 100m in Paris 2024?"
        },
        "id": "search_call_19201"
      }
      ```



??? note "**GoogleSearchResultStep**"

      Google 搜尋結果步驟。






    ??? note "**result**: required `GoogleSearchResultItem array` Google 搜尋的結果。"

        **search_suggestions**: `string`

        可嵌入網頁或應用程式 webview 的網路內容摘要。





    ---


      **call_id**: required `string`

      用來與函式呼叫區塊中的 ID 對應的 ID。



    ---


      **type**: required `object`

      Value: `google_search_result`



    ---


      **is_error**: `boolean`

      Google 搜尋是否發生錯誤。



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **GoogleSearchResultStep**

      **Example**

      **GoogleSearchResultStep**

      ```json
      {
        "type": "google_search_result",
        "call_id": "search_call_19201",
        "result": [
          {
            "title": "Paris 2024 Olympics: Noah Lyles wins men's 100m gold",
            "url": "https://olympics.com/en/news/paris-2024-noah-lyles-wins-mens-100m-gold",
            "snippet": "American Noah Lyles won the Olympic men's 100m gold medal in a photo finish."
          }
        ]
      }
      ```



??? note "**McpServerToolCallStep**"

      MCPServer 工具呼叫步驟。




      **name**: required `string`

      被呼叫的工具名稱。



    ---


      **server_name**: required `string`

      所使用的 MCP 伺服器名稱。



    ---


      **arguments**: required `object`

      函式引數的 JSON 物件。



    ---


      **id**: required `string`

      此特定工具呼叫的專屬 ID。



    ---


      **type**: required `object`

      Value: `mcp_server_tool_call`






      **範例**

      **McpServerToolCallStep**

      **Example**

      **McpServerToolCallStep**

      ```json
      {
        "name": "calculate_tax",
        "type": "mcp_server_tool_call",
        "arguments": {
          "income": 120000,
          "state": "CA"
        },
        "id": "mcp_call_29012",
        "server_name": "financial_mcp_server"
      }
      ```



??? note "**McpServerToolResultStep**"

      MCPServer 工具結果步驟。






    ??? note "**result**: required ([`AudioContent`](/api-reference/interactions-api/#Resource:AudioContent) or [`DocumentContent`](/api-reference/interactions-api/#Resource:DocumentContent) or [`Function`](/api-reference/interactions-api/#Resource:Function) or [`ImageContent`](/api-reference/interactions-api/#Resource:ImageContent) or [`TextContent`](/api-reference/interactions-api/#Resource:TextContent) or [`VideoContent`](/api-reference/interactions-api/#Resource:VideoContent)) `array` or `object` or `string` MCP 伺服器呼叫的輸出。可以是簡單文字或豐富內容。"

          **可能的類型**： 



        ??? note "**([AudioContent](/api-reference/interactions-api/#Resource:AudioContent) or [DocumentContent](/api-reference/interactions-api/#Resource:DocumentContent) or [Function](/api-reference/interactions-api/#Resource:Function) or [ImageContent](/api-reference/interactions-api/#Resource:ImageContent) or [TextContent](/api-reference/interactions-api/#Resource:TextContent) or [VideoContent](/api-reference/interactions-api/#Resource:VideoContent)) array**"

            清單中的每個項目為下列其中之一：[`AudioContent`](/api-reference/interactions-api/#Resource:AudioContent)、[`DocumentContent`](/api-reference/interactions-api/#Resource:DocumentContent)、[`Function`](/api-reference/interactions-api/#Resource:Function)、[`ImageContent`](/api-reference/interactions-api/#Resource:ImageContent)、[`TextContent`](/api-reference/interactions-api/#Resource:TextContent)、[`VideoContent`](/api-reference/interactions-api/#Resource:VideoContent)。





        ??? note "**string**"

            直接的字串值。





    ---


      **call_id**: required `string`

      用來與函式呼叫區塊中的 ID 對應的 ID。



    ---


      **type**: required `object`

      Value: `mcp_server_tool_result`



    ---


      **name**: `string`

      此特定工具呼叫所呼叫的工具名稱。



    ---


      **server_name**: `string`

      所使用的 MCP 伺服器名稱。






      **範例**

      **McpServerToolResultStep**

      **Example**

      **McpServerToolResultStep**

      ```json
      {
        "name": "calculate_tax",
        "type": "mcp_server_tool_result",
        "call_id": "mcp_call_29012",
        "result": {
          "tax_due": 32400
        },
        "server_name": "financial_mcp_server"
      }
      ```



??? note "**ModelOutputStep**"

      模型生成的輸出。




      **type**: required `object`

      Value: `model_output`



    ---


      **content**: [`Content`](/api-reference/interactions-api/#Resource:Content) `array`






      **範例**

      **ModelOutputStep**

      **Example**

      **ModelOutputStep**

      ```json
      {
        "type": "model_output",
        "content": [
          {
            "type": "text",
            "text": "The capital of France is Paris."
          }
        ]
      }
      ```



??? note "**ProcessingCallStep**"

      伺服器發起的媒體分析處理步驟（例如影片
      理解）。


      **id**: required `string`

      此特定工具呼叫的專屬 ID。



    ---


      **type**: required `object`

      Value: `processing_call`



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。



??? note "**ProcessingResultStep**"

      伺服器發起之媒體處理步驟的結果。


      **call_id**: required `string`

      用來與函式呼叫區塊中的 ID 對應的 ID。



    ---


      **type**: required `object`

      Value: `processing_result`



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。



??? note "**SystemInputStep**"


      代表對話中開發人員指令的步驟。



      **type**: required `object`

      Value: `system_input`


    ---


      **content**: [`Content`](/api-reference/interactions-api/#Resource:Content) `array`

      系統輸入步驟的內容。


    ---


      **added_tools**: [`Tool`](/api-reference/interactions-api/#Resource:Tool) `array`

      選用。在對話的這個時間點動態新增的工具。


    ---


      **removed_tools**: [`Tool`](/api-reference/interactions-api/#Resource:Tool) `array`

      選用。在對話的這個時間點動態移除的工具。

      **範例**

      **SystemInputStep**

      **Example**

      **SystemInputStep**

      ```json
      {
        "type": "system_input",
        "content": [
          {
            "type": "text",
            "text": "Respond in French."
          }
        ]
      }
      ```


??? note "**ThoughtStep**"

      思考步驟。




      **type**: required `object`

      Value: `thought`



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。



    ---


      **summary**: [`Content`](/api-reference/interactions-api/#Resource:Content) `array`

      思考的摘要。






      **範例**

      **ThoughtStep**

      **Example**

      **ThoughtStep**

      ```json
      {
        "type": "thought",
        "signature": "thought_sig_abcd1234",
        "summary": [
          {
            "type": "text",
            "text": "The model is searching Google for the capital of France."
          }
        ]
      }
      ```



??? note "**ToolSearchCallStep**"


      工具擷取呼叫步驟。


    ??? note "**arguments**: required `ToolSearchCallStepArguments` 工具擷取的引數。"


          **function_names**: `string array`

          要明確載入的函式名稱清單。


    ---


      **id**: required `string`

      此特定工具呼叫的專屬 ID。


    ---


      **type**: required `object`

      Value: `tool_search_call`


    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。


??? note "**ToolSearchResultStep**"


      工具擷取結果步驟。


      **call_id**: required `string`

      用來與函式呼叫區塊中的 ID 對應的 ID。


    ---


      **type**: required `object`

      Value: `tool_search_result`


    ---


    **result**: [`Function`](/api-reference/interactions-api/#Resource:Function) `array`

    擷取到的函式定義。


    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。

??? note "**UrlContextCallStep**"

      URL 上下文呼叫步驟。






    ??? note "**arguments**: required `UrlContextCallArguments` 要傳遞給 URL 上下文的引數。"

        **urls**: `string array`

        要擷取的 URL。





    ---


      **id**: required `string`

      此特定工具呼叫的專屬 ID。



    ---


      **type**: required `object`

      Value: `url_context_call`



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **UrlContextCallStep**

      **Example**

      **UrlContextCallStep**

      ```json
      {
        "type": "url_context_call",
        "arguments": {
          "urls": [
            "https://www.example.com"
          ]
        },
        "id": "url_call_10219"
      }
      ```



??? note "**UrlContextResultStep**"

      URL 上下文結果步驟。






    ??? note "**result**: required `UrlContextResult array` URL 上下文的結果。"

          **url**: `string`

          已擷取的 URL。



        ??? note "**status**: `string enum` URL 擷取的狀態。"

            可能的值：

            - `success`：URL 擷取成功。
            - `error`：URL 擷取因錯誤而失敗。
            - `paywall`：URL 擷取失敗，因為內容位於付費牆之後。
            - `unsafe`：URL 擷取失敗，因為內容不安全。





    ---


      **call_id**: required `string`

      用來與函式呼叫區塊中的 ID 對應的 ID。



    ---


      **type**: required `object`

      Value: `url_context_result`



    ---


      **is_error**: `boolean`

      URL 上下文是否發生錯誤。



    ---


      **signature**: `string`

      供後端驗證用的簽章雜湊。






      **範例**

      **UrlContextResultStep**

      **Example**

      **UrlContextResultStep**

      ```json
      {
        "type": "url_context_result",
        "call_id": "url_call_10219",
        "result": [
          {
            "title": "Example Domain",
            "url": "https://www.example.com",
            "snippet": "This domain is for use in illustrative examples in documents."
          }
        ]
      }
      ```



??? note "**UserInputStep**"

      使用者提供的輸入。




      **type**: required `object`

      Value: `user_input`



    ---


      **content**: [`Content`](/api-reference/interactions-api/#Resource:Content) `array`






      **範例**

      **UserInputStep**

      **Example**

      **UserInputStep**

      ```json
      {
        "type": "user_input",
        "content": [
          {
            "type": "text",
            "text": "What is the capital of France?"
          }
        ]
      }
      ```



### EnvironmentConfig {#Resource:EnvironmentConfig}

自訂環境的設定。


  
  **屬性**：

  
  **type**: required `object`

  Value: `remote`

  

---


  

??? note "**sources**: `Source array`"

    ??? note "**type**: `string enum`"

        可能的值：

        - `gcs`：Cloud Storage 值區。
        - `inline`：行內內容。
        - `repository`：一般存放庫。來源 URL 中的通訊協定前綴可識別提供者（例如 github://、gcs://）。



      **source**: `string`

      環境的來源。對 Cloud Storage 而言，這是 Cloud Storage 路徑；對 GitHub 而言，這是 GitHub 路徑。

      **target**: `string`

      來源應在環境中出現的位置。

      **content**: `string`

      當 `type` 為 `INLINE` 時的行內內容。

      **encoding**: `string`

      行內內容的選用編碼（例如 `base64`）。



  

---


  

??? note "**network**: [`EnvironmentNetworkEgressAllowlist`](/api-reference/interactions-api/#Resource:EnvironmentNetworkEgressAllowlist) or `string enum` 環境的網路設定。"

      **可能的類型**： 



    ??? note "**[EnvironmentNetworkEgressAllowlist](/api-reference/interactions-api/#Resource:EnvironmentNetworkEgressAllowlist)**"

          環境的網路輸出流量設定。



        ??? note "**allowlist**: `EgressRule array` or `string enum` 允許的網域及其設定清單。設為 `"disabled"` 可封鎖所有網路輸出流量。"

              **可能的類型**： 



            ??? note "**EgressRule array**"

                單一網域允許清單規則，可選擇性注入標頭。

                **domain**: required `string`

                允許發出對外請求的網域。支援萬用字元（例如 '*.googleapis.com'）。使用 '*' 可允許所有網域。

                **transform**: `object`

                要注入至符合此規則之請求的標頭。Key：標頭名稱（例如 "Authorization"）。Value：標頭值（例如 "Bearer your-token"）。

                **credential**: `string`

                選用。以 ID 參照伺服器代管的 Credential 資源。





            ??? note "**string enum**"

                可能的值：

                - `disabled`：封鎖所有網路輸出流量。





    ??? note "**string enum**"

        可能的值：

        - `disabled`：封鎖所有網路輸出流量。



  

---


  **environment_id**: `string`

  選用。互動的環境 ID。指定時，請求會更新既有環境，而不是建立新環境；建立時專用的欄位（`env` 和 `sources`）在恢復既有環境時無法更新。

  

---


  

??? note "**env**: `object` or `string` 要在沙箱環境中設定的環境變數。"

      **可能的類型**： 



    ??? note "**string**"

        直接的字串值。



  

---


  

??? note "**mode**: `string enum` 此環境的運算生命週期模式。"

    可能的值：

    - `on_demand`：此環境的運算生命週期模式。
    - `self_hosted`：此環境的運算生命週期模式。



  

---


  **custom_config**: `object`

  選用。任意的客戶自訂 JSON 設定，會直接傳遞給自託管環境的輪詢器。僅在 `mode` 為 `SELF_HOSTED` 時支援。

  

  

  
  **範例**

  

=== "行內來源"

  **Example**

=== "Inline Sources"

      ```json
      {
        "type": "remote",
        "sources": [
          {
            "type": "inline",
            "content": "You are a data analyst. Always include visualizations and export results as PDF.",
            "target": ".agents/AGENTS.md"
          },
          {
            "type": "inline",
            "content": "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html",
            "target": ".agents/skills/slide-maker/SKILL.md"
          }
        ]
      }
      ```

=== "外部來源"

      ```json
      {
        "type": "remote",
        "sources": [
          {
            "type": "repository",
            "source": "https://github.com/my-org/my-skills.git",
            "target": ".agents/skills"
          },
          {
            "type": "gcs",
            "source": "gs://my-bucket/my-folder",
            "target": "/workspace/data"
          }
        ]
      }
      ```

=== "網路允許清單"

      ```json
      {
        "type": "remote",
        "network": {
          "allowlist": [
            {
              "domain": "pypi.org"
            },
            {
              "domain": "*.github.com"
            }
          ]
        }
      }
      ```

=== "Proxy 憑證"

      ```json
      {
        "type": "remote",
        "network": {
          "allowlist": [
            {
              "domain": "api.github.com",
              "transform": {
                "Authorization": "Bearer YOUR_GITHUB_TOKEN"
              }
            }
          ]
        }
      }
      ```


  


### EnvironmentNetworkEgressAllowlist {#Resource:EnvironmentNetworkEgressAllowlist}

環境的網路輸出流量設定。


  
  **屬性**：

  
  

??? note "**allowlist**: `EgressRule array` or `string enum` 允許的網域及其設定清單。設為 `"disabled"` 可封鎖所有網路輸出流量。"

      **可能的類型**： 



    ??? note "**EgressRule array**"

        單一網域允許清單規則，可選擇性注入標頭。

        **domain**: required `string`

        允許發出對外請求的網域。支援萬用字元（例如 '*.googleapis.com'）。使用 '*' 可允許所有網域。

        **transform**: `object`

        要注入至符合此規則之請求的標頭。Key：標頭名稱（例如 "Authorization"）。Value：標頭值（例如 "Bearer your-token"）。

        **credential**: `string`

        選用。以 ID 參照伺服器代管的 Credential 資源。





    ??? note "**string enum**"

        可能的值：

        - `disabled`：封鎖所有網路輸出流量。



  

  

  
  **範例**

  **Network Allowlist**

  **Example**

  **Network Allowlist**

  ```json
  {
    "allowlist": [
      {
        "domain": "github.com",
        "transform": [
          {
            "Authorization": "Bearer your-token"
          }
        ]
      },
      {
        "domain": "*.googleapis.com"
      }
    ]
  }
  ```

  


### ToolChoiceConfig {#Resource:ToolChoiceConfig}

包含允許使用之工具的工具選擇設定。


  
  **屬性**：

  
  

??? note "**allowed_tools**: `AllowedTools` 允許使用的工具。"

    ??? note "**mode**: `string enum` 工具選擇的模式。"

        可能的值：

        - `auto`：自動工具選擇。
        - `any`：任意工具選擇。
        - `none`：不選擇工具。
        - `validated`：已驗證的工具選擇。



      **tools**: `string array`

      允許使用的工具名稱。



  

  

  
  **範例**

  **Example**

  ```json
  {
    "allowed_tools": {
      "mode": "any",
      "tools": [
        "my_tool"
      ]
    }
  }
  ```

  


### AudioContent {#Resource:AudioContent}

音訊內容區塊。


  
  **屬性**：

  
  **type**: required `object`

  Value: `audio`

  

---


  **data**: `string`

  音訊內容。

  

---


  **uri**: `string`

  音訊的 URI。

  

---


  **channels**: `integer`

  音訊聲道數量。

  

---


  **sample_rate**: `integer`

  音訊的取樣率。

  

---


  

??? note "**processing**: `AudioMediaProcessing` or `string enum` 模型如何處理此音訊以進行理解。"


      **可能的類型**：


    ??? note "**AudioMediaProcessing**"


          **type**: required `object`

          Value: `static`

          **start_offset**: `string`

          選用。片段開始時間，相對於音訊串流的開頭。以十進位秒數加上 's' 後綴指定，例如 "10.5s"。必須為非負數。

          **end_offset**: `string`

          選用。片段結束時間，相對於音訊串流的開頭。以十進位秒數加上 's' 後綴指定，例如 "30s"。必須為正數，且在設定了 `start_offset` 時必須大於 `start_offset`。


    ??? note "**string enum**"


          可能的值：

          - `static`：所有音訊都放入上下文。


  

---


  

??? note "**mime_type**: `string enum` 音訊的 MIME 類型。"


      可能的值：

      - `audio/wav`：WAV 音訊格式
      - `audio/mp3`：MP3 音訊格式
      - `audio/aiff`：AIFF 音訊格式
      - `audio/aac`：AAC 音訊格式
      - `audio/ogg`：OGG 音訊格式
      - `audio/flac`：FLAC 音訊格式
      - `audio/mpeg`：MPEG 音訊格式
      - `audio/m4a`：M4A 音訊格式
      - `audio/l16`：L16 音訊格式
      - `audio/opus`：OPUS 音訊格式
      - `audio/alaw`：ALAW 音訊格式
      - `audio/mulaw`：MULAW 音訊格式
      - `audio/webm`：WEBM 音訊格式


  

  

  
  **範例**

  **音訊**

  **Example**

  **Audio**

  ```json
  {
    "type": "audio",
    "data": "BASE64_ENCODED_AUDIO",
    "mime_type": "audio/wav"
  }
  ```
### DocumentContent {#Resource:DocumentContent}

文件內容區塊。


  
  **屬性**：

  
  **type**: required `object`

  Value: `document`

  

---


  **data**: `string`

  文件內容。

  

---


  **uri**: `string`

  文件的 URI。

  

---


  

??? note "**resolution**: `MediaResolution` 媒體的解析度。當在 content_layers 中選取 PAGE_IMAGE 時適用。"


      可能的值：

      - `low`：低解析度。
      - `medium`：中解析度。
      - `high`：高解析度。
      - `ultra_high`：超高解析度。


  

---


  

??? note "**processing**: `DocumentMediaProcessing` or `string enum` 模型如何處理此文件以進行理解。"


      **可能的類型**：


    ??? note "**DocumentMediaProcessing**"


          **type**: required `object`

          Value: `static`


        ??? note "**page_options**: `PageProcessingOptions` 分頁文件的選項。僅適用於分頁文件 MIME 類型（例如 PDF、Office 文件與簡報）。"


              **start_page**: `integer`

              選用。起始頁，以 1 起算，包含起始頁。

              **end_page**: `integer`

              選用。結束頁，以 1 起算，包含結束頁。若設定了 `start_page`，必須大於或等於 `start_page`。


            ??? note "**content_layers**: `string enum array` 選用。要從分頁文件中擷取的內容層。"


                  可能的值：

                  - `page_image`：頁面的轉譯影像。
                  - `page_text`：頁面的文字。


        ??? note "**spreadsheet_options**: `SpreadsheetProcessingOptions` 試算表的選項。僅適用於試算表 MIME 類型（.xlsx、.xls、.ods）。"


              **visible_cells**: `string`

              選用。要擷取的儲存格範圍，以 A1 標記法表示（例如 "A1:D10"）。若未設定，將使用工作表已佔用的完整範圍。

              **sheet_index**: `integer`

              選用。要擷取的工作表索引，以 1 起算，依活頁簿順序。若未設定，會擷取全部工作表。


            ??? note "**content_layers**: `string enum array` 選用。要從試算表中擷取的內容層。"


                  可能的值：

                  - `visual`：工作表的轉譯影像。
                  - `data`：儲存格值、合併儲存格與格式。
                  - `formulas`：公式運算式及其計算結果。


    ??? note "**string enum**"


          可能的值：

          - `static`：已擷取的所有頁面都放入上下文。


  

---


  

??? note "**mime_type**: `string enum` 文件的 MIME 類型。"


      可能的值：

      - `application/pdf`：PDF 文件格式
      - `text/csv`：CSV 文件格式
      - `application/vnd.openxmlformats-officedocument.presentationml.presentation`：PPTX 簡報格式
      - `application/vnd.ms-powerpoint`：PPT 簡報格式
      - `application/vnd.oasis.opendocument.presentation`：ODP 簡報格式
      - `application/vnd.openxmlformats-officedocument.wordprocessingml.document`：DOCX 文件格式
      - `application/msword`：DOC 文件格式
      - `application/vnd.openxmlformats-officedocument.wordprocessingml.template`：DOTX 文件範本格式
      - `application/vnd.oasis.opendocument.text`：ODT 文件格式
      - `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`：XLSX 試算表格式
      - `application/vnd.ms-excel`：XLS 試算表格式
      - `application/vnd.oasis.opendocument.spreadsheet`：ODS 試算表格式


  

  

  
  **範例**

  **文件**

  **Example**

  **Document**

  ```json
  {
    "type": "document",
    "data": "BASE64_ENCODED_DOCUMENT",
    "mime_type": "application/pdf"
  }
  ```
### Function {#Resource:Function}

模型可使用的工具。


  
  **屬性**：

  
  **type**: required `object`

  Value: `function`

  

---


  **name**: `string`

  函式的名稱。

  

---


  **description**: `string`

  函式的說明。

  

---


  **parameters**: `object`

  函式參數的 JSON Schema。支援 JSON Schema 的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 與 `maxContains` 會被忽略且不強制執行。

  

---


  **defer_loading**: `boolean`

  若為 true，系統會延遲載入此函式。

  

---


  **short_description**: `string`

  函式的簡短描述；對於設定了 `defer_loading` 的函式，模型會看到這段摘要。

  

  

  
  **範例**

  **Example**

  

=== "REST"

      ```sh
      curl -X POST https://generativelanguage.googleapis.com/v1beta/interactions \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "gemini-4-hydrogen",
          "tools": [{
            "type": "function",
            "name": "get_weather",
            "description": "Get the current weather in a given location",
            "parameters": {
              "type": "object",
              "properties": {
                "location": {
                  "type": "string",
                  "description": "The city and state, e.g. San Francisco, CA"
                }
              },
              "required": ["location"]
            }
          }],
          "input": "What is the weather like in Boston, MA?"
        }'
      ```

=== "Python"

      ```python
      from google import genai

      client = genai.Client()
      response = client.interactions.create(
          model="gemini-4-hydrogen",
          tools=[{
              "type": "function",
              "name": "get_weather",
              "description": "Get the current weather in a given location",
              "parameters": {
                  "type": "object",
                  "properties": {
                      "location": {
                          "type": "string",
                          "description": (
                              "The city and state, e.g. San Francisco, CA"
                          ),
                      }
                  },
                  "required": ["location"],
              },
          }],
          input="What is the weather like in Boston?",
      )
      print(response.steps[-1])
      ```

=== "JavaScript"

      ```javascript
      import {GoogleGenAI} from '@google/genai';

      const ai = new GoogleGenAI({});
      const interaction = await ai.interactions.create({
        model: 'gemini-4-hydrogen',
        tools: [
          {
            type: 'function',
            name: 'get_weather',
            description: 'Get the current weather in a given location',
            parameters: {
              type: 'object',
              properties: {
                location: {
                  type: 'string',
                  description: 'The city and state, e.g. San Francisco, CA',
                },
              },
              required: ['location'],
            },
          },
        ],
        input: 'What is the weather like in Boston?',
      });
      console.log(interaction.steps.at(-1));
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.Function;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.Step;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import com.google.genai.gaos.models.operations.CreateInteractionResponse;
      import java.util.List;
      import java.util.Map;

      Client client = new Client();
      Map<String, Object> parameters =
          Map.of(
              "type", "object",
              "properties",
                  Map.of(
                      "location",
                      Map.of(
                          "type", "string",
                          "description", "The city and state, e.g. San Francisco, CA")),
              "required", List.of("location"));
      Function functionTool =
          Function.builder()
              .name("get_weather")
              .description("Get the current weather in a given location")
              .parameters(parameters)
              .build();
      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model("gemini-4-hydrogen")
              .tools(List.of(functionTool))
              .input(InteractionsInput.of("What is the weather like in Boston?"))
              .build();
      CreateInteractionResponse response =
          client.interactions.create(CreateInteractionRequestBody.of(params));
      Interaction interaction =
          response.interaction().orElseThrow(() -> new RuntimeException("No interaction returned"));
      List<Step> steps = interaction.steps().orElse(List.of());
      if (!steps.isEmpty()) {
        System.out.println(steps.get(steps.size() - 1));
      }
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"
          "google.golang.org/genai"
          gaos_interactions "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          function := gaos_interactions.Function{
              Name:        genai.Ptr("get_weather"),
              Description: genai.Ptr("Get the current weather in a given location"),
              Parameters: map[string]any{
                  "type": "object",
                  "properties": map[string]any{
                      "location": map[string]any{
                          "type":        "string",
                          "description": "The city and state, e.g. San Francisco, CA",
                      },
                  },
                  "required": []string{"location"},
              },
          }

          tool := gaos_interactions.NewTool(function)

          body := operations.NewCreateInteractionRequestBody(gaos_interactions.CreateModelInteraction{
              Model: gaos_interactions.Model("gemini-4-hydrogen"),
              Input: genai.Ptr(gaos_interactions.NewInteractionsInput("What is the weather like in Boston, MA?")),
              Tools: []gaos_interactions.Tool{tool},
          })

          req := operations.CreateInteractionRequest{
              Body: body,
          }

          res, err := client.Interactions.Create(ctx, req)
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction != nil {
              for _, step := range res.Interaction.Steps {
                  if step.FunctionCallStep != nil {
                      fmt.Println("Function Call:", step.FunctionCallStep.Name)
                      fmt.Println("Arguments:", step.FunctionCallStep.Arguments)
                  }
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using System;
      using System.Collections.Generic;
      using System.Text.Json;
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();
      var function = new Function
      {
          Name = "get_weather",
          Description = "Get the current weather in a given location",
          Parameters = new Dictionary<string, object>
          {
              ["type"] = "object",
              ["properties"] = new Dictionary<string, object>
              {
                  ["location"] = new Dictionary<string, object>
                  {
                      ["type"] = "string",
                      ["description"] = "The city and state, e.g. San Francisco, CA",
                  },
              },
              ["required"] = new[] { "location" },
          },
      };

      var response = await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-4-hydrogen",
          Tools = [function],
          Input = "What is the weather like in Boston?",
      });

      foreach (var step in response.Interaction?.Steps ?? [])
      {
          if (step.FunctionCallStep is { } call)
          {
              Console.WriteLine($"Function Call: {call.Name}");
              Console.WriteLine($"Arguments: {JsonSerializer.Serialize(call.Arguments)}");
          }
      }
      ```

### ImageContent {#Resource:ImageContent}

圖片內容區塊。


  
  **屬性**：

  
  **type**: required `object`

  Value: `image`

  

---


  **data**: `string`

  圖片內容。

  

---


  **uri**: `string`

  圖片的 URI。

  

---


  

??? note "**resolution**: `MediaResolution` 媒體的解析度。"

    可能的值：

    - `low`：低解析度。
    - `medium`：中解析度。
    - `high`：高解析度。
    - `ultra_high`：超高解析度。



  

---


  

??? note "**annotations**: `ImageAnnotation array` 此圖片的中繼資料與註釋。"


      **可能的類型**： 


    ??? note "**ImageMetadata**"


          說明模型如何使用輸入圖片的中繼資料。

          **type**: required `object`
          Value: `image_metadata`


        ??? note "**reference_type**: `string enum` 模型使用此圖片的方式。"


              可能的值：

              - `base_image`：要編輯的圖片；遮罩會套用至此圖片。每一輪至多一張。若未標記任何圖片，模型會自行選取要編輯的圖片。
              - `mask`：套用於基礎圖片的遮罩。白色像素標示要編輯的區域。每次遮罩編輯恰好一張；必須與基礎圖片大小相同。


    ??? note "**ImageUrlCitation**"


          URL 引用註釋。

          **type**: required `object`
          Value: `url_citation`

          **url**: `string`

          URL。

          **title**: `string`

          URL 的標題。

          **image_url**: `string`

          用於接地的來源圖片 URL。


  
---


  

??? note "**mime_type**: `string enum` 圖片的 MIME 類型。"

    可能的值：

    - `image/png`：PNG 圖片格式
    - `image/jpeg`：JPEG 圖片格式
    - `image/webp`：WebP 圖片格式
    - `image/heic`：HEIC 圖片格式
    - `image/heif`：HEIF 圖片格式
    - `image/gif`：GIF 圖片格式
    - `image/bmp`：BMP 圖片格式
    - `image/tiff`：TIFF 圖片格式



  

  

  
  **範例**

  **圖片**

  **Example**

  **Image**

  ```json
  {
    "type": "image",
    "data": "BASE64_ENCODED_IMAGE",
    "mime_type": "image/png"
  }
  ```

  


### TextContent {#Resource:TextContent}

文字內容區塊。


  
  **屬性**：

  
  **text**: required `string`

  文字內容。

  

---


  **type**: required `object`

  Value: `text`

  

---


  

??? note "**annotations**: `Annotation array` 模型生成內容的引用資訊。"

      **可能的類型**： 



    ??? note "**FileCitation**"

        檔案引用註記。

        **type**: required `object`

        Value: `file_citation`

        **document_uri**: `string`

        檔案的 URI。

        **file_name**: `string`

        檔案的名稱。

        **source**: `string`

        文字某一部分所歸因的來源。

        **custom_metadata**: `object`

        使用者提供的、關於所擷取上下文的中繼資料。

        **page_number**: `integer`

        所引用文件的頁碼（如適用）。

        **media_id**: `string`

        圖片引用時的媒體 ID（如適用）。

        **start_index**: `integer`

        回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

        **end_index**: `integer`

        歸因片段的終點（不含）。





    ??? note "**PlaceCitation**"

          地點引用註記。

          **type**: required `object`

          Value: `place_citation`

          **place_id**: `string`

          地點的 ID，格式為 `places/{place_id}`。

          **name**: `string`

          地點的標題。

          **url**: `string`

          地點的 URI 參照。



        ??? note "**review_snippets**: `ReviewSnippet array` 評論摘要，用來生成關於 Google 地圖中特定地點特色的回答。"

            **title**: `string`

            評論的標題。

            **url**: `string`

            對應至 Google 地圖上使用者評論的連結。

            **review_id**: `string`

            評論摘要的 ID。



          **start_index**: `integer`

          回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

          **end_index**: `integer`

          歸因片段的終點（不含）。





    ??? note "**SpeechAnnotation**"

        文字內容的語音註記。

        **type**: required `object`

        Value: `speech_metadata`

        **speaker**: `string`

        要與此回合相關聯的說話者。

        **style**: `string`

        語音合成的風格指令。

        **start_index**: `integer`

        回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

        **end_index**: `integer`

        歸因片段的終點（不含）。





    ??? note "**UrlCitation**"

        URL 引用註記。

        **type**: required `object`

        Value: `url_citation`

        **url**: `string`

        URL。

        **title**: `string`

        URL 的標題。

        **image_url**: `string`

        用於接地的來源圖片 URL。

        **start_index**: `integer`

        回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

        **end_index**: `integer`

        歸因片段的終點（不含）。





    ??? note "**WordInfo**"

        轉錄輸出使用的字詞層級 ASR 註記，包含字詞文字、選用的時間資訊，以及選用的說話者歸屬。

        **type**: required `object`

        Value: `word_info`

        **text**: `string`

        轉錄出的字詞。

        **start_offset**: `string`

        字詞相對於音訊起點的開始時間偏移。當 timestamp_granularities 包含 "word" 時提供。

        **end_offset**: `string`

        字詞相對於音訊起點的結束時間偏移。當 timestamp_granularities 包含 "word" 時提供。

        **speaker**: `string`

        選用。此字詞的說話者標籤（例如 "spk_1"、"spk_2"）。當 TranscriptionConfig 中設定了 diarization_mode 時提供。

        **language_code**: `string`

        選用。代表此字詞或片段所偵測語言的 [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) 語言代碼（例如 "en"、"es"）。在 `verbatim` 轉錄模式下會自動填入。

        **start_index**: `integer`

        回應中歸因於此來源的片段起點。索引表示片段的起始位置，以位元組為單位。

        **end_index**: `integer`

        歸因片段的終點（不含）。



  

  

  
  **範例**

  **文字**

  **Example**

  **Text**

  ```json
  {
    "type": "text",
    "text": "Hello, how are you?"
  }
  ```

  


### VideoContent {#Resource:VideoContent}

影片內容區塊。


  
  **屬性**：

  
  **type**: required `object`

  Value: `video`

  

---


  **data**: `string`

  影片內容。

  

---


  **uri**: `string`

  影片的 URI。

  

---


  

??? note "**resolution**: `MediaResolution` 媒體的解析度。"


      可能的值：

      - `low`：低解析度。
      - `medium`：中解析度。
      - `high`：高解析度。
      - `ultra_high`：超高解析度。


  

---


  

??? note "**processing**: `MediaProcessing` or `string enum` 模型如何處理此影片以進行理解。"


      **可能的類型**：


    ??? note "**MediaProcessing**"


          **type**: required `object`

          Value: `static`

          **start_offset**: `string`

          選用。片段開始時間。以十進位秒數加上 's' 後綴指定，例如 "10.5s"。必須為非負數。

          **end_offset**: `string`

          選用。片段結束時間。以十進位秒數加上 's' 後綴指定，例如 "30s"。必須為非負數，且在設定了 `start_offset` 時必須大於 `start_offset`。

          **fps**: `number`

          選用。影片影格率取樣密度。


        ??? note "**content_layers**: `string enum array` 選用。要從影片中擷取的內容層。"


              可能的值：

              - `frames`：影片的影格。
              - `audio`：影片的音訊。
              - `transcript`：音軌的逐字稿。


    ??? note "**string enum**"


          可能的值：

          - `static`：固定速率擷取影格。所有影格都放入上下文。
          - `agentic`：由模型驅動的動態導覽。
          - `auto`：伺服器會依每支影片的長度，為其選用 STATIC 或 AGENTIC。短影片以靜態方式處理，長影片則以代理方式處理。


  

---


  **name**: `string`

  此內容區塊的使用者自訂名稱。模型可在最終回應中參照此名稱。

  

---


  

??? note "**mime_type**: `string enum` 影片的 MIME 類型。"


      可能的值：

      - `video/mp4`：MP4 影片格式
      - `video/mpeg`：MPEG 影片格式
      - `video/mpg`：MPG 影片格式
      - `video/mov`：MOV 影片格式
      - `video/avi`：AVI 影片格式
      - `video/x-flv`：FLV 影片格式
      - `video/webm`：WebM 影片格式
      - `video/wmv`：WMV 影片格式
      - `video/3gpp`：3GPP 影片格式


  

  

  
  **範例**

  **影片**

  **Example**

  **Video**

  ```json
  {
    "type": "video",
    "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
  }
  ```
