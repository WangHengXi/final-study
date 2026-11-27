## Context

共享導覽列目前在已登入狀態渲染兩個獨立的原生 `<details>`：主選單與帳號選單。兩者沒有共同狀態，所以可以同時開啟；也沒有外部點擊與連結啟用時的收合處理。帳號選單仍列出前往 `/profile/edit/` 的連結，而 `/profile/` 本身已有該操作的主要按鈕。

此變更僅影響核心共享導覽列。既有 Overview、課程、行事曆與個人頁的資料及頁面內容不在變更範圍。

## Goals / Non-Goals

**Goals:**

- 讓已登入導覽列的主選單和帳號選單共享單一展開狀態。
- 在導頁與頁面外點擊時可靠地回復為收合狀態。
- 維持可鍵盤操作的原生 `<details>`／`<summary>` 語意，並以測試保護連結與可視項目。
- 移除帳號選單中重複的「編輯個人資料」，保留個人頁的編輯入口。

**Non-Goals:**

- 不重構導覽資訊架構，也不調整 Overview、課程、行事曆、今日安排或本週計畫。
- 不增加後端 API、持久化選單狀態、使用者偏好欄位或前端框架。
- 不改變登入、登出或個人資料編輯路徑。

## Decisions

### Single navbar controller with native disclosure semantics

保留原生 `<details>` 作為可存取的開關元件，為兩個選單加上可識別的導覽 hook，並以小型、範圍限定的 JavaScript 控制器監聽 `toggle`、文件指標事件與選單內連結啟用事件。當其中一個 `<details>` 開啟時，控制器會將另一個的 `open` 屬性設為 false；控制器不會取消原生 summary 的預設切換，因此重複點擊同一控制項仍自然收合。

替代方案是改用 CSS `:focus-within` 或僅靠原生 `<details>`。前者無法穩定表示點擊頁面外後的明確收合，後者無法讓兩個獨立元件互斥，因此不採用。

### Close disclosures before navigation and on outside interaction

控制器 SHALL 在指標事件發生於兩個下拉元件外時關閉所有選單；在選單內任一錨點被啟用時立即關閉所有選單，再由瀏覽器執行既有導頁。登出表單提交時也會先收合，避免瀏覽器歷史回復或導頁延遲時殘留展開畫面。

鍵盤使用者按下連結 Enter／Space 所觸發的 click 也走相同的連結事件；Escape 不屬本次必要行為，避免擴大需求。

### Stable overlay bounds without changing page layout

兩個面板維持相對於各自觸發控制項的絕對定位，使用共享層級與可視寬度上限，確保面板在窄螢幕內不水平溢出。互斥行為確保任何時間最多一張面板可見，因此不用以不可靠的 z-index 競爭處理重疊。

### Account dropdown keeps only top-level account actions

帳號選單的完整可見動作固定為「我的個人頁」、「偏好設定」及登出。`/profile/` 頁面保留唯一的「編輯個人資料」入口，導向 `/profile/edit/`。這避免在兩個位置提供相同帳號操作，但不移除使用者編輯個人資料的功能。

## Implementation Contract

**Behavior:** 對已登入使用者，主選單與帳號選單同時最多一個具有 `open` 狀態。使用者開啟另一控制項、點擊頁面非選單區域、啟用任何面板連結，或提交帳號面板的登出表單後，所有不應保留的下拉狀態 MUST 關閉。新頁面載入時兩個選單 MUST 預設收合。

**Interface/data shape:** 導覽模板提供兩個可被控制器辨識的 disclosure 根節點與面板連結；控制器只讀寫這兩個原生 `<details>` 的 `open` 屬性，不儲存資料、不呼叫 API，也不改變 URL。核心 base template 在已載入共享導覽列的頁面載入控制器一次。

**Failure modes:** 若導覽列不存在（例如公開首頁），控制器 MUST 無聲結束，且不得影響頁面 JavaScript。若只有一個下拉元件存在，控制器 MUST 仍允許該元件正常切換。

**Acceptance criteria:** Django 導覽測試確認帳號選單沒有「編輯個人資料」、仍保留三個帳號動作與個人頁編輯入口；前端行為測試或可重複的瀏覽器驗證確認兩個開關互斥、外部點擊及選單連結會收合，並檢查窄螢幕寬度下不發生水平溢出。既有 Overview、課程、行事曆路由測試 MUST 持續通過。

**Scope boundaries:** 此合約只涵蓋共享導覽列的下拉互動與帳號動作呈現；不涵蓋個人資料、主題、行事曆、Overview 內容、任務資料與其他主選單項目。

## Risks / Trade-offs

- [原生 summary 的事件順序在瀏覽器間不同] → 以 `<details>` 的 `toggle` 事件決定互斥關係，不依賴 summary click 的切換時序。
- [文件點擊處理誤關閉面板內操作] → 以 disclosure 根節點的 `contains()` 判定內外部，再處理關閉。
- [新增 script 影響未使用共享導覽列的頁面] → 控制器先查詢導覽根節點；缺少時直接返回。
- [窄螢幕面板溢出] → CSS 限制面板最大寬度至可視寬度，並以右側對齊維持觸發控制項關聯。

## Migration Plan

部署不需要資料庫 migration。先加入控制器與導覽 hook，再更新樣式與測試；若必須回退，移除控制器載入與 hook 即可回復原生的獨立 `<details>` 行為，帳號選單連結的移除可獨立回復而不影響資料或路由。

## Open Questions

無。
