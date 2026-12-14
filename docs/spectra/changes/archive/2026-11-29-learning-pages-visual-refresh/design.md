## Context

課程頁現以大尺寸 Hero、單欄 AJAX 卡片與獨立的建立按鈕組成；資料端點目前只回傳名稱、代碼、建立者和詳細頁 URL。行事曆已具備私有月曆、分類色、完成樣式和日期預填，但標題、月份切換和建立按鈕分散，且今日沒有明確資料旗標或樣式。

這是跨 Django view、JSON contract、template、vanilla JavaScript 和 CSS 的介面調整。它依賴 `question-images-and-attempts` 先完成，才能在課程卡片顯示真實 Attempt 衍生資訊；在尚無 Attempt 時採用明確空狀態。

## Goals / Non-Goals

**Goals:**

- 讓兩頁在桌機與手機一進入視窗就呈現清楚的資料和下一步操作。
- 保留所有既有資料、路由和工作流程，並提高課程卡片與日曆日期的可點擊辨識。
- 只顯示資料庫可正確推導的課程資訊，不製造完成率或活動資料。
- 使用既有 shared theme roles 及固定的任務分類色，維持成熟安靜的莫蘭迪外觀。

**Non-Goals:**

- 不新增資料表、後端排序／篩選行為、資料分析或新的 JavaScript framework。
- 不變更 Course、Chapter、Question、Tag、StudyTask、Attempt 的既有資料內容、權限或 URL。
- 不調整 Overview、待辦、個人頁、頭像或課程詳細頁的視覺與功能。

## Decisions

### Compact responsive course hierarchy

課程頁將 Hero 收斂為標題、說明、數量 badge 與明確「＋ 新增課程」主操作；搜尋 form 變成同一工具列。AJAX JavaScript 持續負責搜尋、分頁、history state、載入與錯誤狀態，但把每個項目渲染為資料密集的卡片。CSS grid 使用單欄作為窄螢幕基線、中等寬度兩欄、寬螢幕三欄，卡片高度由內容決定並提供受限、可存取的 hover／focus feedback。

不把卡片整列維持成列表，因為無法在寬螢幕中改善密度；不引入 framework，因為現有 endpoint 和 vanilla renderer 已完整承擔互動需求。

### Truthful derived course metadata

課程資料端點在保留既有 JSON 欄位、搜尋、排序與分頁契約下，加入章節數、錯題數、學習設定存在狀態、最近 Attempt 日期與正誤、Attempt 次數。聚合必須以所有者的課程資料庫關聯推導，避免 N+1 查詢；沒有 Question 或 Attempt 的課程回傳明確空值，前端顯示「尚未開始整理」或等效中性文字。介面不顯示百分比進度條，因為資料目前沒有定義可靠分母。

不以課程建立時間偽裝成學習活動，也不在這個 change 增加真正可用的排序／篩選參數。

### Unified calendar toolbar and preserved date creation

行事曆模板保留月 query、前後月連結、任務分類、完成操作與每一日期的 create-task URL；將它們置入兩列工具列，加入指向當月的「今天」控制。view 在 calendar cell context 加入今日旗標，CSS 以 theme role 標示今天，且日期格 hover／focus 讓「點擊新增該日事項」更可辨識。日期連結原本的 `date=YYYY-MM-DD` prefill 是不可變行為。

不將月份切換改為 JavaScript state 或拖曳月曆，避免改變既有可連結、可返回的伺服器端月份導航。

### Theme roles, semantic category colors, and reduced motion

一般卡片、邊框、文字、hover 和 today surfaces 使用既有 `--theme-*` 角色；不為每門課設定獨立色盤。日曆的一般、讀書、考試、作業、生活標籤保持固定語意色，已完成內容保持淡化及刪除線。互動 transition 在 `prefers-reduced-motion` 下關閉，窄螢幕規則必須讓長課名、月份和按鈕不溢位。

### Repair applied layout contracts

**Supersedes**: learning-pages-visual-refresh / Compact responsive course hierarchy

