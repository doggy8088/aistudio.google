# 更新代理


!!! note " "

      此 API 為 Beta 版。端點位於 `/v1beta/`。


`PATCH` `https://generativelanguage.googleapis.com/v1beta/agents/{agentsId}`

更新既有的 Agent。


  
## 參數 {#parameters}

  
  **agentsId**: required `string`

  要更新的代理名稱。

  

---


  **update_mask**: `string`

  選用。要更新的欄位清單。

  

## 請求主體 {#request-body}

  
  **id**: `string`

  代理的唯一識別碼。

  

---


  **base_agent**: `string`

  要擴充的基礎代理。

  

---


  **system_instruction**: `string`

  代理的系統指令。

  

---


  **description**: `string`

  供開發人員快速閱讀與理解的代理說明。

  

---


  

??? note "**agent_config**: `AntigravityAgentConfig` 代理的設定參數。"


      **type**: required `object`

      值：`antigravity`

      **model**: `string`

      代理推理所使用的模型。

      **max_total_tokens**: `string`

      代理執行期間的 token 總數上限。


  

---


  

??? note "**base_environment**: `EnvironmentConfig` or `string` 代理的環境設定。"


      **可能的類型：** 


    ??? note "**EnvironmentConfig**"


          自訂環境的設定。

          **type**: required `object`

          值：`remote`


        ??? note "**sources**: `Source array`"


            ??? note "**type**: `string enum`"


                  可能的值：

                  - `gcs`：Cloud Storage 值區。
                  - `inline`：行內內容。
                  - `repository`：一般儲存庫。來源 URL 中的通訊協定前置字元可識別提供者（例如 github://、gcs://）。


              **source**: `string`

              環境的來源。對於 Cloud Storage，這是 Cloud Storage 路徑；對於 GitHub，這是 GitHub 路徑。

              **target**: `string`

              來源在環境中應出現的位置。

              **content**: `string`

              當 `type` 為 `INLINE` 時的行內內容。

              **encoding**: `string`

              行內內容的選用編碼（例如 `base64`）。


        ??? note "**network**: `EnvironmentNetworkEgressAllowlist` or `string enum` 環境的網路設定。"


              **可能的類型：** 


            ??? note "**EnvironmentNetworkEgressAllowlist**"


                  環境的網路輸出設定。


                ??? note "**allowlist**: `EgressRule array` or `string enum` List of allowed domains and their configurations. Set to `"disabled"` to block all network egress."


                      **可能的類型：** 


                    ??? note "**EgressRule array**"


                          單一網域允許清單規則，可選擇性注入標頭。

                          **domain**: required `string`

                          允許送出請求的網域。支援萬用字元（例如 '*.googleapis.com'）。使用 '*' 可允許所有網域。

                          **transform**: `object`

                          要注入至符合此規則之請求的標頭。鍵：標頭名稱（例如 "Authorization"）。值：標頭值（例如 "Bearer your-token"）。

                          **credential**: `string`

                          選用。透過 ID 參照由伺服器管理的 Credential 資源。


                    ??? note "**string enum**"


                          可能的值：

                          - `disabled`：所有網路輸出皆被封鎖。


            ??? note "**string enum**"


                  可能的值：

                  - `disabled`：所有網路輸出皆被封鎖。


          **environment_id**: `string`

          選用。互動的環境 ID。若有指定，請求將更新現有環境，而非建立新環境；建立時專用的欄位（`env` 和 `sources`）在恢復既有環境時無法更新。


        ??? note "**env**: `object` or `string` 要在沙箱環境中設定的環境變數。"


              **可能的類型：** 


            ??? note "**string**"


                  直接的字串值。


        ??? note "**mode**: `string enum` 此環境的運算生命週期模式。"


              可能的值：

              - `on_demand`：此環境的運算生命週期模式。
              - `self_hosted`：此環境的運算生命週期模式。


          **custom_config**: `object`

          選用。傳遞至自行託管環境輪詢器的任意客戶自訂 JSON 設定。僅在 `mode` 為 `SELF_HOSTED` 時支援。


    ??? note "**string**"


          直接的字串值。


  

---


  

