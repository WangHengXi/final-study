## 1. 個人資料與私人帳號路由

- [x] 1.1 實作「使用 UserProfile 作為個人資料與偏好設定的單一儲存處」：在 `apps/accounts/models.py` 新增選填、最多 200 字的 `bio` 與預設為 `lavender` 的受限 `theme` choices，建立可套用的帳號 migration，並以 model／migration 測試確認新舊 profile 都有預設主題且 201 字 bio 無法通過驗證。
- [x] 1.2 實作「以核心私人路由提供自己的個人頁與偏好設定」的個人資料部分：新增登入保護的 `/profile/` 與 `/profile/edit/`、表單與獨立模板，使「Private self profile」只顯示自己的文字頭像、已解析名稱、username、非空 bio、編輯按鈕與隱私提示，且「Private profile editing」只可保存 display_name 與有效 bio；以 `apps/core` 或 `apps/accounts` 測試驗證 CRUD、200 字邊界、空 bio、不含學習資料及匿名重導登入。 [after: 1.1]
- [x] 1.3 實作「Private account boundaries and deferred social features」與「Authentication protects account pages」：讓缺少歷史 UserProfile 的已登入帳號安全取得預設 profile，禁止任何他人 profile、社交發現或學習資料讀寫入口，並以路由與內容測試驗證三個私人頁面只暴露請求者的帳號資料及匿名請求沒有個人資料。 [after: 1.2]

## 2. 可持久保存的主題系統

- [x] 2.1 實作「以根節點的主題資料屬性覆寫全站 CSS variables」與「A shared Morandi purple-and-white palette」：在共享 shell 與 `apps/core/static/core/studytrack-theme.css` 建立 `--theme-primary`、`--theme-soft`、`--theme-accent`、`--theme-border` 及衍生角色，依白名單主題輸出根節點狀態；驗證未登入、缺 profile、未知值和 `lavender` 都保留 `#82748E`、`#F8F6FA`、`#EEEAF2`、`#EAD1D7`、`#DED7E4`、`#393741` 的現行紫白角色。
- [x] 2.2 實作「Per-user persistent interface theme」：建立登入保護的 `/settings/`、七張可選主題卡片與 POST 保存流程，加入指定的語言預留文案；以整合測試驗證刷新與重新登入保留選擇、A 的 mist-blue 不影響 B 的 lavender、無效輸入回退預設，並確認 `config/settings/base.py` 的登入後目的地仍是 `core:overview`。 [after: 1.1, 2.1]
- [x] 2.3 實作「任務分類色獨立於一般主題角色」與「Decorative multicolor course styling is absent」：將受影響既有一般介面色彩接到共用主題角色，但保留行事曆、今日待辦、本週計畫與其他任務列表的一般／讀書／考試／作業／生活固定分類色；以樣式與頁面回歸測試驗證切換 sage、mist-blue、rose、apricot、graphite、minimal-white 時分類色不被覆寫。 [after: 2.1]
- [x] 2.4 實作「Deprecated decorative palette sources do not return」：移除受影響一般介面的退役裝飾色碼 `#DFBEC7`、`#DFBCC6`、`#F0F3F0`、`#F0E7EB`、`#E7ECE9`，保留共用 lavender 的 `#EAD1D7` 與固定任務分類色；以 CSS 搜尋檢查和 visual-theme 測試確認規格例外及預設外觀。

## 3. 共用導覽與既有備考流程回歸

- [x] 3.1 實作「將帳號入口加入既有共用導覽而保留主要學習入口」與「Authenticated navigation」：在 `apps/core/templates/core/includes/navbar.html` 和 `navbar.css` 加入顯示 display_name 或 username 的圓形文字頭像帳號控制與四個可用項目，同時保留 Overview、行事曆、我的課程與既有主選單；以 `apps/core/test_navigation.py` 驗證含／不含 UserProfile 的帳號都可渲染並保留 CSRF 登出。 [after: 1.3]
- [x] 3.2 實作「使用現有登入重導與資料私有性作為不可退讓的邊界」與「Authenticated study overview route」：補足登入重導、Overview 的今天安排與本週計畫、課程與行事曆回歸測試，確認 `/overview/` 不是個人頁容器、既有主功能和版面不被移動、刪除或改名，且所有既有所有權隔離測試仍通過。 [after: 1.3, 2.3, 3.1]

## 4. 整體驗證

- [x] 4.1 執行帳號、核心與學習 app 的完整 Django 測試套件及靜態資產檢查，手動以預設 lavender 與至少一個非預設帳號巡覽 `/overview/`、`/learning/courses/`、`/learning/calendar/`、`/profile/`、`/profile/edit/`、`/settings/`；驗證所有「Private self profile」、「Private profile editing」、「Per-user persistent interface theme」、「Private account boundaries and deferred social features」、「Authentication protects account pages」、「Authenticated navigation」、「A shared Morandi purple-and-white palette」、「Decorative multicolor course styling is absent」、「Deprecated decorative palette sources do not return」與「Authenticated study overview route」的可觀察結果。 [after: 2.2, 2.4, 3.2]
