## 1. 到期佇列與資料規則

- [x] 1.1 實作 Private due-review queue 與「以最近一次重做與課程間隔判定到期」、「依學習風險排序，而非建立不可見分數」：為指定使用者計算只含本人題目的到期 Question，排除無設定與無紀錄題目，並依最新結果、熟悉程度、到期日與最近重做時間排序；以 `apps/learning/tests.py` 的到期邊界、排序與跨帳號隔離測試驗證。

## 2. 連續複習流程

- [x] 2.1 實作 Continuous due-review session 與「重新計算佇列並以工作階段保留本次摘要」：受保護的 `/learning/review/` 一次顯示一題，僅接受目前到期佇列中的題目提交，成功後新增獨立 Attempt、重新選出下一題，並在佇列清空時顯示本次完成/答對/答錯摘要；以 `apps/learning/tests.py` 的有效提交、失效或跨帳號提交、空佇列與摘要測試驗證。 [after: 1.1]

- [x] 2.2 擴充 Continuous creation of private redo attempts，讓連續複習建立的 Attempt 完整出現在既有題目詳情歷程，且仍能使用原有單筆編輯與刪除；以 `apps/learning/tests.py` 驗證新紀錄不覆寫既有紀錄與既有管理路由持續可用。 [after: 2.1]

## 3. 首頁入口與整合驗證

- [x] 3.1 實作 Overview review entry point 與「首頁僅展示摘要與單一入口」：登入後首頁顯示個人的到期題數和複習連結，零筆時顯示明確空狀態且不洩漏題目內容；以 `apps/core` 的首頁測試驗證有題與無題使用者的呈現及隱私界線。 [after: 1.1]

- [x] 3.2 執行 `uv run python manage.py test apps.learning apps.core`，確認新的到期判定、連續提交與首頁摘要不破壞既有課程、錯題、Attempt 與行事曆行為；手動確認首頁入口可走至完成摘要。 [after: 2.2, 3.1]
