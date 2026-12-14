## 1. 私人分析資料與弱點判讀

- [x] 1.1 [after: 1.2] 實作「Private weakness summaries by course and chapter」：依「Reuse private attempt data without a new analytics model」與「Define weakness with transparent course targets and chapter accuracy」彙整目前登入者擁有課程及其本人 Attempt 的作答數、答對數、正確率與課程目標狀態，依規格排序且排除零作答與他人資料；以 `apps/learning/tests.py` 的 Django 測試驗證計算、排序、目標判讀與資料隔離。
- [x] 1.2 在 `apps/learning/tests.py` 建立分析資料的基準 fixtures 與視圖測試輔助方法，使課程、章節、題目、作答時間和不同使用者的情境可重複表達；以執行對應 Django 測試確認 fixtures 同時覆蓋同一題多筆作答與他人資料邊界。

## 2. 趨勢與今日可行動項目

- [x] 2.1 [after: 1.2] 實作「Recent accuracy trend uses consecutive local-date windows」：依「Compare two explicit seven-day accuracy windows」以本地日期比較最近與前一期各 7 天的本人 Attempt，正確呈現上升、持平、下降或資料不足；以 `apps/learning/tests.py` 固定本地日期驗證兩個視窗邊界、百分比和四種狀態。
- [x] 2.2 [after: 2.1] 實作「Existing due-review order drives today's priority list」：依「Surface the existing due-review queue as today's priority」直接取用 `get_due_review_questions` 的前五項，保留既有排序、呈現課程和章節識別及既有複習頁入口；以 Django 測試驗證六題佇列僅顯示前五項、順序不變、空佇列不顯示題目。

## 3. 分析頁整合與空狀態

- [x] 3.1 [after: 1.1, 2.2] 在 `apps/learning/views.py`、`apps/learning/urls.py` 與分析模板建立受登入保護的 `/learning/review/analytics/`，將弱點摘要、趨勢與優先題目在同一頁提供給本人；以路由與模板 Django 測試驗證成功回應、未登入保護、各區塊內容與 `/learning/review/` 入口。
- [x] 3.2 [after: 3.1] 實作「Analytics explains unavailable data」：當沒有合格作答、任一趨勢區間缺資料或沒有到期題目時，頁面以清楚空狀態與相關下一步取代虛構的數據或趨勢；以 `apps/learning/tests.py` 驗證三種空狀態、成功回應與不渲染不存在的正確率或優先題目。
- [x] 3.3 [after: 3.1] 為分析頁加入與既有 StudyTrack 響應式視覺系統一致的樣式，使摘要、趨勢、優先題目和空狀態在桌面與窄螢幕皆可辨識；以手動桌面／窄螢幕檢查及既有 Django 模板測試確認內容、連結與可讀性均未遺失。

## 4. 整體驗證

- [x] 4.1 [after: 3.2, 3.3] 在 `apps/learning/tests.py` 將月曆今日標記測試改為檢視包含 `date.today()` 的當月，而非固定 2026-11，使測試無論執行日期都能驗證今天格具有 `is_today` 並保留回到當月的連結；接著執行 `uv run python manage.py test apps.learning`，確認複習分析沒有改變既有到期複習佇列、作答流程或其他 learning 行為，且新測試完整覆蓋私有弱點摘要、七天趨勢、今日優先清單與空狀態。

## 5. 導覽入口

- [x] 5.1 [after: 4.1] 將已登入主選單中的「複習分析（即將推出）」替換為連往 `learning:review-analytics` 的可點擊「複習分析」連結，保留既有其他選單項目；以 `apps/core/test_navigation.py` 驗證連結 URL 存在且舊提示文字不再輸出。
