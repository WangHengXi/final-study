## 1. Resend 郵件傳送基礎

- [x] 1.1 實作「專案自有的 Resend Django 郵件 backend」與「Resend delivery for Django email」，讓 Django `EmailMessage` 與 `EmailMultiAlternatives` 經 Resend HTTPS API 傳送寄件者、收件者、主旨、純文字與可選 HTML 內容，並遵守 `fail_silently` 的成功數量與錯誤傳播契約；以 mock HTTP 單元測試驗證 payload、API 拒絕、網路失敗與靜默失敗行為。[after: 1.2]
- [x] 1.2 設定全域 Django 寄送路徑，使 `EMAIL_BACKEND`、`DEFAULT_FROM_EMAIL`、`RESEND_API_KEY` 與 `RESEND_FROM_EMAIL` 形成不含祕密值的環境設定契約，並在缺少必要設定時清楚失敗；以 settings 測試驗證缺失設定及測試環境不會發出真實網路請求。

## 2. 強制註冊驗證與品牌體驗

- [x] 2.1 實作「本地註冊採強制一次性連結驗證」與「Mandatory verification for email-and-password registration」，將 allauth 設為本地註冊完成後必須使用一次性連結驗證、未驗證密碼登入被拒絕、驗證後可登入；以帳號流程測試驗證 pending、confirmed 與 login 三個狀態。[after: 1.1]
- [x] 2.2 實作「僅覆寫註冊驗證信與其網頁流程」與「Branded verification message and confirmation recovery」，覆寫註冊驗證信的繁中主旨、純文字與 HTML 模板，使 HTML 信包含 StudyTrack 品牌、主要確認動作與可見的備援 URL；以模板渲染測試檢查兩種內容和確認 URL。[after: 2.1]
- [x] 2.3 覆寫 allauth 的寄信完成、有效確認與無效／過期連結頁面，讓使用者看見繁中下一步、收件匣與垃圾信提醒，以及不洩漏 confirmation key 的重寄路徑；以頁面測試驗證成功確認、無效連結恢復流程與 pending 帳號重寄驗證信。[after: 2.2]

## 3. 整合驗證

- [x] 3.1 實作「將 Resend 與帳號流程測試隔離」，整合 Resend backend 與帳號流程測試，證明註冊驗證信經配置 backend 送出、驗證前無法登入、驗證後可登入，且測試沒有使用真實 API key 或網路；執行 `uv run python manage.py test apps.accounts` 驗證通過。[after: 2.3]
- [x] 3.2 以已驗證的 staging 寄件網域執行人工驗收：註冊、收到 StudyTrack HTML／文字驗證信、點擊確認連結、登入成功與重寄流程均可完成；在變更紀錄中記錄結果但不得記錄 API key 或收件者內容。[after: 3.1]
