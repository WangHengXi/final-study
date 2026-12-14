## Why

目前錯題僅能以文字建立，且只存在於課程詳細頁的簡短清單，無法保存數學題、手寫題或螢幕截圖，也無法累積每次重做的結果。使用者需要在不改動現有公開頭像 R2 流程的前提下，安全地保存私人題目圖片，並以可追溯的重做紀錄檢視自己的學習變化。

## What Changes

- 新增可為純文字、純圖片或文字加圖片的錯題內容；每題最多五張 JPEG、PNG 或 WEBP 真實圖片，每張上限 5 MB。
- 新增私人題目圖片儲存與受保護讀取端點；任何圖片請求都先驗證登入者是該題目的課程擁有者，模板不輸出原始 R2 URL。
- 新增錯題詳細、編輯、刪除流程；編輯文字不會刪除既有圖片，且可獨立刪除單張圖片。
- 新增每題可累積多筆的重做紀錄，包含重做時間、正誤、熟悉程度與心得，並限定題目擁有者管理。
- 新增資料庫 migration、Django Admin 與權限、上傳驗證、歷程保留、私人圖片存取的自動測試。

## Capabilities

### New Capabilities

- `question-images-and-attempts`: 私人的錯題圖片與重做紀錄，涵蓋檔案驗證、受保護媒體讀取、錯題生命週期及累積歷程。

### Modified Capabilities

- None.

## Impact

- `apps/learning/models.py`、`apps/learning/forms.py`、`apps/learning/views.py`、`apps/learning/urls.py`、`apps/learning/admin.py` 與新的 learning migration。
- `apps/learning/templates/learning/` 的錯題表單、課程詳細頁與新錯題詳細／重做紀錄頁，以及對應的靜態樣式。
- `config/settings/base.py` 與 `.env.example` 增加只供題目圖片使用的私有 R2 儲存設定；既有頭像的 default storage 設定不變。
- `apps/learning/tests.py` 與媒體設定測試，並要求 Cloudflare R2 新增一個不公開的 bucket。
