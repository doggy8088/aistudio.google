# 使用 Workspace 帳號存取 Google AI Studio

所有 [Google Workspace](https://workspace.google.com) 使用者預設都能存取 AI Studio。AI Studio 也是使用者管理 Gemini API 計費的主要位置。如果您是 Workspace 使用者，想開始使用 AI Studio，請參閱 [AI Studio 快速入門](/docs/ai-studio-quickstart/)。

## 疑難排解 {#troubleshooting}

如果您的 Google Workspace 帳號無法存取 AI Studio，您可能會看到類似以下的錯誤訊息：

`We are sorry, but you do not have access to Google AI Studio. Please contact
your Organization Administrator for access.`

如果您認為自己應該有權存取 AI Studio，請聯絡您的 Workspace 管理員。如果您能開啟 AI Studio，但建立專案或建立 API 金鑰失敗，請參閱[管理員與 Workspace 疑難排解](/docs/workspace/#admin-troubleshooting)。

## 為 Workspace 使用者啟用 AI Studio {#enable-ai-studio}


!!! note " "

      **重要事項**：本節內容適用對象為 Google Workspace 管理員。


身為 Google Workspace 管理員，您可以控管哪些人可以使用 AI Studio：

* 所有版本預設都會開啟 AI Studio。

* 您可以針對跨組織單位或組織單位內的使用者群組，關閉或開啟 AI Studio。

* Google Workspace for Education 版本：未滿 18 歲的使用者不得使用其 Google Workspace for Education 帳號使用 AI Studio，即使 AI Studio 設定已開啟也是如此。詳情請參閱[依年齡控管 Google 服務存取權](https://support.google.com/a/answer/10651918)。


!!! note " "

      如果您關閉 AI Studio，使用者將無法管理 Gemini API 的計費。


如要為機構中的使用者啟用或停用 AI Studio，請參閱[為使用者開啟或關閉 Google AI Studio](https://support.google.com/a/answer/15004095)。

## 僅為管理 Gemini API 計費的使用者開啟 AI Studio {#billing-group}

如果您不想為所有人開啟 AI Studio，可以只為管理 Gemini API 計費的使用者群組開啟。

1.  [建立群組](https://support.google.com/a/answer/167160)：前往 [admin.google.com/ac/groups](https://admin.google.com/ac/groups)，並將管理 Gemini API 計費的使用者加入群組。
2.  為該群組開啟 **Security** 標籤。詳情請參閱[使用安全群組控管機敏資料的存取權](https://support.google.com/a/answer/9468710)。
3.  在管理控制台中，前往[其他 Google 服務](https://admin.google.com/ac/appslist/additional)，依序點選 **AI Studio** 和 **Service status**。
4.  在左側的 **Groups** 底下，搜尋並選取您建立的群組。
5.  勾選 **ON** 方塊。
6.  點選 **Save**。

![](https://www.gstatic.com/cloud-cms/0b387a2e93b19fe4e6bd41475b82d8de.png)

## 管理員與 Workspace 疑難排解 {#admin-troubleshooting}

擁有 Google Workspace 或 Google Workspace for Education 帳號的使用者，即使管理員已開啟 Google AI Studio，仍可能遇到阻擋。大多數阻擋來自 Google Cloud 服務設定、IAM 角色或機構政策。

請使用這份檢查清單，確認您的機構允許使用者開啟 AI Studio、建立 Google Cloud 專案，以及產生 Gemini API 金鑰。

### 管理員啟用檢查清單 {#admin-checklist}

1.  **開啟 Google AI Studio：**在管理控制台中，依序前往 **Apps > Additional Google services > AI Studio**，並將 **Service status** 設為 **ON**，套用至使用者的組織單位或群組。請參閱[為使用者開啟或關閉 Google AI Studio](https://support.google.com/a/answer/15004095)。
2.  **確認年齡指定（Workspace for Education）：**確認受影響的使用者在管理控制台中指定為 18 歲以上。未滿 18 歲的使用者即使已開啟服務，也無法存取 AI Studio。請參閱[依年齡控管 Google 服務存取權](https://support.google.com/a/answer/10651918)。
3.  **開啟 Google Cloud 與專案建立功能：**在管理控制台中，依序前往 **Apps > Additional Google services > Google Cloud Platform**，並將 **Service status** 設為 **ON**。僅開啟 AI Studio 並不允許使用者建立 Google Cloud 專案或 API 金鑰。在 **Cloud Resource Manager API settings > Project Creation Settings** 底下，也請確認已啟用 **Allow users to create projects**。請參閱[控管機構中哪些人可以使用 Google Cloud](https://support.google.com/a/answer/9197205)。
4.  **授予專案建立存取權或預先建立專案：**當 Workspace 使用者在 AI Studio 中建立專案時，Cloud Resource Manager 會將專案置於網域的 Google Cloud 機構之下。已移除預設網域範圍 **Project Creator** 角色的機構，必須從以下兩種選項中擇一：
    *   授予 **Project Creator** 角色（`roles/resourcemanager.projectCreator`，包含 `resourcemanager.projects.create`），套用至機構的使用者或安全性群組。請參閱[管理預設機構角色](https://cloud.google.com/resource-manager/docs/default-access-control)。
    *   保持機構層級的專案建立功能受限，並改為提供專案。請為使用者建立專案，或在資料夾上授予 **Project Creator**，讓使用者能在 [Google Cloud console](https://console.cloud.google.com/projectcreate) 中建立專案。接著請他們[將專案匯入 AI Studio](/docs/api-key/#import-projects)，因為 AI Studio 在建立專案時無法選取父資料夾。
5.  **檢閱機構政策：**確認機構政策未封鎖 AI Studio 所需的 API 或服務帳戶：
    *   `constraints/gcp.restrictServiceUsage`：允許 Generative Language API（`generativelanguage.googleapis.com`）。請參閱[限制服務用量](https://cloud.google.com/organization-policy/restrict-services)。
    *   `constraints/iam.disableServiceAccountCreation`：在 AI Studio 中建立的新 API 金鑰，是繫結至 Google Cloud 服務帳戶的授權金鑰。封鎖服務帳戶建立功能會導致使用者無法在 AI Studio 中產生新的 API 金鑰。


### 常見專案建立錯誤 {#project-creation-errors}


| 症狀或錯誤 | 可能的原因 | 解決方法 |
| --- | --- | --- |
| 開啟 AI Studio 時遭到拒絕存取，或被重新導向至年齡驗證 | 管理控制台中已關閉 **AI Studio**，或 Google Workspace for Education 帳號未指定為 18 歲以上。 | 在 **Additional Google services** 底下開啟 **AI Studio**，並確認 Workspace for Education 使用者的 18 歲以上年齡標籤。 |
| 專案建立功能已停用（`FAILED_PRECONDITION`） | 管理控制台中已關閉 **Google Cloud Platform**、**Cloud Resource Manager API settings** 底下已停用 **Allow users to create projects**，或尚未接受 Google Cloud 服務條款。 | 在 **Additional Google services** 底下開啟 **Google Cloud Platform**、在 **Cloud Resource Manager API settings > Project Creation Settings** 底下啟用 **Allow users to create projects**，或登入 [Google Cloud console](https://console.cloud.google.com/) 接受服務條款。 |
| 建立專案時權限不足（`PERMISSION_DENIED`） | 使用者在機構上缺少 `resourcemanager.projects.create`，或機構政策封鎖了專案建立功能。 | 在機構上授予 `roles/resourcemanager.projectCreator`，或在 Google Cloud console 中建立專案後[將其匯入 AI Studio](/docs/api-key/#import-projects)。 |
| 已達 Google Cloud 專案配額（`RESOURCE_EXHAUSTED`） | 使用者或機構已達 Google Cloud 專案配額。 | 在 Google Cloud console 中刪除未使用的專案、[匯入現有專案](/docs/api-key/#import-projects)，或[申請提高專案配額](https://cloud.google.com/resource-manager/docs/creating-managing-projects#managing_project_quotas)。 |
| 已達 AI Studio 專案上限（`PERMISSION_DENIED`，或使用者介面中已停用專案建立功能） | 使用者已達 AI Studio 上限：建立的專案 10 個或匯入的專案 50 個。 | 從 AI Studio 中移除未使用的專案，或（在匯入專案少於 50 個的情況下）[匯入現有專案](/docs/api-key/#import-projects)。 |
| 專案已建立，但 Generative Language API 已停用 | 使用者缺少 `serviceusage.services.enable`，或 `constraints/gcp.restrictServiceUsage` 封鎖了 `generativelanguage.googleapis.com`。 | 在機構政策中允許 `generativelanguage.googleapis.com`，並在 Google Cloud console 中啟用 [Generative Language API](https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com)。 |
| 無法在匯入的專案中建立 API 金鑰 | 使用者缺少專案層級的金鑰建立 IAM 權限，或 `constraints/iam.disableServiceAccountCreation` 封鎖了繫結服務帳戶的建立。 | 授予[金鑰建立權限疑難排解](/docs/api-key/#key-permission)中所列的 IAM 權限，並允許在專案上建立服務帳戶。 |


## 後續步驟 {#whats-next}

* [Google AI Studio 的 Google Cloud IAM 權限](/docs/troubleshoot-ai-studio/#iam-permissions)：檢閱每項 AI Studio 功能所需的 IAM 權限。
* [使用 Gemini API 金鑰](/docs/api-key/#project-permission)：排解專案建立與 API 金鑰權限問題。

