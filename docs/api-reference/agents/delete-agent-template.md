# 刪除代理範本


!!! note " "

      此 API 為 Beta 版。端點位於 `/v1beta/`。


`DELETE` `https://generativelanguage.googleapis.com/v1beta/agents/templates/{templatesId}`

刪除 AgentTemplate 及其所有版本。


  
## 參數 {#parameters}

  
  **templatesId**: required `string`

  要刪除的代理範本名稱。

  

  

  
  **請求範例** 

  

=== "REST"

      ```sh
      curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/agents/templates/$TEMPLATE_ID" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```


  


## 回應 {#response}


