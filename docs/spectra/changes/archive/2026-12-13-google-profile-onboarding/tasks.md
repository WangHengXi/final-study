## 1. Google 首次登入帳號建立

- [x] 1.1 實作「Google 首次登入先補填兩種名稱」（Google first-time sign-in collects account and display names）：在 Google 授權後以 django-allauth 社群註冊表單要求 `帳號名稱` 與 `顯示名稱`，並只在兩欄有效時建立 username、UserProfile 與社群帳號連結；Google 名稱僅能預填顯示名稱。於 `apps/accounts/forms.py`、社群註冊模板與 `config/settings/base.py` 接上流程，並新增整合測試驗證成功送出後資料皆正確儲存與登入流程延續。
- [x] 1.2 實作「Social account onboarding rejects an unavailable account name」：社群註冊對空白、格式無效與重複帳號名稱顯示帳號名稱欄位錯誤、保留已填顯示名稱，且不得留下 User、UserProfile 或社群帳號連結；以社群註冊整合測試驗證三種失敗提交與資料庫未變動。

## 2. 個人資料名稱管理

- [x] 2.1 實作「帳號名稱唯一且可由本人更新」與「Private profile editing」：在 `/profile/edit/` 同時提供必填 `帳號名稱` 與必填 `顯示名稱`，以交易式更新保證帳號名稱無效或重複時不改變 username、UserProfile、bio 或頭像，成功時導向 `/profile/`；於 `apps/accounts/forms.py`、`apps/core/views.py`、個人資料模板及 `apps/core/test_profile.py` 驗證成功改名、重複名稱失敗和既有頭像流程。
- [x] 2.2 實作「顯示名稱可重複且不得再回退為新 Google 名稱」與「Private self profile」：個人頁、導覽列及名稱欄位使用「帳號名稱」與「顯示名稱」的清楚用語，個人頁將帳號名稱顯示為 `@username`，並保留既有空白顯示名稱帳號以帳號名稱作為相容替代；以 `apps/core/test_profile.py` 驗證兩種名稱的呈現、空白既有資料的替代呈現及資料隔離。[after: 2.1]

## 3. 讀書夥伴改名相容性

- [x] 3.1 實作「好友關係依內部使用者身分維持」：使用者更新帳號名稱後，`/study-buddies/` 必須以新的精確 `@帳號名稱` 找到該使用者，既有 FriendRequest、Friendship 與 StudyBuddyActivity 仍指向同一使用者並可使用；在 `apps/social/test_views.py` 或同等整合測試建立關係、改名、搜尋新名稱後驗證關係與動態未遺失。[after: 2.1]

## 4. 完整驗證

- [x] 4.1 將完整測試的既有假設與目前行為對齊：儀表板測試只斷言「今日待辦」區塊不出現非今日事項，同時保留本週計畫呈現該使用者其他日期事項的行為；Resend 測試在覆寫 `RESEND_FROM_EMAIL` 時同步覆寫 `DEFAULT_FROM_EMAIL`，使 EmailMultiAlternatives 的預設寄件者與驗證設定一致。以 `.venv/bin/python manage.py test apps.accounts apps.core apps.social` 驗證完整套件通過。[after: 1.1, 1.2, 2.2, 3.1]
