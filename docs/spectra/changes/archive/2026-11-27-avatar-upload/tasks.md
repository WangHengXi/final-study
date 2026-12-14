## 1. 儲存與資料模型基礎

- [x] 1.1 實作 R2 media mode fails closed and local media remains isolated：加入 S3 相容 Django 儲存依賴、R2 環境變數說明與 settings 選擇邏輯，讓本機 `R2_MEDIA_ENABLED` 未啟用時使用 `MEDIA_ROOT`／`MEDIA_URL`，而啟用時只用完整 R2 設定並在缺漏時拒絕啟動；驗證方式為不發出網路請求的設定測試，覆蓋本機 URL、完整 R2 公開 URL 與每個必要 R2 值缺漏的失敗狀態。
- [x] 1.2 實作 Optional avatar field with deterministic fallback：為 UserProfile 加入可空白的單一 avatar 欄位、以不採用使用者檔名的路徑保存、建立 migration，並提供缺少或無法取得頭像時的文字頭像資料；驗證方式為執行 migration 檢查與帳號模型測試，確認既有 Profile 可維持空白 avatar。[after: 1.1]

## 2. 上傳與生命週期

- [x] 2.1 實作 Server-side decoded-image validation and explicit removal：擴充 UserProfileForm 以接受 multipart 上傳與明確移除欄位，僅接受 Pillow 實際可解碼的 JPEG、PNG、WEBP，大小至多 5 MiB，並在錯誤時保留舊圖；驗證方式為表單／模型測試覆蓋合法 JPEG、PNG、WEBP、偽裝副檔名、不可讀 bytes、GIF 與 5 MiB 邊界及超限檔案。[after: 1.2]
- [x] 2.2 實作 Replacement and removal clean up prior objects after persistence：讓 `/profile/edit/` 對 `request.FILES` 儲存新圖或清除既有圖，並在交易完成後刪除舊儲存物件；驗證方式為 ProfileEditView 測試確認上傳、替換、移除、驗證失敗不覆寫舊圖，以及成功儲存後導回 `/profile/`。[after: 2.1]

## 3. 個人頁與共享導覽呈現

- [x] 3.1 實作 Owner-managed optional profile avatar、Private self profile 與 Private profile editing 的可見行為：在編輯頁既有欄位上方呈現當前頭像預覽與上傳／更換／移除控制，在個人頁既有頭像位置切換為照片或文字 fallback，且不改變個人頁其餘內容與版面結構；驗證方式為模板／view 測試和瀏覽器檢查照片儲存後立即顯示、移除後回復文字頭像。[after: 2.2]
- [x] 3.2 實作 Shared circular avatar presentation 與 Authenticated navigation：讓 shared navbar 在有頭像時使用相同圖片 URL、無頭像時維持首字 fallback，並以圓形 `object-fit: cover` 呈現個人頁、編輯預覽與右上角帳號頭像；驗證方式為 navigation 與 profile 測試確認三處 URL／fallback 一致，並在桌面與窄螢幕瀏覽器檢查不拉伸或破壞既有導覽互斥行為。[after: 3.1]

## 4. 整合驗收

- [x] 4.1 驗證 Decoded avatar image validation、Environment-specific durable avatar storage 與 Shared circular avatar presentation 的完整流程：執行帳號與核心測試、Django check 及本機 media 上傳／替換／移除驗收，確認不實作人工審核、內容審核、AI 辨識、好友、聊天或公開他人個人頁；驗證方式為完整測試套件、設定測試與明確的瀏覽器驗收紀錄。[after: 1.1, 3.2]

## 5. 頭像容量調整

> Change note: 5.1 supersedes the completed 2.1 5 MiB cap while preserving its validation, format, and removal behavior.

- [x] 5.1 實作 Server-side decoded-image validation and explicit removal 的 10 MiB 上限：將 `UserProfileForm` 的容量常數與可讀錯誤訊息改為 10 MiB，並將表單邊界測試改為接受恰好 10 MiB、拒絕 10 MiB 加 1 byte；驗證方式為 `apps.accounts.tests.UserProfileAvatarFormTests`。[after: 2.1]

## 6. 頭像保存與公開顯示可靠性

> Change note: 6.1 compensates for the completed 2.1 behavior so an ordinary profile update cannot clear a stored avatar.

- [x] 6.1 實作 Avatar persistence and versioned public rendering 與 Preserve existing avatar and version public rendering：沒有新檔且未勾選移除時保留既有 avatar name；新檔替換、移除才清空；所有顯示位置使用相同 R2_PUBLIC_BASE_URL 版本化 URL；R2 寫入或 URL 失敗要記錄 exception 並顯示可讀錯誤。驗證方式為 ProfileEditView、navigation、R2 settings 與 storage-error 回歸測試，覆蓋只改 bio、替換、移除和失敗情境。[after: 2.2, 3.2]
