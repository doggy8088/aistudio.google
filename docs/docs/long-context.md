# 長上下文

許多 Gemini 模型都具備大型上下文視窗，可容納 100 萬個以上的 token。過去，大型語言模型（LLM）受到一次能傳入模型的文字（或 token）數量嚴重限制。Gemini 的長上下文視窗開啟了許多新的使用情境與開發範式。

你目前用於[文字生成](/docs/text-generation/)或[多模態輸入](/docs/image-understanding/)等情境的程式碼，無需任何修改即可直接用於長上下文。

本文件概述使用上下文視窗達 100 萬個以上 token 的模型能達成哪些目標。本文將簡要說明什麼是上下文視窗，並探討開發人員應如何思考長上下文、長上下文的各種實際使用情境，以及如何最佳化長上下文的使用方式。

如需查詢特定模型的上下文視窗大小，請參閱[模型](/docs/models/)頁面。

## 什麼是上下文視窗？ {#what-is-context-window}

使用 Gemini 模型的基本方式，是將資訊（上下文）傳給模型，模型隨後產生回應。上下文視窗可以用短期記憶來比喻。人的短期記憶能儲存的資訊量有限，生成式模型也是如此。

在 Gemini 4（`gemini-4-carbon`、`gemini-4-argon`、`gemini-4-neon` 與 `gemini-4-hydrogen`）中，100 萬 tokens 的上下文視窗會由**輸入、思考與輸出 tokens 共同使用**，且模型可透過[長解碼](/docs/long-decode/)產生最多 100 萬個輸出 tokens。若你的輸入 tokens 加上 `max_output_tokens` 超過 1,048,576 tokens，API 會自動將輸出上限設為上下文視窗的剩餘空間（`1,048,576` 減去你的輸入 token 數）。早期的 Gemini 3 與 2.5 模型則採用各自獨立的 100 萬輸入預算與 64K 輸出預算。

如需進一步了解模型如何運作，請參閱我們的[生成式模型指南](/docs/prompting-strategies/)。

## 開始使用長上下文 {#getting-started-with-long-context}

早期的生成式模型一次只能處理 8,000 tokens。較新的模型將上限推升至 32,000 個，甚至 128,000 tokens。Gemini 是第一個能接受 100 萬 tokens 的模型。

在實務上，100 萬 tokens 相當於：

- 50,000 行程式碼（以每行標準 80 個字元計算）
- 過去 5 年傳送的所有文字訊息
- 8 本平均長度的英文小說
- 超過 200 集平均長度 Podcast 節目的逐字稿

許多其他模型較受限的上下文視窗，往往需要採取任意捨棄舊訊息、摘要內容、使用搭配向量資料庫的 RAG，或篩選提示詞以節省 token 等策略。

這些技巧在特定情境下仍有價值，但 Gemini 龐大的上下文視窗提供更直接的做法：一開始就提供所有相關資訊。由於 Gemini 模型是專為大規模上下文能力而打造，展現出強大的上下文內學習能力。例如，僅使用上下文內的教學素材（一本 500 頁的參考文法、一本字典，以及約 400 組平行句子），Gemini [學會了翻譯](https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)英文到 Kalamang——一種使用人數不到 200 人的巴布亞語言——其品質與使用相同素材的人類學習者相當。這說明 Gemini 長上下文所帶來的典範轉移，透過強大的上下文內學習開啟全新可能性。

## 長上下文使用情境 {#long-context-use-cases}