??? note "**environment**: `EnvironmentConfig` or `string` 僅供輸入。要為代理佈建的環境（取代 `base_environment`）。佈建完成的環境會在 `environment_id` 中回傳。"


      **可能的類型：** 


    ??? note "**EnvironmentConfig**"


          自訂環境的設定。

          **type**: required `object`

          值：`remote`


        ??? note "**sources**: `Source array`"


            ??? note "**type**: `string enum`"


                  可能的值：

                  - `gcs`：Cloud Storage 值區。
                  - `inline`：行內內容。
                  - `repository`：一般儲存庫。來源 URL 中的通訊協定前置字元可識別提供者（例如 github://、gcs://）。


              **source**: `string`

              環境的來源。對於 Cloud Storage，這是 Cloud Storage 路徑；對於 GitHub，這是 GitHub 路徑。

              **target**: `string`

              來源在環境中應出現的位置。

              **content**: `string`

              當 `type` 為 `INLINE` 時的行內內容。

              **encoding**: `string`

              行內內容的選用編碼（例如 `base64`）。


        ??? note "**network**: `EnvironmentNetworkEgressAllowlist` or `string enum` 環境的網路設定。"


              **可能的類型：** 


            ??? note "**EnvironmentNetworkEgressAllowlist**"


                  環境的網路輸出設定。


                ??? note "**allowlist**: `EgressRule array` or `string enum` List of allowed domains and their configurations. Set to `"disabled"` to block all network egress."


                      **可能的類型：** 


                    ??? note "**EgressRule array**"


                          單一網域允許清單規則，可選擇性注入標頭。

                          **domain**: required `string`

                          允許送出請求的網域。支援萬用字元（例如 '*.googleapis.com'）。使用 '*' 可允許所有網域。

                          **transform**: `object`

                          要注入至符合此規則之請求的標頭。鍵：標頭名稱（例如 "Authorization"）。值：標頭值（例如 "Bearer your-token"）。

                          **credential**: `string`

                          選用。透過 ID 參照由伺服器管理的 Credential 資源。


                    ??? note "**string enum**"


                          可能的值：

                          - `disabled`：所有網路輸出皆被封鎖。


            ??? note "**string enum**"


                  可能的值：

                  - `disabled`：所有網路輸出皆被封鎖。


          **environment_id**: `string`

          選用。互動的環境 ID。若有指定，請求將更新現有環境，而非建立新環境；建立時專用的欄位（`env` 和 `sources`）在恢復既有環境時無法更新。


        ??? note "**env**: `object` or `string` 要在沙箱環境中設定的環境變數。"


              **可能的類型：** 


            ??? note "**string**"


                  直接的字串值。


        ??? note "**mode**: `string enum` 此環境的運算生命週期模式。"


              可能的值：

              - `on_demand`：此環境的運算生命週期模式。
              - `self_hosted`：此環境的運算生命週期模式。


          **custom_config**: `object`

          選用。傳遞至自行託管環境輪詢器的任意客戶自訂 JSON 設定。僅在 `mode` 為 `SELF_HOSTED` 時支援。


    ??? note "**string**"


          直接的字串值。


  

---


  

