## Context

讀書夥伴功能已提供帳號搜尋、邀請、接受邀請與一對一固定動態，但 `StudyBuddyView` 與 `BuddyActivityView` 使用的模板目前只輸出基本的原生 HTML。共享 base template 已經提供 Tailwind CDN、`core/studytrack-theme.css`、`core/navbar.css` 與 page-specific CSS block；全站主題以 CSS 變數提供背景、表面、文字、邊框與互動狀態。

這項工作只改變社交頁面如何呈現既有資料與提交既有表單。資料模型、視圖動作、URL、好友授權、CSRF 與未讀判定都是既有行為，必須維持。

## Goals / Non-Goals

**Goals:**

- 為讀書夥伴列表與一對一互動建立一致、柔和療癒的資訊層級。
- 讓使用者在窄螢幕與寬螢幕上都能辨識尋找夥伴、收到的邀請、既有夥伴、快捷動態與活動紀錄。
- 使用共享主題角色，讓每個已登入使用者的主題選擇套用到社交頁面。
- 維持可鍵盤操作、可閱讀的焦點、狀態與表單回饋。

**Non-Goals:**

- 不新增或修改社交資料模型、資料庫遷移、URL 或視圖 POST action。
- 不新增自由文字、聊天室、群組、反應、好友移除或通知機制。
- 不修改全站導覽列、其他學習頁面或使用者主題選擇器。

## Decisions

### 專屬社交頁樣式表透過共享主題角色呈現

兩個 social 模板將在 `page_css` block 載入同一份外部 CSS。樣式表只使用共享的 `--page-bg`、`--surface`、`--surface-subtle`、`--primary`、`--border`、`--text`、`--text-muted` 與 `--focus` 角色，而不新增固定色票或 inline style。

這會讓 lavender、sage、mist-blue、rose、apricot、graphite 與 minimal-white 都自然套用到社交頁。相較於在模板中放入專屬 hex 顏色，CSS 角色不會破壞使用者已儲存的主題偏好。

### 以語意區塊和卡片建立夥伴頁的行動順序

列表頁將保留既有 GET 搜尋表單與 POST 邀請／接受表單，但以頁首、尋找夥伴卡片、收到的邀請卡片、我的夥伴卡片及系統訊息區塊呈現。搜尋結果與每位夥伴會顯示既有可取得的頭像、解析顯示名稱與帳號；未有資料時，對應區塊將顯示描述目前狀態及下一個可行操作的空狀態。

寬螢幕上的邀請與夥伴區塊使用兩欄；窄螢幕使用單欄。此選擇比單一長清單更能先突出「找朋友」這項主要行動，並避免在手機上強迫維持兩欄。

### 固定動態保留表單語意並以時間紀錄呈現

一對一頁會保留三個個別 CSRF POST 表單與既有 `activity_type` 值，將它們呈現為清楚的快捷操作。活動紀錄仍依伺服器提供的順序渲染，並以送出者、固定文案與時間組成可掃讀的時間軸式清單；它不會增加自由文字輸入欄。

保留原生表單提交而非引入 JavaScript 即時互動，可維持目前可靠的 POST-redirect-GET 流程與授權邊界，並避免為純視覺改版增加狀態同步風險。

### 視覺狀態必須有文字與非色彩提示

按鈕、連結、搜尋結果、邀請及空狀態將有清楚的標籤、文字或圖示輔助；focus 與 hover 會使用共享主題角色提供可見回饋。系統訊息會被包入具角色的狀態區域，但不會僅以背景顏色傳達成功或失敗。

這比以色彩或裝飾圖案承擔狀態更能保留鍵盤與低色覺辨識的可用性。

## Implementation Contract

**Behavior:** 已登入使用者開啟 `/study-buddies/` 時，仍能搜尋精確 `@username`、送出邀請、接受收到的邀請與進入每位夥伴的互動頁；但每個動作與資料集合在有標題的柔和卡片中呈現。空的邀請或夥伴集合會顯示下一步提示，而非只有技術性空白文字。開啟互動頁時，使用者仍只能送出三種固定動態，並看到由新到舊的活動紀錄。

**Interface / data shape:** `StudyBuddyView` 的 `search_username`、`search_result`、`received_requests`、`friendships` 與 Django messages context 保持可用；`BuddyActivityView` 的 `friendship` 與 `activities` context 保持可用。邀請 POST 使用 `action=invite` 與 `username`，接受 POST 使用 `action=accept` 與 `request_id`，活動 POST 使用既有 `activity_type` 枚舉值。頁面透過 `{% static %}` 載入同一份 social CSS，且不加入 inline `<style>`。

**Failure modes:** 找不到帳號、重複或自我邀請、無法處理邀請與權限不足的既有訊息與回應保持不變；樣式不得讓訊息、按鈕文字、帳號、頭像替代文字或鍵盤 focus 不可見。不存在資料時不得產生斷裂的卡片或空連結。

**Acceptance criteria:** Django 測試確認兩個頁面載入 social 外部樣式表、保留 GET／POST 欄位與 CSRF token、搜尋／邀請／接受／固定活動行為及非成員 404 不變。手動確認在寬螢幕上邀請與夥伴區塊並列、窄螢幕堆疊，所有支援主題皆使用共享角色，且搜尋、空狀態、按鈕、活動時間與鍵盤 focus 可讀。

**Scope boundaries:** 範圍包含兩個 social 模板、其專屬 CSS 與涵蓋視覺契約的測試；不包含資料模型、服務、導覽列、資料庫或其他應用頁面。

## Risks / Trade-offs

- [共享 base template 會同時載入 Tailwind 與主題 CSS] → social CSS 採命名空間 class、共享 CSS 角色及外部檔案，避免用全域元素選擇器覆寫其他頁面。
- [目前 context 未直接提供所有展示欄位] → 模板僅使用既有好友／使用者物件可安全取得的解析名稱、帳號與頭像 helper；若需新增展示資料，必須維持既有隱私邊界。
- [桌面雙欄可能在中小螢幕壓縮內容] → 使用 CSS media query 在窄螢幕堆疊為單欄，讓表單與按鈕保持可點選。
- [裝飾性圖示可能削弱可讀性] → 圖示僅輔助文字；互動控制始終保留可見文字與 accessible name。

## Migration Plan

1. 部署模板、social CSS 與測試更新；不需要資料庫遷移或既有資料轉換。
2. 對已登入使用者驗證列表與互動頁在支援主題和窄／寬螢幕下的呈現，以及現有 POST 流程。
3. 若需要回復，移除社交頁的 CSS link 與新結構，還原兩個模板；既有邀請、好友與活動資料不受影響。
