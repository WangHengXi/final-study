## 1. 計時頁可操作狀態

- [x] 1.1 依「在沒有可選課程時改為引導而非無效表單」完成 Course-linked timer setup：使用者擁有課程時，`apps/learning/templates/learning/study_timer.html` 完整呈現課程、模式與番茄鐘設定；沒有課程時改顯示建立課程的可用連結，且不能提交無效計時。以 `StudyTimerSetupViewTests` 的新案例及瀏覽器手動檢查驗證。 [after: 1.2]
- [x] 1.2 為 Course-linked timer setup 補齊 `apps/learning/forms.py` 與 `apps/learning/tests.py` 的頁面狀態測試：只允許自己的課程與有效設定，並可區分空課程清單和輸入驗證錯誤。以 `uv run python manage.py test apps.learning` 驗證。
- [x] 1.3 完成 Active timer recovery and exclusive ownership 的完整狀態呈現：`static/final-study/js/study-timer.js` 與計時模板在重整後持續顯示正向或番茄鐘時間，並在桌面和窄螢幕下不裁切控制項。以既有恢復測試及手動重整驗證。 [after: 1.1]

## 2. 完成與回顧流程

- [x] 2.1 依「以伺服器儲存為完成紀錄的唯一來源」完成 Focus-only completion and discard 與 Completed timer feedback and review handoff：結束並儲存只建立一筆正確秒數的 `StudyRecord`，顯示已儲存與回顧連結；放棄則明示未儲存且不建立紀錄。以 `StudyTimerLifecycleViewTests` 的儲存、放棄與回饋斷言及 `uv run python manage.py test apps.learning` 驗證。 [after: 1.3]
- [x] 2.2 依「回顧以可讀時間與月份查詢呈現」完成 Private monthly study-time review：`StudyTimeReviewView` 與回顧模板接受 `month=YYYY-MM`，以小時／分鐘顯示該使用者的總計和課程分組，並為空月份保留明確空狀態。以 `StudyTimeReviewViewTests` 的月份、格式、刪除課程和跨使用者隔離案例驗證。 [after: 2.1]
- [x] 2.3 為計時與回顧頁套用既有共用主題角色及回應式版面，使文字、按鈕與卡片在使用者截圖所示的桌面尺寸和窄螢幕均可讀、可操作。以模板靜態資產檢查與兩個頁面的手動瀏覽器驗證。 [after: 2.2]

## 3. 可重現的本機驗證

- [x] 3.1 依「將本機啟動收斂為單一明確命令」在既有 README 或既有 `scripts/` 文件化安全的單一開發伺服器檢查、啟動與驗證步驟；不得自動終止未確認的行程。以從乾淨終端依文件啟動、載入 `/learning/timer/` 與 `/learning/study-time/` 驗證目前工作區頁面。 [after: 2.3]
- [x] 3.2 執行完整回歸驗證：以一個目前工作區的開發伺服器手動完成「建立課程 → 開始計時 → 結束並儲存 → 開啟回顧」流程，並執行 `uv run python manage.py test apps.learning`；確認其他使用者或本次變更以外的未提交檔案未被修改。 [after: 3.1]

## 4. 番茄鐘休息與繼續確認

- [x] 4.1 依「休息結束由使用者確認下一輪」、「以階段訊息呈現即時轉換」與 Learner-controlled Pomodoro continuation 實作可保存的等待確認階段：專注結束立即提示休息，休息結束後顯示繼續讀書或結束並儲存，只有繼續動作開始下一輪。以 `StudyTimerLifecycleViewTests`、`StudyTimerRecoveryViewTests` 和手動短時長番茄鐘流程驗證。 [after: 3.2]