??? note "**tools**: `AgentTool array` 代理可使用的工具。"


      **可能的類型：** 


    ??? note "**CodeExecution**"


          模型可用來執行程式碼的工具。

          **type**: required `object`

          值：`code_execution`


    ??? note "**Function**"


          模型可使用的工具。

          **type**: required `object`

          值：`function`

          **name**: `string`

          函式的名稱。

          **description**: `string`

          函式的說明。

          **parameters**: `object`

          函式參數的 JSON Schema。支援 JSON Schema 的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 會被忽略且不強制執行。

          **defer_loading**: `boolean`

          若為 true，系統會延遲載入此函式。

          **short_description**: `string`

          函式的簡短描述；對於設定了 `defer_loading` 為 true 的函式，會以簡短摘要的形式呈現給模型。


    ??? note "**GoogleSearch**"


          模型可用來搜尋 Google 的工具。

          **type**: required `object`

          值：`google_search`


        ??? note "**search_types**: `string enum array` 要啟用的搜尋接地類型。"


              可能的值：

              - `web_search`：設定此欄位可啟用網路搜尋，且僅回傳文字結果。
              - `image_search`：設定此欄位可啟用圖片搜尋，並會回傳圖片位元組。


    ??? note "**McpServer**"


          MCPServer 是模型可呼叫以執行各項動作的伺服器。

          **type**: required `object`

          值：`mcp_server`

          **name**: `string`

          MCPServer 的名稱。

          **url**: `string`

          MCPServer 端點的完整 URL。範例："https://api.example.com/mcp"

          **headers**: `object`

          選用：如有需要，可填寫驗證標頭、逾時等欄位。


        ??? note "**allowed_tools**: `AllowedTools array` 允許使用的工具。"


            ??? note "**mode**: `string enum` 工具選擇的模式。"


                  可能的值：

                  - `auto`：自動工具選擇。
                  - `any`：任意工具選擇。
                  - `none`：不選擇工具。
                  - `validated`：已驗證的工具選擇。


              **tools**: `string array`

              允許使用之工具的名稱。


          **defer_loading**: `boolean`

          若為 true，系統會延遲載入此 MCP 伺服器上的工具。

          **credential**: `string`

          選用。透過 ID 參照由伺服器管理的 Credential 資源。


    ??? note "**UrlContext**"


          模型可用來擷取 URL 上下文的工具。

          **type**: required `object`

          值：`url_context`


  

---


  **template**: `string`

  選用。代理實例化所依據的範本版本（例如 "video-agent@v1" 或 "video-agent@latest"）。

  

  

  
  **請求範例** 

  

=== "REST"

      ```sh
      curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/agents/$AGENT_ID" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```


  


  
## 回應 {#response}

  
  **id**: `string`

  代理的唯一識別碼。

  

---


  **base_agent**: `string`

  要擴充的基礎代理。

  

---


  **system_instruction**: `string`

  代理的系統指令。

  

---


  **description**: `string`

  供開發人員快速閱讀與理解的代理說明。

  

---


  

??? note "**agent_config**: `AntigravityAgentConfig` 代理的設定參數。"


      **type**: required `object`

      值：`antigravity`

      **model**: `string`

      代理推理所使用的模型。

      **max_total_tokens**: `string`

      代理執行期間的 token 總數上限。


  

---


  

??? note "**base_environment**: `EnvironmentConfig` or `string` 代理的環境設定。"


      **可能的類型：** 


    ??? note "**EnvironmentConfig**"


          自訂環境的設定。

          **type**: required `object`

          值：`remote`


        ??? note "**sources**: `Source array`"


            ??? note "**type**: `string enum`"


                  可能的值：

                  - `gcs`：Cloud Storage 值區。
                  - `inline`：行內內容。
                  - `repository`：一般儲存庫。來源 URL 中的通訊協定前置字元可識別提供者（例如 github://、gcs://）。


              **source**: `string`

              環境的來源。對於 Cloud Storage，這是 Cloud Storage 路徑；對於 GitHub，這是 GitHub 路徑。

              **target**: `string`

              來源在環境中應出現的位置。

              **content**: `string`

              當 `type` 為 `INLINE` 時的行內內容。

              **encoding**: `string`

              行內內容的選用編碼（例如 `base64`）。


        ??? note "**network**: `EnvironmentNetworkEgressAllowlist` or `string enum` 環境的網路設定。"


              **可能的類型：** 


            ??? note "**EnvironmentNetworkEgressAllowlist**"


                  環境的網路輸出設定。


                ??? note "**allowlist**: `EgressRule array` or `string enum` List of allowed domains and their configurations. Set to `"disabled"` to block all network egress."


                      **可能的類型：** 


                    ??? note "**EgressRule array**"


                          單一網域允許清單規則，可選擇性注入標頭。

                          **domain**: required `string`

                          允許送出請求的網域。支援萬用字元（例如 '*.googleapis.com'）。使用 '*' 可允許所有網域。

                          **transform**: `object`

                          要注入至符合此規則之請求的標頭。鍵：標頭名稱（例如 "Authorization"）。值：標頭值（例如 "Bearer your-token"）。

                          **credential**: `string`

                          選用。透過 ID 參照由伺服器管理的 Credential 資源。


                    ??? note "**string enum**"


                          可能的值：

                          - `disabled`：所有網路輸出皆被封鎖。


            ??? note "**string enum**"


                  可能的值：

                  - `disabled`：所有網路輸出皆被封鎖。


          **environment_id**: `string`

          選用。互動的環境 ID。若有指定，請求將更新現有環境，而非建立新環境；建立時專用的欄位（`env` 和 `sources`）在恢復既有環境時無法更新。


        ??? note "**env**: `object` or `string` 要在沙箱環境中設定的環境變數。"


              **可能的類型：** 


            ??? note "**string**"


                  直接的字串值。


        ??? note "**mode**: `string enum` 此環境的運算生命週期模式。"


              可能的值：

              - `on_demand`：此環境的運算生命週期模式。
              - `self_hosted`：此環境的運算生命週期模式。


          **custom_config**: `object`

          選用。傳遞至自行託管環境輪詢器的任意客戶自訂 JSON 設定。僅在 `mode` 為 `SELF_HOSTED` 時支援。


    ??? note "**string**"


          直接的字串值。


  

