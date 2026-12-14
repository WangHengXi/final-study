## Context

目前 `UserProfile` 只儲存顯示名稱、自我介紹與主題，個人頁和導覽列以文字頭像呈現，編輯表單不接受檔案。現有 WhiteNoise 設定只服務靜態檔，沒有使用者上傳媒體的正式持久化位置。

本變更新增一張可選頭像。安全範圍只驗證圖片位元組、格式與大小；使用者已明確排除人工審核、內容審核及 AI 圖片辨識。已完成的初版在沒有新檔案的 ModelForm POST 中可能覆寫既有 `avatar` 欄位，且 URL 沒有明確版本提示，必須修正。

## Goals / Non-Goals

**Goals:**

- 讓登入使用者在 `/profile/edit/` 上傳、更換或移除一張頭像。
- 在個人頁、編輯預覽與帳號導覽共用同一張照片；無照片時保留文字頭像。
- 一般欄位更新必須保留既有頭像；只有新檔或移除控制可以改變它。
- 本機以 `MEDIA_ROOT` 保存，正式環境以 Cloudflare R2 保存。
- 在保存個人資料前拒絕不可讀、不支援或超過 10 MiB 的圖片。

**Non-Goals:**

- 不實作人工審核、內容審核、AI 辨識、臉部處理、裁切服務、縮圖或 EXIF 處理。
- 不新增註冊上傳、多圖相簿、好友、搜尋、聊天室或公開他人個人頁。
- R2 模式設定錯誤時不得回退至本機磁碟。

## Decisions

### Optional avatar field with deterministic fallback

`UserProfile` 新增可空白的 `ImageField`，儲存名稱不使用用戶端檔名。模板只在欄位有可用檔案時輸出 `<img>`；否則使用既有首字文字頭像。不採用獨立 model 或必填欄位，因為只需要一張可選照片並必須保留舊使用者體驗。

### Server-side decoded-image validation and explicit removal

**Supersedes**: avatar-upload / Server-side decoded-image validation and explicit removal (the completed 5 MiB cap).

編輯表單以 multipart 與 `request.FILES` 接收檔案，Pillow 必須能開啟並驗證。只接受解碼為 JPEG、PNG、WEBP 且位元組大小最多 10 MiB 的檔案；副檔名及用戶端 MIME type 不能決定是否接受。已有照片時顯示明確移除控制。只靠 HTML `accept` 或副檔名會被偽造，因此不採用。

### Preserve existing avatar and version public rendering

**Supersedes**: avatar-upload / Optional avatar field with deterministic fallback (a general profile POST must not clear a saved avatar).

表單的 `avatar` 檔案欄位只表示本次選擇的新檔案，不是目前已保存的 FieldFile。view 在驗證後以 `request.FILES` 與移除控制明確判斷：新檔取代、移除才清空、兩者皆無時還原既有 storage name 後才保存其他欄位。每個已保存的頭像 URL 加入以儲存 name 為基礎的版本參數；隨機新 object name 使替換後三個顯示位置立即請求新 URL。R2 寫入或 URL 產生錯誤必須記錄 exception 並在個人頁／編輯頁呈現可讀錯誤，不能無提示地退回文字頭像。

### R2 media mode fails closed and local media remains isolated

`R2_MEDIA_ENABLED` 未設定或為 false 時使用 `MEDIA_ROOT`／`MEDIA_URL`。為 true 時使用 S3 相容 R2 storage，要求 `R2_ACCESS_KEY_ID`、`R2_SECRET_ACCESS_KEY`、`R2_BUCKET_NAME`、`R2_ENDPOINT_URL`、`R2_PUBLIC_BASE_URL` 全部存在且有效；缺任一值時設定載入失敗。公開 URL 由 `R2_PUBLIC_BASE_URL` 組成，帳密與 bucket 不得進入模板、migration 或受版控的預設值。WhiteNoise 不用於媒體，因為只處理靜態檔。

### Replacement and removal clean up prior objects after persistence

替換或移除時記錄舊 storage name，個人資料交易完成後才刪除舊物件；驗證失敗時舊圖保持不變。這套行為透過 Django storage interface 同時適用於本機與 R2，避免舊 R2 物件累積。

## Implementation Contract

**Behavior:** 使用者可在 `/profile/edit/` 預覽、上傳、更換或移除頭像；成功後導向 `/profile/` 並立即顯示。僅更新 display name 或 bio 時頭像不變。導覽列顯示同一個版本化 URL。沒有頭像時所有位置顯示既有文字回退。

**Interface / data shape:** `UserProfile.avatar` 是可選欄位。POST 使用 multipart，包含 `avatar` 與布林移除欄位。`avatar` 不在 `request.FILES` 且 remove 為 false 時保留舊 name。環境契約為 `R2_MEDIA_ENABLED`、`R2_ACCESS_KEY_ID`、`R2_SECRET_ACCESS_KEY`、`R2_BUCKET_NAME`、`R2_ENDPOINT_URL`、`R2_PUBLIC_BASE_URL`；本機使用 `MEDIA_ROOT`、`MEDIA_URL`。公開 URL 不可含帳密，並使用儲存 name 版本參數。

**Failure modes:** 超過 10 MiB、不可讀或非 JPEG／PNG／WEBP 的檔案顯示可讀錯誤並保留舊頭像。R2 mode 缺設定時 Django 不啟動；R2 上傳失敗時不更新 avatar、記錄 exception，並在表單顯示可讀錯誤。已保存 avatar 的 URL 無法產生時，頁面明示暫時無法載入頭像而不是靜默當成沒有頭像。

**Acceptance criteria:** profile view 測試覆蓋僅更新 bio 後 avatar name、物件與三個位置 URL 都不變；替換後三處 URL 都使用新版本且舊物件被刪除；移除後才回退文字頭像；設定測試驗證 R2 URL 採用公開 base；R2 upload error 的 view test 驗證可讀錯誤和 logging。

**Scope boundaries:** 只改變本人頭像和媒體儲存，不改變學習資料隱私、登入、個人頁可搜尋性、好友、聊天、內容審核或學習頁結構。

## Risks / Trade-offs

- [副檔名可偽裝] → 以 Pillow 解碼格式判斷。
- [R2 漏設可能寫入暫存磁碟] → R2 啟用時任一必要值缺少即拒絕啟動。
- [舊物件刪除失敗] → 記錄 storage 錯誤供維運追蹤，保留已成功的新資料庫狀態。
- [巨大像素尺寸增加解碼風險] → 維持 Pillow decompression-bomb 防護；縮圖服務留待後續變更。

## Migration Plan

1. 新增 storage 依賴與不含帳密的環境變數說明。
2. 加入可空白 avatar 欄位及 migration，再上線 UI。
3. staging 配好 R2 bucket、公開網址與環境變數，完成上傳／讀取／移除 smoke test 後才啟用 R2。
4. 部署表單、view、模板與樣式；既有空白欄位使用文字頭像。
5. 回復時保留可空白欄位與既有物件；只在本機媒體能持久保存時停用 R2。

## Open Questions

無。
