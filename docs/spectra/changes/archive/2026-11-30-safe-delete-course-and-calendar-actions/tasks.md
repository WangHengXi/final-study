## 1. 安全刪除課程

- [x] 1.1 實作 **Course owner can permanently remove a course** 與 **Course deletion uses a confirmation page and owner-scoped POST**：課程建立者可從詳情頁前往說明連帶影響的確認頁並以 CSRF POST 永久刪除；非建立者回傳 404，關聯行程解除課程關聯而課程子資料被連帶清除。更新 `apps/learning/views.py`、`apps/learning/urls.py`、課程模板與 `apps/learning/tests.py`，以 Django 測試驗證擁有者、非擁有者、連帶刪除、行程保留及導回課程列表。
- [x] 1.2 驗證課程永久刪除後既有題目圖片的私有儲存檔案仍由既有刪除訊號於交易提交後清除，且失敗不會留下不一致的資料；擴充 `apps/learning/tests.py` 的刪除情境，並執行 `python manage.py test apps.learning.tests` 驗證。[after: 1.1]

## 2. 緊湊且可操作的月曆行程

- [x] 2.1 實作 **Categorized planner task presentation** 與 **Calendar task layout reserves actions and abbreviates category labels**：月曆將五種分類固定呈現為 GEN、STD、EXM、WRK、LIF，提供中文無障礙名稱或提示，且只有長標題可省略；完成與刪除圖示按鈕在長標題或長課程名稱下仍可見並可鍵盤聚焦。更新月曆模板、`static/final-study/css/study-calendar.css` 與 `apps/learning/tests.py`，以渲染測試和鍵盤手動檢查驗證。[after: 2.2]
- [x] 2.2 保留月曆既有低飽和分類色與已完成的辨識狀態，同時把操作區排版成不會被裁切的固定區域；以長標題、長課程名稱與五種分類的手動畫面檢查及既有視覺測試驗證。

## 3. 不跳閃的完成切換

- [x] 3.1 實作 **Manage completion and removal of personal tasks** 與 **Calendar completion uses an asynchronous JSON response with rollback** 的伺服器契約：同一完成路由在 JSON 請求成功時回傳任務 id 與持久化後的 is_completed，未登入、非擁有者與不存在目標回傳正確錯誤；非 JSON 表單流程與儀表板重新導向保持不變。更新 `apps/learning/views.py` 與 `apps/learning/tests.py`，以 Django 測試驗證 JSON 與回退回應。[after: 2.1]
- [x] 3.2 為月曆加入漸進增強腳本：背景完成請求期間防止重複提交，成功時只更新該行程的完成樣式、圖示與可存取名稱且不導頁，失敗時保留最後已確認狀態並顯示可存取錯誤訊息；JavaScript 不可用時仍使用原有表單提交。新增或更新月曆靜態腳本與模板，以瀏覽器手動驗證無整頁跳閃、網路失敗回退與鍵盤操作。[after: 3.1]

## 4. 整合驗證

- [x] 4.1 執行 `python manage.py test apps.learning.tests apps.core`，並手動驗證課程確認刪除、長行程的固定操作區、英文分類碼與月曆完成切換不重新載入頁面；修正任何與兩份變更規格不符的結果。[after: 1.2, 3.2]