---


  

??? note "**environment**: `EnvironmentConfig` or `string` 僅供輸入。要為代理佈建的環境（取代 `base_environment`）。佈建完成的環境會在 `environment_id` 中回傳。"


      **可能的類型：** 


    ??? note "**EnvironmentConfig**"


          自訂環境的設定。

          **type**: required `object`

          值：`remote`


        ??? note "**sources**: `Source array`"


            ??? note "**type**: `string enum`"


                  可能的值：

                  - `gcs`：Cloud Storage 值區。
                  - `inline`：行內內容。
                  - `repository`：一般儲存庫。來源 URL 中的通訊協定前置字元可識別提供者（例如 github://、gcs://）。


              **source**: `string`

              環境的來源。對於 Cloud Storage，這是 Cloud Storage 路徑；對於 GitHub，這是 GitHub 路徑。

              **target**: `string`

              來源在環境中應出現的位置。

              **content**: `string`

              當 `type` 為 `INLINE` 時的行內內容。

              **encoding**: `string`

              行內內容的選用編碼（例如 `base64`）。


        ??? note "**network**: `EnvironmentNetworkEgressAllowlist` or `string enum` 環境的網路設定。"


              **可能的類型：** 


            ??? note "**EnvironmentNetworkEgressAllowlist**"


                  環境的網路輸出設定。


                ??? note "**allowlist**: `EgressRule array` or `string enum` List of allowed domains and their configurations. Set to `"disabled"` to block all network egress."


                      **可能的類型：** 


                    ??? note "**EgressRule array**"


                          單一網域允許清單規則，可選擇性注入標頭。

                          **domain**: required `string`

                          允許送出請求的網域。支援萬用字元（例如 '*.googleapis.com'）。使用 '*' 可允許所有網域。

                          **transform**: `object`

                          要注入至符合此規則之請求的標頭。鍵：標頭名稱（例如 "Authorization"）。值：標頭值（例如 "Bearer your-token"）。

                          **credential**: `string`

                          選用。透過 ID 參照由伺服器管理的 Credential 資源。


                    ??? note "**string enum**"


                          可能的值：

                          - `disabled`：所有網路輸出皆被封鎖。


            ??? note "**string enum**"


                  可能的值：

                  - `disabled`：所有網路輸出皆被封鎖。


          **environment_id**: `string`

          選用。互動的環境 ID。若有指定，請求將更新現有環境，而非建立新環境；建立時專用的欄位（`env` 和 `sources`）在恢復既有環境時無法更新。


        ??? note "**env**: `object` or `string` 要在沙箱環境中設定的環境變數。"


              **可能的類型：** 


            ??? note "**string**"


                  直接的字串值。


        ??? note "**mode**: `string enum` 此環境的運算生命週期模式。"


              可能的值：

              - `on_demand`：此環境的運算生命週期模式。
              - `self_hosted`：此環境的運算生命週期模式。


          **custom_config**: `object`

          選用。傳遞至自行託管環境輪詢器的任意客戶自訂 JSON 設定。僅在 `mode` 為 `SELF_HOSTED` 時支援。


    ??? note "**string**"


          直接的字串值。


  

