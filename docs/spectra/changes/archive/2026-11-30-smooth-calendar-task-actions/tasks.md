## 1. 刪除回應與伺服器保護

- [x] 1.1 實作「月曆刪除使用 JSON 成功回應與局部 DOM 移除」所需的刪除視圖回應：當 `POST /learning/calendar/tasks/<task_id>/delete/` 接受 JSON 時，成功回傳 HTTP 200 與已刪除 `id`；非 JSON 請求仍重導向到該事項月份，且既有登入、所有權與 CSRF 保護不變。於 `apps/learning/tests.py` 新增或更新 `StudyTaskActionViewTests`，驗證 JSON 成功、非 JSON 回退、未登入 JSON 401 與非擁有者 404。

## 2. 月曆事項的清楚操作文案

- [x] 2.1 實作「以狀態對應的文字按鈕取代符號操作」：在 `apps/learning/templates/learning/study_calendar.html`，未完成事項顯示「完成／刪除」，已完成事項顯示「取消完成／刪除」，並讓可存取名稱持續包含事項標題與目前動作；在 `static/final-study/css/study-calendar.css` 維持長標題時兩個按鈕可見且可鍵盤操作。於月曆 Django 測試驗證兩種完成狀態的可見文字與可存取名稱。

## 3. 無重新載入的刪除互動

- [x] 3.1 實作「失敗時保留事項並顯示月曆狀態訊息」及「Manage completion and removal of personal tasks」的月曆刪除行為：在 `static/final-study/js/study-calendar.js` 攔截刪除表單，以包含 CSRF 權杖的背景 POST 請求送出，成功時僅移除回應 `id` 對應的 `.study-calendar__task`，請求中停用按鈕；失敗、無效 JSON 或不符的 `id` 時保留事項、顯示「未能刪除事項，請再試一次。」並恢復重試。以手動瀏覽月曆確認刪除不會整頁跳閃、其他事項仍留在目前月份，並在模擬失敗回應時確認事項與錯誤訊息皆正確。

## 4. 整合驗證

- [x] 4.1 執行 `python manage.py test apps.learning.tests`，確認文字按鈕、JSON 刪除、非 JavaScript 重導向回退及任務所有權保護皆通過；再手動確認完成切換後文案在「完成」與「取消完成」間正確切換，且刪除成功後沒有完整頁面導覽。
