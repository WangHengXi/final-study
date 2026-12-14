## Why

Google 首次登入目前會自動建立帳號並以信箱前綴產生 username，使用者無法在建立時決定自己的帳號名稱，且目前個人資料頁也不能修改它。這會讓公開用於讀書夥伴搜尋的 `@帳號名稱` 難以辨識，也讓「帳號名稱」和顯示在介面上的名稱混在一起。

## What Changes

- 新增 Google 首次登入後的帳號資料補填流程；帳號完成建立前，使用者必須填寫唯一的帳號名稱與顯示名稱。
- 將唯一、用於 `@` 搜尋與新增讀書夥伴的 `username` 在介面中統一稱為「帳號名稱」。
- 將個人頁、導覽列與互動內容呈現的 `display_name` 在介面中統一稱為「顯示名稱」；顯示名稱可與其他使用者重複。
- 讓已登入使用者在個人資料編輯頁修改帳號名稱與顯示名稱；提交重複帳號名稱時保留其他輸入並顯示可理解的錯誤。
- 保持既有讀書夥伴關係以使用者內部身分識別綁定；使用者改帳號名稱後，既有關係不受影響，新的搜尋須使用新帳號名稱。

## Capabilities

### New Capabilities

- `social-account-onboarding`: Google 首次登入時收集並驗證帳號名稱與顯示名稱，再完成 StudyTrack 帳號建立。

### Modified Capabilities

- `account-profile-settings`: 個人資料編輯可更新唯一帳號名稱與顯示名稱，並更新帳號名稱／顯示名稱的介面用語與呈現規則。

## Impact

- Google 社群登入設定與 django-allauth 的社群註冊流程。
- `apps/accounts/forms.py`、`apps/core/views.py`、個人資料及帳號註冊模板。
- 現有使用者名稱驗證、個人資料與讀書夥伴搜尋的測試。
