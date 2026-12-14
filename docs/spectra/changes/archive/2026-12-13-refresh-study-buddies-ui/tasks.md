## 1. 建立共享主題的社交視覺基礎

- [x] 1.1 實作「專屬社交頁樣式表透過共享主題角色呈現」：在 `apps/social/static/social/study_buddies.css` 提供命名空間化的柔和卡片、表單、按鈕、清單、空狀態與窄／寬螢幕版面，讓「Study-buddy surfaces consume shared theme roles」在所有支援主題下使用共享角色而非固定色票；以瀏覽器手動確認主題切換、窄螢幕堆疊與寬螢幕雙欄為驗證。
- [x] 1.2 實作「視覺狀態必須有文字與非色彩提示」：在同一樣式表提供可見 focus、hover、訊息與 disabled／空狀態的可讀回饋，讓搜尋欄、邀請動作、夥伴連結與固定動態控制不依賴顏色傳達狀態；以鍵盤 Tab 手動檢查每個控制項的焦點與可讀文字為驗證。

## 2. 重組讀書夥伴頁面

- [x] 2.1 [after: 1.1] 實作「以語意區塊和卡片建立夥伴頁的行動順序」：更新 `apps/social/templates/social/study_buddies.html`，讓「A user can discover and manage study-buddy relationships from a structured page」透過標題、搜尋、邀請、夥伴、訊息與空狀態區塊呈現，同時保留既有 GET／POST name、action、URL、CSRF token 與邀請／接受行為；以 `StudyBuddyViewTests` 的搜尋、邀請、接受案例及手動檢查空狀態為驗證。
- [x] 2.2 [after: 1.1] 實作「Study-buddy relationship data is presented with clear identity and responsive hierarchy」：在列表模板中為搜尋結果、邀請與夥伴項目提供既有頭像、顯示名稱、`@username`、替代文字與可辨識連結，並連結專屬外部樣式表；以 Django response assertions 與窄／寬螢幕手動檢查身分資訊及版面順序為驗證。

## 3. 重組一對一讀書動態頁

- [x] 3.1 [after: 1.1] 實作「固定動態保留表單語意並以時間紀錄呈現」：更新 `apps/social/templates/social/buddy_activity.html`，讓「A buddy pair can use fixed study-status shortcuts from a readable activity page」具有夥伴脈絡、三個可見文字快捷操作與送出者／文案／時間皆可讀的最新優先紀錄，同時保留三個 `activity_type` 值、獨立 CSRF form 與無自由文字欄位；以 `test_buddies_exchange_fixed_activities_in_reverse_order` 及手動檢查空紀錄為驗證。

## 4. 驗證既有行為與外部資產契約

- [x] 4.1 [after: 2.1, 2.2, 3.1] 實作「The social interface preserves existing authorization and feedback behavior」的回歸測試：擴充 `apps/social/test_views.py`，確認無效邀請仍提供文字回饋、原有 POST 欄位與 CSRF token 存在、非成員活動頁仍為 404，且重新設計未改變邀請、接受與固定活動行為；以 `python manage.py test apps.social` 為驗證。
- [x] 4.2 [after: 2.1, 2.2, 3.1] 驗證兩個社交頁載入可被 Django staticfiles 找到的專屬外部樣式表、沒有 inline `<style>`，且「Study-buddy surfaces consume shared theme roles」的 CSS 使用共享角色；更新 `apps/core/test_static_assets.py` 或適當的 social 測試，並以 `python manage.py test apps.core apps.social` 為驗證。
