## 1. 語系基礎與安全切換

- [x] 1.1 依「Django locale activation and catalog-based fixed copy」建立 `zh-hant` 與 `en` 的 Django 語系設定、LocaleMiddleware、翻譯目錄、語言切換端點及安全返回位置處理，使 Full-site fixed interface copy is available in Traditional Chinese and English 所需的模板、表單與帳號流程共用同一語系；新增核心語系設定與切換測試，並以 `python manage.py compilemessages` 和對應測試驗證。
- [x] 1.2 實作 Language selection has safe fallback behavior：只接受 `zh-hant` 與 `en`，將遺失、毀損或不支援值安全回退到繁體中文，且拒絕外部返回網址；新增涵蓋無效語言、安全重導與預設語系的測試，並以 `python manage.py test apps.core` 驗證。 [after: 1.1]

## 2. 使用者語言偏好

- [x] 2.1 依「Saved user language preference with anonymous session fallback」為 `UserProfile` 新增預設 `zh-hant`、僅允許兩種語言的持久欄位與 migration，讓既有與新建個人資料都有可用預設；新增模型／migration 測試，並以 `python manage.py test apps.accounts` 驗證。
- [x] 2.2 實作 Per-user persistent interface language：在偏好設定顯示繁體中文與 English、保存登入使用者選擇並立即套用；無效提交顯示欄位錯誤且保留有效舊值，兩個帳號的語言互不影響；新增設定視圖與表單測試，並以 `python manage.py test apps.core apps.accounts` 驗證。 [after: 2.1]
- [x] 2.3 讓未登入訪客以 session 保存語言切換，登入後由保存的 `UserProfile` 偏好覆蓋訪客 session，符合 Saved user language preference with anonymous session fallback；新增 guest session 與登入優先權測試，並以 `python manage.py test apps.core` 驗證。 [after: 1.2, 2.2]

## 3. 全站固定文字與共用框架

- [ ] 3.1 依「Complete surface audit and regression coverage」盤點並將 `apps/core/templates`、`apps/learning/templates`、`apps/social/templates`、`templates/account`、伺服器端固定文字與使用者可見 JavaScript 訊息納入繁中／英文 catalog，使 Full-site fixed interface copy is available in Traditional Chinese and English；建立兩種語系的 catalog 完整性檢查與代表性回應測試，並以 `python manage.py compilemessages` 和 `python manage.py test` 驗證。 [after: 1.1]
- [x] 3.2 實作 Shared shell exposes the active interface language：共用 base template 依目前語系輸出 `lang="zh-Hant"` 或 `lang="en"`，共用導覽以相同語系顯示固定標籤，但保留現有訪客／登入控制項、目的地、頭像與選單開關行為；新增 `apps.core` 導覽與 HTML 語言屬性測試，並以 `python manage.py test apps.core` 驗證。 [after: 1.1, 2.3]

## 4. 資料原樣呈現與完整驗收

- [ ] 4.1 實作 Learner-authored content remains language-neutral 與「Preserve user-authored content exactly」：在切換介面語言後，課程、任務、題目、答案、筆記、個人檔案等使用者輸入仍以資料庫原文呈現，系統不得翻譯、覆寫或建立平行資料；新增中英交叉內容呈現測試，並以 `python manage.py test apps.learning apps.core apps.social` 驗證。 [after: 3.1, 3.2]
- [ ] 4.2 執行 `python manage.py compilemessages` 與 `python manage.py test`，並手動以繁中和英文檢查首頁、登入／註冊、overview、課程、行事曆、題目、複習、社群、個人資料與偏好設定；確認 Full-site fixed interface copy is available in Traditional Chinese and English、Language selection has safe fallback behavior、Per-user persistent interface language、Shared shell exposes the active interface language 與 Learner-authored content remains language-neutral 的可見行為皆符合規格。 [after: 2.3, 3.1, 3.2, 4.1]
