## Why

StudyTrack 目前只有繁體中文介面，英文使用者無法以熟悉的語言使用導覽、表單與學習流程。現在需要讓每位使用者能在全站切換繁體中文與英文，同時保護其自行輸入的學習資料不被改寫或翻譯。

## What Changes

- 提供繁體中文與英文的全站介面文字，涵蓋共用導覽、核心頁面、學習頁面、社群頁面與帳號流程。
- 在偏好設定提供語言選擇；登入使用者的選擇會保存為個人偏好，未登入訪客的選擇會在目前瀏覽器工作階段保留。
- 讓所有支援的語系套用一致的 HTML 語言標記、表單標籤、驗證／錯誤訊息與頁面標題。
- 保持使用者建立或輸入的課程、任務、題目、筆記、個人資料及其他內容原樣保存與顯示，不自動翻譯。

## Capabilities

### New Capabilities

- `bilingual-interface`: 提供繁體中文與英文的全站介面切換、語言偏好保存與未登入訪客的工作階段選擇。

### Modified Capabilities

- `account-profile-settings`: 偏好設定從僅顯示目前語言擴充為可選擇並保存繁中或英文。
- `shared-navigation`: 共用頁面框架與導覽列依目前語系呈現文字與 HTML 語言標記。

## Impact

- Django 國際化設定、中介層、URL／語言選擇處理與翻譯目錄。
- `apps/accounts` 的使用者偏好模型、表單與 migration。
- `apps/core` 的共用 context processor、偏好設定、基底模板、導覽與測試。
- `apps/learning`、`apps/social`、`templates/account` 的使用者可見模板、表單與測試，以及必要的 JavaScript 顯示文字。
