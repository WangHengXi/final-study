## Problem

已登入導覽列的「選單」與帳號控制使用兩個獨立的下拉元件，因此可同時展開並互相重疊。帳號選單也重複提供「編輯個人資料」，而個人頁已提供同一目的的中央按鈕。

## Root Cause

`apps/core/templates/core/includes/navbar.html` 以兩個互不協調的原生 `<details>` 元件呈現主選單與帳號選單；目前沒有管理開關狀態、頁面外點擊或連結導頁前關閉的行為。

## Proposed Solution

- 讓主選單與帳號選單在同一時間最多展開一個；開啟其中一個時自動關閉另一個，再次點擊相同控制項時關閉自身。
- 在頁面空白處點擊時關閉所有導覽下拉選單；選取任一導覽或帳號選單連結時，導頁前先關閉選單，且新頁面初始狀態為收合。
- 維持選單面板在觸發控制項附近、位於導覽列上層且不超出可視區域，避免面板重疊或被遮蔽。
- 從帳號選單移除「編輯個人資料」；保留「我的個人頁」、「偏好設定」與 CSRF 保護的 POST 登出。
- 保留 `/profile/` 頁面中央通往 `/profile/edit/` 的「編輯個人資料」按鈕。

## Non-Goals

- 不調整 Overview、我的課程、行事曆、今日安排或本週計畫的內容、功能與版面。
- 不新增或修改個人資料欄位、頭像上傳、好友功能、聊天室或多語系功能。
- 不變更主要導覽項目的名稱、路徑或登入／登出權限模型。

## Success Criteria

- 開啟主選單後點擊帳號控制，主選單關閉且只有帳號選單展開；反向操作亦成立。
- 點擊任一控制項第二次會收合該選單；點擊頁面其他位置或任一選單連結後，兩個選單皆為收合。
- 帳號選單只顯示「我的個人頁」、「偏好設定」與登出，不顯示「編輯個人資料」；`/profile/` 仍有前往 `/profile/edit/` 的按鈕。
- 導覽列在桌面與小螢幕寬度下維持可操作，選單不重疊、不被導覽列遮蔽，也不水平溢出可視區域。

## Impact

- Affected code:
  - Modified: `apps/core/templates/core/includes/navbar.html`
  - Modified: `apps/core/static/core/navbar.css`
  - Modified: `apps/core/test_navigation.py`
  - New: `apps/core/static/core/navbar.js`（若以獨立 JavaScript 管理互斥與關閉行為）
  - Modified: `apps/core/templates/core/base.html`（僅在需要載入新的導覽 JavaScript 時）
- Affected specification: `shared-navigation`
