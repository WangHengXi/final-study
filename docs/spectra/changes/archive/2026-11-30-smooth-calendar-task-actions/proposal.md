## Summary

將月曆事項右側的符號操作改為文字按鈕，並讓刪除事項在背景完成後直接更新目前畫面。

## Motivation

目前完成狀態可在不離開月曆的情況下儲存，但刪除事項仍會提交表單並重新導向整個月份。這會造成明顯跳閃，也讓完成與刪除兩個常用操作呈現方式不一致。

## Proposed Solution

- 將未完成事項的右側操作顯示為「完成」與「刪除」文字按鈕；已完成事項則顯示「取消完成」與「刪除」。
- 為刪除端點提供月曆使用的 JSON 成功回應，保留既有非 JSON 表單提交時返回該事項月份的行為。
- 月曆前端以背景請求刪除事項；成功後只移除對應事項列，不重新載入頁面。
- 刪除失敗時保留事項列並向使用者顯示可理解的錯誤訊息。

## Non-Goals (optional)

- 不新增刪除確認對話框。
- 不變更事項資料模型、分類、編輯流程或月曆的版面結構。
- 不調整儀表板上的事項操作。

## Alternatives Considered (optional)

保留傳統表單刪除與整頁重新導向；不採用，因為它是月曆跳閃的直接原因，且與既有背景完成切換的互動不一致。

## Impact

- Affected specs: study-calendar
- Affected code:
  - Modified: apps/learning/templates/learning/study_calendar.html
  - Modified: static/final-study/js/study-calendar.js
  - Modified: static/final-study/css/study-calendar.css
  - Modified: apps/learning/views.py
  - Modified: apps/learning/tests.py
  - New: none
  - Removed: none
