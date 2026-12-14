## Why

讀書計時與回顧的基本流程已修正，但番茄鐘在專注結束後沒有清楚提醒使用者已進入休息，休息結束後又自動切回讀書，使使用者錯過是否繼續的選擇。

## What Changes

- 在番茄鐘專注結束時，畫面立即切換為休息狀態並以可辨識訊息提醒使用者休息開始。
- 在休息結束時停止自動循環，呈現「要繼續讀書嗎？」的明確選擇；只有確認繼續才建立下一輪專注。
- 保持既有計時、儲存、放棄與月度回顧的規則。

## Capabilities

### New Capabilities

- 無。

### Modified Capabilities

- `timed-study-records`: 番茄鐘階段轉換改為可見休息提示和休息結束後的使用者確認。

## Impact

- `apps/learning/models.py`
- `apps/learning/views.py`
- `apps/learning/urls.py`
- `apps/learning/templates/learning/study_timer.html`
- `static/final-study/js/study-timer.js`
- `static/final-study/css/study-timer.css`
- `apps/learning/tests.py`
