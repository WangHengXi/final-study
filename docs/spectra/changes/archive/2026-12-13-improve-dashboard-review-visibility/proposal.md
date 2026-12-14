## Summary

調整備考首頁的桌面卡片編排，讓「今日複習」成為「今日待辦」左欄的直接下一個區塊，而非由「本週計畫」的高度決定其垂直位置。

## Motivation

目前在今日待辦為空或項目很少時，本週計畫仍會撐高第一列，將今日複習推到首屏之外。這使使用者進入首頁時容易錯過已到期或尚待處理的複習。

## Proposed Solution

- 將桌面首頁改為兩個彼此獨立的欄位：左欄依序呈現今日待辦與今日複習，右欄呈現本週計畫。
- 讓今日複習的位置只隨今日待辦內容的高度改變；待辦較少時，複習區塊應緊接其下；待辦增加時，複習區塊自然向下移動。
- 保持窄螢幕的單欄閱讀順序為今日待辦、今日複習、本週計畫。
- 新增可驗證首頁模板結構與卡片順序的測試，同時保留現有的到期複習計數、連結與空狀態行為。

## Non-Goals (optional)

不修改到期複習的計算、複習題排序、StudyTask 資料、首頁內容文案或本週計畫的資料呈現。

## Alternatives Considered (optional)

- 只降低空白今日待辦卡的最小高度：無法保證本週計畫較高時今日複習仍靠近待辦。
- 固定定位今日複習：在待辦變多時容易造成重疊或留下不必要空白。

## Impact

- Affected specs: study-dashboard
- Affected code:
  - Modified: apps/core/templates/core/dashboard.html
  - Modified: static/final-study/css/home.css
  - Modified: apps/core/tests.py
  - New: none
  - Removed: none
