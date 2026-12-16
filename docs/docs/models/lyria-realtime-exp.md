# Lyria RealTime 實驗版


!!! warning " "

      Lyria RealTime（`lyria-realtime-exp`）已
      [淘汰](/docs/deprecations/#lyria-deprecated-models)，並已於 2026 年 12 月 15 日
      關閉。它已不再於 Gemini API 或 Google AI Studio 中提供，API 也不會自動
      重新導向要求。Live Music API 工作階段會因 WebSocket 關閉錯誤而失敗，REST
      呼叫 `lyria-realtime-exp` 則會回傳 HTTP `4xx` 錯誤。

      [Live Music API](/api-reference/live-music/)（`BidiGenerateMusic` 端點）過去僅
      支援 `lyria-realtime-exp` 模型。即時串流音樂生成與 Google GenAI SDK 的
      `live.music.connect` 方法已不再提供。

      請移除或停用對 `lyria-realtime-exp` 的呼叫。如需非即時音樂生成，請使用
      [`lyria-4`](/docs/models/lyria-4/)、[`lyria-3.5`](/docs/models/lyria-3.5/) 或
      [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview/)。請參閱
      [使用 Lyria 生成與編輯音樂](/docs/music-generation/)。


Lyria RealTime（`lyria-realtime-exp`）曾是即時串流音樂生成的實驗版模型，
已於 2026 年 12 月 15 日關閉。它透過 WebSockets 串流 48 kHz 立體聲 PCM 音訊，
並以加權提示詞引導，預設生成器樂音訊，並提供選用的 `VOCALIZATION` 生成模式。

## 文件 {#documentation}

[使用 Lyria RealTime 即時生成音樂](/docs/realtime-music-generation/)指南在
2026 年 12 月 15 日關閉後仍以封存參考文件形式提供。如需使用
[`lyria-4`](/docs/models/lyria-4/)、[`lyria-3.5`](/docs/models/lyria-3.5/) 與
[`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview/) 的非即時音樂
生成替代方案，請參閱[使用 Lyria 生成與編輯音樂](/docs/music-generation/)。

## lyria-realtime-exp {#lyria-realtime-exp}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | **Gemini API** `lyria-realtime-exp` |
| 支援的資料類型 | **輸入** 文字（加權提示詞） **輸出** 音訊（原始 16 位元 PCM） |
| 串流限制 | **取樣率** 48kHz（立體聲） **控制延遲** 最長 2 秒 |
| 版本 | 如需詳細資訊，請參閱[模型版本命名模式](/docs/models/#model-versions)。已關閉：`lyria-realtime-exp` |
| 最近更新 | 2025 年 5 月 |



