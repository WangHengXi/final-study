## Why

目前的讀書行事曆把所有安排侷限為讀書事項，無法自然記錄考試、報告與生活提醒；今日頁也只能查看，不能直接完成待辦。使用者需要在維持個人資料隔離與既有紫白莫蘭迪視覺的前提下，將每日安排改為可操作的通用規劃工具。

## What Changes

- 將日曆、表單與今日頁的「讀書事項」文案改為通用的「事項／我的行事曆／每日規劃」。
- 為既有 StudyTask 加入必填且有預設值的固定分類，讓一般事項、讀書／複習、考試、作業／報告與生活提醒可以用低飽和莫蘭迪標籤辨識。
- 保留課程關聯為選填；未選課程的事項可正常建立、顯示、完成、修改與刪除。
- 讓日曆日期格可直接以該日期預填新增表單，頁面新增按鈕則預填今天。
- 將備考首頁的今日區塊改成可直接切換完成狀態的 To-do List，並以資料庫保存完成狀態。
- 將 Overview 擴充為左側今日待辦、右側週一到週日的本週計畫。
- 新增每週重複建立：所選星期到結束日之間的每一筆事項均獨立，單次上限為 366 筆。
- 將 Overview 重做為緊湊的桌機雙欄卡片儀表板，保留既有資料與操作行為。
- 確保日期 query parameter 不只傳入 view，而是實際渲染為 HTML date input 的 YYYY-MM-DD value。
- 以參考圖作為 Overview 最終 UI：1200px 置中、桌機 58/42 雙卡、768px 才堆疊，且五種分類色在月曆與所有事項呈現一致。
- 維持所有事項、課程選項與操作僅限其擁有的已登入使用者。

## Non-Goals

- 不新增第三方行事曆同步、提醒通知、重複「系列」管理、拖曳排序或跨使用者共用事項。
- 不重新命名資料表或移除既有 StudyTask 資料；保留現有路由名稱以避免不必要的連結破壞。
- 不改變公開首頁、登入流程或全站紫白莫蘭迪設計系統。

## Capabilities

### New Capabilities

- 無。

### Modified Capabilities

- study-calendar: 將私人的月曆與事項建立流程擴充為通用事項、分類標籤與日期預填。
- study-dashboard: 將今日摘要改為可直接切換完成狀態的個人 To-do List。

## Impact

- 更新 apps/learning 的 StudyTask model、migration、form、views、routes、calendar 與事項表單。
- 更新 apps/core 的 overview 查詢與今日待辦模板。
- 更新 static/final-study/css/study-calendar.css 與 static/final-study/css/home.css，沿用既有紫白與莫蘭迪色彩 token。
- 擴充 apps/learning/tests.py 與 apps/core/tests.py，驗證分類、日期預填、完成切換及使用者資料隔離。
- 更新 dashboard template 與既有 home CSS，不更動 Overview 的查詢、完成切換、權限或重複建立邏輯。
