## Context

`Question` 現在只保存必填標題與可選文字，且僅有建立頁；課程詳細頁直接列出內容。現有頭像使用 default storage：正式環境是有公開 custom domain 的 R2，開發環境是 `MEDIA_ROOT`。此 change 必須新增圖片、重做歷程與完整題目生命週期，同時不可改變頭像 bucket、路徑、上傳驗證或顯示 URL。

題目圖片的私密性不能依賴 UUID 檔名。公開 R2 custom domain 加上 `querystring_auth=False` 不符合「猜到 URL 也不能讀取」的要求，因此題目圖片必須在獨立、不公開的 R2 bucket 中保存，並只透過 Django 的所有權驗證端點讀取。

## Goals / Non-Goals

**Goals:**

- 讓一題可保存文字、最多五張經實際解碼驗證的圖片，或兩者兼有。
- 為題目擁有者提供詳細、編輯、刪除、單張圖片刪除與累積重做紀錄。
- 以獨立的私有儲存 alias 保存圖片，讓正式環境重新部署後仍由 R2 讀取而不公開物件 URL。
- 以 migration、Admin 與自動測試固定資料、權限、驗證與保留歷程行為。

**Non-Goals:**

- 不變更頭像的 R2 bucket、default storage、環境變數、上傳流程或顯示流程。
- 不做圖片 OCR、AI／人工內容審核、圖片排序拖曳、分享連結或公開題目。
- 不修改 Overview、行事曆、待辦、個人頁、課程與章節的既有功能或路由。
- 不在本 change 實作課程列表的新統計卡片；該顯示工作屬於 `learning-pages-visual-refresh`。

## Decisions

### Separate private R2 storage and owner-gated streaming

新增 `question_images` storage alias。正式環境使用既有 R2 endpoint 與憑證，但改用新的 `QUESTION_IMAGE_R2_BUCKET_NAME`，不設定公開 custom domain，也不讓 template 呼叫 `QuestionImage.image.url`。開發環境使用 `MEDIA_ROOT` 之外的 private filesystem root，因此 Django 的 debug media URL 不會直接暴露該檔案。

`QuestionImage` 的受保護讀取 view 先以 `image.pk`、`question__chapter__course__owner=request.user` 找資料，再以 `FileResponse` 從 storage 串流檔案。未登入者不取得圖片；其他帳號與不存在的圖片都得到不可讀取的回應。這保留既有頭像的公開 bucket 與 default storage，不把私密題目圖片混入可公開媒體。

考慮過使用同一個公開 bucket 搭配不可預測檔名，但這只是隱藏網址，不符合需求；也考慮把現有 bucket 全部私有化後替頭像加簽，但會改動明確排除的頭像流程。

### Question images are validated before persistence and retained independently

新增 `QuestionImage`，欄位為 `question`、私有 `image`、可選 `caption`、`sort_order` 與 `created_at`；檔名使用題目 id 與 UUID，順序以建立順序指定。`Question.title` 改為可空，畫面以「未命名錯題」fallback 顯示；表單仍要求至少有文字內容或一張有效圖片，禁止完全空白的題目。

題目表單採用可多選的檔案欄位。伺服器端對每一檔案檢查 5 MB 上限，以 Pillow 開啟與 `verify()` 確認真實可讀，再只接受 JPEG、PNG、WEBP 並依驗證出的格式正規化副檔名。新增和編輯都驗證「既有加新選」總數不超過五張。更新題目文字不會觸及既有 `QuestionImage`；刪除一張圖片是單獨、擁有者限定的 POST 操作。

考慮過只用 HTML `accept` 或檔名副檔名，但它們都不能辨識偽造檔案；考慮用 Question 的 JSON 欄位保存圖片，但不利於權限、Admin、排序及單張刪除。

### Attempts are append-only records scoped through their question owner

新增 `Attempt`，保存 `question`、`user`、`attempted_at`、`is_correct`、可選的 `confidence`（不熟悉／普通／熟悉）、可選 `note` 與 `created_at`。建立時由 request user 指派，讀取、更新與刪除都以題目所屬課程的 owner 及 `attempt.user=request.user` 篩選。詳細頁按最近重做時間顯示完整歷程；每次新增建立新列，絕不覆寫舊列。

