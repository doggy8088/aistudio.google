# 搭配 Gemini API 使用 LiteLLM


### 關於本指南 {#about-this-guide}

  由 Google DeepMind 與 [LiteLLM](https://docs.litellm.ai)（[BerriAI](https://berri.ai)）共同撰寫，他們是開源 [LiteLLM](https://github.com/BerriAI/litellm) AI 閘道與 Python SDK 的維護者。

  

**開始使用 Gemini 建構**

在免費方案上，兩次點選即可產生 Gemini API 金鑰。

[取得 API 金鑰](/apikey)


### 開始之前 {#before-you-start}

  * 一組 Gemini API 金鑰
  * Python 3.10+（供 SDK 使用）
  * Docker（供閘道使用）
  * 一個 Postgres 資料庫

  

**相關指南**

**[LiteLLM Gemini 提供者文件](https://docs.litellm.ai/docs/providers/gemini)**

思考、接地、快取與多模態輸入


  

**[GitHub 上的 LiteLLM](https://github.com/BerriAI/litellm)**

BerriAI/litellm 開源儲存庫


  

**[使用 Gemini 與 Cua Driver 操作電腦](/learn/partner-cua-computer-use-gemini/)**

以背景代理操作真實的桌面應用程式


## 總覽 {#overview}

LiteLLM 是一個開源 AI 閘道，位於你的應用程式與 Gemini API 之間。它提供：

* **每個應用程式專屬的金鑰與預算。**你的 Gemini API 金鑰很安全，因為應用程式永遠看不到它們。
* **支出追蹤**，涵蓋每個要求與每個應用程式。
* 一個模型名稱背後可使用**多把 Gemini API 金鑰**，讓你能隨著流量擴充。
* **自動備援**至第二個模型，讓要求持續運作。

LiteLLM 也有 Python SDK。我們先從 SDK 開始，了解呼叫格式。接著再執行閘道。

### 你需要的東西 {#what-you-need}

* 一組來自 [Google AI Studio](/apikey) 的 Gemini API 金鑰。
* Python 3.10 或更新版本，供 SDK 使用。
* Docker 與 Postgres 資料庫，供閘道使用。

## 第一部分：兩分鐘試用 LiteLLM {#part-1-try-litellm-in-two-minutes}

### 1. 安裝 SDK 並設定金鑰 {#install-the-sdk-and-set-your-key}

安裝 SDK 並設定你的金鑰：

```bash
uv add litellm   # or: pip install litellm
export GEMINI_API_KEY="your-ai-studio-key"
```

### 2. 呼叫 Gemini {#call-gemini}

接著呼叫 Gemini。`gemini/` 前綴告訴 LiteLLM 使用你的 AI Studio 金鑰。LiteLLM 對每個提供者使用相同的呼叫格式，因此你只需一行就能更換模型。

```python
from litellm import completion

response = completion(
    model="gemini/gemini-4-neon",
    messages=[{"role": "user", "content": "Summarize the CAP theorem in two sentences."}],
)

print(response.choices[0].message.content)
```

SDK 適合單一指令碼使用。當多個應用程式使用 Gemini 時，請執行閘道。你只需設定一次，所有應用程式都能使用上述閘道功能。

## 第二部分：為團隊執行閘道 {#part-2-run-a-gateway-for-your-team}

以下是本指南其餘部分的範例。你的團隊在 Gemini 上有三個應用程式：支援機器人、文件搜尋工具與程式設計代理。以下每個步驟解決這些應用程式的一個問題。

閘道讀取一個名為 `config.yaml` 的檔案。這個檔案列出你的模型與金鑰。步驟 1 與 2 建立這個檔案。步驟 3 用它啟動閘道。

### 1. 以多把 API 金鑰擴充 {#1-scale-with-more-than-one-api-key}

每個 AI Studio 專案都有自己的[速率限制](/docs/rate-limits/)。隨著三個應用程式成長，你可以把流量分散到來自多個專案的金鑰。

在另一個 AI Studio 專案中建立第二把金鑰。接著在 `config.yaml` 中為兩把金鑰指定相同的模型名稱：

```yaml
# config.yaml
model_list:
  - model_name: gemini-4-neon
    litellm_params:
      model: gemini/gemini-4-neon
      api_key: os.environ/GEMINI_API_KEY_1
      rpm: 1000   # requests per minute for this project
  - model_name: gemini-4-neon
    litellm_params:
      model: gemini/gemini-4-neon
      api_key: os.environ/GEMINI_API_KEY_2
      rpm: 500
```

你的應用程式呼叫 `gemini-4-neon`。LiteLLM 為每個要求選擇一把金鑰，並把更多要求傳送給 `rpm` 較高的金鑰。LiteLLM 使用 `rpm` 只是為了分配流量。它不會在達到該數字時停止要求。

![三個應用程式呼叫同一個 LiteLLM 模型名稱 gemini-4-neon。LiteLLM 將約三分之二的要求傳送給專案 A 的金鑰 1（rpm 1000），三分之一傳送給專案 B 的金鑰 2（rpm 500）](https://www.gstatic.com/cloud-cms/1b9d847122aba7185c7e28d53f81cd67.png)如果一把金鑰達到上限，LiteLLM 會暫停該金鑰，並把要求傳送給另一把金鑰。請參閱[負載平衡](https://docs.litellm.ai/docs/proxy/load_balancing)與[路由](https://docs.litellm.ai/docs/routing)。

### 2. 模型故障時讓應用程式持續運作 {#2-keep-apps-working-when-a-model-fails}

備援模型可在繁忙時刻（例如產品發表）讓使用者持續獲得服務。

加入備援模型。在 `config.yaml` 末尾加入以下幾行：

```yaml
  - model_name: gemini-3.8-flash
    litellm_params:
      model: gemini/gemini-3.8-flash
      api_key: os.environ/GEMINI_API_KEY_1

router_settings:
  num_retries: 2
  fallbacks: [{"gemini-4-neon": ["gemini-3.8-flash"]}]
```

如果 `gemini-4-neon` 在重試兩次後仍然繁忙，LiteLLM 會把要求傳送給 `gemini-3.8-flash`。你的應用程式不需要變更。請參閱[備援](https://docs.litellm.ai/docs/proxy/reliability)。

![要求 gemini-4-neon 時達到速率限制。LiteLLM 再次嘗試，然後把要求傳送給 gemini-3.8-flash，由它傳回回應](https://www.gstatic.com/cloud-cms/7c2355c0b9a4027efe12b02111641734.png)

### 3. 啟動閘道 {#3-start-the-gateway}

使用你的 `config.yaml` 啟動閘道。閘道把虛擬金鑰與支出資料保存在 Postgres 中，因此請設定 `DATABASE_URL`。管理員金鑰是你管理閘道的密碼。請務必為管理員金鑰選擇夠強的值。

```bash
export GEMINI_API_KEY_1="your-first-ai-studio-key"
export GEMINI_API_KEY_2="your-second-ai-studio-key"
export LITELLM_MASTER_KEY="sk-<paste-a-long-random-key>"

docker run -d \
  -v $(pwd)/config.yaml:/app/config.yaml \
  -e GEMINI_API_KEY_1=$GEMINI_API_KEY_1 \
  -e GEMINI_API_KEY_2=$GEMINI_API_KEY_2 \
  -e LITELLM_MASTER_KEY=$LITELLM_MASTER_KEY \
  -e DATABASE_URL=postgresql://<user>:<password>@<host>:5432/<dbname> \
  -p 127.0.0.1:4000:4000 \
  docker.litellm.ai/berriai/litellm:latest \
  --config /app/config.yaml
```

閘道現在執行於 `http://localhost:4000`。

**偏好使用介面？**[LiteLLM 快速入門](https://docs.litellm.ai/docs/proxy/docker_quick_start)會啟動閘道與 Postgres 資料庫。執行前先下載並檢查 `quickstart.sh`（或依照連結文件中的 Docker Compose 設定）：

```bash
curl -fsSLO https://raw.githubusercontent.com/BerriAI/litellm/main/litellm/scripts/quickstart.sh
# Inspect quickstart.sh before executing:
sh quickstart.sh
```

快速入門不會讀取 `config.yaml`。你改在管理介面中加入模型與金鑰。

### 4. 為每個應用程式設定專屬預算 {#4-give-each-app-its-own-budget}

每個應用程式一把金鑰，你就能看出哪個應用程式花費最多，並為每個應用程式設定上限。程式設計代理中的錯誤無法用掉你整月的預算。而且，你真正的 API 金鑰只放在一個地方。

為每個應用程式建立一把虛擬金鑰。每把金鑰都有自己的預算與自己的模型清單：

```bash
curl -X POST http://localhost:4000/key/generate \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{"key_alias": "support-bot", "models": ["gemini-4-neon", "gemini-3.8-flash"], "max_budget": 50, "budget_duration": "30d"}'
```

支援機器人現在只能呼叫 `gemini-4-neon` 及其備援模型。當支出超過 50 美元，LiteLLM 會停止它的要求。支出每 30 天重設。請為每個應用程式執行相同操作。請參閱[虛擬金鑰](https://docs.litellm.ai/docs/proxy/virtual_keys)與[預算](https://docs.litellm.ai/docs/proxy/users)。

![兩把虛擬金鑰。support-bot 在 30 天 50 美元的預算中用了 31.20 美元。docs-search 已達到 20 美元的預算。LiteLLM 記錄每把金鑰的支出，並把要求傳送給 AI Studio 中的 gemini-4-neon](https://www.gstatic.com/cloud-cms/24113483d389ff90aa07d330505a205a.png)

### 5. 透過閘道傳送要求 {#5-send-a-request-through-the-gateway}

將應用程式指向閘道，並使用它的虛擬金鑰：

```bash
curl -i http://localhost:4000/v1/chat/completions \
  -H "Authorization: Bearer sk-<the key from step 4>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-neon",
    "messages": [{"role": "user", "content": "Summarize the CAP theorem in two sentences."}]
  }'
```

閘道使用標準的 Chat Completions 格式，因此大多數現有的 SDK 與工具都能直接搭配使用。`x-litellm-response-cost` 標頭會顯示該要求的費用（以美元計）。請參閱[支出追蹤](https://docs.litellm.ai/docs/proxy/cost_tracking)。

## 後續步驟 {#next-steps}

* **LiteLLM 中的 Gemini 功能**（思考、使用 Google 搜尋接地、上下文快取、音訊、影片與 PDF 輸入）：[Gemini 提供者頁面](https://docs.litellm.ai/docs/providers/gemini)。
* **搭配 Google SDK 使用閘道**：[Google GenAI SDK 教學](https://docs.litellm.ai/docs/tutorials/google_genai_sdk)。
* **使用虛擬金鑰與支出追蹤的原生 Gemini API 端點**：[Google AI Studio 直通](https://docs.litellm.ai/docs/pass_through/google_ai_studio)。
* **Gemini Enterprise Agent Platform**：如要在相同模型名稱下加入它，請參閱 [Gemini Enterprise Agent Platform 提供者頁面](https://docs.litellm.ai/docs/providers/vertex)。


**開始使用 Gemini 與 LiteLLM 建構**

在 Google AI Studio 中取得 Gemini API 金鑰，幾分鐘內即可在你的應用程式前方架設 LiteLLM 閘道。

[取得 API 金鑰](/apikey)
