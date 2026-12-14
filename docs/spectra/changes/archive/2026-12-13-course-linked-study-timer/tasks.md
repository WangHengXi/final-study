## 1. 資料模型與資料保護

- [x] 1.1 實作「獨立讀書紀錄與單一進行中計時」的模型與 migration：每個使用者最多一筆 active timer，已完成紀錄保存課程、模式、開始／結束時間與讀書秒數，且課程刪除後保留歷史紀錄並清除關聯；在 `apps/learning/tests.py` 新增 `TimedStudyRecordModelTests`，驗證唯一 active timer 與課程刪除後的未分類歷史，並以 `python manage.py test apps.learning` 驗證。 

## 2. 計時生命週期伺服器契約

- [x] 2.1 實作「Course-linked timer setup」與「擁有者隔離與課程刪除」：在 learning 的表單、路由與視圖中，讓使用者只能為自己的課程以有效模式與正整數番茄鐘設定開始計時；他人課程、無效模式或設定不得建立資料。新增 `StudyTimerSetupViewTests` 驗證成功建立、欄位錯誤與跨使用者隔離，並以 `python manage.py test apps.learning` 驗證。 [after: 1.1]
- [x] 2.2 實作「Focus-only completion and discard」與「兩種模式與番茄鐘計時範圍」：伺服器從保存的時間戳記計算正向與番茄鐘的讀書秒數，番茄鐘休息秒數不計入；結束建立一筆完成紀錄，放棄不建立紀錄。新增 `StudyTimerLifecycleViewTests` 驗證正向計時、已完成與部分讀書階段、休息排除及放棄，並以 `python manage.py test apps.learning` 驗證。 [after: 1.1]
- [x] 2.3 實作「Active timer recovery and exclusive ownership」與「時間戳記為權威，瀏覽器負責畫面更新」的伺服器狀態：重複開始回到既有 active timer，重新載入能取得模式、階段、階段開始時間、已累積讀書秒數與設定時長，並由伺服器處理跨越番茄鐘階段的狀態。新增 `StudyTimerRecoveryViewTests` 驗證 reload 恢復、階段推導與不重複建立，並以 `python manage.py test apps.learning` 驗證。 [after: 2.1, 2.2]

## 3. 計時與回顧頁面

- [x] 3.1 新增讀書計時頁與其 CSS／JavaScript，使使用者先選課程與模式、可設定番茄鐘讀書／休息分鐘、可開始／結束／放棄，並讓畫面依伺服器保存時間戳記每秒顯示正確正向或倒數時間而不每秒送出請求；以既有 active timer 資料進行手動 reload 與瀏覽器網路面板驗證，並以對應視圖測試確認頁面契約。 [after: 2.3]
- [x] 3.2 實作「Private monthly study-time review」與「月度回顧採資料庫彙總」：新增 YYYY-MM 月份回顧路由與頁面，只彙總目前使用者在該月完成的 focus seconds，顯示總時數、每課程時數與 `已刪除課程` 群組，排除 active／discarded timer。新增 `StudyTimeReviewViewTests` 驗證月份邊界、課程分組、已刪除課程及跨使用者排除，並以 `python manage.py test apps.learning` 驗證。 [after: 1.1]
- [x] 3.3 從既有 authenticated shared navigation 加入可進入讀書計時與讀書回顧的入口，且不改變既有行事曆與課程連結；以登入狀態的模板回應測試與手動導覽驗證入口只對登入者可見。 [after: 3.1, 3.2]

## 4. 整合驗證

- [x] 4.1 執行 `python manage.py test`，確認新增計時／回顧功能與既有課程、行事曆、首頁流程共同通過；手動完成一次「選機率概論 → 可調 25 分鐘番茄鐘 → reload 恢復 → 結束 → 當月回顧顯示時數」流程，並記錄任何失敗以供修正。 [after: 3.3]
