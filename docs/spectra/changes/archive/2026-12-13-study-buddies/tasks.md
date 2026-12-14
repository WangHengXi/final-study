## 1. 社交資料基礎

- [x] 1.1 依「建立需接受的雙向好友關係」建立 `apps.social` Django 應用，註冊至專案設定與根路由；新增資料庫模型與遷移，使 `FriendRequest` 能保存邀請者、受邀者、建立時間，且 `Friendship` 能保存每一對不同使用者的唯一無方向關係。以模型驗證與 Django 測試確認不能邀請自己、不能建立重複關係，且受邀請與已接受狀態可持久化。
- [x] 1.2 [after: 1.1] 依「限制一對一固定讀書動態」新增 `StudyBuddyActivity` 模型與遷移，使活動只能屬於一個好友關係、由關係成員送出，且只接受 `started_studying`、`study_reminder`、`completed_study_block` 三種固定類型與建立時間。以模型／視圖測試確認任意文字不能成為活動內容，且可依最新時間排序。
- [x] 1.3 [after: 1.1] 依「使用獨立 social Django 應用與關係擁有權檢查」建立以目前登入使用者為起點的好友關係查詢與授權輔助程式，讓非關係成員不能讀寫關係資料。以授權測試確認第三方無法取得活動或邀請細節。

## 2. 好友邀請與夥伴清單

- [x] 2.1 [after: 1.1] 實作「Search and invite a study buddy」：在 `/study-buddies/` 讓已登入使用者以精確 `@username` 搜尋非本人帳號、查看安全的公開識別資訊並送出邀請；空白、找不到、自我、既有好友與重複邀請都不建立資料並呈現可理解回饋。以 Django 整合測試驗證成功邀請與每個拒絕邊界。
- [x] 2.2 [after: 2.1] 實作「Accept and list study buddies」：受邀者能在 `/study-buddies/` 接受只屬於自己的邀請，成功後雙方看見對方的頭像、解析顯示名稱、帳號與互動頁連結。以 Django 整合測試驗證接受流程、兩端清單與第三方不能接受。
- [x] 2.3 [after: 2.2] 依「以讀書夥伴清單作為社交入口」完成讀書夥伴頁的空狀態、搜尋、待接受邀請與好友列表畫面，並重用既有個人資料的頭像／名稱解析而不渲染學習資料。以手動瀏覽與模板測試確認所有區塊與私人資料邊界。

## 3. 一對一固定讀書互動與隱私

- [x] 3.1 [after: 1.2, 1.3, 2.2] 實作「Exchange predefined study activities with a buddy」：在 `/study-buddies/<friendship-id>/` 為好友雙方顯示共同的反時間排序活動紀錄與三個固定動作按鈕；每個成功 POST 都有 CSRF 保護、建立相對應類型並重新導向頁面。以 Django 整合測試驗證三種動作、送出者、排序與沒有自由文字輸入。
- [x] 3.2 [after: 3.1] 實作「Preserve social and learning-data privacy」：互動頁與活動 POST 必須只允許兩位關係成員，且頁面只顯示好友公開識別與固定活動，不顯示課程、錯題、行事曆、待辦、時數或統計。以非成員存取測試及回應內容斷言確認拒絕存取與未洩漏資料。

## 4. 導覽提示與完整驗證

- [x] 4.1 [after: 2.1, 3.1] 實作「Show unread study-buddy attention state」：保存或等價計算每位使用者最後查看夥伴頁後收到的邀請與他人活動，讓進入 `/study-buddies/` 清除當前提示，之後的新接收互動重新建立提示。以時間順序的 Django 測試確認自己的活動不造成提示、查看會清除、後續活動會恢復提示。
- [x] 4.2 [after: 4.1] 實作「Authenticated navigation」：在既有主要選單加入目標為 `/study-buddies/` 的 `讀書夥伴` 入口，於有未讀提示時顯示非純文字指示，並保持帳號選單不含此入口與兩個下拉選單既有互斥行為。以 `apps/core/test_navigation.py` 擴充測試及手動桌面／窄螢幕檢查驗證。
- [x] 4.3 [after: 4.2] 執行讀書夥伴與共享導覽相關 Django 測試，驗證邀請、接受、授權、三種固定活動、未讀提示與主要選單入口全數通過；以 `uv run python manage.py test apps.social apps.core.test_navigation` 為驗證指令，並修正由此功能造成的失敗。
