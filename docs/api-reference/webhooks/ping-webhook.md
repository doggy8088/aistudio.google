# Ping webhook


!!! note " "

      您正在檢視 Webhooks API 的 Beta 版。端點位於 `/v1beta/` 之下。穩定的 [v1 版](/api-reference/webhooks/ping-webhook/?api-version=v1) 也可使用。


`POST` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}:ping`

將 ping 事件傳送至 Webhook。


  
## 參數 {#parameters}

  
  **id**: required `string`

  要 ping 的 webhook ID。

  

  

  
  **請求範例** 

  

=== "REST"

      ```sh
      curl -X POST "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID:ping" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```


  


## 回應 {#response}

