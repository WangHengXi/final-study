## 1. 完成操作文字與靜態檔同步

- [x] 1.1 實作 **Use visible text for both completion states**：在 `static/final-study/js/study-calendar.js` 的 `data-calendar-toggle` 成功回應路徑中，依 `is_completed` 更新同一按鈕的可見文字為「取消完成」或「完成」，並維持相應 `aria-label` 與完成樣式；以 `node --test tests/study_calendar_controller.test.js` 驗證兩種 JSON 狀態更新。
- [x] 1.2 [after: 1.1] 實作 **Synchronize the deployable static controller with its source**：透過 Django 靜態檔收集流程，使 `staticfiles/final-study/js/study-calendar.js` 與來源使用相同的文字更新邏輯；以 `uv run python manage.py collectstatic --noinput` 後檢查輸出不含用於完成切換的 `↶` 或 `✓` 符號確認。

## 2. 行為測試與驗證

- [x] 2.1 [after: 1.1] 補齊 **Manage completion and removal of personal tasks** 的前端控制器測試：在 `tests/study_calendar_controller.test.js` 模擬成功完成與成功取消完成，驗證可見文字、包含行程標題的 `aria-label`、`study-calendar__task--completed` 類別與按鈕重新啟用；以 `node --test tests/study_calendar_controller.test.js` 驗證。
- [x] 2.2 [after: 1.2, 2.1] 執行月曆回歸驗證：以 `uv run python manage.py test apps.learning.tests` 確認初次渲染仍顯示「完成／刪除」與「取消完成／刪除」，並以 `node --test tests/study_calendar_controller.test.js` 確認背景切換不導覽且操作文字正確。
