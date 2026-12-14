## 1. 課程資料與卡片工作區

- [x] 1.1 實作「Truthful derived course metadata」與「Authenticated paginated course data」：在不改變既有搜尋、分頁、所有者隔離和 JSON 欄位的前提下，為每筆課程回傳章節、錯題、設定和 Attempt 衍生 metadata，並讓課程／題目／Attempt 變更使清單 cache 失效；以 query payload、空 Attempt 和跨使用者的 Django tests 驗證。 
- [x] 1.2 實作「Compact responsive course hierarchy」與「Responsive course workspace hierarchy」：將 `/learning/courses/` 改成緊湊 header、工具列與 1／2／3 欄 AJAX 卡片，真實顯示 metadata 或空狀態，同時保留搜尋、history、分頁、detail 和 create route；以 renderer unit tests、course-list view tests 與桌機／手機手動檢查驗證。 [after: 1.1]

## 2. 行事曆工具列與共同可用性

- [x] 2.1 實作「Unified calendar toolbar and preserved date creation」與「Private monthly study calendar」：在既有月 query 和任務流程上提供整合月份控制、今天控制和今日 cell context／樣式，並保留前後月、日期預填、分類色、完成和操作路由；以 calendar view tests 驗證 today、月份連結和 `date=YYYY-MM-DD` prefill。 
- [x] 2.2 實作「Theme roles, semantic category colors, and reduced motion」與「Responsive interaction and theme continuity」：讓課程卡片與日曆工具列使用 shared theme roles、可見 focus、hover feedback、reduced-motion 與窄螢幕不溢位，同時維持固定分類色和完成淡化／刪除線；以 CSS content review、theme tests 與 375px／桌機截圖驗證。 [after: 1.2, 2.1]

## 3. 回歸與視覺驗收

- [x] 3.1 執行整體驗證：完成 learning 與 core Django tests、`python manage.py check`、課程搜尋／分頁與行事曆新增／編輯／切換／刪除事項回歸，並產出 `/learning/courses/` 和 `/learning/calendar/` 的桌機與手機實際截圖供確認；以所有命令通過和無文字／按鈕跑版為完成條件。 [after: 2.2]

## 4. 已完成呈現工作之補償修復

- [x] 4.1 實作「Repair applied layout contracts」：實際在瀏覽器檢查 `/learning/courses/` 和 `/learning/calendar/` 的 Console、Network 與輸出 DOM，找出造成 CSS／template／course-list renderer class 未套用的原因；修正同一 class 契約及資源載入，使課程頁在桌機為置中 header、完整搜尋工具列與兩欄緊湊卡片，行事曆為兩列緊湊且第二列水平的月份工具列；手機才可堆疊。保留搜尋、分頁、課程連結、月導航、日期預填、分類、完成及刪除行為，並以桌機與手機真實截圖、無相關 Console error／CSS 或 JS 404 及既有 Django 檢查驗證。 [after: 3.1]
