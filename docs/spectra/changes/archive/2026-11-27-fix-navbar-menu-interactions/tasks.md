## 1. 導覽列互斥控制

- [x] 1.1 實作 Single navbar controller with native disclosure semantics：在共享導覽列為主選單與帳號選單提供穩定 hook，並載入範圍限定的控制器，使兩個原生 `<details>` 同時最多一個開啟、再次啟用已開啟控制項會收合；驗證方式為在瀏覽器依序開啟兩個控制項，確認後開者是唯一具有 `open` 狀態的元件，且公開首頁在未渲染導覽列時無 JavaScript 錯誤。
- [x] 1.2 實作 Close disclosures before navigation and on outside interaction：控制器須在兩個 disclosure 外的指標互動、選單內連結啟用及登出表單提交前關閉所有面板；驗證方式為瀏覽器手動測試外部點擊、主選單／帳號選單連結與登出提交，並確認目的頁初始沒有任何展開面板。[after: 1.1]

## 2. 選單呈現與帳號動作

- [x] 2.1 實作 Stable overlay bounds without changing page layout：限制兩種面板在窄螢幕可視寬度內、維持相對觸發控制項的定位與共同覆蓋層級，讓任一時間的單一面板不水平溢出、不被導覽列遮蔽；驗證方式為以桌面與 320px 寬度檢視 Overview、課程與行事曆的導覽列，確認既有頁面內容及版面未改變。[after: 1.1]
- [x] 2.2 實作 Account dropdown keeps only top-level account actions：帳號下拉選單只呈現「我的個人頁」、「偏好設定」與登出，移除其「編輯個人資料」連結，同時保留 `/profile/` 中央前往 `/profile/edit/` 的按鈕；驗證方式為渲染已登入 navbar 和個人頁，確認各自可見項目與目標路徑正確。[after: 1.1]

## 3. 規格保護與回歸驗證

- [x] 3.1 更新 Authenticated navigation 的 Django 導覽測試，驗證沒有預建 UserProfile 的使用者仍可使用所有既有主選單項目、帳號下拉選單不再輸出「編輯個人資料」、仍有個人頁／偏好設定／CSRF 登出動作，且 `/profile/` 保留編輯入口；驗證方式為執行 `python manage.py test apps.core.test_navigation apps.core.test_profile`。[after: 2.2]
- [x] 3.2 完成共享導覽列互動的整合驗收：測試先開主選單再開帳號選單與反向流程、重複點擊收合、外部點擊及連結導頁收合，以及桌面與窄螢幕不重疊；驗證方式為執行相關 Django 測試、既有 Overview／課程／行事曆測試，並記錄可重複的瀏覽器驗收結果。[after: 1.2, 2.1, 3.1]
