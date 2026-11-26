## 1. 資料模型與表單合約

- [x] 1.1 實作 Keep the compatible StudyTask schema and add fixed categories：新增不可空的五種 category 選項與 general 預設值，建立保留既有 StudyTask 資料的附加 migration，並維持 scheduled_date、notes、選填 course、owner 與完成狀態欄位。以 model focused tests、python manage.py makemigrations --check 及 python manage.py check 驗證。
- [x] 1.2 [after: 1.1] 實作 Keep owner-scoped forms and mutations as the security boundary：讓 StudyTaskForm 顯示通用中文標籤與 category，並讓選填 course 的 queryset 僅含目前 owner 的課程。以 form tests 驗證無課程建立、預設與指定分類，以及拒絕他人 course identifier。

## 2. 私人行事曆與安全操作

- [x] 2.1 [after: 1.2] 完成 Private monthly study calendar 與 Create and edit a dated study task 合約：呈現通用規劃文案，頁首新增預填今天，每個日期格以 YYYY-MM-DD date query 建立事項，且有效日期預填 scheduled_date、無效或缺少日期回退為今天。以 calendar 與 create-view tests 驗證 2026-11-26 預填、無效日期、月份導覽與 owner-only 月份結果。
- [x] 2.2 [after: 1.2] 實作 Use named return targets for completion toggles，完成 Manage completion and removal of personal tasks 的具名回跳合約：透過 CSRF 保護 POST 持久化完成狀態，只有固定 overview target 回到 overview，calendar 或未知 target 安全回退到事項月份，並維持 owner-only 編輯、切換與刪除。以 view tests 驗證資料庫切換、overview redirect、未知 target 回退與跨使用者 404。

## 3. 分類視覺與每日待辦

- [x] 3.1 [after: 2.1, 2.2] 完成 Categorized planner task presentation 與 Render category and completion as composable presentation states：更新月曆、事項表單模板與 study-calendar.css，讓五種分類各有低飽和莫蘭迪標籤或小卡，完成事項保留分類辨識但變淡並有刪除線，所有文案使用「我的行事曆」與「事項」。以 template response assertions 與 CSS source review 驗證五種分類和完成狀態。
- [x] 3.2 [after: 3.1] 完成 Dashboard summarizes only today's personal tasks 合約：讓 overview 以「今天有什麼安排？」呈現 To-do List，列出目前使用者所有今日事項的分類、標題、選填課程、圓形 CSRF 完成控制與「新增今天事項」日期連結。以 core view/template tests 驗證個人資料隔離、選填課程、持久化完成切換回 overview、完成視覺與空狀態。

## 4. 整體驗證

- [x] 4.1 [after: 3.2] 驗證完整每日規劃整合：執行 python manage.py check 與 python manage.py test，確認沒有測試顯示跨使用者事項資料或允許跨使用者操作，並人工檢視完成頁面仍採紫白、低飽和莫蘭迪設計。

## 5. 每週重複事項

- [x] 5.1 [after: 4.1] 實作 Create independently completable weekly recurring tasks 的 StudyTaskForm 重複設定、星期和結束日期欄位；驗證每週重複必須有星期、結束日期不可早於安排日期且預計筆數不得超過 366。
- [x] 5.2 [after: 5.1] 實作 Create independently completable weekly recurring tasks／Expand weekly recurrence into independent private tasks 的建立 view：以原子交易建立彼此獨立且 owner-only 的每週重複事項，並測試建立、完成隔離與超額時零寫入。
- [x] 5.3 [after: 5.1] 更新新增事項表單，在不重複時隱藏每週設定、在每週重複時顯示星期與結束日期。

## 6. 雙欄 Overview 與本週計畫

- [x] 6.1 [after: 4.1] 實作 Dashboard presents a private weekly plan 的 owner-only 週一到週日資料，並以測試驗證週界、跨使用者隔離與空日。
- [x] 6.2 [after: 6.1] 實作 Dashboard presents a private weekly plan 的響應式雙欄 Overview：左欄今日待辦可切換完成，右欄列出本週計畫、分類色與完整行事曆連結。

## 7. 擴充驗證

- [x] 7.1 [after: 5.2, 5.3, 6.2] 執行 makemigrations、migrate、Django check 與完整測試，確認重複事項不需要新的持久化 series 資料表且所有使用者邊界仍受保護。
- [x] 7.2 防止每週重複選擇的星期在起訖區間內沒有任何相符日期時，誤建立單筆不重複事項。

## 8. 儀表板視覺與日期輸入修正

- [x] 8.1 [after: 7.2] 實作 Compact Morandi dashboard presentation／Render a compact dashboard without changing planner behavior：將 Overview 保持既有資料與 POST 操作下重做為桌機 58/42 雙欄卡片、緊湊七日列、最多兩枚事項標籤與手機單欄版；以 template response assertions 驗證結構。
- [x] 8.2 [after: 7.2] 驗證 Create and edit a dated study task 的 HTML date input 直接輸出 scheduled_date 的 YYYY-MM-DD value，並以 response assertion 驗證 query date 與今天預設值。
- [x] 8.3 [after: 8.1, 8.2] 執行 Django check 與完整測試，確認僅改動呈現與日期 widget 格式，未改動 owner、完成切換、分類或重複事項契約。

## 9. 參考圖定稿與共用分類色

- [x] 9.1 [after: 8.3] 實作 Reference dashboard layout and completion state：以 1200px、58/42、24px、768px breakpoint、白色 20px 卡片、綠色完成控制與無虛構時間的待辦列取代先前 Overview 視覺規則。
- [x] 9.2 [after: 9.1] 實作 Adopt the reference layout and shared category tokens：讓 Calendar task labels 與 Overview 所有 task chips 使用指定五種固定背景／文字色，並以 template/CSS source assertions 驗證分類語意。
- [x] 9.3 [after: 9.2] 在桌機實際檢視 overview，執行完整測試、Django check 與 collectstatic，確認卡片並排、手機 breakpoint 與完成切換均可用。
