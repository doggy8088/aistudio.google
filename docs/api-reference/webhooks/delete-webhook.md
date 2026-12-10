# 刪除 webhook


!!! note " "

      您正在檢視 Webhooks API 的 Beta 版。端點位於 `/v1beta/` 之下。穩定的 [v1 版](/api-reference/webhooks/delete-webhook/?api-version=v1) 也可使用。


`DELETE` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}`

刪除 Webhook。


  
## 參數 {#parameters}

  
  **id**: required `string`

  要刪除的 webhook ID。

  

  

  
  **請求範例** 

  

=== "REST"

      ```sh
      curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```


  


## 回應 {#response}

