## Why

已登入使用者目前缺少統一的帳號入口、獨立個人資料頁與可持久保存的視覺偏好；同時現有紫白視覺系統無法依使用者帳號調整。此變更在保留既有備考工作流程與版面的前提下，補足帳號管理與個人化介面。

## What Changes

- 在已登入使用者的右上角導覽新增帶有預設圓形頭像、暱稱／帳號名稱的帳號入口，以及「我的個人頁」、「編輯個人資料」、「偏好設定」與正常登出的可用選單。
- 新增受登入保護的 `/profile/` 與 `/profile/edit/`，分別呈現使用者自己的簡要個人資料與編輯 `display_name`、選填 `bio` 的表單；不在個人頁呈現任何學習資料或統計。
- 擴充 `UserProfile`，保存最多 200 字的 `bio` 和每個帳號個別選擇的主題值，並提供資料庫 migration。
- 新增受登入保護的 `/settings/`，讓使用者選擇並保存七個低飽和主題；預設維持既有薰衣草紫白色系。
- 將全站共用視覺角色改由 CSS variables 管理，讓帳號主題套用於一般介面色彩；任務分類顏色保留獨立語意色，不由主題覆蓋。
- 在設定頁保留「語言／繁體中文（目前僅支援）／更多語言即將推出」的位置，不導入翻譯或多語系框架。
- 維持 `/overview/`、課程、行事曆、既有主選單與其現有資料範圍、功能及版面結構；成功登入仍導向 `/overview/`。

## Capabilities

### New Capabilities

- `account-profile-settings`: 已登入使用者可管理自己的簡要個人資料與持久化介面主題，且個人資料與學習資料邊界明確分離。

### Modified Capabilities

- `shared-navigation`: 已登入導覽改為提供帳號入口及四個可用帳號操作，同時保留既有的 Overview、行事曆與課程入口。
- `morandi-purple-white-visual-system`: 共享色彩角色改由可依使用者主題覆寫的 CSS variables 提供，並保證預設主題維持現行紫白外觀與任務分類色辨識。
- `study-overview`: 登入後導向與 Overview 既有的今日安排、本週計畫和私人資料範圍不改變，個人資料改由獨立路由提供。

## Impact

- `apps/accounts/models.py`、`apps/accounts/forms.py`、`apps/accounts/views.py`、帳號 migration 與測試：個人資料欄位、編輯流程與主題保存。
- `apps/core/urls.py`、`apps/core/views.py`、核心模板、共用導覽與樣式：新私人路由、帳號選單、主題 CSS variables 與獨立頁面。
- `apps/core/templates/core/includes/navbar.html`、`apps/core/templates/core/base.html`、`apps/core/static/core/navbar.css`、`apps/core/static/core/studytrack-theme.css`、`static/final-study/css/`：共用主題角色及受影響既有頁面的既有色彩改用角色變數，保持版面。
- `config/settings/base.py`：確認登入後預設目的地維持 `core:overview`。
- 不新增外部依賴、公開 API、好友功能、聊天室、頭像上傳或多語系套件。