考慮過在 Question 直接保存最新結果，但會遺失歷程且無法回應多次重做需求。`user` 雖可由題目 owner 推導，仍保存它以讓資料完整、查詢與防呆明確；表單不允許客戶端選擇該欄位。

### Course ownership remains the single authorization boundary

題目與衍生資源沒有新的共享權限。所有題目、圖片與重做 view 共用 owner-scoped lookup：`question__chapter__course__owner=request.user`。建立題目先以該條件取得章節；圖片與 Attempt 則透過所屬題目取得。Django Admin 顯示與管理新模型給具權限的站務人員，但不會成為一般使用者的資料入口。

## Implementation Contract

- **Data:** `QuestionImage` 必須以 ForeignKey 關聯 Question，排序穩定；`Attempt` 必須以 ForeignKey 關聯 Question 和 User，並保留每一次儲存的列。刪除 QuestionImage 或 Question 時，對應私有 storage 物件在成功交易後刪除；刪除失敗記錄伺服器端錯誤，不影響已完成的資料庫刪除。
- **圖片建立與更新:** 可送出純文字、純圖片或兩者；單題最多五張、單檔最多 5 MB、僅接受可被 Pillow 驗證的 JPEG／PNG／WEBP。空白題目、超量、過大、損壞或不支援格式必須在表單顯示錯誤且不新增任何 QuestionImage。沒有新檔案的更新必須保留全部既有圖片。
- **受保護圖片介面:** 題目詳細頁的圖片 `src` 必須指向命名的 Django 受保護圖片路由，不是 R2／storage URL。圖片端點對擁有者以原始內容 inline 回應；訪客不得取得內容，其他使用者不得藉 image id、檔名或 URL 取得內容。
- **題目與 Attempt 介面:** 題目擁有者可開啟詳細頁、修改或刪除題目、刪除單張圖片、新增重做，並只可修改或刪除自己的 Attempt。詳細頁必須同時顯示圖片縮圖、原圖開啟連結及每筆 Attempt 的日期、正誤、熟悉程度、心得。課程詳細頁保留其既有題目清單，但以詳細頁連結作為深入操作入口。
- **測試與驗收:** Django tests 必須覆蓋三種題目內容組合、格式與實際內容驗證、大小與五張上限、文字更新保圖、單圖刪除不傷其他圖、三筆 Attempt 都保留，以及未登入和其他使用者無法讀取／操作私人題目資源。既有頭像與公開 default storage 的設定測試必須保持通過。
- **Scope:** 僅限 learning app 的錯題資料、私有圖片存取與重做記錄及其設定／測試；不重寫頭像、課程／章節／Tag 關聯或其他頁面。

## Risks / Trade-offs

- [Django 串流私有圖片增加應用程式流量] → 每張圖片限制 5 MB、每題限制五張；未來若需擴充，可在不暴露物件的前提下導入短效簽名 URL 或受控 edge proxy。
- [R2 私有 bucket 在部署前未設定] → settings 在正式 R2 模式下對缺少 `QUESTION_IMAGE_R2_BUCKET_NAME` fail fast，部署清單先建立 bucket 和環境變數。
- [外部儲存與資料庫交易不共用 rollback] → 表單先完成所有驗證，保存失敗時清理已寫入但未建立資料列的物件，模型刪除則在 transaction commit 後清理。
- [直接存取 private filesystem root] → 開發用儲存根目錄設在 `MEDIA_ROOT` 之外，且不在 URLconf 掛載。

## Migration Plan

1. 在 Cloudflare 建立新的 private R2 bucket，不公開綁定自訂網域，不更動既有頭像 bucket。
2. 在正式部署新增 `QUESTION_IMAGE_R2_BUCKET_NAME`，並保留既有 R2 endpoint、帳密、公開頭像 base URL 和 `R2_MEDIA_ENABLED`。
3. 部署含 migration 的版本，執行 migration 與測試；既有 Question 的 title 和資料保持有效。
4. 驗證擁有者可顯示私有圖片、其他帳號無法讀取，並確認頭像 URL 與上傳未變。
5. 若需 rollback，先停止新圖片上傳並回滾應用與 migration；保留 private bucket 的既有物件，待資料遷移策略明確後再處理，不刪除頭像 bucket 或其物件。
