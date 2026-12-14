## Why

目前使用者只能看到由暱稱或帳號首字組成的文字頭像，無法以自己的照片辨識帳號。使用者需要能安全地上傳、替換及移除個人頭像，並在正式環境持久保存圖片，而不改變既有個人頁的資料內容或版面結構。

## What Changes

- 為 `UserProfile` 新增可選的頭像圖片欄位與 migration；沒有圖片時保留現有粉紫色圓形文字頭像。
- 在 `/profile/edit/` 最上方加入目前頭像預覽、上傳／更換與移除操作，成功儲存後回到 `/profile/`。
- 一般個人資料更新在未選新檔、未勾選移除時，必須保留既有頭像；新檔才取代、移除控制才清空並刪除舊檔。
- 接受實際可解碼的 JPG/JPEG、PNG、WEBP 圖片，限制單檔最大 10 MiB；拒絕副檔名偽裝、不可讀與不支援格式的檔案，不加入任何內容審核或 AI 圖片辨識。
- 讓個人頁大頭像、編輯頁預覽及右上角帳號頭像共用同一個已上傳的照片；以圓形與 `object-fit: cover` 呈現，並使用檔名版本參數避免更換後顯示舊快取。
- 本機以 Django `MEDIA_ROOT`／`MEDIA_URL` 保存上傳檔；設定正式環境使用 Cloudflare R2，所有連線資料、bucket、endpoint 與公開圖片基底網址皆由環境變數提供。
- 在正式 R2 模式缺少必要設定時，使應用程式設定失敗而非靜默寫入本機磁碟；替換或移除頭像時刪除舊儲存物件，避免留下孤兒檔案；R2 上傳失敗時保留既有頭像、記錄伺服器錯誤並顯示可讀錯誤。

## Capabilities

### New Capabilities

- `profile-avatar-upload`: User-owned image avatar upload, validation, replacement, removal, and environment-specific persistence.

### Modified Capabilities

- `account-profile-settings`: Private profile and profile-edit behavior changes from text-only avatars to an uploaded-photo-or-text fallback.
- `shared-navigation`: The authenticated account control changes to render the user's uploaded avatar photo when present while retaining the text fallback.

## Impact

- Affected code: `apps/accounts/models.py`, `apps/accounts/forms.py`, `apps/accounts/migrations/`, `apps/core/views.py`, `apps/core/context_processors.py`, profile and navbar templates, shared navbar CSS, `config/settings/base.py`, `.env.example`, and account/core tests.
- Dependency: add an S3-compatible Django storage backend and its Cloudflare R2 client dependency.
- Operations: Cloudflare R2 bucket, endpoint, credentials, public image base URL, and an explicit environment-controlled R2 media mode are required for production.
