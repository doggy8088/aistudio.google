# Lyria RealTime 實驗版


!!! note " "

      Lyria RealTime（`lyria-realtime-exp`）已
      [淘汰](/docs/deprecations/#lyria-preview-models)，並將於 2026 年 12 月 15 日
      關閉。自該日起，它將不再於 Gemini API 或 Google AI Studio 中提供。API 請求
      不會自動重新導向。Live Music 工作階段將因 WebSocket 關閉錯誤而失敗，REST
      呼叫 `lyria-realtime-exp` 則會回傳 HTTP `4xx` 錯誤。

      [Live Music API](/api-reference/live-music/)（`BidiGenerateMusic` 端點）僅支援
      `lyria-realtime-exp` 模型。即時串流音樂生成將結束，Google GenAI SDK 的
      `live.music.connect` 方法也將在同一天停止運作。

      請在 2026 年 12 月 15 日之前移除或停用對 `lyria-realtime-exp` 的呼叫。如需
      非即時音樂生成，請使用 [`lyria-3.5`](/docs/models/lyria-3.5/) 或
      [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview/) 模型。請參閱
      [使用 Lyria 3.5 生成音樂](/docs/music-generation/)。


Lyria RealTime（`lyria-realtime-exp`）是已淘汰的實驗版即時串流音樂生成模型，
將於 2026 年 12 月 15 日關閉。它透過 WebSockets 串流 48 kHz 立體聲 PCM 音訊，
並支援加權提示詞引導。預設生成器樂音訊，也支援選用的 `VOCALIZATION` 生成模式。

## 文件 {#documentation}

[使用 Lyria RealTime 即時生成音樂](/docs/realtime-music-generation/)指南在
2026 年 12 月 15 日關閉前仍可供參考。如需使用
[`lyria-3.5`](/docs/models/lyria-3.5/) 與
[`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview/) 模型的非即時音樂
生成替代方案，請參閱[使用 Lyria 3.5 生成音樂](/docs/music-generation/)。

## lyria-realtime-exp {#lyria-realtime-exp}


| 屬性 | 說明 |
| --- | --- |
| 模型代碼 | **Gemini API** `lyria-realtime-exp` |
| 支援的資料類型 | **輸入** 文字（加權提示詞） **輸出** 音訊（原始 16 位元 PCM） |
| 串流限制 | **取樣率** 48kHz（立體聲） **控制延遲** 最長 2 秒 |
| 版本 | 如需詳細資訊，請參閱[模型版本命名模式](/docs/models/#model-versions)。已淘汰（實驗版）：`lyria-realtime-exp`（將於 2026 年 12 月 15 日關閉，不會自動重新導向） |
| 最近更新 | 2025 年 5 月 |



