# 如何用 Firebase 在幾分鐘內建立 Android 應用程式


**把想法變成應用程式**

在幾分鐘內從提示詞到你的主畫面。

[開啟 Build](/apps?features=build_android_app)


### 你需要的東西 {#what-you-need}

  * 一個 Google 帳號
  * 一個想嘗試的應用程式點子

  

**相關資源**

**[AI Studio 中的 Android 應用程式](/docs/aistudio-android/)**

設定、Firebase 與 Google Play 文件


  

**[Google Play 個人書庫應用程式](https://support.google.com/googleplay/android-developer/answer/18765789)**

資格、設定與更新常見問題


  

**[Firebase 部落格](https://firebase.blog/posts/2026/11/full-stack-android-apps-ai-studio-integration)**

使用 App Check 保護 Gemini 呼叫


  

**[將應用程式與 GitHub 同步](/learn/sync-your-ai-studio-apps-with-github/)**

將程式碼推送到 GitHub 並從 GitHub 拉取


每個人心裡都有一個個人 Android 應用程式的點子，但從點子到口袋裡真正能用的應用程式，才是困難的部分。直到最近，想把自訂應用程式裝到自己的手機上，還得安裝 Android Studio、設定 Gradle、透過 USB 線安裝，或支付 25 美元的開發人員註冊費。

現在不用了，我們做了許多改進，讓你現在可以用 [Google AI Studio](/apps?features=build_android_app)，在幾分鐘內從提示詞做出全端 Android 應用程式並裝到自己的手機上。用你自己的話描述一個 Android 應用程式，讓 Gemini 幫你建立，在瀏覽器中即時測試語音與 UI、連接 Firebase，並免費從 Google Play 的個人書庫安裝你的應用程式。

[從 Google AI Studio 打造、設計 Wayword 旅遊會話手冊，並透過 Google Play 安裝到 Android 手機](https://www.gstatic.com/aistudio-static/editorial/build-android-apps/3c2ff626.mp4)

打造應用程式、在瀏覽器中測試、加入 Firebase 與 Gemini 整合，並透過 Google Play 直接安裝到你的手機。

## 五個步驟，從提示詞到你的手機 {#go-from-prompt-to-your-phone-in-five-steps}


1. **描述你的 Android 應用程式**

在 AI Studio 中開啟 [Android 的 Build 模式](/apps?features=build_android_app)，選取 **Build an Android app**，並用你自己的話描述你希望應用程式做什麼。你可以直接在開場提示詞中指定視覺方向、版面結構與互動方式。

  [以 Wayword 提示詞開啟 Build 模式 →](/apps?features=build_android_app&prompt=Build%20a%20travel%20phrasebook%20called%20Wayword%2C%20always-light%20warm%20paper%20with%20a%20cobalt%20accent%20and%20serif%20headings.%20Center%20a%20spacious%20Tokyo%20flashcard%20with%20single-line%20script%2C%20phonetics%2C%20white-text%20Normal%20and%20Slow%20voice%20buttons%2C%20one%20city%20picker%20pill%20above%2C%20and%20a%20translator%20sheet.%20No%20chip%20rows%20or%20emoji.)

![在 AI Studio 中輸入 Wayword 旅遊會話手冊提示詞，並選取 Build an Android app](https://www.gstatic.com/cloud-cms/576167d4fadbab74173066df7b7bb82b.webp)


  

2. **在 Android 模擬器中建立與預覽**

![AI Studio 工作區：左側顯示生成的 Kotlin 與 Compose 檔案，右側顯示在雲端 Android 模擬器中執行的 Wayword](https://www.gstatic.com/cloud-cms/d6a2d619b2467d2c1b72d53466361ea6.webp)


  

3. **使用 Firebase 連接登入、儲存空間與 AI 邏輯**

![放大檢視對話內的 Enable Firebase 設定卡，正在佈建 Cloud Firestore 與 Gemini 整合](https://www.gstatic.com/cloud-cms/b62a42b059146d5693b2aa924424fcf9.webp)


  

4. **以 HD 測試，並用螢幕截圖精修**

在浮動模擬器工具列中開啟 **HD**，以高品質解析度檢視字體與間距。發現想調整的版面細節？點按右上角預覽列中的相機按鈕，把即時模擬器螢幕截圖直接附加進對話。

![雲端 Android 模擬器特寫，標示箭頭指向已開啟的 HD 串流與右上角的 Send screenshot to chat 按鈕](https://www.gstatic.com/cloud-cms/338cbed386848be1baf5bbaf2cca7fdc.webp)


  

5. **發布並掃描 Google Play QR code 安裝**

點按右上角工具列中的 **Publish**，並選擇 **Add your app to personal library**。免費將你的個人 Google 帳號（`@gmail.com`）與 Google Play 連接，用 Android 手機掃描生成的 QR code，即可從 Google Play 安裝；之後每當你推出新變更，隨時點按 **Update app**。

![放大檢視 AI Studio 中的 Publish 抽屜，顯示將此應用程式加入 Google Play 個人書庫](https://www.gstatic.com/cloud-cms/ff671d79462e2ba0ec23af306cb2eca6.webp)


## AI Studio 中 Android 應用程式的新功能 {#what-s-new-for-android-apps-in-ai-studio}

### 直接從 Google Play 安裝與更新 {#install-and-update-straight-from-google-play}

把自己的應用程式裝到手機上測試，曾經是行動開發最困難的一哩路。在 **Publish** 下，AI Studio 現在提供兩種 Google Play 發布管道，並為你處理自動應用程式簽署：

* **Google Play 個人書庫（免註冊費）**：選取 **Add your app to personal library** 並連接你的個人 Google 帳號（`@gmail.com`）。AI Studio 會簽署你的建置項目並產生 QR code，開啟[你的 Google Play 個人書庫](https://support.google.com/googleplay/android-developer/answer/18765789)中的私人上架頁面，不需要 USB 線、開發人員選項或 25 美元註冊費。之後進行編輯時，點按 **Update app** 即可透過 Google Play 推送更新。
* **最多 100 名測試人員的內部測試**：準備好與朋友、家人或隊友分享了嗎？選取 **Publish your app to internal testing**，連接 Google Play Console 開發人員帳號（一次性 25 美元費用），即可向最多 100 名測試人員發布已簽署的 Android App Bundle。

### 在對話中佈建登入、雲端同步與受保護的 Gemini 呼叫 {#provision-sign-in-cloud-sync-and-protected-gemini-calls-in-chat}

使用 AI 的行動應用程式，一旦需要真實資料或模型呼叫，往往立刻遇到瓶頸。把原始 Gemini API 金鑰嵌入 Android APK 會讓它面臨被抽取的風險，而自行架設自訂後端伺服器又會拖慢小型應用程式的開發。

當你要求帳號、已儲存的資料或 AI 功能時，對話內的卡片可讓你點按 **Enable Firebase**，在免費的 Firebase Spark 方案上啟用，不必離開 AI Studio：

* **使用 Firebase AI Logic 與 App Check 的用戶端安全 Gemini**：不必把原始 API 金鑰放進用戶端程式碼，就能從 Android 應用程式呼叫 Gemini Live、語音與視覺模型。AI Studio 會自動為瀏覽器與 USB 測試設定 App Check 除錯 token，並自動將 Google Play 建置項目切換為發布驗證。
* **一鍵 Google 登入與 Cloud Firestore**：AI Studio 會註冊你的應用程式簽署憑證、串接 Google 登入，並設定具有自動生成安全性規則的 Cloud Firestore，讓筆記、相片與收藏集跨裝置同步，並可離線使用。


!!! info " "

      **Google Play 個人書庫：** 將個人應用程式加入 Google Play，目前免費提供給特定國家與地區的個人 *@gmail.com* 帳號（測試版），更多地區即將陸續推出。

      [閱讀 Google Play 個人書庫常見問題](https://support.google.com/googleplay/android-developer/answer/18765789)，了解資格與支援地區。


### 即時 HD 模擬器串流 {#live-hd-emulator-stream}

在底層，AI Studio Build 會透過 Android CLI，依據最新的 Android SDK 文件生成單一 Activity 的 Kotlin 與 Jetpack Compose 應用程式，並套用 Material 3 主題。這種接地方式可讓 Gradle 相依性保持一致，並在多輪反覆運算中避免使用已淘汰的 Compose API。

對話旁的雲端模擬器是為緊密的視覺與音訊回饋迴圈而打造：

* **HD 顯示與即時瀏覽器音訊**：在浮動模擬器工具列中開啟 **HD**，檢查字體與視覺精緻度。取消模擬器音訊靜音，即可在瀏覽器中測試 Gemini Live 語音工作階段與口述旁白。
* **螢幕截圖轉代理視覺修正**：發現尷尬的邊距或被裁切的卡片？點按預覽列中的相機圖示，把即時模擬器畫面附加到提示詞，讓代理檢視並修正 UI，或在對話中要求捆綁 Google Fonts。

### 在瀏覽器預覽、手機硬體與 Android Studio 之間切換 {#move-between-browser-previews-phone-hardware-and-android-studio}

使用瀏覽器模擬器快速反覆調整版面、導覽、旋轉與音訊，接著在想要使用真實硬體感測器時，盡快移至實體手機。相機拍照、藍牙、NFC、即時 GPS，以及 Google 登入與 Google 地圖等 Google Play 服務，都可以在應用程式透過 Google Play 或 WebUSB 使用 **Install** 安裝到 Android 裝置後運作。

在每一步，你都擁有生成的專案。

開啟 **Code** 分頁直接檢視或編輯檔案、從 **Export** 選單下載完整的 Gradle ZIP，或[將應用程式與 GitHub 同步](/learn/sync-your-ai-studio-apps-with-github/)，以便繼續在 Android Studio 中開發。

## 從預先填好的 Android 提示詞開始 {#start-from-a-pre-filled-android-prompt}

每個連結都會開啟 Android 的 Build 模式並預先填好提示詞，讓你可以自訂它，或立即執行。


  

**[Wayword 旅遊會話手冊](/apps?features=build_android_app&prompt=Build%20a%20travel%20phrasebook%20called%20Wayword%2C%20always-light%20warm%20paper%20with%20a%20cobalt%20accent%20and%20serif%20headings.%20Center%20a%20spacious%20Tokyo%20flashcard%20with%20single-line%20script%2C%20phonetics%2C%20white-text%20Normal%20and%20Slow%20voice%20buttons%2C%20one%20city%20picker%20pill%20above%2C%20and%20a%20translator%20sheet.%20No%20chip%20rows%20or%20emoji.)**

旅遊 + 語音

翻閱口說城市字卡，包含單行文字、Normal 與 Slow 語音播放，以及快速片語翻譯表單。


  

**[Sunpath 黃金時刻規劃工具](/apps?features=build_android_app&prompt=Build%20a%20golden-hour%20app%20called%20Sunpath%2C%20always-light%20sand%20with%20an%20amber%20accent.%20Draw%20a%20bold%20continuous%20amber%20sun%20arc%20from%20sunrise%20to%20sunset%20with%20the%20sun%20at%20golden%20hour%2C%20sunrise%20and%20sunset%20cards%20below%2C%20city%20picker%2C%20and%20photo-walk%20sheet.%20No%20emoji%20or%20floating%20buttons.)**

地平線 + 散步

追蹤你所在地區的太陽，讓你永遠不會錯過完美的黃金時刻散步機會，包含城市切換與建議的散步行程表單。


  

**[散步語音腦力傾倒](/apps?features=build_android_app&prompt=Make%20a%20walking%20voice-note%20app.%20Let%20me%20hold%20one%20big%20button%20to%20ramble%20messy%20thoughts%20out%20loud%2C%20turn%20them%20into%20clean%20titled%20notes%20and%20next%20steps%2C%20and%20let%20me%20sign%20in%20so%20everything%20stays%20synced%20across%20my%20phones.)**

語音 + 同步

在散步時按住一個大按鈕，大聲傾倒思緒、整理下一步，並讓筆記在手機之間保持同步。


## 常見問題 {#faq}


  

??? note "**從 Google Play 安裝我的 Android 應用程式需要付費嗎？**"


      不需要。在[支援的國家與地區](https://support.google.com/googleplay/android-developer/answer/18765789)，使用個人 Google 帳號（`@gmail.com`）將個人應用程式加入 Google Play 個人書庫完全免費，不需要 25 美元註冊費。透過內部測試與最多 100 名測試人員分享，則使用標準 Google Play Console 開發人員帳號（一次性 25 美元費用）。


  

??? note "**我的 Android 應用程式內的 Gemini API 呼叫如何受到保護？**"


      AI Studio 會設定 Firebase AI Logic 與 Firebase App Check，而不是把原始 API 金鑰嵌入你的應用程式套件。瀏覽器預覽與 USB 安裝會自動使用受管理的除錯 token，而 Google Play 建置項目則會驗證來自你的應用程式的請求，不需要自訂後端伺服器。


  

??? note "**在 Google AI Studio 中設定 Firebase 需要信用卡嗎？**"


      不需要。從對話佈建 Google 登入、Cloud Firestore 與 Firebase AI Logic，使用的是免費的 Firebase Spark 方案，不需要計費。你可以在附加付款方式之前，先加入登入、同步的雲端儲存空間與 Gemini 呼叫。


  

??? note "**掃描 QR code 後，我要在哪裡找到 Google Play 中的應用程式？**"


      掃描 QR code 會開啟 Google Play 商店中的私人應用程式上架頁面。之後想在 Android 手機上再次找到它，請開啟 Google Play、點按你的個人資料相片，並選取 **Manage apps and device** > **Your personal library**。如需資格與疑難排解詳細資訊，請參閱 [Google Play 個人書庫應用程式](https://support.google.com/googleplay/android-developer/answer/18765789)的說明中心常見問題。


  

??? note "**我可以將 Android 應用程式程式碼匯出到 GitHub 或 Android Studio 嗎？**"


      可以。AI Studio 會生成一個標準的 Kotlin 與 Jetpack Compose 專案，完全歸你所有。開啟 **Code** 檢視畫面，並從 **Export** 選單選取 **Download as .zip file**，或[將應用程式與 GitHub 同步](/learn/sync-your-ai-studio-apps-with-github/)，以便繼續在 Android Studio 中開發。


**把你的下一個應用程式點子放上主畫面**

使用 Gemini 與 Firebase 建立自訂 Android 應用程式，接著掃描 QR code，從 Google Play 安裝它。

[開始建立](/apps?features=build_android_app)

