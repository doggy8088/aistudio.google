# Webhooks


!!! note " "

      此功能目前為[預覽版](/docs/models/#preview)。


Webhook 讓 Gemini API 能在非同步操作或長時間執行操作（LRO）完成時，將即時通知推送到您的伺服器。如此一來，您無須再輪詢 API 查詢狀態更新，可降低延遲與額外負擔。

[Batch](/docs/batch-api/) 工作、[Interactions](/docs/interactions-overview/) 與[影片生成](/docs/video/)等操作都可使用 webhook。

## 運作方式 {#how-it-works}

您無須反覆輪詢 `GET /operations` 來確認工作是否完成，只要設定 Gemini API Webhook，事件一觸發便會立即向您的監聽 URL 送出 HTTP POST 請求。

Gemini API 提供兩種設定 webhook 的方式：

* [**靜態 webhook**](/docs/webhooks/#static-webhooks)：專案層級的端點，透過 Gemini [WebhookService API](/api-reference/webhooks/) 設定。適合全域整合（例如通知 Slack、同步資料庫）。

* [**動態 webhook**](/docs/webhooks/#dynamic-webhooks)：請求層級的覆寫設定，在特定工作呼叫的設定 payload 中傳入 webhook URL。適合將特定工作導向專屬端點。


## 靜態 webhook {#static-webhooks}

靜態 webhook 會為整個[專案](/docs/api-key/#google-cloud-projects)註冊，並在任何符合的事件發生時觸發。

### 建立 webhook {#create-webhook}

您可以使用 SDK 或 REST API 建立端點。

**重要**：建立 webhook 時，API 回傳的**簽署密鑰**只會出現**一次**。請務必將它安全儲存（例如存放在環境變數中），以便日後驗證簽章。若遺失簽署密鑰，您必須將它[輪替](/docs/webhooks/#rotate-signing-secret)。


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      webhook = client.webhooks.create(
          name="MyBatchWebhook",
          subscribed_events=["batch.succeeded", "batch.failed"],
          uri="https://my-api.com/gemini-callback",
      )

      # Store webhook.new_signing_secret securely
      webhook_secret = webhook.new_signing_secret
      print(f"Created webhook: {webhook.name}, {webhook.id}")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI();

      async function createWebhook() {
        const webhook = await client.webhooks.create({
          name: "MyBatchWebhook",
          subscribed_events: ["batch.succeeded", "batch.failed"],
          uri: "https://my-api.com/gemini-callback",
        });

        // Store webhook.signingSecret securely
        const webhookSecret = webhook.new_signing_secret;
        console.log(`Created webhook: ${webhook.name}, ${webhook.id}`);
      }

      await createWebhook();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.webhooks.Webhook;
      import com.google.genai.gaos.models.webhooks.WebhookInput;
      import com.google.genai.gaos.models.webhooks.WebhookSubscribedEvent;
      import java.util.Arrays;

      Client client = new Client();

      WebhookInput input =
          WebhookInput.builder()
              .name("MyBatchWebhook")
              .subscribedEvents(
                  Arrays.asList(
                      WebhookSubscribedEvent.BATCH_SUCCEEDED, WebhookSubscribedEvent.BATCH_FAILED))
              .uri("https://my-api.com/gemini-callback")
              .build();

      Webhook webhook = client.webhooks.create(input).webhook().get();

      // Store webhook.newSigningSecret() securely
      String webhookSecret = webhook.newSigningSecret().orElse("");
      System.out.println(
          "Created webhook: " + webhook.name().orElse("") + ", " + webhook.id().orElse(""));
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/operations"
          "google.golang.org/genai/interactions/models/webhooks"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Webhooks.Create(ctx, operations.CreateWebhookRequest{
              Body: webhooks.WebhookInput{
                  Name: genai.Ptr("MyBatchWebhook"),
                  SubscribedEvents: []webhooks.WebhookSubscribedEvent{
                      webhooks.WebhookSubscribedEventBatchSucceeded,
                      webhooks.WebhookSubscribedEventBatchFailed,
                  },
                  URI: "https://my-api.com/gemini-callback",
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          webhook := res.Webhook
          // Store webhook.GetNewSigningSecret() securely
          _ = webhook.GetNewSigningSecret()
          fmt.Printf("Created webhook: %v, %v\n", webhook.GetName(), webhook.GetID())
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Webhooks;

      var client = new Client();

      var webhook = (await client.Webhooks.CreateAsync(new WebhookInput
      {
          Name = "MyBatchWebhook",
          SubscribedEvents = new List<WebhookSubscribedEvent>
          {
              WebhookSubscribedEvent.BatchSucceeded,
              WebhookSubscribedEvent.BatchFailed,
          },
          Uri = "https://my-api.com/gemini-callback",
      })).Webhook!;

      // Store webhook.NewSigningSecret securely
      var webhookSecret = webhook.NewSigningSecret;
      Console.WriteLine($"Created webhook: {webhook.Name}, {webhook.Id}");
      ```


=== "REST"

      ```shell
      curl -X POST \
        "https://generativelanguage.googleapis.com/v1/webhooks" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
          "name": "MyBatchWebhook",
          "uri": "https://my-api.com/gemini-callback",
          "subscribed_events": ["batch.succeeded", "batch.failed"]
        }'
      ```

=== "CLI"

      ```bash
      gemini-api webhooks create \
        --name MyBatchWebhook \
        --uri https://my-api.com/gemini-callback \
        --subscribed-events '["batch.succeeded","batch.failed"]'
      ```


如需瞭解如何設定伺服器以接收資料，請參閱[處理 webhook 請求](/docs/webhooks/#handle-webhook-requests)一節。

### 取得 webhook {#get-webhook}

透過資源名稱取得特定 webhook 的詳細資訊。


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      webhook = client.webhooks.get(id="")

      print(f"Webhook: {webhook.name}")
      print(f"URI: {webhook.uri}")
      print(f"Events: {webhook.subscribed_events}")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI(); // Assumes process.env.GEMINI_API_KEY is set

      async function getWebhook() {
        const webhook = await client.webhooks.get("");

        console.log(`Webhook: ${webhook.name}`);
        console.log(`URI: ${webhook.uri}`);
        console.log(`Events: ${webhook.subscribed_events}`);
      }

      await getWebhook();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.webhooks.Webhook;
      import java.util.Collections;

      Client client = new Client();

      Webhook webhook = client.webhooks.get("<your_webhook_id>").webhook().get();

      System.out.println("Webhook: " + webhook.name().orElse(""));
      System.out.println("URI: " + webhook.uri().orElse(""));
      System.out.println("Events: " + webhook.subscribedEvents().orElse(Collections.emptyList()));
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Webhooks.Get(ctx, operations.GetWebhookRequest{
              ID: "<your_webhook_id>",
          })
          if err != nil {
              log.Fatal(err)
          }

          webhook := res.Webhook
          if webhook.Name != nil {
              fmt.Printf("Webhook: %s\n", *webhook.Name)
          }
          fmt.Printf("URI: %s\n", webhook.URI)
          fmt.Printf("Events: %v\n", webhook.SubscribedEvents)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;

      var client = new Client();

      var webhook = (await client.Webhooks.GetAsync("<your_webhook_id>")).Webhook!;

      Console.WriteLine($"Webhook: {webhook.Name}");
      Console.WriteLine($"URI: {webhook.Uri}");
      Console.WriteLine($"Events: {string.Join(", ", webhook.SubscribedEvents ?? [])}");
      ```


=== "REST"

      ```shell
      curl -X GET \
        "https://generativelanguage.googleapis.com/v1/webhooks/<your_webhook_id>" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```

=== "CLI"

      ```bash
      gemini-api webhooks get YOUR_WEBHOOK_ID
      ```


### 列出 webhook {#list-webhooks}

列出目前專案已設定的所有 webhook，並可選擇分頁。


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      webhooks = client.webhooks.list()

      for wh in webhooks:
          print(f"{wh.id}: {wh.name} -> {wh.uri}")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI();

      async function listWebhooks() {
        const webhooks = await client.webhooks.list();

        for (const wh of webhooks.webhooks || []) {
          console.log(`${wh.id}: ${wh.name} -> ${wh.uri}`);
        }
      }

      await listWebhooks();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.webhooks.Webhook;
      import com.google.genai.gaos.models.webhooks.WebhookListResponse;
      import java.util.Collections;

      Client client = new Client();

      WebhookListResponse response =
          client.webhooks.listDirect().webhookListResponse().orElse(new WebhookListResponse());

      for (Webhook wh : response.webhooks().orElse(Collections.emptyList())) {
        System.out.println(
            wh.id().orElse("") + ": " + wh.name().orElse("") + " -> " + wh.uri().orElse(""));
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
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Webhooks.List(ctx, operations.ListWebhooksRequest{})
          if err != nil {
              log.Fatal(err)
          }

          if res.WebhookListResponse != nil {
              for _, wh := range res.WebhookListResponse.Webhooks {
                  fmt.Printf("%v: %v -> %s\n", wh.GetID(), wh.GetName(), wh.URI)
              }
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;

      var client = new Client();

      var response = await client.Webhooks.ListAsync();

      foreach (var wh in response.WebhookListResponse?.Webhooks ?? [])
      {
          Console.WriteLine($"{wh.Id}: {wh.Name} -> {wh.Uri}");
      }
      ```


=== "REST"

      ```shell
      curl -X GET \
        "https://generativelanguage.googleapis.com/v1/webhooks" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```

=== "CLI"

      ```bash
      gemini-api webhooks list
      ```


### 更新 webhook {#update-webhook}

更新既有 webhook 的屬性，例如顯示名稱、目標 URI 或訂閱的事件。


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      updated_webhook = client.webhooks.update(
          id="",
          subscribed_events=["batch.succeeded", "batch.failed", "batch.cancelled"],
      )

      print(f"Updated webhook: {updated_webhook.name}")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI();

      async function updateWebhook() {
        const updatedWebhook = await client.webhooks.update(
          "",
          {
            subscribed_events: ["batch.succeeded", "batch.failed", "batch.cancelled"],
          }
        );

        console.log(`Updated webhook: ${updatedWebhook.name}`);
      }

      await updateWebhook();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.webhooks.Webhook;
      import com.google.genai.gaos.models.webhooks.WebhookUpdate;
      import com.google.genai.gaos.models.webhooks.WebhookUpdateSubscribedEvent;
      import java.util.Arrays;

      Client client = new Client();

      WebhookUpdate updateBody =
          WebhookUpdate.builder()
              .subscribedEvents(
                  Arrays.asList(
                      WebhookUpdateSubscribedEvent.BATCH_SUCCEEDED,
                      WebhookUpdateSubscribedEvent.BATCH_FAILED,
                      WebhookUpdateSubscribedEvent.of("batch.cancelled")))
              .build();

      Webhook updatedWebhook =
          client.webhooks
              .update()
              .id("<your_webhook_id>")
              .updateMask("subscribed_events")
              .body(updateBody)
              .call()
              .webhook()
              .get();

      System.out.println("Updated webhook: " + updatedWebhook.name().orElse(""));
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/operations"
          "google.golang.org/genai/interactions/models/webhooks"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Webhooks.Update(ctx, operations.UpdateWebhookRequest{
              ID:         "<your_webhook_id>",
              UpdateMask: genai.Ptr("subscribed_events"),
              Body: &webhooks.WebhookUpdate{
                  SubscribedEvents: []webhooks.WebhookUpdateSubscribedEvent{
                      webhooks.WebhookUpdateSubscribedEventBatchSucceeded,
                      webhooks.WebhookUpdateSubscribedEventBatchFailed,
                      webhooks.WebhookUpdateSubscribedEvent("batch.cancelled"),
                  },
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Webhook.Name != nil {
              fmt.Printf("Updated webhook: %s\n", *res.Webhook.Name)
          }
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Requests;
      using Google.GenAI.Interactions.Models.Webhooks;

      var client = new Client();

      var updatedWebhook = (await client.Webhooks.UpdateAsync(
          "<your_webhook_id>",
          new WebhookUpdate
          {
              SubscribedEvents = new List<WebhookUpdateSubscribedEvent>
              {
                  WebhookUpdateSubscribedEvent.BatchSucceeded,
                  WebhookUpdateSubscribedEvent.BatchFailed,
                  WebhookUpdateSubscribedEvent.Of("batch.cancelled"),
              },
          },
          new UpdateWebhookOptions { UpdateMask = "subscribed_events" })).Webhook!;

      Console.WriteLine($"Updated webhook: {updatedWebhook.Name}");
      ```


=== "REST"

      ```shell
      curl -X PATCH \
        "https://generativelanguage.googleapis.com/v1/webhooks/<your_webhook_id>" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
          "subscribed_events": ["batch.succeeded", "batch.failed", "batch.cancelled"]
        }'
      ```

=== "CLI"

      ```bash
      gemini-api webhooks update YOUR_WEBHOOK_ID \
        --subscribed-events '["batch.succeeded","batch.failed","batch.expired"]'
      ```


### 刪除 webhook {#delete-webhook}

將 webhook 端點從專案中移除，該端點之後便不再接收事件傳遞。


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      client.webhooks.delete(id="")

      print("Webhook deleted.")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI();

      async function deleteWebhook() {
        await client.webhooks.delete("");

        console.log("Webhook deleted.");
      }

      await deleteWebhook();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;

      Client client = new Client();

      client.webhooks.delete("<your_webhook_id>");

      System.out.println("Webhook deleted.");
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          _, err = client.Webhooks.Delete(ctx, operations.DeleteWebhookRequest{
              ID: "<your_webhook_id>",
          })
          if err != nil {
              log.Fatal(err)
          }

          fmt.Println("Webhook deleted.")
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;

      var client = new Client();

      await client.Webhooks.DeleteAsync("<your_webhook_id>");

      Console.WriteLine("Webhook deleted.");
      ```


=== "REST"

      ```shell
      curl -X DELETE \
        "https://generativelanguage.googleapis.com/v1/webhooks/<your_webhook_id>" \
        -H "x-goog-api-key: $GEMINI_API_KEY"
      ```

=== "CLI"

      ```bash
      gemini-api webhooks delete YOUR_WEBHOOK_ID
      ```


### 輪替簽署密鑰 {#rotate-signing-secret}

輪替 webhook 的簽署密鑰。您可以設定先前有效的密鑰是立即撤銷，或在 24 小時寬限期後才撤銷。

**重要**：新的簽署密鑰在輪替時只會回傳**一次**。請先將它安全儲存，再更新您的驗證邏輯。


=== "Python"

      ```python
      from google import genai
      from google.genai import types

      client = genai.Client()

      response = client.webhooks.rotate_signing_secret(
          id="",
          revocation_behavior="revoke_previous_secrets_after_h24",
      )

      # Store response.secret securely, then update your server's verification config
      print("New signing secret generated. Update your server configuration.")
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI();

      async function rotateSigningSecret() {
        const response = await client.webhooks.rotateSigningSecret(
          "",
          {
            revocation_behavior: "revoke_previous_secrets_after_h24",
          }
        );

        // Store response.secret securely, then update your server's verification config
        console.log("New signing secret generated. Update your server configuration.");
      }

      await rotateSigningSecret();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.webhooks.RevocationBehavior;
      import com.google.genai.gaos.models.webhooks.RotateSigningSecretRequest;
      import com.google.genai.gaos.models.webhooks.WebhookRotateSigningSecretResponse;

      Client client = new Client();

      RotateSigningSecretRequest requestBody =
          RotateSigningSecretRequest.builder()
              .revocationBehavior(RevocationBehavior.REVOKE_PREVIOUS_SECRETS_AFTER_H24)
              .build();

      WebhookRotateSigningSecretResponse response =
          client.webhooks
              .rotateSigningSecret()
              .id("<your_webhook_id>")
              .body(requestBody)
              .call()
              .webhookRotateSigningSecretResponse()
              .get();

      // Store response.secret() securely, then update your server's verification config
      String newSecret = response.secret().orElse("");
      System.out.println("New signing secret generated. Update your server configuration.");
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/operations"
          "google.golang.org/genai/interactions/models/webhooks"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Webhooks.RotateSigningSecret(ctx, operations.RotateSigningSecretRequest{
              ID: "<your_webhook_id>",
              Body: &webhooks.RotateSigningSecretRequest{
                  RevocationBehavior: webhooks.RevocationBehaviorRevokePreviousSecretsAfterH24.ToPointer(),
              },
          })
          if err != nil {
              log.Fatal(err)
          }

          // Store res.WebhookRotateSigningSecretResponse.GetSecret() securely, then update your server's verification config
          _ = res.WebhookRotateSigningSecretResponse.GetSecret()
          fmt.Println("New signing secret generated. Update your server configuration.")
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Webhooks;

      var client = new Client();

      var response = (await client.Webhooks.RotateSigningSecretAsync(
          "<your_webhook_id>",
          new RotateSigningSecretRequest
          {
              RevocationBehavior = RevocationBehavior.RevokePreviousSecretsAfterH24,
          })).WebhookRotateSigningSecretResponse!;

      // Store response.Secret securely, then update your server's verification config
      var newSecret = response.Secret;
      Console.WriteLine("New signing secret generated. Update your server configuration.");
      ```


=== "REST"

      ```shell
      curl -X POST \
        "https://generativelanguage.googleapis.com/v1/webhooks/<your_webhook_id>:rotateSigningSecret" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -d '{
          "revocation_behavior": "revoke_previous_secrets_after_h24"
        }'
      ```

=== "CLI"

      ```bash
      gemini-api webhooks rotate-signing-secret YOUR_WEBHOOK_ID \
        --revocation-behavior revoke_previous_secrets_after_h24
      ```


### 在伺服器上處理 webhook 請求 {#handle-webhook-requests}

當您訂閱的事件發生時，您的 webhook URL 會收到 HTTP POST 請求。您的端點必須在數秒內回應 2xx 狀態碼，以免觸發重試。為確保傳遞成功，Gemini API 會以指數退避方式，在 24 小時內自動重試失敗的請求。

Gemini 在安全標頭方面嚴格遵循 [Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks) 規格。請在伺服器上使用已簽署的標頭簽章，以及您儲存的靜態簽署密鑰來驗證 payload。payload 的相關資訊請參閱 [Webhook 信封結構](/docs/webhooks/#webhook-envelope)一節。

以下是以 Flask 作為 HTTP 監聽器的範例：


=== "Python"

      ```python
      # pip install flask standardwebhooks
      import os
      from flask import Flask, request, jsonify
      # Standard verification wrapper for Standard Webhook Headers
      from standardwebhooks.webhooks import Webhook, WebhookVerificationError

      app = Flask(__name__)

      SIGNING_SECRET = os.environ.get('WEBHOOK_SIGNING_SECRET')

      @app.route('/gemini-callback', methods=['POST'])
      def gemini_callback():
          payload = request.get_data(as_text=True)
          headers = request.headers

          try:
              wh = Webhook(SIGNING_SECRET)
              event = wh.verify(payload, headers)
          except WebhookVerificationError as e:
              return jsonify({"error": "Signature invalid"}), 400

          # Process thin payload contents
          if event.get("type") == "batch.succeeded":
              print(f"Batch completed! ID: {event['data']['id']}")
              if event["data"].get("output_file_uri"):
                  # For batch jobs with input file
                  print(f"Batch file: {event['data']['output_file_uri']}")
          elif event.get("type") == "interaction.completed":
              print(f"Interaction completed! ID: {event['data']['id']}")
          elif event.get("type") == "video.generated":
              print(f"Video generated! URI: {event['data']['output_file_uri']}")

          return jsonify({"status": "received"}), 200

      if __name__ == "__main__":
          app.run(port=8000)
      ```

=== "JavaScript"

      ```javascript
      // npm install standardwebhooks
      import { GoogleGenAI } from "@google/genai";
      import { Webhook } from "standardwebhooks";
      import express from "express";

      const app = express();
      const client = new GoogleGenAI();

      // Don't use express.json() because signature verification needs the raw text body
      app.use(express.text({ type: "application/json" }));

      app.post("/gemini-callback", async (req, res) => {
        const payload = req.body;
        const headers = req.headers;

        try {
          const wh = new Webhook(process.env.WEBHOOK_SIGNING_SECRET || "");
          const event = wh.verify(payload, headers);
          console.log(`Event type: ${event.type}, data: ${JSON.stringify(event.data)}`);

                // Process thin payload contents
                if (event.type === "batch.succeeded") {
                    console.log(`Batch completed! ID: ${event.data.id}`);
                    if (event.data.output_file_uri) {
                        // For batch jobs with input file
                        console.log(`Batch file: ${event.data.output_file_uri}`);
                    }
                } else if (event.type === "interaction.completed") {
                    console.log(`Interaction completed! ID: ${event.data.id}`);
                } else if (event.type === "video.generated") {
                    console.log(`Video generated! URI: ${event.data.output_file_uri}`);
                }

                res.status(200).json({ status: "received" });
            } catch (e) {
                console.error("Webhook verification failed:", e);
                res.status(400).send("Invalid signature");
            }
      });

      app.listen(8000, () => {
        console.log("Webhook server is running on port 8000");
      });
      ```

=== "Java"

      ```java
      import com.sun.net.httpserver.HttpServer;
      import java.io.OutputStream;
      import java.net.InetSocketAddress;
      import java.nio.charset.StandardCharsets;
      import java.util.Base64;
      import java.util.regex.Matcher;
      import java.util.regex.Pattern;
      import javax.crypto.Mac;
      import javax.crypto.spec.SecretKeySpec;

      String signingSecret = System.getenv("WEBHOOK_SIGNING_SECRET");

      HttpServer server = HttpServer.create(new InetSocketAddress(8000), 0);
      server.createContext(
          "/gemini-callback",
          exchange -> {
            String payload =
                new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
            String msgId = exchange.getRequestHeaders().getFirst("webhook-id");
            String msgTimestamp = exchange.getRequestHeaders().getFirst("webhook-timestamp");
            String msgSignature = exchange.getRequestHeaders().getFirst("webhook-signature");

            try {
              String toSign = msgId + "." + msgTimestamp + "." + payload;
              Mac mac = Mac.getInstance("HmacSHA256");
              byte[] secretBytes =
                  Base64.getDecoder().decode(signingSecret.replaceFirst("^whsec_", ""));
              mac.init(new SecretKeySpec(secretBytes, "HmacSHA256"));
              String expectedSig =
                  "v1,"
                      + Base64.getEncoder()
                          .encodeToString(mac.doFinal(toSign.getBytes(StandardCharsets.UTF_8)));

              if (msgSignature == null || !msgSignature.contains(expectedSig)) {
                byte[] resp = "{\"error\": \"Signature invalid\"}".getBytes(StandardCharsets.UTF_8);
                exchange.sendResponseHeaders(400, resp.length);
                try (OutputStream os = exchange.getResponseBody()) {
                  os.write(resp);
                }
                return;
              }

              Matcher typeMatcher = Pattern.compile("\"type\"\\s*:\\s*\"([^\"]+)\"").matcher(payload);
              String type = typeMatcher.find() ? typeMatcher.group(1) : "";

              Matcher idMatcher = Pattern.compile("\"id\"\\s*:\\s*\"([^\"]+)\"").matcher(payload);
              String id = idMatcher.find() ? idMatcher.group(1) : "";

              Matcher uriMatcher =
                  Pattern.compile("\"output_file_uri\"\\s*:\\s*\"([^\"]+)\"").matcher(payload);
              String outputFileUri = uriMatcher.find() ? uriMatcher.group(1) : "";

              if ("batch.succeeded".equals(type)) {
                System.out.println("Batch completed! ID: " + id);
                if (!outputFileUri.isEmpty()) {
                  System.out.println("Batch file: " + outputFileUri);
                }
              } else if ("interaction.completed".equals(type)) {
                System.out.println("Interaction completed! ID: " + id);
              } else if ("video.generated".equals(type)) {
                System.out.println("Video generated! URI: " + outputFileUri);
              }

              byte[] resp = "{\"status\": \"received\"}".getBytes(StandardCharsets.UTF_8);
              exchange.sendResponseHeaders(200, resp.length);
              try (OutputStream os = exchange.getResponseBody()) {
                os.write(resp);
              }
            } catch (Exception e) {
              exchange.sendResponseHeaders(400, -1);
            }
          });
      server.start();
      ```

=== "Go"

      ```go
      package main

      import (
          "crypto/hmac"
          "crypto/sha256"
          "encoding/base64"
          "encoding/json"
          "fmt"
          "io"
          "log"
          "net/http"
          "os"
          "strings"

      )

      func main() {
          signingSecret := os.Getenv("WEBHOOK_SIGNING_SECRET")

          http.HandleFunc("/gemini-callback", func(w http.ResponseWriter, r *http.Request) {
              payloadBytes, err := io.ReadAll(r.Body)
              if err != nil {
                  http.Error(w, `{"error": "Failed to read body"}`, http.StatusBadRequest)
                  return
              }
              payload := string(payloadBytes)
              msgID := r.Header.Get("webhook-id")
              msgTimestamp := r.Header.Get("webhook-timestamp")
              msgSignature := r.Header.Get("webhook-signature")

              secretBytes, err := base64.StdEncoding.DecodeString(strings.TrimPrefix(signingSecret, "whsec_"))
              if err != nil {
                  http.Error(w, `{"error": "Invalid secret"}`, http.StatusBadRequest)
                  return
              }

              toSign := fmt.Sprintf("%s.%s.%s", msgID, msgTimestamp, payload)
              mac := hmac.New(sha256.New, secretBytes)
              mac.Write([]byte(toSign))
              expectedSig := "v1," + base64.StdEncoding.EncodeToString(mac.Sum(nil))

              if msgSignature == "" || !strings.Contains(msgSignature, expectedSig) {
                  http.Error(w, `{"error": "Signature invalid"}`, http.StatusBadRequest)
                  return
              }

              var event struct {
                  Type string `json:"type"`
                  Data struct {
                      ID            string `json:"id"`
                      OutputFileURI string `json:"output_file_uri"`
                  } `json:"data"`
              }
              _ = json.Unmarshal(payloadBytes, &event)

              switch event.Type {
              case "batch.succeeded":
                  fmt.Printf("Batch completed! ID: %s\n", event.Data.ID)
                  if event.Data.OutputFileURI != "" {
                      fmt.Printf("Batch file: %s\n", event.Data.OutputFileURI)
                  }
              case "interaction.completed":
                  fmt.Printf("Interaction completed! ID: %s\n", event.Data.ID)
              case "video.generated":
                  fmt.Printf("Video generated! URI: %s\n", event.Data.OutputFileURI)
              }

              w.Header().Set("Content-Type", "application/json")
              w.WriteHeader(http.StatusOK)
              _, _ = w.Write([]byte(`{"status": "received"}`))
          })

          log.Fatal(http.ListenAndServe(":8000", nil))
      }
      ```

=== "C#"

      ```csharp
      using System.Globalization;
      using System.Security.Cryptography;
      using System.Text;
      using System.Text.Json;

      var builder = WebApplication.CreateBuilder(args);
      var app = builder.Build();
      var signingSecret = Environment.GetEnvironmentVariable("WEBHOOK_SIGNING_SECRET");
      if (string.IsNullOrWhiteSpace(signingSecret))
      {
          throw new InvalidOperationException("WEBHOOK_SIGNING_SECRET is not set.");
      }
      var secretBytes = Convert.FromBase64String(
          signingSecret.StartsWith("whsec_") ? signingSecret["whsec_".Length..] : signingSecret);

      app.MapPost("/gemini-callback", async (HttpRequest request) =>
      {
          using var reader = new StreamReader(request.Body);
          var payload = await reader.ReadToEndAsync();

          var msgId = request.Headers["webhook-id"].ToString();
          var msgTimestamp = request.Headers["webhook-timestamp"].ToString();
          var msgSignature = request.Headers["webhook-signature"].ToString();

          if (string.IsNullOrEmpty(msgId) || string.IsNullOrEmpty(msgTimestamp) || string.IsNullOrEmpty(msgSignature))
          {
              return Results.BadRequest(new { error = "Missing webhook headers" });
          }

          var now = DateTimeOffset.UtcNow.ToUnixTimeSeconds();
          if (!long.TryParse(msgTimestamp, NumberStyles.Integer, CultureInfo.InvariantCulture, out var timestampSeconds) ||
              timestampSeconds < now - 300 || timestampSeconds > now + 300)
          {
              return Results.BadRequest(new { error = "Timestamp outside tolerance" });
          }

          using var hmac = new HMACSHA256(secretBytes);
          var toSign = Encoding.UTF8.GetBytes($"{msgId}.{msgTimestamp}.{payload}");
          var expectedBytes = hmac.ComputeHash(toSign);

          var isValid = false;
          foreach (var part in msgSignature.Split(' ', StringSplitOptions.RemoveEmptyEntries))
          {
              if (!part.StartsWith("v1,")) continue;
              try
              {
                  var sigBytes = Convert.FromBase64String(part["v1,".Length..]);
                  if (CryptographicOperations.FixedTimeEquals(sigBytes, expectedBytes))
                  {
                      isValid = true;
                      break;
                  }
              }
              catch (FormatException)
              {
              }
          }

          if (!isValid)
          {
              return Results.BadRequest(new { error = "Signature invalid" });
          }

          using var doc = JsonDocument.Parse(payload);
          var eventType = doc.RootElement.GetProperty("type").GetString();
          var data = doc.RootElement.GetProperty("data");

          if (eventType == "batch.succeeded")
          {
              Console.WriteLine($"Batch completed! ID: {data.GetProperty("id").GetString()}");
              if (data.TryGetProperty("output_file_uri", out var uri))
              {
                  Console.WriteLine($"Batch file: {uri.GetString()}");
              }
          }
          else if (eventType == "interaction.completed")
          {
              Console.WriteLine($"Interaction completed! ID: {data.GetProperty("id").GetString()}");
          }
          else if (eventType == "video.generated")
          {
              Console.WriteLine($"Video generated! URI: {data.GetProperty("output_file_uri").GetString()}");
          }

          return Results.Ok(new { status = "received" });
      });

      app.Run("http://localhost:8000");
      ```



## 動態 webhook {#dynamic-webhooks}

動態 webhook 可將 webhook 端點綁定到**特定請求設定**，非常適合代理協調佇列。動態 webhook 採用非對稱公鑰 JWKS 簽章，而非對稱密鑰。

### 提交動態請求 {#submit-dynamic-request}

觸發非同步工作（例如建立 Batch）時，加入 `webhook_config`。


=== "Python"

      ```python
      # This will only work for SDK newer than 2.0.0
      from google import genai

      client = genai.Client()

      response = client.interactions.create(
          model='gemini-4-hydrogen',
          input='Tell me a short joke about programming.',
          background=True, # Required when webhook_config is specified
          webhook_config={
              'uris': ["https://my-api.com/gemini-webhook-dynamic"],
              'user_metadata': {"job_group": "nightly-eval", "priority": "high"}
          }
      )

      print(f"Interaction created! ID: {response.id}")
      print(f"Status: {response.status}")
      ```

=== "JavaScript"

      ```javascript
      // This will only work for SDK newer than 2.0.0
      import { GoogleGenAI } from "@google/genai";

      const client = new GoogleGenAI();

      async function createInteractionWithWebhook() {
        const response = await client.interactions.create({
          model: "gemini-4-hydrogen",
          input: "Tell me a short joke about programming.",
          background: true, // Required when webhook_config is specified
          webhook_config: {
            uris: ["https://my-api.com/gemini-webhook-dynamic"],
            user_metadata: { job_group: "nightly-eval", priority: "high" },
          },
        });

        console.log(`Interaction created! ID: ${response.id}`);
        console.log(`Status: ${response.status}`);
      }

      await createInteractionWithWebhook();
      ```

=== "Java"

      ```java
      import com.google.genai.Client;
      import com.google.genai.gaos.models.interactions.CreateModelInteraction;
      import com.google.genai.gaos.models.interactions.Interaction;
      import com.google.genai.gaos.models.interactions.InteractionStatus;
      import com.google.genai.gaos.models.interactions.InteractionsInput;
      import com.google.genai.gaos.models.interactions.WebhookConfig;
      import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
      import java.util.Arrays;
      import java.util.HashMap;
      import java.util.Map;

      Client client = new Client();

      Map<String, Object> userMetadata = new HashMap<>();
      userMetadata.put("job_group", "nightly-eval");
      userMetadata.put("priority", "high");

      WebhookConfig webhookConfig =
          WebhookConfig.builder()
              .uris(Arrays.asList("https://my-api.com/gemini-webhook-dynamic"))
              .userMetadata(userMetadata)
              .build();

      CreateModelInteraction params =
          CreateModelInteraction.builder()
              .model("gemini-4-hydrogen")
              .input(InteractionsInput.of("Tell me a short joke about programming."))
              .background(true) // Required when webhookConfig is specified
              .webhookConfig(webhookConfig)
              .build();

      Interaction response =
          client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

      System.out.println("Interaction created! ID: " + response.id().orElse(""));
      System.out.println(
          "Status: " + response.status().map(InteractionStatus::value).orElse(""));
      ```

=== "Go"

      ```go
      package main

      import (
          "context"
          "fmt"
          "log"

          "google.golang.org/genai"
          "google.golang.org/genai/interactions/models/interactions"
          "google.golang.org/genai/interactions/models/operations"
      )

      func main() {
          ctx := context.Background()
          client, err := genai.NewClient(ctx, nil)
          if err != nil {
              log.Fatal(err)
          }

          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:      interactions.Model("gemini-4-hydrogen"),
                  Input:      interactions.NewInteractionsInput("Tell me a short joke about programming."),
                  Background: genai.Ptr(true), // Required when WebhookConfig is specified
                  WebhookConfig: &interactions.WebhookConfig{
                      Uris: []string{"https://my-api.com/gemini-webhook-dynamic"},
                      UserMetadata: map[string]any{
                          "job_group": "nightly-eval",
                          "priority":  "high",
                      },
                  },
              }),
          })
          if err != nil {
              log.Fatal(err)
          }

          if res.Interaction.ID != nil {
              fmt.Printf("Interaction created! ID: %s\n", *res.Interaction.ID)
          }
          fmt.Printf("Status: %s\n", res.Interaction.Status)
      }
      ```

=== "C#"

      ```csharp
      using Google.GenAI;
      using Google.GenAI.Interactions.Models.Interactions;

      var client = new Client();

      var interaction = (await client.Interactions.CreateAsync(new CreateModelInteraction
      {
          Model = "gemini-4-hydrogen",
          Input = InteractionsInput.CreateStr("Tell me a short joke about programming."),
          Background = true, // Required when WebhookConfig is specified
          WebhookConfig = new WebhookConfig
          {
              Uris = new List<string> { "https://my-api.com/gemini-webhook-dynamic" },
              UserMetadata = new Dictionary<string, object>
              {
                  ["job_group"] = "nightly-eval",
                  ["priority"] = "high",
              },
          },
      })).Interaction!;

      Console.WriteLine($"Interaction created! ID: {interaction.Id}");
      Console.WriteLine($"Status: {interaction.Status}");
      ```


=== "REST"

      ```shell
      # Specifies the API revision to avoid breaking changes when they become default
      curl -X POST \
        "https://generativelanguage.googleapis.com/v1/interactions" \
        -H "Content-Type: application/json" \
        -H "x-goog-api-key: $GEMINI_API_KEY" \
        -H "Api-Revision: 2026-05-20" \
        -d '{
          "model": "gemini-4-hydrogen",
          "input": "Tell me a short joke about programming.",
          "background": true,
          "webhook_config": {
            "uris": ["https://my-api.com/gemini-webhook-dynamic"],
            "user_metadata": {"job_group": "nightly-eval", "priority": "high"}
          }
        }'
      ```

=== "CLI"

      ```bash
      gemini-api agent run "Tell me a short joke about programming." \
        -m gemini-4-hydrogen \
        --background --stream=false \
        --body '{"webhook_config": {
          "uris": ["https://my-api.com/gemini-webhook-dynamic"],
          "user_metadata": {"job_group": "nightly-eval", "priority": "high"}
        }}'
      ```


### 驗證動態簽章（JWKS）{#verify-dynamic-signatures}

Gemini 使用 Ed25519 為動態 webhook 請求簽章，並將簽章以 `v1a,<signature>` 格式放入 `Webhook-Signature` 標頭。Gemini 簽署的原始訊息 payload 由 `Webhook-Id` 標頭、`Webhook-Timestamp` 標頭與未解析的請求主體組成：`${webhook_id}.${webhook_timestamp}.${raw_body}`。請注意，`Webhook-Id` 與 `Webhook-Timestamp` 是 HTTP 標頭，不同於 JSON payload 信封中的 `id` 與 `timestamp` 欄位。

金鑰輪替期間，Gemini 會在 `Webhook-Signature` 標頭中放入多個以空白分隔的簽章。由於標頭與金鑰都未指定 Key ID（`kid`），您的監聽器必須逐一以金鑰集中的每把公開金鑰嘗試驗證，直到其中一把成功為止。另外請注意，標頭中的簽章使用標準 Base64 編碼，而 JWKS 中的公開金鑰座標（`x`）則使用無填充的 Base64url 編碼。

若要驗證動態 webhook 請求，請執行下列步驟：

1. 將 `Webhook-Timestamp` 標頭與目前時間比對，拒絕超出 5 分鐘容許範圍的請求。
2. 從 `Webhook-Signature` 標頭擷取所有 `v1a,` 簽章，並以標準 Base64 解碼。
3. 從 Gemini API 的 [JSON Web Key Set（JWKS）端點](https://generativelanguage.googleapis.com/.well-known/jwks.json)（`kty: OKP`、`crv: Ed25519`、`alg: EdDSA`）取得公開金鑰，並在本機以較短的存活時間（TTL）快取金鑰。
4. 以公開金鑰驗證 `${webhook_id}.${webhook_timestamp}.${raw_body}` 上的 Ed25519 簽章。


=== "Python"

      ```python
      # pip install cryptography flask requests
      import base64
      import json
      import time
      from cryptography.hazmat.primitives.asymmetric import ed25519
      from flask import Flask, jsonify, request
      import requests

      app = Flask(__name__)

      JWKS_URI = "https://generativelanguage.googleapis.com/.well-known/jwks.json"
      CACHE_TTL_SECONDS = 300
      _cached_keys = []
      _cache_expires_at = 0


      def get_public_keys():
        """Fetch public Ed25519 keys from the Gemini JWKS endpoint with caching."""
        global _cached_keys, _cache_expires_at
        now = time.time()
        if _cached_keys and now < _cache_expires_at:
          return _cached_keys

        response = requests.get(JWKS_URI, timeout=10)
        response.raise_for_status()
        jwks = response.json()
        keys = []
        for key in jwks.get("keys", []):
          if key.get("kty") == "OKP" and key.get("crv") == "Ed25519":
            x = key.get("x", "")
            # Add padding for urlsafe base64 decoding if required
            x += "=" * ((4 - len(x) % 4) % 4)
            key_bytes = base64.urlsafe_b64decode(x)
            keys.append(ed25519.Ed25519PublicKey.from_public_bytes(key_bytes))
        _cached_keys = keys
        _cache_expires_at = now + CACHE_TTL_SECONDS
        return keys


      def verify_signature(
          webhook_id, timestamp, raw_body, signature_header, keys
      ):
        # Reject timestamps outside the 5-minute tolerance window
        now = int(time.time())
        if abs(now - int(timestamp)) > 300:
          raise ValueError("Timestamp outside tolerance window")

        message = f"{webhook_id}.{timestamp}.{raw_body}".encode("utf-8")

        # Extract v1a signatures (signatures may be space-separated)
        signatures = []
        for part in signature_header.split(" "):
          if part.startswith("v1a,"):
            sig_b64 = part[4:]
            signatures.append(base64.b64decode(sig_b64))

        if not signatures:
          raise ValueError("No v1a signatures found in header")

        for pub_key in keys:
          for sig in signatures:
            try:
              pub_key.verify(sig, message)
              return True
            except Exception:
              continue
        return False


      @app.route("/gemini-webhook-dynamic", methods=["POST"])
      def dynamic_handler():
        webhook_id = request.headers.get("Webhook-Id")
        timestamp = request.headers.get("Webhook-Timestamp")
        signature = request.headers.get("Webhook-Signature")
        raw_body = request.get_data(as_text=True)

        if not all([webhook_id, timestamp, signature]):
          return jsonify({"error": "Missing required webhook headers"}), 400

        try:
          keys = get_public_keys()
        except requests.RequestException:
          return jsonify({"error": "Failed to fetch public keys"}), 502

        try:
          if not verify_signature(
              webhook_id, timestamp, raw_body, signature, keys
          ):
            return jsonify({"error": "Invalid webhook signature"}), 400
        except Exception:
          return jsonify({"error": "Invalid webhook signature"}), 400

        # Parse the verified JSON payload
        try:
          event = json.loads(raw_body)
        except json.JSONDecodeError:
          return jsonify({"error": "Invalid JSON body"}), 400

        print(f"Verified dynamic webhook payload: {event.get('type')}")
        return jsonify({"status": "received"}), 200


      if __name__ == "__main__":
        app.run(port=8000)
      ```

=== "JavaScript"

      ```javascript
      // npm install express
      import crypto from "crypto";
      import express from "express";

      const app = express();
      // Signature verification requires the raw text body
      app.use(express.text({ type: "application/json" }));

      const JWKS_URI =
        "https://generativelanguage.googleapis.com/.well-known/jwks.json";
      const CACHE_TTL_MS = 5 * 60 * 1000;
      let cachedKeys = [];
      let cacheExpiresAt = 0;

      async function getPublicKeys() {
        const now = Date.now();
        if (cachedKeys.length > 0 && now < cacheExpiresAt) {
          return cachedKeys;
        }

        const response = await fetch(JWKS_URI);
        if (!response.ok) {
          throw new Error(`Failed to fetch JWKS: ${response.statusText}`);
        }
        const jwks = await response.json();
        const keys = [];
        for (const key of jwks.keys || []) {
          if (key.kty === "OKP" && key.crv === "Ed25519") {
            keys.push(
              crypto.createPublicKey({
                key: {
                  kty: "OKP",
                  crv: "Ed25519",
                  x: key.x,
                },
                format: "jwk",
              })
            );
          }
        }
        cachedKeys = keys;
        cacheExpiresAt = now + CACHE_TTL_MS;
        return keys;
      }

      function verifySignature(webhookId, timestamp, rawBody, signatureHeader, keys) {
        // Reject timestamps outside the 5-minute tolerance window
        const now = Math.floor(Date.now() / 1000);
        const ts = Number(timestamp);
        if (!Number.isInteger(ts) || Math.abs(now - ts) > 300) {
          throw new Error("Timestamp outside tolerance window");
        }

        const message = Buffer.from(`${webhookId}.${timestamp}.${rawBody}`, "utf8");

        // Extract all v1a signatures (signatures may be space-separated)
        const signatures = signatureHeader
          .split(" ")
          .filter((part) => part.startsWith("v1a,"))
          .map((part) => Buffer.from(part.slice(4), "base64"));

        if (signatures.length === 0) {
          throw new Error("No v1a signatures found in header");
        }

        for (const pubKey of keys) {
          for (const sig of signatures) {
            if (crypto.verify(null, message, pubKey, sig)) {
              return true;
            }
          }
        }
        return false;
      }

      app.post("/gemini-webhook-dynamic", async (req, res) => {
        const webhookId = req.headers["webhook-id"];
        const timestamp = req.headers["webhook-timestamp"];
        const signature = req.headers["webhook-signature"];
        const rawBody = req.body;

        if (
          !webhookId ||
          !timestamp ||
          !signature ||
          typeof rawBody !== "string"
        ) {
          res.status(400).json({ error: "Missing required webhook headers" });
          return;
        }

        let keys;
        try {
          keys = await getPublicKeys();
        } catch (err) {
          res.status(502).json({ error: "Failed to fetch public keys" });
          return;
        }

        try {
          if (!verifySignature(webhookId, timestamp, rawBody, signature, keys)) {
            res.status(400).json({ error: "Invalid webhook signature" });
            return;
          }
        } catch (err) {
          res.status(400).json({ error: "Invalid webhook signature" });
          return;
        }

        let event;
        try {
          event = JSON.parse(rawBody);
        } catch (err) {
          res.status(400).json({ error: "Invalid JSON body" });
          return;
        }

        console.log("Verified dynamic webhook payload:", event.type);
        res.status(200).json({ status: "received" });
      });

      app.listen(8000, () => {
        console.log("Webhook server is running on port 8000");
      });
      ```

=== "Java"

      ```java
      import com.sun.net.httpserver.HttpServer;
      import java.io.InputStream;
      import java.io.OutputStream;
      import java.net.InetSocketAddress;
      import java.net.URI;
      import java.nio.charset.StandardCharsets;
      import java.security.KeyFactory;
      import java.security.PublicKey;
      import java.security.Signature;
      import java.security.SignatureException;
      import java.security.spec.X509EncodedKeySpec;
      import java.time.Instant;
      import java.util.ArrayList;
      import java.util.Base64;
      import java.util.List;
      import java.util.regex.Matcher;
      import java.util.regex.Pattern;

      String jwksUri =
          "https://generativelanguage.googleapis.com/.well-known/jwks.json";
      long cacheTtlSeconds = 300;
      List<PublicKey> cachedKeys = new ArrayList<>();
      long[] cacheExpiresAt = new long[] {0};

      HttpServer server = HttpServer.create(new InetSocketAddress(8000), 0);
      server.createContext(
          "/gemini-webhook-dynamic",
          exchange -> {
            String webhookId = exchange.getRequestHeaders().getFirst("Webhook-Id");
            String timestamp =
                exchange.getRequestHeaders().getFirst("Webhook-Timestamp");
            String sigHeader =
                exchange.getRequestHeaders().getFirst("Webhook-Signature");

            if (webhookId == null || timestamp == null || sigHeader == null) {
              byte[] resp =
                  "{\"error\": \"Missing webhook headers\"}"
                      .getBytes(StandardCharsets.UTF_8);
              exchange.sendResponseHeaders(400, resp.length);
              try (OutputStream os = exchange.getResponseBody()) {
                os.write(resp);
              }
              return;
            }

            try {
              long ts = Long.parseLong(timestamp);
              long now = Instant.now().getEpochSecond();
              if (Math.abs(now - ts) > 300) {
                throw new SecurityException("Timestamp outside tolerance window");
              }

              byte[] rawBodyBytes = exchange.getRequestBody().readAllBytes();
              String message =
                  webhookId
                      + "."
                      + timestamp
                      + "."
                      + new String(rawBodyBytes, StandardCharsets.UTF_8);

              List<byte[]> signatures = new ArrayList<>();
              for (String part : sigHeader.split(" ")) {
                if (part.startsWith("v1a,")) {
                  signatures.add(Base64.getDecoder().decode(part.substring(4)));
                }
              }
              if (signatures.isEmpty()) {
                throw new SecurityException("No v1a signatures found in header");
              }

              List<PublicKey> publicKeys = new ArrayList<>();
              synchronized (cachedKeys) {
                if (!cachedKeys.isEmpty() && now < cacheExpiresAt[0]) {
                  publicKeys.addAll(cachedKeys);
                } else {
                  byte[] derPrefix =
                      new byte[] {
                        0x30, 0x2a, 0x30, 0x05, 0x06, 0x03, 0x2b, 0x65, 0x70, 0x03,
                        0x21, 0x00
                      };
                  KeyFactory kf = KeyFactory.getInstance("Ed25519");
                  try (InputStream in = URI.create(jwksUri).toURL().openStream()) {
                    String jwksJson =
                        new String(in.readAllBytes(), StandardCharsets.UTF_8);
                    Matcher objMatcher =
                        Pattern.compile("\\{[^}]+\\}").matcher(jwksJson);
                    Pattern xPattern =
                        Pattern.compile("\"x\"\\s*:\\s*\"([^\"]+)\"");
                    Pattern ktyPattern = Pattern.compile("\"kty\"\\s*:\\s*\"OKP\"");
                    Pattern crvPattern =
                        Pattern.compile("\"crv\"\\s*:\\s*\"Ed25519\"");
                    while (objMatcher.find()) {
                      String obj = objMatcher.group();
                      if (ktyPattern.matcher(obj).find()
                          && crvPattern.matcher(obj).find()) {
                        Matcher xMatcher = xPattern.matcher(obj);
                        if (xMatcher.find()) {
                          byte[] rawPub =
                              Base64.getUrlDecoder().decode(xMatcher.group(1));
                          byte[] der = new byte[derPrefix.length + rawPub.length];
                          System.arraycopy(derPrefix, 0, der, 0, derPrefix.length);
                          System.arraycopy(
                              rawPub, 0, der, derPrefix.length, rawPub.length);
                          publicKeys.add(
                              kf.generatePublic(new X509EncodedKeySpec(der)));
                        }
                      }
                    }
                    cachedKeys.clear();
                    cachedKeys.addAll(publicKeys);
                    cacheExpiresAt[0] = now + cacheTtlSeconds;
                  } catch (Exception fetchErr) {
                    byte[] resp =
                        "{\"error\": \"Failed to fetch public keys\"}"
                            .getBytes(StandardCharsets.UTF_8);
                    exchange.sendResponseHeaders(502, resp.length);
                    try (OutputStream os = exchange.getResponseBody()) {
                      os.write(resp);
                    }
                    return;
                  }
                }
              }

              boolean verified = false;
              for (PublicKey pubKey : publicKeys) {
                for (byte[] sig : signatures) {
                  if (sig.length != 64) {
                    continue;
                  }
                  try {
                    Signature verifier = Signature.getInstance("Ed25519");
                    verifier.initVerify(pubKey);
                    verifier.update(message.getBytes(StandardCharsets.UTF_8));
                    if (verifier.verify(sig)) {
                      verified = true;
                      break;
                    }
                  } catch (SignatureException e) {
                    continue;
                  }
                }
                if (verified) {
                  break;
                }
              }

              if (!verified) {
                throw new SecurityException("Invalid webhook signature");
              }

              System.out.println(
                  "Verified dynamic webhook payload: "
                      + new String(rawBodyBytes, StandardCharsets.UTF_8));
              byte[] resp =
                  "{\"status\": \"received\"}".getBytes(StandardCharsets.UTF_8);
              exchange.sendResponseHeaders(200, resp.length);
              try (OutputStream os = exchange.getResponseBody()) {
                os.write(resp);
              }
            } catch (Exception e) {
              byte[] resp =
                  "{\"error\": \"Invalid webhook signature\"}"
                      .getBytes(StandardCharsets.UTF_8);
              exchange.sendResponseHeaders(400, resp.length);
              try (OutputStream os = exchange.getResponseBody()) {
                os.write(resp);
              }
            }
          });
      server.start();
      ```

=== "Go"

      ```go
      package main

      import (
        "crypto/ed25519"
        "encoding/base64"
        "encoding/json"
        "fmt"
        "io"
        "log"
        "net/http"
        "strconv"
        "strings"
        "sync"
        "time"
      )

      const jwksURI =
        "https://generativelanguage.googleapis.com/.well-known/jwks.json"

      var (
        httpClient = &http.Client{Timeout: 10 * time.Second}
        keyMu      sync.RWMutex
        cachedKeys []ed25519.PublicKey
        cacheExp   time.Time
      )

      func getPublicKeys() ([]ed25519.PublicKey, error) {
        keyMu.RLock()
        if len(cachedKeys) > 0 && time.Now().Before(cacheExp) {
          keys := cachedKeys
          keyMu.RUnlock()
          return keys, nil
        }
        keyMu.RUnlock()

        keyMu.Lock()
        defer keyMu.Unlock()
        if len(cachedKeys) > 0 && time.Now().Before(cacheExp) {
          return cachedKeys, nil
        }

        resp, err := httpClient.Get(jwksURI)
        if err != nil {
          return nil, err
        }
        defer resp.Body.Close()
        if resp.StatusCode != http.StatusOK {
          return nil, fmt.Errorf("JWKS fetch returned status %d", resp.StatusCode)
        }

        jwksBytes, err := io.ReadAll(resp.Body)
        if err != nil {
          return nil, err
        }

        var jwks struct {
          Keys []struct {
            Kty string `json:"kty"`
            Crv string `json:"crv"`
            X   string `json:"x"`
          } `json:"keys"`
        }
        if err := json.Unmarshal(jwksBytes, &jwks); err != nil {
          return nil, err
        }

        var keys []ed25519.PublicKey
        for _, k := range jwks.Keys {
          if k.Kty == "OKP" && k.Crv == "Ed25519" {
            pubKeyBytes, err := base64.RawURLEncoding.DecodeString(k.X)
            if err == nil && len(pubKeyBytes) == ed25519.PublicKeySize {
              keys = append(keys, ed25519.PublicKey(pubKeyBytes))
            }
          }
        }
        cachedKeys = keys
        cacheExp = time.Now().Add(5 * time.Minute)
        return keys, nil
      }

      func main() {
        http.HandleFunc(
            "/gemini-webhook-dynamic",
            func(w http.ResponseWriter, r *http.Request) {
              webhookID := r.Header.Get("Webhook-Id")
              timestampStr := r.Header.Get("Webhook-Timestamp")
              sigHeader := r.Header.Get("Webhook-Signature")

              if webhookID == "" || timestampStr == "" || sigHeader == "" {
                http.Error(
                    w, `{"error": "Missing webhook headers"}`, http.StatusBadRequest)
                return
              }

              ts, err := strconv.ParseInt(timestampStr, 10, 64)
              now := time.Now().Unix()
              if err != nil || now-ts > 300 || ts-now > 300 {
                http.Error(
                    w,
                    `{"error": "Timestamp outside tolerance window"}`,
                    http.StatusBadRequest,
                )
                return
              }

              bodyBytes, err := io.ReadAll(r.Body)
              if err != nil {
                http.Error(
                    w, `{"error": "Failed to read body"}`, http.StatusBadRequest)
                return
              }

              message := fmt.Sprintf(
                  "%s.%s.%s", webhookID, timestampStr, string(bodyBytes))

              var signatures [][]byte
              for _, part := range strings.Split(sigHeader, " ") {
                if strings.HasPrefix(part, "v1a,") {
                  sigBytes, err := base64.StdEncoding.DecodeString(
                      strings.TrimPrefix(part, "v1a,"))
                  if err == nil && len(sigBytes) == ed25519.SignatureSize {
                    signatures = append(signatures, sigBytes)
                  }
                }
              }
              if len(signatures) == 0 {
                http.Error(
                    w,
                    `{"error": "No v1a signatures found in header"}`,
                    http.StatusBadRequest,
                )
                return
              }

              keys, err := getPublicKeys()
              if err != nil {
                http.Error(
                    w,
                    `{"error": "Failed to fetch public keys"}`,
                    http.StatusBadGateway,
                )
                return
              }

              verified := false
              for _, pubKey := range keys {
                for _, sig := range signatures {
                  if ed25519.Verify(pubKey, []byte(message), sig) {
                    verified = true
                    break
                  }
                }
                if verified {
                  break
                }
              }

              if !verified {
                http.Error(
                    w,
                    `{"error": "Invalid webhook signature"}`,
                    http.StatusBadRequest,
                )
                return
              }

              var event struct {
                Type string `json:"type"`
              }
              if err := json.Unmarshal(bodyBytes, &event); err != nil {
                http.Error(
                    w, `{"error": "Invalid JSON body"}`, http.StatusBadRequest)
                return
              }

              fmt.Printf(
                  "Verified dynamic webhook payload: %s\n", event.Type)
              w.Header().Set("Content-Type", "application/json")
              w.WriteHeader(http.StatusOK)
              _, _ = w.Write([]byte(`{"status": "received"}`))
            })

        log.Fatal(http.ListenAndServe(":8000", nil))
      }
      ```

=== "C#"

      ```csharp
      // dotnet add package BouncyCastle.Cryptography
      using System.Globalization;
      using System.Text;
      using System.Text.Json;
      using Org.BouncyCastle.Math.EC.Rfc8032;

      var builder = WebApplication.CreateBuilder(args);
      var app = builder.Build();

      const string jwksUri =
          "https://generativelanguage.googleapis.com/.well-known/jwks.json";
      var cacheTtl = TimeSpan.FromMinutes(5);
      var httpClient = new HttpClient { Timeout = TimeSpan.FromSeconds(10) };

      var jwksLock = new SemaphoreSlim(1, 1);
      IReadOnlyList<byte[]> cachedKeys = Array.Empty<byte[]>();
      var cacheExpiresAt = DateTimeOffset.MinValue;

      static byte[] Base64UrlDecode(string input)
      {
          var s = input.Replace('-', '+').Replace('_', '/');
          return Convert.FromBase64String(s.PadRight(s.Length + (4 - s.Length % 4) % 4, '='));
      }

      async Task<IReadOnlyList<byte[]>> GetPublicKeysAsync()
      {
          await jwksLock.WaitAsync();
          try
          {
              var now = DateTimeOffset.UtcNow;
              if (cachedKeys.Count > 0 && now < cacheExpiresAt)
              {
                  return cachedKeys;
              }

              var jwksJson = await httpClient.GetStringAsync(jwksUri);
              using var jwksDoc = JsonDocument.Parse(jwksJson);
              var keys = new List<byte[]>();
              if (jwksDoc.RootElement.ValueKind == JsonValueKind.Object &&
                  jwksDoc.RootElement.TryGetProperty("keys", out var keysProp) &&
                  keysProp.ValueKind == JsonValueKind.Array)
              {
                  foreach (var key in keysProp.EnumerateArray())
                  {
                      if (key.ValueKind == JsonValueKind.Object &&
                          key.TryGetProperty("kty", out var ktyEl) && ktyEl.ValueKind == JsonValueKind.String && ktyEl.GetString() == "OKP" &&
                          key.TryGetProperty("crv", out var crvEl) && crvEl.ValueKind == JsonValueKind.String && crvEl.GetString() == "Ed25519" &&
                          key.TryGetProperty("x", out var xEl) && xEl.ValueKind == JsonValueKind.String && xEl.GetString() is { Length: > 0 } xStr)
                      {
                          try
                          {
                              var pubKeyBytes = Base64UrlDecode(xStr);
                              if (pubKeyBytes.Length == Ed25519.PublicKeySize)
                              {
                                  keys.Add(pubKeyBytes);
                              }
                          }
                          catch (FormatException)
                          {
                          }
                      }
                  }
              }

              cachedKeys = keys;
              cacheExpiresAt = now.Add(cacheTtl);
              return keys;
          }
          finally
          {
              jwksLock.Release();
          }
      }

      app.MapPost("/gemini-webhook-dynamic", async (HttpRequest request) =>
      {
          var webhookId = request.Headers["Webhook-Id"].ToString();
          var timestamp = request.Headers["Webhook-Timestamp"].ToString();
          var sigHeader = request.Headers["Webhook-Signature"].ToString();

          if (string.IsNullOrEmpty(webhookId) ||
              string.IsNullOrEmpty(timestamp) ||
              string.IsNullOrEmpty(sigHeader))
          {
              return Results.BadRequest(new { error = "Missing required webhook headers" });
          }

          // Reject timestamps outside the 5-minute tolerance window
          var now = DateTimeOffset.UtcNow.ToUnixTimeSeconds();
          if (!long.TryParse(timestamp, NumberStyles.Integer, CultureInfo.InvariantCulture, out var ts) ||
              ts < now - 300 || ts > now + 300)
          {
              return Results.BadRequest(new { error = "Timestamp outside tolerance window" });
          }

          using var reader = new StreamReader(request.Body, Encoding.UTF8);
          var rawBody = await reader.ReadToEndAsync();
          var messageBytes = Encoding.UTF8.GetBytes($"{webhookId}.{timestamp}.{rawBody}");

          // Extract all v1a signatures (signatures may be space-separated)
          var signatures = new List<byte[]>();
          foreach (var part in sigHeader.Split(' ', StringSplitOptions.RemoveEmptyEntries))
          {
              if (!part.StartsWith("v1a,", StringComparison.Ordinal)) continue;
              try
              {
                  var sigBytes = Convert.FromBase64String(part["v1a,".Length..]);
                  if (sigBytes.Length == Ed25519.SignatureSize)
                  {
                      signatures.Add(sigBytes);
                  }
              }
              catch (FormatException)
              {
              }
          }

          if (signatures.Count == 0)
          {
              return Results.BadRequest(new { error = "No v1a signatures found in header" });
          }

          IReadOnlyList<byte[]> keys;
          try
          {
              keys = await GetPublicKeysAsync();
          }
          catch (Exception ex) when (ex is HttpRequestException or TaskCanceledException or JsonException)
          {
              return Results.Json(
                  new { error = "Failed to fetch public keys" },
                  statusCode: StatusCodes.Status502BadGateway);
          }

          var verified = false;
          foreach (var pubKey in keys)
          {
              foreach (var sig in signatures)
              {
                  if (Ed25519.Verify(sig, 0, pubKey, 0, messageBytes, 0, messageBytes.Length))
                  {
                      verified = true;
                      break;
                  }
              }
              if (verified) break;
          }

          if (!verified)
          {
              return Results.BadRequest(new { error = "Invalid webhook signature" });
          }

          string? eventType = null;
          try
          {
              using var doc = JsonDocument.Parse(rawBody);
              if (doc.RootElement.ValueKind == JsonValueKind.Object &&
                  doc.RootElement.TryGetProperty("type", out var typeProp) &&
                  typeProp.ValueKind == JsonValueKind.String)
              {
                  eventType = typeProp.GetString();
              }
          }
          catch (JsonException)
          {
              return Results.BadRequest(new { error = "Invalid JSON body" });
          }

          Console.WriteLine($"Verified dynamic webhook payload: {eventType}");
          return Results.Ok(new { status = "received" });
      });

      app.Run("http://localhost:8000");
      ```



## Webhook 信封結構 {#webhook-envelope}

為避免頻寬壅塞，Gemini webhook 採用**精簡 payload** 模型來傳遞資料。每次傳遞會送出包含狀態詳細資訊與結果指標的快照，而不是原始輸出檔案本身。

以下是 payload 格式範例：

```json
{
  "type": "batch.succeeded",
  "version": "v1",
  "timestamp": "2026-01-22T12:00:00Z",
  "data": {
    "id": "batch_123456",
    "output_file_uri": "gs://my-bucket/results.jsonl"
  }
}
```

## 事件目錄參考 {#event-catalog}

下列事件會由支援的工作觸發：

| 事件類型 | 觸發時機 | Payload 項目（`data`） |
| :--- | :--- | :--- |
| `batch.succeeded` | 處理成功完成。 | `id`、`output_file_uri` |
| `batch.cancelled` | 使用者取消了請求 | `id` |
| `batch.expired` | 批次在 24 小時內尚未處理完成 | `id` |
| `batch.failed` | 批次工作失敗（系統或驗證錯誤）。 | `id`、`error_code`、`error_message` |
| `interaction.requires_action` | 函式呼叫，使用者需要採取行動 | `id` |
| `interaction.completed` | Interactions API 中的 LRO 成功 | `id` |
| `interaction.failed` | Interactions API 中的 LRO 失敗（系統或驗證錯誤）。 | `id`、`error_code`、`error_message` |
| `interaction.cancelled` | Interactions API 中的 LRO 已取消 | `id` |
| `video.generated` | 影片生成 LRO 完成。 | `id`、`output_file_uri`、`file_name` |

## 最佳實務 {#best-practices}

為確保運作可靠且可擴充：

* **嚴格的重放保護檢查**：所有請求都帶有 `webhook-timestamp` 標頭。請務必在伺服器設定層驗證此時間戳記，拒絕超過 **5 分鐘**的 payload（以防範重放攻擊）。

* **快取 JWKS 公開金鑰**：將 JWKS 端點的公開金鑰以較短的 TTL（例如 5 分鐘）快取在記憶體中，以避免網路延遲，並保護您的端點，不致在每個 webhook 到達時都向外擷取而造成放大效應。

* **非同步處理**：一旦偵測到有效簽章，立即回應 `2xx OK`，並在內部將解析操作排入佇列。監聽器占用時間過長會觸發傳遞重試週期。

* **去重複處理**：Standard Webhooks 採用「至少一次」（At-least-once）傳遞。在壅塞程度較高的流程中，請使用一致的 `webhook-id` 標頭來處理可能出現的重複項目。


## 後續步驟 {#whats-next}

* [Batch API](/docs/batch-api/)：運用 webhook 將大流量端點自動化。
