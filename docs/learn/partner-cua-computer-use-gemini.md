# 使用 Gemini 與 Cua Driver 操作電腦


**開始使用 Gemini 建構**

在免費層級點兩下即可生成 Gemini API 金鑰。

[Get API key](/apikey)


### 開始之前 {#before-you-start}

  * macOS 14+、Windows 或 Linux
  * 一組 Gemini API 金鑰
  * Cua Driver 0.35.2 或更新版本
  * Python 3.10+ 或 Node.js 20+

  

**相關指南**

**[Gemini Interactions API](/docs/interactions/)**

多回合代理狀態與工具迴圈


  

**[函式呼叫指南](/docs/function-calling/)**

Gemini 中的結構化工具結構描述


  

**[Antigravity MCP 設定](https://antigravity.google/docs/mcp)**

本機 MCP 設定與允許規則


  

**[GitHub 上的 Cua Driver](https://github.com/trycua/cua/tree/main/libs/cua-driver)**

trycua/cua 開源儲存庫


## 總覽 {#overview}

本指南說明如何建立一個 Gemini 代理，在您繼續工作的同時，於電腦上操作真正的桌面應用程式。[Cua Driver](https://cua.ai/docs/cua-driver) 會透過各應用程式的無障礙樹狀結構與螢幕截圖讀取應用程式，並在背景將點擊與按鍵傳送給該應用程式，因此您的鍵盤、指標與焦點都仍屬於您。

### 選擇要如何將 Gemini 連接至 Cua Driver： {#choose-how-you-want-to-connect-gemini-to-cua-driver}


  

**[在 Antigravity 中連接](/learn/partner-cua-computer-use-gemini/#connect-cua-driver-in-antigravity)**

將 Cua Driver 新增為本機 MCP 伺服器，讓 Antigravity 代理無須撰寫任何應用程式程式碼即可操作桌面應用程式。前往 Antigravity 設定


  

**[建立自訂 SDK 迴圈](/learn/partner-cua-computer-use-gemini/#build-a-custom-loop-with-the-interactions-api)**

使用 google-genai SDK 與 Cua Driver 的型別化工具，搭配 Interactions API，以約 100 行程式碼完成。前往自訂 SDK 迴圈


## 您將建立的內容 {#what-you-ll-build}

一個能以一般語言接受任務的代理，例如「將這個 PDF 中的人員加入通訊錄」，並在背景於原生應用程式中完成任務。在它工作時，您可以繼續在另一個應用程式中打字。沒有任何視窗會跳到前方，您的按鍵也不會傳送到代理操作的應用程式。

相同做法適用於任何具有無障礙樹狀結構的應用程式：macOS、Windows 與 Linux 上的原生應用程式、Electron 應用程式與瀏覽器。

## 設定 Cua Driver {#set-up-cua-driver}


1. **匯出您的 Gemini API 金鑰**

在 [Google AI Studio](/apikey) 中建立 API 金鑰，並在您打算使用的終端機工作階段中設定 `GEMINI_API_KEY`。本教學使用 macOS 14 或更新版本（Windows 與 Linux 指令請參閱下方的後續步驟）。

  ```bash
  export GEMINI_API_KEY="YOUR_API_KEY"
  ```


  

2. **安裝 Cua Driver**

執行安裝指令碼，安裝 Cua Driver 0.35.2 或更新版本。

  ```bash
  /bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"
  ```


  

3. **授予 macOS 無障礙與螢幕權限**

要求 Cua Driver 檢查與操作背景應用程式所需的權限。當 macOS 提示您時，選擇 **Open System Settings**，並在 **Accessibility** 與 **Screen & System Audio Recording** 下開啟 **CuaDriver**。在 macOS 26 上，當系統詢問是否直接存取您的螢幕時，也請選擇 **Allow**。

  ```bash
  cua-driver permissions grant
  ```


  

4. **檢查權限狀態**

確認 Accessibility 與 Screen Recording 都回報為已授予。

  ```bash
  cua-driver permissions status
  ```


## 在 Antigravity 中連接 Cua Driver {#connect-cua-driver-in-antigravity}


1. **安裝 Antigravity CLI**

[Antigravity](https://antigravity.google/docs/home) 會以本機 MCP 伺服器執行 Gemini 代理，桌面應用程式、IDE 與 CLI 共用同一份 MCP 設定。請安裝 `agy` 1.1.16 或更新版本（`agy mcp` 需要 1.1.16+，`modelProvider` 需要 1.1.13+）。若要改用 Gemini API 金鑰登入，而非 Google 帳號，請在步驟 3 中設定 `"modelProvider": "gemini"`。

  ```bash
  curl -fsSL https://antigravity.google/cli/install.sh | bash
  ```


  

2. **將 Cua Driver 註冊為本機 MCP 伺服器**

把伺服器項目寫入 `~/.gemini/config/mcp_config.json`，並確認它顯示為 `enabled`。如果您偏好手動編輯該檔案，請執行 `cua-driver mcp-config --client antigravity` 印出 JSON 區塊。

  ```bash
  agy mcp add cua-driver "$(command -v cua-driver)" mcp
  agy mcp list

  # Output:
  # NAME        TYPE   STATUS   COMMAND/URL
  # cua-driver  stdio  enabled  /Users/you/.local/bin/cua-driver mcp
  ```


  

3. **自動允許 Cua Driver 工具呼叫**

在 `~/.gemini/antigravity-cli/settings.json` 中加入一條允許規則，讓 Antigravity 不必在每個 Cua Driver 動作之前都詢問。它在執行未核准的 shell 指令之前仍會詢問。

  ```json
  {
    "modelProvider": "gemini",
    "permissions": {
      "allow": ["mcp(cua-driver/*)"]
    }
  }
  ```


  

4. **啟動 Antigravity 並指派背景任務**

以 `--model gemini-4-carbon-low` 啟動 `agy`，將它限制為只能使用 `cua-driver` 工具，並註明您正在使用這台電腦。若要非互動式執行，請傳入 `-p`（列印模式會拒絕不在您允許清單上的工具，並在 `stderr` 上說明原因）。

  ```prompt
  Use only the cua-driver tools. In Contacts, open Daniel Reyes and add this note
  to his card: "Met at the Design Systems Meetup booth." Save the card. Work in
  the background; I'm using the computer.
  ```

或以列印模式非互動式執行：

  ```bash
  agy --model gemini-4-carbon-low -p "Use only the cua-driver tools. List the windows that are open right now."
  ```


## 使用 Interactions API 建立自訂迴圈 {#build-a-custom-loop-with-the-interactions-api}


1. **安裝 Gemini 與 Cua Driver SDK**

若要自行控制提示詞、工具組與執行迴圈，請將 Gemini 的 [Interactions API](/docs/interactions/) 與 Cua Driver 的型別化 Python（3.10+）或 TypeScript（Node.js 20+）SDK 搭配使用。在 macOS 上，也請在系統設定中為您的終端機應用程式啟用 Accessibility 與 Screen Recording。

  ```bash
  # Python
  pip install google-genai cua-driver

  # TypeScript
  npm install @google/genai @trycua/cua-driver
  ```


  

2. **儲存下方的桌面代理指令碼**

將這些步驟正下方所示的實作儲存為 `gemini_cua_agent.py`（或 TypeScript 分頁的 `gemini-cua-agent.ts`）。這個迴圈連接三個部分：


  

3. **在桌面任務上執行指令碼**

在目標應用程式開啟的狀態下，於命令列傳入任何以一般語言描述的桌面任務。

  ```bash
  # Python
  python gemini_cua_agent.py "Add each person in signups.pdf (open in Preview) to Contacts."

  # TypeScript
  npx tsx gemini-cua-agent.ts "Add each person in signups.pdf (open in Preview) to Contacts."
  ```


**桌面代理實作**


=== "Python"

      ```python
      """Save as `gemini_cua_agent.py`.

      A minimal Gemini agent that operates desktop apps in the background with Cua Driver.

      Gemini plans through the Interactions API; Cua Driver's typed Python SDK runs
      each tool call in this process. The user can keep working while it runs.

          pip install google-genai cua-driver
          export GEMINI_API_KEY=...            # from https://aistudio.google.com/apikey
          python gemini_cua_agent.py "Add each person in signups.pdf (open in Preview) to Contacts"
      """

      from __future__ import annotations

      import argparse
      import asyncio
      import json
      import os
      import time

      from cua_driver import CuaDriver
      from google import genai

      MODEL = os.environ.get("GEMINI_MODEL", "gemini-4-carbon")

      # A focused subset of Cua Driver's tools. Fewer tools means shorter prompts
      # and fewer wrong turns. This example expects its apps to be open already; add
      # "launch_app" if the agent should open apps itself. Batch tools are added
      # automatically when the installed Cua Driver offers them.
      TOOLS = [
          "list_apps",
          "list_windows",
          "get_window_state",
          "click",
          "type_text",
          "set_value",
          "press_key",
          "hotkey",
          "scroll",
          "invoke_menu",
          "verify_state",
      ]
      OPTIONAL_TOOLS = ["run_steps", "run_script"]

      SYSTEM_INSTRUCTION = """\
      You operate macOS apps through Cua Driver tools while the user keeps working
      on the same computer.

      - Stay in the background. Don't bring windows to the front, and keep the
        default background delivery for every action.
      - Find the apps you need with list_apps and list_windows.
      - Before acting on a window, call get_window_state(pid, window_id) and use the
        element_token values from that snapshot. Take a fresh snapshot after any
        change; old tokens go stale.
      - Prefer accessibility actions (element_token, set_value, invoke_menu) over
        pixel coordinates.
      - Check the result of each change in a fresh snapshot before moving on.
      - When the task is done, reply with a short summary and call no more tools.
      """

      TIMEOUT_S = 20 * 60  # Thinking plus long outputs can take minutes per call.


      def to_function(tool: dict) -> dict:
          """Map one Cua Driver tool to a Gemini function declaration."""
          return {
              "type": "function",
              "name": tool["name"],
              "description": tool["description"],
              "parameters": tool["inputSchema"],
          }


      def to_result(call, result) -> dict:
          """Map a Cua Driver ToolResult to a Gemini function_result input."""
          content = [{"type": "text", "text": result.text or "ok"}]
          if result.structured_json:  # IDs, element tokens and other details
              content.append({"type": "text", "text": result.structured_json})
          content += [
              {"type": "image", "mime_type": image.mime_type, "data": image.data_base64}
              for image in result.images
          ]
          return {
              "type": "function_result",
              "name": call.name,
              "call_id": call.id,
              "result": content,
              "is_error": result.is_error,
          }


      async def run(task: str, max_turns: int, thinking_level: str) -> str:
          client = genai.Client()
          driver = CuaDriver.create()
          try:
              catalog = json.loads(await driver.list_tools_json())["tools"]
              wanted = set(TOOLS + OPTIONAL_TOOLS)
              tools = [to_function(t) for t in catalog if t["name"] in wanted]

              request = dict(
                  model=MODEL,
                  tools=tools,
                  system_instruction=SYSTEM_INSTRUCTION,
                  generation_config={"thinking_level": thinking_level},
                  timeout=TIMEOUT_S,
              )
              interaction = await client.aio.interactions.create(input=task, **request)

              for turn in range(1, max_turns + 1):
                  calls = [s for s in interaction.steps or [] if s.type == "function_call"]
                  if not calls:
                      return interaction.output_text or ""

                  results = []
                  for call in calls:
                      started = time.monotonic()
                      result = await driver.call_tool(call.name, json.dumps(call.arguments))
                      status = "error" if result.is_error else "ok"
                      args = json.dumps(call.arguments)[:100]
                      print(f"[{turn}] {call.name} {args} -> {status} ({time.monotonic() - started:.1f}s)")
                      results.append(to_result(call, result))

                  interaction = await client.aio.interactions.create(
                      input=results, previous_interaction_id=interaction.id, **request
                  )
              return f"Stopped after {max_turns} turns."
          finally:
              await driver.shutdown()


      def main() -> None:
          parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
          parser.add_argument("task")
          parser.add_argument("--max-turns", type=int, default=100)
          parser.add_argument(
              "--thinking-level",
              default="low",
              choices=["minimal", "low", "medium", "high"],
          )
          args = parser.parse_args()
          print(asyncio.run(run(args.task, args.max_turns, args.thinking_level)))


      if __name__ == "__main__":
          main()
      ```

=== "TypeScript"

      ```typescript
      // Save as `gemini-cua-agent.ts`.
      //
      // A minimal Gemini agent that operates desktop apps in the background with Cua Driver.
      //
      //   npm install @google/genai @trycua/cua-driver
      //   export GEMINI_API_KEY=...
      //   npx tsx gemini-cua-agent.ts "Add each person in signups.pdf (open in Preview) to Contacts"

      import { GoogleGenAI } from "@google/genai";
      import { CuaDriver } from "@trycua/cua-driver";

      const MODEL = process.env.GEMINI_MODEL ?? "gemini-4-carbon";

      // This example expects its apps to be open; add "launch_app" to let the agent open apps.
      const TOOLS = new Set([
        "list_apps", "list_windows", "get_window_state",
        "click", "type_text", "set_value", "press_key", "hotkey", "scroll",
        "invoke_menu", "verify_state",
        "run_steps", "run_script", // used when the installed Cua Driver offers them
      ]);

      const SYSTEM_INSTRUCTION = `You operate macOS apps through Cua Driver tools while the user keeps working on the same computer.
      - Stay in the background. Don't bring windows to the front, and keep the default background delivery.
      - Find the apps you need with list_apps and list_windows.
      - Before acting on a window, call get_window_state(pid, window_id) and use element_token values from that snapshot.
      - Prefer accessibility actions (element_token, set_value, invoke_menu) over pixel coordinates.
      - Check each change in a fresh snapshot. When done, reply with a short summary and call no more tools.`;

      const TIMEOUT_MS = 20 * 60 * 1000;

      async function run(task: string, maxTurns = 100): Promise<string> {
        const ai = new GoogleGenAI({});
        const driver = CuaDriver.create(undefined);
        try {
          const catalog = JSON.parse(await driver.listToolsJson()).tools as Array<{
            name: string; description: string; inputSchema: object;
          }>;
          const tools = catalog
            .filter((t) => TOOLS.has(t.name))
            .map((t) => ({
              type: "function" as const,
              name: t.name,
              description: t.description,
              parameters: t.inputSchema,
            }));

          const request = {
            model: MODEL,
            tools,
            system_instruction: SYSTEM_INSTRUCTION,
            generation_config: { thinking_level: "low" as const },
          };
          let interaction = await ai.interactions.create(
            { ...request, input: task }, { timeout: TIMEOUT_MS },
          );

          for (let turn = 1; turn <= maxTurns; turn++) {
            const calls = (interaction.steps ?? []).filter((s) => s.type === "function_call");
            if (calls.length === 0) return interaction.output_text ?? "";

            const results = [];
            for (const call of calls) {
              const result = await driver.callTool(call.name, JSON.stringify(call.arguments));
              console.log(`[${turn}] ${call.name} ${JSON.stringify(call.arguments).slice(0, 100)} -> ${result.isError ? "error" : "ok"}`);
              results.push({
                type: "function_result" as const,
                name: call.name,
                call_id: call.id,
                is_error: result.isError,
                result: [
                  { type: "text" as const, text: result.text || "ok" },
                  // IDs, element tokens and other details
                  ...(result.structuredJson ? [{ type: "text" as const, text: result.structuredJson }] : []),
                  ...result.images.map((image) => ({
                    type: "image" as const,
                    mime_type: image.mimeType,
                    data: image.dataBase64,
                  })),
                ],
              });
            }
            interaction = await ai.interactions.create(
              { ...request, input: results, previous_interaction_id: interaction.id },
              { timeout: TIMEOUT_MS },
            );
          }
          return `Stopped after ${maxTurns} turns.`;
        } finally {
          await driver.shutdown();
          // shutdown() drains the runtime; this releases the native handle.
          (driver as unknown as { uniffiDestroy(): void }).uniffiDestroy();
        }
      }

      console.log(await run(process.argv[2] ?? "List the apps that are running."));
      ```


## 範例：在您打字的同時將報名者加入通訊錄 {#example-add-sign-ups-to-contacts-while-you-type}


1. **開啟「預覽程式」與「通訊錄」**

假設您想在「文字編輯」中撰寫狀態更新的同時，把 PDF 中的攤位報名者加入通訊錄。請下載 [signups.pdf](https://storage.googleapis.com/generativeai-downloads/learn/signups.pdf)，在「預覽程式」中開啟它，並開啟「通訊錄」，讓兩個目標應用程式都在執行中。


  

2. **啟動背景通訊錄任務**

執行代理，並指示它在背景工作，讓您繼續在「文字編輯」中打字。

  ```bash
  python gemini_cua_agent.py "The PDF signups.pdf is open in Preview. Add each
  person in its table to Contacts as a new contact with their first name, last
  name, company and email. Contacts is already open. Work in the background: I'm
  typing in TextEdit, so don't bring any window to the front. When all three
  contacts are saved, tell me what you added."
  ```


  

3. **繼續在「文字編輯」中打字並查看摘要**

切換到「文字編輯」繼續打字。代理會從「預覽程式」的螢幕截圖與無障礙樹狀結構讀取表格、從「通訊錄」的檔案選單建立每張名片、以元素 token 填寫欄位、在新的快照中驗證每張已儲存的名片，並在完成時印出摘要：

  ```text
  [1] list_windows {"session": "contacts_task"} -> ok (0.1s)
  [2] get_window_state {"window_id": 861, "session": "contacts_task", "pid": 39179} -> ok (0.4s)
  [3] invoke_menu {"pid": 39181, "session": "contacts_task", "window_id": 860, "path": ["File", "New Card"]} -> ok (0.5s)
  [5] set_value {"session": "contacts_task", "value": "Okafor", "pid": 39181, "element_token": "s00000003:7"} -> ok (1.1s)

  I have added and saved all three people from signups.pdf into Contacts in the background:
  1. Maya Okafor, Northwind Labs (maya.okafor@example.com)
  2. Daniel Reyes, Bluefin Studio (daniel.reyes@example.com)
  3. Priya Shah, Lumen Health (priya.shah@example.com)
  ```


[Gemini 與 Cua Driver 背景桌面自動化示範](https://storage.googleapis.com/generativeai-downloads/learn/gemini_cua_driver_demo.mp4)

螢幕錄影：Gemini 在背景操作「通訊錄」，使用者同時繼續在「文字編輯」中打字做筆記（52 秒，加速播放）。

## Gemini 桌面代理的使用訣竅 {#tips-for-gemini-desktop-agents}

* **給每次呼叫留出空間**：開啟思考功能時，單次 Gemini 呼叫可能需要一段時間，較長的計畫或較大的輸出可能需要數分鐘。請將要求逾時設為至少 20 分鐘（Python 中為 `timeout=20 * 60`），並為整個任務設定專屬的實際時間預算，而非較短的單次呼叫限制。
* **依步驟調整思考強度**：大多數 UI 步驟都屬於例行操作，因此 `thinking_level: "low"` 能讓迴圈保持靈敏。當任務需要真正的規劃時（例如比對兩份文件），再提高至 `"high"`。
* **保持觀察結果精簡**：`get_window_state` 會回傳視窗的無障礙樹狀結構（包含結構化元素與精簡的 Markdown 樹狀結構）以及一張螢幕截圖。當代理只需要新的元素 token 時，請傳入 `include_screenshot: false` 以略過圖片。
* **優先使用無障礙操作**：`set_value`、`invoke_menu` 以及透過 `element_token` 進行的點擊，都能在背景視窗上運作，且不依賴像素座標。
* **批次執行步驟以減少往返次數**：自 0.35 版起，`run_steps` 與 `run_script` 預設為啟用，可在一次工具呼叫中執行多個動作。
* **只傳送新的內容**：使用 `previous_interaction_id` 時，Gemini 會在伺服器端保留對話狀態，因此每個回合只需傳送新的函式結果。
* **提供聚焦的工具組合**：Cua Driver 擁有 50 多種工具（請參閱 [MCP 工具參考文件](https://cua.ai/docs/reference/cua-driver/mcp-tools)）。提供約十幾種桌面工具可讓提示詞保持簡短、選擇保持明確；當任務在網頁中進行時，再加入 `browser_*` 工具。
* **讓高風險操作保持有人監督**：請在獨立的作業系統使用者帳號或虛擬機器中執行無人值守的代理，並將購買、訊息、刪除與憑證排除在無人值守的任務之外。

## 後續步驟：Windows、Linux 與共用電腦 {#next-steps-windows-linux-and-shared-computers}

Cua Driver 同樣可在 Windows 10 與 11，以及 x86_64 Linux 桌面（X11 或搭配 AT-SPI 2 的 XWayland）上執行，使用相同的 MCP 伺服器與 SDK；平台詳細資訊請參閱 [Cua Driver 快速入門](https://cua.ai/docs/cua-driver/quickstart)。使用自訂 SDK 指令碼時，請將 `SYSTEM_INSTRUCTION` 中的 "macOS apps" 更新為符合您平台的內容。對於團隊工作流程，[Cua Spaces](https://cua.ai/spaces) 提供團隊成員與代理可共同觀察的共用虛擬電腦。

在 Windows（PowerShell）上，請使用下列指令安裝並啟動 Cua Driver：

```none
irm https://cua.ai/driver/install.ps1 | iex
cua-driver autostart kick
```

在 Linux（Bash）上，請使用下列指令安裝並啟動本機伺服器：

```bash
/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"
cua-driver serve
```


**開始使用 Gemini 打造桌面代理**

在 Google AI Studio 中取得 Gemini API 金鑰，並以 Cua Driver 將 Gemini 連接到原生桌面應用程式。

[Get API key](/apikey)
