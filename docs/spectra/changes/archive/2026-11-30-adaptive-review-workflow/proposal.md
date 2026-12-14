## Why

StudyTrack 已能保存錯題、重做結果與課程複習間隔，但學習者仍要自行判斷今天該重做哪些題目，且每次重做都需要逐題開啟與提交。將現有資料整理為私人的每日複習清單與連續練習流程，能讓課程設定轉為可立即執行的下一步。

## What Changes

- 新增每日自動複習清單：只列出目前登入使用者、已到期且具有至少一筆重做紀錄的題目。
- 依題目最近一次重做結果、熟悉程度、課程複習間隔與今天日期，決定題目是否到期及其排序；答錯或標示不熟悉的到期題目排在前面。
- 新增連續複習頁面，讓使用者從清單逐題完成既有的「答對／答錯、熟悉程度、心得」紀錄，送出後前往下一題，並在結束顯示本次結果摘要。
- 在登入後的首頁顯示今日複習清單的數量與開始複習入口；沒有到期題目時顯示明確空狀態。
- 保持既有錯題詳情頁的單筆重做建立、編輯與刪除流程可用。

## Capabilities

### New Capabilities

- `adaptive-review-workflow`: 根據既有重做紀錄與課程設定產生私人到期複習清單，並提供連續完成複習的流程。

### Modified Capabilities

- `question-images-and-attempts`: 將既有的私人重做紀錄納入自動複習與連續提交流程，同時保留原有單筆管理方式。

## Impact

- `apps/learning/models.py`、`apps/learning/views.py`、`apps/learning/urls.py`：計算到期題目、處理連續複習與建立重做紀錄。
- `apps/core/views.py`、`apps/core/templates/core/dashboard.html`：在首頁提供私人複習摘要與入口。
- `apps/learning/templates/learning/`：新增或調整複習畫面與完成摘要。
- `apps/learning/tests.py`：驗證到期判定、排序、存取隔離與連續送出行為。
