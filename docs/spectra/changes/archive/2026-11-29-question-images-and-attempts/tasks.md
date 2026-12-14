## 1. 私有儲存與資料模型

- [x] 1.1 實作「Separate private R2 storage and owner-gated streaming」所需的 `question_images` storage alias：正式環境使用既有 R2 endpoint／憑證與新的私有 bucket，開發環境使用 `MEDIA_ROOT` 外的根目錄，且既有頭像 default storage、bucket、URL 行為完全不變；以設定測試與既有頭像媒體設定測試驗證。
- [x] 1.2 實作「Rich private question content」資料層：新增可排序的 `QuestionImage`、累積的 `Attempt`、可空 Question title fallback、migration 與 Django Admin，使 Course、Chapter、Tag 關聯不變；以 migration check、Admin 註冊檢查與模型測試驗證。 [after: 1.1]
- [x] 1.3 實作「Question images are validated before persistence and retained independently」的儲存生命週期：私有檔名、成功交易後刪除 QuestionImage 或 parent Question 的 backing object，以及儲存失敗清理；以隔離的 private storage 測試驗證不留下可存取的刪除檔案。 [after: 1.2]

## 2. 錯題內容與私有圖片操作

- [x] 2.1 實作「Rich private question content」與「Question images are validated before persistence and retained independently」表單：接受純文字、純圖片或混合內容，伺服器以 Pillow 驗證 JPEG／PNG／WEBP、每檔 5 MB、每題五張與非空題目，並在錯誤時不持久化圖片；以有效、損壞、偽造副檔名、超大、超量的表單測試驗證。 [after: 1.2]
- [x] 2.2 實作「Owner-scoped question lifecycle」與「Course ownership remains the single authorization boundary」的題目詳細、編輯與刪除路由及頁面，使課程詳細清單可進入詳細頁且所有 Question lookup 以課程 owner 限制；以 owner、guest、其他使用者的 view tests 驗證。 [after: 2.1]
- [x] 2.3 實作「Private question image storage and delivery」受保護 inline 圖片端點與縮圖／原圖連結，且模板只輸出應用程式路由、不輸出 R2 URL；以 owner 可讀、guest 與非 owner 不取得內容、HTML 不含 storage URL 的 integration tests 驗證。 [after: 2.2]
- [x] 2.4 實作「Independent image retention and deletion」單張圖片擁有者限定刪除，並確保僅更新文字不會移除舊圖片；以兩圖文字更新、三圖刪一保二、非 owner 拒絕的 view tests 驗證。 [after: 2.3]

## 3. 重做歷程與整體驗證

- [x] 3.1 實作「Attempts are append-only records scoped through their question owner」與「Cumulative private redo attempts」的新增、編輯、刪除與詳細頁歷程，保存 attempted time、正誤、熟悉程度、心得和 creating user，且每次新增不覆寫舊列；以同題三筆嘗試、逆時間顯示與非 owner 無法操作的 integration tests 驗證。 [after: 2.2]
- [x] 3.2 完成端對端回歸驗證：執行 learning 與 core 測試、Django system check，人工檢查桌機與窄螢幕的題目表單、縮圖與重做歷程不溢位，並確認頭像上傳／顯示的既有測試仍通過。 [after: 1.3, 2.4, 3.1]