雖然多數生成式模型的標準使用情境仍是文字輸入，Gemini 模型系列開啟了多模態使用情境的新典範。這些模型能原生理解文字、影片、音訊與圖片。同時，[Gemini API 可接受多模態檔案類型](/docs/files/#prompt-guide)，使用上十分便利。

### 長篇文字 {#long-form-text}

文字已證明是推動 LLM 發展動能的核心智慧層。如前所述，LLM 過去許多實務限制，都源自上下文視窗不夠大，無法完成某些任務。這促使檢索增強生成（RAG）等技術快速普及，這類技術會動態提供模型相關的上下文資訊。如今，隨著上下文視窗越來越大，新的技術也隨之出現，開啟了新的使用情境。

文字型長上下文的新興與標準使用情境包括：

- 摘要大型文字語料庫

  -   以往使用上下文較小的模型做摘要時，需要採用滑動視窗或其他技巧，才能在新的 token 傳入模型時，持續掌握先前區段的狀態

- 問答

  -   過去由於上下文有限且模型的事實回憶能力較低，這類任務只能透過 RAG 達成

- 代理工作流程

  -   文字是代理掌握自身已完成事項與待辦事項狀態的基礎；若對世界與代理目標的資訊不足，將限制代理的可靠性


[多樣本上下文內學習](https://arxiv.org/pdf/2404.11018)是長上下文模型所解鎖的最獨特能力之一。研究顯示，將常見的「單樣本」或「多樣本」範例範式（即向模型提供一個或少數幾個任務範例）擴大到數百、數千，甚至數十萬個範例，能為模型帶來嶄新的能力。這種多樣本做法的表現，也已證明與針對特定任務微調的模型相當。對於 Gemini 模型表現尚未足以用於正式上線的使用情境，可以嘗試多樣本做法。如同後續長上下文最佳化章節所述，上下文快取讓這類高輸入 token 量的工作負載在經濟上更可行，在某些情況下甚至能降低延遲。

### 長篇影片 {#long-form-video}

影片內容的實用性，長期受限於媒體本身不易取用。過去很難快速瀏覽內容，逐字稿往往無法捕捉影片的細微差異，多數工具也無法同時處理圖片、文字與音訊。透過 Gemini，長上下文的文字能力延伸為能針對多模態輸入進行推理與回答問題，且能維持穩定的表現。

影片長上下文的新興與標準使用情境包括：

- 影片問答

- 影片記憶，如 [Google 的 Project Astra](https://deepmind.google/technologies/gemini/project-astra/) 所示

- 影片字幕

- 影片推薦系統，透過新的多模態理解來豐富既有中繼資料

- 影片客製化，透過檢視資料語料庫與相關影片中繼資料，移除與觀眾無關的影片片段

- 影片內容審核

- 即時影片處理


處理影片時，務必考慮[影片如何轉換為 token](/docs/tokens/#video)，這會影響計費與使用上限。如需進一步了解如何使用影片檔案撰寫提示詞，請參閱[提示詞指南](/docs/files/#prompt-guide)。

### 長篇音訊 {#long-form-audio}

Gemini 模型是第一批能原生理解音訊的多模態大型語言模型。過去，開發人員的典型工作流程會串連多個領域專用模型，例如語音轉文字模型與文字轉文字模型，來處理音訊。這需要多次來回請求，帶來額外延遲，且多模型架構彼此不連貫，通常也會導致效能下降。

音訊上下文的新興與標準使用情境包括：

- 即時轉錄與翻譯
- Podcast／影片問答
- 會議轉錄與摘要
- 語音助理

如需進一步了解如何使用音訊檔案撰寫提示詞，請參閱[提示詞指南](/docs/files/#prompt-guide)。

## 長上下文最佳化 {#long-context-optimizations}

處理長上下文工作負載時，主要的最佳化方式是使用[上下文快取](/docs/caching/)。當應用程式反覆查詢大型 PDF、程式碼庫或影片時，每一輪都重新傳送這些 token 會提高輸入成本。

在 Gemini 4 模型上，當共用的提示詞前綴達到 4,096 個 token 時，[隱式快取](/docs/caching/#implicit-caching)便會啟用。相符的前綴可獲得 95% 的輸入 token 折扣，且無儲存費用、無需撰寫快取生命週期程式碼。請使用 [Files API](/docs/files/) 將可重複使用的檔案上傳一次，放在多變的查詢文字之前，並在各輪之間保持順序固定。如需進一步了解如何快取上傳的媒體，請參閱[Files API 與多模態上下文](/docs/caching/#files-api)。

以下範例會將兩份 PDF 上傳一次，並在每次提問前以固定順序放置。請在第二次呼叫時檢查 `usage.total_cached_tokens`，確認快取命中：


=== "Python"

      ```python
      from google import genai

      client = genai.Client()

      # Upload reusable files once with the Files API.
      manual = client.files.upload(file="manual.pdf")
      appendix = client.files.upload(file="appendix.pdf")

      # Keep the system instruction and file order fixed across turns.
      system_instruction = "Answer questions concisely using only the uploaded documents."
      shared_files = [
          {"type": "document", "uri": manual.uri, "mime_type": manual.mime_type},
          {"type": "document", "uri": appendix.uri, "mime_type": appendix.mime_type},
      ]

      for question in [
          "Summarize the refund policy.",
          "List the regional SLA terms in the appendix.",
      ]:
          interaction = client.interactions.create(
              model="gemini-4-neon",
              system_instruction=system_instruction,
              input=[*shared_files, {"type": "text", "text": question}],
          )
          print("Answer:", interaction.output_text)
          print("Cached tokens:", interaction.usage.total_cached_tokens or 0)
      ```

=== "JavaScript"

      ```javascript
      import { GoogleGenAI } from "@google/genai";

      const ai = new GoogleGenAI({});

      async function main() {
        // Upload reusable files once with the Files API.
        const manual = await ai.files.upload({
          file: "manual.pdf",
          config: { mimeType: "application/pdf" },
        });
        const appendix = await ai.files.upload({
          file: "appendix.pdf",
          config: { mimeType: "application/pdf" },
        });

        // Keep the system instruction and file order fixed across turns.
        const systemInstruction =
          "Answer questions concisely using only the uploaded documents.";
        const sharedFiles = [
          { type: "document", uri: manual.uri, mime_type: manual.mimeType },
          { type: "document", uri: appendix.uri, mime_type: appendix.mimeType },
        ];

        const questions = [
          "Summarize the refund policy.",
          "List the regional SLA terms in the appendix.",
        ];

        for (const question of questions) {
          const interaction = await ai.interactions.create({
            model: "gemini-4-neon",
            system_instruction: systemInstruction,
            input: [...sharedFiles, { type: "text", text: question }],
          });
          console.log("Answer:", interaction.output_text);
          console.log("Cached tokens:", interaction.usage?.total_cached_tokens ?? 0);
        }
      }

      await main();
      ```

=== "REST"

      ```bash
      upload_pdf() {
        local path="$1"
        local num_bytes
        num_bytes=$(wc -c < "$path" | tr -d ' ')

        local upload_url
        upload_url=$(jq -n --arg name "$path" '{file: {display_name: $name}}' \
          | curl -s -D - -o /dev/null -X POST "https://generativelanguage.googleapis.com/upload/v1beta/files" \
              -H "x-goog-api-key: $GEMINI_API_KEY" \
              -H "X-Goog-Upload-Protocol: resumable" \
              -H "X-Goog-Upload-Command: start" \
              -H "X-Goog-Upload-Header-Content-Length: $num_bytes" \
              -H "X-Goog-Upload-Header-Content-Type: application/pdf" \
              -H "Content-Type: application/json" \
              -d @- \
          | grep -i '^x-goog-upload-url:' | awk '{print $2}' | tr -d '\r')

        curl -s -X POST "$upload_url" \
          -H "Content-Length: $num_bytes" \
          -H "X-Goog-Upload-Offset: 0" \
          -H "X-Goog-Upload-Command: upload, finalize" \
          --data-binary "@$path" | jq -r '.file.uri'
      }

      # Upload reusable files once with the Files API.
      MANUAL_URI=$(upload_pdf "manual.pdf")
      APPENDIX_URI=$(upload_pdf "appendix.pdf")
      SYSTEM_INSTRUCTION="Answer questions concisely using only the uploaded documents."

      # Keep the system instruction and file order fixed before each variable query.
      for QUESTION in \
        "Summarize the refund policy." \
        "List the regional SLA terms in the appendix."
      do
        jq -n \
          --arg sys "$SYSTEM_INSTRUCTION" \
          --arg manual "$MANUAL_URI" \
          --arg appendix "$APPENDIX_URI" \
          --arg q "$QUESTION" \
          '{
            model: "gemini-4-neon",
            system_instruction: $sys,
            input: [
              { type: "document", uri: $manual, mime_type: "application/pdf" },
              { type: "document", uri: $appendix, mime_type: "application/pdf" },
              { type: "text", text: $q }
            ]
          }' \
        | curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
            -H "x-goog-api-key: $GEMINI_API_KEY" \
            -H "Content-Type: application/json" \
            -d @- \
        | jq '{cached_tokens: (.usage.total_cached_tokens // 0)}'
      done
      ```


Gemini 3 與 Gemini 2.5 模型在 `generateContent` 上也支援[顯式快取](/docs/caching/?generate-content=true#explicit-caching)，若您需要自訂 TTL 並按比例計收儲存費用，可使用該功能。

## 長上下文的限制 {#long-context-limitations}

在本指南的各個章節中，我們談到 Gemini 模型在各種大海撈針檢索評測中如何達到高效能。這些測試考量的是最基本的設定，也就是只有一根你要尋找的針。在你可能有多根「針」或多個特定資訊片段需要尋找的情況下，模型的表現就無法達到相同準確度。表現會因上下文而有很大的差異。這一點務必納入考量，因為正確檢索資訊與成本之間存在固有的取捨。你可以在單一查詢上達到約 99% 的準確度，但每次傳送該查詢都必須支付輸入 tokens 成本。因此，若要檢索 100 項資訊，且需要 99% 的表現，你很可能需要傳送 100 次請求。這正是上下文快取能在維持高效能的同時，大幅降低使用 Gemini 模型相關成本的絕佳範例。

## 常見問題 {#faqs}

### 在上下文視窗中，查詢放在哪個位置最好？ {#where-is-the-best-place-to-put-my-query-in-the-context-window}

在大多數情況下，尤其是總上下文很長時，將查詢／問題放在提示詞的末尾（在所有其他上下文之後），模型的表現會更好。

### 在查詢中加入更多 token，會降低模型表現嗎？ {#do-i-lose-model-performance-when-i-add-more-tokens-to-a-query}

一般而言，若不需要將 token 傳給模型，最好不要傳入。不過，若你有一大段含有某些資訊的 token，並想針對該資訊提問，模型非常擅長擷取該資訊（在許多情況下準確度高達 99%）。

### 如何降低長上下文查詢的成本？ {#how-can-i-lower-my-cost-with-long-context-queries}

若你有一組類似的 token／上下文，想重複使用多次，[上下文快取](/docs/caching/)能協助降低針對該資訊提問的相關成本。

### 上下文長度會影響模型延遲嗎？ {#does-the-context-length-affect-the-model-latency}

任何請求都有一定的固定延遲，與大小無關，但一般而言，較長的查詢延遲會較高（即產生第一個 token 的時間較長）。
