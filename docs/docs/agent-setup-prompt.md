# 程式設計代理的設定說明

請依下列步驟為 Gemini API 設定這個工作區。請依序完成每個步驟。


!!! note " "

      如果你使用的是 **Antigravity**，請安裝 **Gemini API** 外掛程式，一併安裝技能與 MCP 伺服器並保持更新，然後跳過步驟 1 和步驟 2：

      ```bash
      agy plugin install https://github.com/google-gemini/gemini-skills
      ```

      你也可以開啟 **Settings > Customizations > Build with Google Plugins** 並安裝 **Gemini API**。


## 1. 連接 Gemini Docs MCP 伺服器

連接官方 Gemini Docs MCP 伺服器（`https://gemini-api-docs-mcp.dev`），使用 `gemini_search_docs` 搜尋與 `gemini_get_doc` 讀取即時的 Gemini API 文件：

```bash
npx add-mcp "https://gemini-api-docs-mcp.dev"
```

如果你的環境使用自己的 CLI 或設定檔，請直接註冊 HTTP 伺服器：

- **Claude Code:**
  ```bash
  claude mcp add --transport http geminiDocs https://gemini-api-docs-mcp.dev
  ```

  - **OpenAI Codex:**
  ```bash
  codex mcp add geminiDocs --url https://gemini-api-docs-mcp.dev
  ```

  或加入 `~/.codex/config.toml`:
  ```toml
  [mcp_servers.geminiDocs]
  url = "https://gemini-api-docs-mcp.dev"
  ```

  - **Cursor (`.cursor/mcp.json` 或 `~/.cursor/mcp.json`):**
  ```json
  {
    "mcpServers": {
      "geminiDocs": {
        "url": "https://gemini-api-docs-mcp.dev"
      }
    }
  }
  ```

- **VS Code (`.vscode/mcp.json`):**
  ```json
  {
    "servers": {
      "geminiDocs": {
        "type": "http",
        "url": "https://gemini-api-docs-mcp.dev"
      }
    }
  }
  ```


  ## 2. 安裝 Gemini 代理技能

  安裝官方 `gemini-api-dev` 技能，載入最新的 API 規則、模型名稱與 SDK 模式：

  ```bash
  npx skills add google-gemini/gemini-skills --skill gemini-api-dev
  ```

## 3. 使用機器可讀文件（`llms.txt` 與 `.md` 網址）

在未使用 MCP 伺服器的情況下查詢 Gemini API 文件（或參照特定網址）時：

- 使用 `https://aistudio.google.com/llms.txt` 作為文件參照索引來尋找頁面（完整文件文字請使用 `https://aistudio.google.com/llms-full.txt`）。
- 在任何文件網址後方加上 `.md`（例如 `https://aistudio.google.com/docs/models.md` 或 `https://aistudio.google.com/docs/interactions-overview.md`），或傳送 `Accept: text/markdown`，即可取得乾淨的 Markdown，而非 HTML。

## 4. 安裝 Gemini API SDK

檢查專案語言並安裝最新的官方 Google GenAI SDK。

Python 專案：

```bash
pip install google-genai
```

TypeScript 或 JavaScript 專案：

```bash
npm install @google/genai
```


!!! note " "

      切勿安裝或匯入舊版程式庫，例如 `google-generativeai` 或 `@google/generative-ai`。


## 5. 檢查 API 金鑰設定

檢查 `GEMINI_API_KEY` 是否已設定，但不要印出金鑰值：

```bash
if [ -n "$GEMINI_API_KEY" ]; then echo "GEMINI_API_KEY is set"; else echo "GEMINI_API_KEY is not set"; fi
```

如果 `GEMINI_API_KEY` 尚未在殼層或 `.env` 檔案中設定，請詢問開發者：

> "Please create a Gemini API key at https://aistudio.google.com/apikey and set it in your environment (`export GEMINI_API_KEY="your-key"`) or in a `.env` file."

## 6. 專案規則（`AGENTS.md`）

在建立或修改任何專案規則檔案之前，請先取得開發者的確認：

> "Would you like me to add Gemini API coding guidelines to your `AGENTS.md` (or `.cursorrules` / `CLAUDE.md`) file?"

開發者確認後，才加入以下規則：

```markdown
# Gemini API Guidelines

- Before writing Gemini API code, check the `geminiDocs` MCP server (`gemini_search_docs` / `gemini_get_doc`).
- For direct documentation lookups, use https://aistudio.google.com/llms.txt as a documentation reference index, or append `.md` to any doc page URL (for example, https://aistudio.google.com/docs/models.md).
- Always use the current Google GenAI SDK (`google-genai` for Python, `@google/genai` for TypeScript/JavaScript). Never use legacy SDKs (`google-generativeai` or `@google/generative-ai`).
- Use the Interactions API (`client.interactions.create`) for new applications unless a specific feature requires `generateContent`.
- Use current recommended models (https://aistudio.google.com/docs/models.md) and avoid deprecated models.
```

## 後續步驟

- [程式設計代理設定與開發者資源](/docs/coding-agents/)
- [開始使用 Gemini API](/docs/get-started/)
- [Interactions API 總覽](/docs/interactions-overview/)
- [可用模型](/docs/models/)
