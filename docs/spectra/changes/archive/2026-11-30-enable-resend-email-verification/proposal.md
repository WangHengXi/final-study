## Why

StudyTrack 目前允許使用者完成註冊後直接使用帳號，並且設定的郵件 backend 只會把信印在伺服器終端。專案已取得 Resend API key，需要在使用者登入前確認其持有註冊信箱，並以正式、符合品牌的信件完成這個流程。

## What Changes

- 要求以信箱和密碼註冊的新帳號完成信箱驗證後才能登入。
- 讓所有 Django 與 django-allauth 郵件透過 Resend API 寄送，憑證與寄件人皆從環境變數取得。
- 以 StudyTrack 的繁體中文文案覆寫註冊驗證信的主旨、純文字內容與 HTML 內容。
- 以 StudyTrack 風格覆寫「驗證信已寄出」、確認連結成功，以及無效／過期連結頁面，並提供重寄路徑。
- 為驗證流程與 Resend 郵件設定加入自動測試。

## Capabilities

### New Capabilities

- `email-verification`: 強制註冊信箱驗證、Resend 寄送，以及品牌化驗證信與網頁流程。

### Modified Capabilities

- None.

## Impact

- `config/settings/` 下的設定與部署環境變數。
- `templates/account/` 下的帳號模板與 `static/final-study/css/` 下的帳號樣式。
- `apps/accounts/` 下的郵件 backend 與帳號流程測試。
- 不新增資料庫 schema；現有 `requests` 依賴足以呼叫 Resend API。