已完成的呈現工作在實際頁面未套用：課程頁 header 與工具列退化為左側未排版文字，AJAX 結果退化為單欄；行事曆月份控制也垂直堆疊。這次補償修復先以瀏覽器確認 CSS／JS 資源、實際 DOM class 與 renderer 輸出，再使 template、靜態 selector 及動態卡片 class 使用同一契約。它不新增任何設計語言或資料功能。

## Implementation Contract

- **課程頁行為:** `/learning/courses/` 保留現有搜尋、分頁、detail URL 與建立課程路由。它以緊湊 header、搜尋工具列和響應式課程卡片顯示真實 metadata；卡片顯示名稱、代碼、建立者、章節數、錯題數、學習設定狀態、最近 Attempt 或空狀態、Attempt 次數和詳情操作。
- **JSON 介面:** `/learning/courses/data/` 成功 payload 保留 `id`、`name`、`code`、`owner_display_name`、`detail_url` 和既有 pagination 欄位，另加入可序列化的 `chapter_count`、`question_count`、`has_learning_setting`、`last_attempted_at`、`last_attempt_is_correct`、`attempt_count`。該端點依舊只傳 request user 的課程、對無效 page 回 400、對訪客回 JSON 401。
- **行事曆行為:** `/learning/calendar/` 仍以 `YYYY-MM` 決定顯示月份，每個日期仍可建立已預填相同日期的事項。工具列能前後切換月份並回到包含今天的月份；今日 cell 可辨識，任務分類色和已完成樣式不變。
- **可用性與響應式:** 所有新互動元素具可見 focus；寬螢幕使用多欄但窄螢幕回到單欄／可換行工具列。課名、代碼、月份、標籤和按鈕不可造成水平捲動或文字溢位。所有動畫遵守 reduced-motion preference。
- **驗收:** Django tests 驗證擴充 JSON metadata 的所有者隔離、空值與既有 pagination；calendar tests 驗證 today context、月導航和日期 prefill；以瀏覽器截圖在桌機和手機寬度檢查 `/learning/courses/` 與 `/learning/calendar/`。既有建立、搜尋、日曆新增、分類與完成行為的 tests 必須通過。
- **Scope:** 僅修改課程列表與行事曆的資料呈現和視覺層；不改變任何模型內容、既有路由、頭像、Overview 或其他頁面。
- **Layout repair acceptance:** 在桌機寬度，課程頁所有主要內容位於同一最大寬度容器、header 為左右兩側、搜尋為完整工具列、結果為兩欄卡片；行事曆為 header 與新增按鈕的第一列，以及前月／標題／次月與今天水平排列的第二列。手機寬度可改為單欄或堆疊。Console 無相關 JavaScript error，Network 無課程或行事曆 CSS／JS 404；既有搜尋、分頁、連結、月導航、日期預填、分類、完成和刪除操作不變。

## Risks / Trade-offs

- [課程 aggregate 讓列表查詢變慢] → 以 annotation／subquery 取代逐卡查詢，並沿用現有 cache；Question 或 Attempt 更新時使該使用者快取失效。
- [依賴第一階段 Attempt 模型] → 只在 `question-images-and-attempts` 通過測試後啟動這個 change；缺少 Attempt 時 change 不可開始實作。
- [CSS 密度調整造成窄螢幕擁擠] → 用 content-driven card 高度、文字折行、縮小控制與截圖檢查 375px 寬度。
- [裝飾色稀釋主題一致性] → 不採 per-course palette，只用 shared theme roles 與固定任務分類色。

## Migration Plan

1. 確認 `question-images-and-attempts` 已完成驗證，使 Attempt aggregates 可用。
2. 部署 view、template、JS 和 CSS 變更；不需要資料 migration 或資料轉換。
3. 在正式站檢查課程搜尋與分頁、長字串卡片、日曆月份導航、今天、日期預填、分類與完成操作。
4. 若發生顯示問題，回滾這些呈現檔案即可；資料、路由與既有操作不受影響。