---


  **environment_id**: `string`

  僅供輸出。建立時為此代理佈建之環境的 ID。與該代理的互動會在此環境中執行。

  

---


  

??? note "**tools**: `AgentTool array` 代理可使用的工具。"


      **可能的類型：** 


    ??? note "**CodeExecution**"


          模型可用來執行程式碼的工具。

          **type**: required `object`

          值：`code_execution`


    ??? note "**Function**"


          模型可使用的工具。

          **type**: required `object`

          值：`function`

          **name**: `string`

          函式的名稱。

          **description**: `string`

          函式的說明。

          **parameters**: `object`

          函式參數的 JSON Schema。支援 JSON Schema 的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 和 `maxContains` 會被忽略且不強制執行。

          **defer_loading**: `boolean`

          若為 true，系統會延遲載入此函式。

          **short_description**: `string`

          函式的簡短描述；對於設定了 `defer_loading` 為 true 的函式，會以簡短摘要的形式呈現給模型。


    ??? note "**GoogleSearch**"


          模型可用來搜尋 Google 的工具。

          **type**: required `object`

          值：`google_search`


        ??? note "**search_types**: `string enum array` 要啟用的搜尋接地類型。"


              可能的值：

              - `web_search`：設定此欄位可啟用網路搜尋，且僅回傳文字結果。
              - `image_search`：設定此欄位可啟用圖片搜尋，並會回傳圖片位元組。


    ??? note "**McpServer**"


          MCPServer 是模型可呼叫以執行各項動作的伺服器。

          **type**: required `object`

          值：`mcp_server`

          **name**: `string`

          MCPServer 的名稱。

          **url**: `string`

          MCPServer 端點的完整 URL。範例："https://api.example.com/mcp"

          **headers**: `object`

          選用：如有需要，可填寫驗證標頭、逾時等欄位。


        ??? note "**allowed_tools**: `AllowedTools array` 允許使用的工具。"


            ??? note "**mode**: `string enum` 工具選擇的模式。"


                  可能的值：

                  - `auto`：自動工具選擇。
                  - `any`：任意工具選擇。
                  - `none`：不選擇工具。
                  - `validated`：已驗證的工具選擇。


              **tools**: `string array`

              允許使用之工具的名稱。


          **defer_loading**: `boolean`

          若為 true，系統會延遲載入此 MCP 伺服器上的工具。

          **credential**: `string`

          選用。透過 ID 參照由伺服器管理的 Credential 資源。


    ??? note "**UrlContext**"


          模型可用來擷取 URL 上下文的工具。

          **type**: required `object`

          值：`url_context`


  

---


  **template**: `string`

  選用。代理實例化所依據的範本版本（例如 "video-agent@v1" 或 "video-agent@latest"）。

  

  

  
  **回應範例** 

  ```json
  {
    "id": "string",
    "base_agent": "string",
    "system_instruction": "string",
    "description": "string",
    "agent_config": {
      "type": "antigravity",
      "model": "string",
      "max_total_tokens": "string"
    },
    "base_environment": {
      "type": "remote",
      "sources": [
        {
          "type": "gcs",
          "source": "string",
          "target": "string",
          "content": "string",
          "encoding": "string"
        }
      ],
      "network": {
        "allowlist": [
          {
            "domain": "string",
            "transform": {},
            "credential": "string"
          }
        ]
      },
      "environment_id": "string",
      "env": {},
      "mode": "on_demand",
      "custom_config": {}
    },
    "environment": {
      "type": "remote",
      "sources": [
        {
          "type": "gcs",
          "source": "string",
          "target": "string",
          "content": "string",
          "encoding": "string"
        }
      ],
      "network": {
        "allowlist": [
          {
            "domain": "string",
            "transform": {},
            "credential": "string"
          }
        ]
      },
      "environment_id": "string",
      "env": {},
      "mode": "on_demand",
      "custom_config": {}
    },
    "environment_id": "string",
    "tools": [
      {
        "type": "code_execution"
      }
    ],
    "template": "string"
  }
  ```

  


