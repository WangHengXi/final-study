## Why

目前的行事曆只能安排與標記讀書事項，無法記錄實際投入的時間。學習者需要把每次讀書連結到課程，並以每月與各課程的累積時數回顧投入情況。

## What Changes

- 新增可在開始前選擇既有課程的讀書計時頁面。
- 提供可調整讀書與休息時長的番茄鐘模式，以及不預設結束時間的正向計時模式。
- 儲存進行中的計時狀態與開始時間，讓使用者重新整理或離開後返回時能繼續顯示正確的計時結果。
- 在使用者結束計時後建立實際讀書紀錄，並提供按月與課程彙總的讀書時數回顧。
- 延續既有帳號與課程的資料隔離，避免任何使用者讀取或操作他人的計時與回顧資料。

## Capabilities

### New Capabilities

- `timed-study-records`: 建立課程連結的雙模式讀書計時、可恢復的進行中計時，以及個人月度讀書時數回顧。

### Modified Capabilities

- 無。

## Impact

- `apps/learning/models.py`：新增實際讀書紀錄與進行中計時所需的資料模型與遷移。
- `apps/learning/views.py`、`apps/learning/urls.py`、`apps/learning/forms.py`：新增計時、結束、放棄與月度回顧的私有路由及伺服器端驗證。
- `apps/learning/templates/learning/`、`static/final-study/css/`、`static/final-study/js/`：新增計時與回顧頁面，並讓瀏覽器根據已保存的開始時間更新顯示。
- `apps/learning/tests.py`：驗證資料隔離、兩種模式、恢復計時、結束計時與統計結果。
