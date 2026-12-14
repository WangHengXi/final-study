## Problem

月曆的來源 JavaScript 已在完成狀態切換後顯示「取消完成」文字，但部署所使用的 `staticfiles/final-study/js/study-calendar.js` 仍使用舊版符號 `↶`。因此使用者按下「完成」後會看見圖示，和月曆原本的文字操作方式不一致。

## Root Cause

`static/final-study/js/study-calendar.js` 已更新為文字按鈕邏輯，但由 Django `collectstatic` 產生並供部署使用的 `staticfiles/final-study/js/study-calendar.js` 沒有同步更新。現有測試只驗證刪除互動，未驗證完成狀態切換後的可見文字，無法攔住此差異。

## Proposed Solution

- 將月曆完成切換後的可見控制項固定為文字：完成時顯示「取消完成」，取消完成時顯示「完成」。
- 同步產生的靜態 JavaScript，使部署檔與來源檔採用相同的文字更新邏輯。
- 擴充前端控制器測試，驗證 JSON 完成切換後的文字、可存取名稱與完成樣式皆正確更新。
- 擴充月曆規格，明確涵蓋背景完成切換後的可見文字。

## Non-Goals (optional)

- 不改變完成／取消完成的伺服器端 API、權限判斷或資料庫欄位。
- 不重新設計月曆版面、顏色或其他行程操作。
- 不把文字操作改回圖示加提示文字的介面。

## Success Criteria

- 月曆事項完成後，畫面立即把操作文字改為「取消完成」，不顯示 `↶`。
- 使用者取消完成後，畫面立即把操作文字改為「完成」。
- 部署使用的靜態檔與來源 JavaScript 使用相同的完成切換文字。
- 自動化測試涵蓋上述兩種背景切換結果與其可存取名稱。

## Impact

- Affected code:
  - Modified: `static/final-study/js/study-calendar.js`
  - Modified: `staticfiles/final-study/js/study-calendar.js`
  - Modified: `tests/study_calendar_controller.test.js`
  - Modified: `docs/spectra/specs/study-calendar/spec.md`
  - New: none
  - Removed: none
