## Context

StudyTrack 使用 django-allauth 65.21 處理信箱密碼註冊與社群登入。目前 `ACCOUNT_EMAIL_VERIFICATION` 為 `"none"`，所以本地註冊帳號不需確認信箱即能使用；`MAILERS` 則使用 Django console backend。專案既有的測試腳本已用 `requests` 成功呼叫 Resend API。

專案層級的模板目錄優先於 allauth 套件模板，因此可在不分叉 allauth 的前提下覆寫驗證信和帳號流程頁面。既有註冊與登入頁使用淡紫背景、白色圓角卡片、低飽和紫色連結與粉灰主按鈕，作為這次的視覺基礎。

## Goals / Non-Goals

**Goals:**

- 本地註冊帳號在信箱驗證完成前不能以密碼登入。
- Django 與 allauth 的信件統一經 Resend HTTPS API 寄送，祕密值不進版控。
- 驗證信具有品牌化 HTML 與等效純文字內容。
- 寄出、確認成功、無效連結與重寄頁面皆為繁中且符合既有帳號頁樣式。
- 測試可驗證寄信與帳號流程，但絕不寄出真實信件。

**Non-Goals:**

- 不重做密碼重設、變更信箱、登入碼或其他 allauth 通知信。
- 不變更既有 Google 社群登入政策，也不導入多因素驗證。
- 不建立寄信佇列、webhook、分析儀表板、取消訂閱或行銷信系統。
- 不回填既有帳號的驗證狀態。

## Decisions

### 本地註冊採強制一次性連結驗證

將 allauth 的信箱驗證設為 mandatory，保留其已驗證的一次性連結流程，而非建立自訂資料表或驗證碼介面。註冊成功會建立 pending email、寄出驗證信並導向已寄出頁；驗證前密碼登入被 allauth 拒絕，驗證成功後才可使用正常登入路徑。

此作法與現有 allauth 模板契約相容，且沒有需求要求使用者輸入數字碼。數字碼方案會多出輸入頁與瀏覽器狀態管理，故不採用。

### 專案自有的 Resend Django 郵件 backend

在 accounts app 內建立小型 Django email backend，把 `EmailMessage` 與 `EmailMultiAlternatives` 轉成 Resend email API payload，再設定為 `EMAIL_BACKEND`。因此 allauth 現有的 `msg.send()` 和其他 Django 郵件會共用同一條寄送路徑，不需要在 view 直接呼叫 Resend。

backend 從環境讀取 `RESEND_API_KEY` 和 `RESEND_FROM_EMAIL`；用既有 `requests` 依賴將 bearer token 僅放在 HTTPS Authorization header，且不記錄 token 或收件內容。當 backend 啟用但缺少任一變數時，設定層必須清楚失敗；`DEFAULT_FROM_EMAIL` 使用該寄件人。backend 保存主旨、收件者、純文字內容和可選 HTML，並遵守 Django `fail_silently`：false 時 API／網路失敗會拋出寄送錯誤，true 時回報零封寄出。

不採用第三方 Resend backend，因為此 adapter 的介面小且穩定、不增加依賴，也能精確測試 payload 與失敗語意。

### 僅覆寫註冊驗證信與其網頁流程

提供 allauth 註冊驗證信的專案版主旨、文字信和 HTML 信。HTML 信顯示 StudyTrack、寄送原因、主要確認動作、可見備援 URL，以及連結失效時的說明；文字信提供相同動作與 URL。

覆寫 allauth 的驗證已寄出頁與信箱確認頁。頁面提供下一步、重寄或管理 pending email 的連結，無效／過期連結須提供恢復路徑，且不得顯示 confirmation key。

不覆寫所有 allauth 信件，因為這次已確認範圍是註冊驗證；未來可在另一項變更新增共用信件樣式。

### 將 Resend 與帳號流程測試隔離

測試以 settings override 與 HTTP mock 執行，不能呼叫真實 Resend。測試需驗證 backend 的文字／HTML payload、遺漏設定、非靜默與靜默失敗；帳號流程需驗證 pending 到 verified 的狀態轉移、驗證前登入被拒、信件渲染、成功確認，以及無效／過期連結和重寄路徑。

## Implementation Contract

**行為：** 訪客完成有效本地註冊後，收到 Resend 寄送的驗證信，但在點擊確認前不能用該密碼登入。信件包含 StudyTrack 品牌 HTML 與等效純文字。有效的一次性連結標示對應地址為 verified；無效或過期連結提供恢復路徑而非未處理錯誤；pending 帳號可透過標準 account-email 路徑重寄。

**介面與設定：** `RESEND_API_KEY` 為私密憑證，`RESEND_FROM_EMAIL` 是 Resend 已驗證網域的寄件人。設定的 Django backend 接受標準 Django 信件物件，送出 from、recipients、subject、text 與可選 html 至 Resend HTTPS endpoint；呼叫端只使用 Django 正常寄信介面。

**失敗模式：** 必填 Resend 設定缺失時，應用程式設定明確失敗。Resend 拒絕或網路失敗在 `fail_silently` 為 false 時向上傳遞、為 true 時回報零封；此變更不把 API key 或信件內容記錄到 log。測試不使用真實 API key 或網路。

**驗收：** 自動測試覆蓋 Resend payload／失敗語意與本地註冊完整生命週期；staging 手動測試以已驗證寄件人確認收到品牌 HTML 信、點擊連結並在驗證後成功登入。

**範圍內：** 本地信箱密碼註冊、全域 Django 寄送通道、註冊驗證信模板、確認相關帳號頁和測試。

**範圍外：** 社群登入政策、既有帳號 migration、註冊驗證以外的 allauth 信件，以及非同步寄信基礎設施。

## Risks / Trade-offs

- [Resend 寄件地址未驗證] → 部署文件與設定要求 `RESEND_FROM_EMAIL`；上線前在 staging 使用已驗證網域。
- [Resend 暫時失敗導致使用者收不到信] → 保留 allauth 重寄路徑並監控寄送錯誤；在使用者點擊連結前絕不標示 verified。
- [強制驗證影響經 signup view 的現有測試] → 僅更新此 view 的測試；直接建 user 的測試不受寄信影響。
- [郵件客戶端不顯示 HTML] → 固定提供等效的純文字與備援連結。
- [allauth 升級改變模板 context] → 覆寫範圍限於已使用的模板名，並以渲染測試鎖定目前 allauth 版本行為。

## Migration Plan

1. 加入 backend、環境設定、allauth policy、模板與測試，不變更資料庫 schema。
2. 在部署祕密管理設定已驗證寄件人與 production API key，兩者皆不得提交。
3. 部署至 staging，走完註冊、收信、確認連結與驗證後登入。
4. 上線後監看 Resend delivery 與應用程式錯誤。
5. 如需 rollback，還原舊 backend 和 `ACCOUNT_EMAIL_VERIFICATION = "none"`；pending confirmation 紀錄可保留給 allauth 管理。

## Open Questions

- 無。寄件人地址是部署階段以 `RESEND_FROM_EMAIL` 提供的營運值，不是原始碼決策。
