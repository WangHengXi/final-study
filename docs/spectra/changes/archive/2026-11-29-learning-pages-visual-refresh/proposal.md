## Summary

重新整理「我的課程」與「我的行事曆」的資訊密度與互動層級，讓使用者進入頁面後立即看見課程狀態、可用操作與月曆內容，同時保留紫色莫蘭迪主題、所有既有資料、路由和操作流程。

## Motivation

現有課程 Hero、搜尋列與單欄課程卡片佔用過多垂直空間，卡片資訊不足；行事曆的標題與月份控制也過於分散，讓資料格子落在視窗較下方。這次需要以小範圍模板、CSS、JavaScript 與既有資料端點調整，改善使用節奏而不把學習工具改成花俏的展示頁。

## Proposed Solution

- 將課程頁改為緊湊 Hero、工具列與響應式 1／2／3 欄課程卡片，保留搜尋、分頁、建立課程和既有 URL。
- 擴充既有課程 JSON 為真實可推導的章節數、錯題數、學習設定、最近重做資訊與重做次數；沒有可計算的進度時顯示中性空狀態，不製造百分比。
- 將行事曆改為兩列的緊湊標題／月份工具列，加入回到今天的控制與今日日期樣式，保留月份切換、分類顏色、已完成狀態與日期預填建立事項。
- 加入可存取的 hover、focus 與窄螢幕版面規則，讓卡片、按鈕、任務標籤和日期格不溢位。

## Non-Goals

- 不變更 Course、Chapter、Question、Tag、StudyTask 或既有資料內容與關聯。
- 不刪除或改名既有路由、搜尋、分頁、建立課程、建立／編輯／切換／刪除事項或分類行為。
- 不新增真正的排序／篩選邏輯、進度演算法、資料分析或虛構的完成率；沒有功能的排序／篩選只作非互動的視覺提示。
- 不替課程引入強烈或每門不同的裝飾色盤，維持現有主題與任務分類色語意。

## Alternatives Considered

- 保留現有單欄列表並只縮小間距：無法提供使用者要求的課程狀態層級與寬螢幕效率。
- 以假資料填滿進度條與最近活動：會誤導使用者，因此只回傳能由現有資料和第一階段 Attempt 資料推導的資訊。
- 導入完整前端框架：目前 AJAX 列表已足夠，會擴大風險且無助於本次視覺目標。

## Impact

- Affected specs: `learning-page-density` (new), `ajax-data-lists` (modified), `study-calendar` (modified)
- Affected code:
  - Modified: `apps/learning/views.py`, `apps/learning/templates/learning/course_list.html`, `apps/learning/templates/learning/study_calendar.html`, `static/final-study/js/course-list.js`, `static/final-study/css/course-list.css`, `static/final-study/css/study-calendar.css`, `apps/learning/tests.py`
  - New: none
  - Removed: none
