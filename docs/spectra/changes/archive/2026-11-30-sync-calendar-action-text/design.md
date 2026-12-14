## Context

月曆行程的完成切換採用 `data-calendar-toggle` 的 JSON 背景請求。來源控制器在伺服器回傳 `is_completed` 後，會切換完成樣式、可見按鈕文字與可存取名稱。Django 設定將 `static/` 作為來源，並以 `staticfiles/` 作為 `collectstatic` 的輸出；目前兩份 `study-calendar.js` 的完成按鈕更新邏輯不同，部署輸出保留了 `↶`／`✓` 圖示。

## Goals / Non-Goals

**Goals:**

- 讓背景完成切換與初次頁面渲染都使用相同的可見文字操作。
- 讓部署靜態檔與來源控制器的完成文字邏輯一致。
- 以自動化測試保護完成與取消完成兩個狀態的文字及可存取名稱。

**Non-Goals:**

- 不變更 `StudyTask` 的資料模型、切換 API JSON 形狀、CSRF 行為或所有權檢查。
- 不調整月曆格線、行程色彩、刪除流程或其他頁面。

## Decisions

### Use visible text for both completion states

背景請求成功後，控制器 SHALL 將按鈕文字設為「取消完成」或「完成」，並同步更新包含行程標題的 `aria-label`。此決策延續月曆已渲染的文字操作，避免圖示在小型月曆中缺乏直接語意。

曾考慮保留 `↶` 與 `✓` 並僅提供提示或螢幕閱讀器名稱；未採用，因為使用者要求可見文字，且提示無法穩定替代畫面文字。

### Synchronize the deployable static controller with its source

完成來源控制器變更後 SHALL 執行專案既有的靜態檔收集流程，並確認 `staticfiles/final-study/js/study-calendar.js` 與來源採用同一文字邏輯。`staticfiles/` 是此專案已追蹤的部署輸出，因此本變更會一併更新它。

曾考慮只修改 `staticfiles/`；未採用，因為下一次收集靜態檔就會覆蓋修正，且來源仍無法表達正確行為。

## Implementation Contract

**Behavior:** 當月曆完成切換請求收到有效 JSON 且 `is_completed` 為 `true`，同一行程保留完成樣式，按鈕可見文字變為「取消完成」，`aria-label` 表示將該標題標記為未完成。當 `is_completed` 為 `false`，同一按鈕可見文字變為「完成」，`aria-label` 表示完成該標題。過程不進行完整頁面導覽。

**Interface and data shape:** 不變更 POST 路徑或回應形狀；控制器繼續使用 `{ id, is_completed: boolean }`。按鈕更新應使用文字內容，而非插入符號 HTML。

**Failure mode:** 非成功 HTTP 回應、無效 JSON 或缺少布林 `is_completed` 時，行程樣式與按鈕文字保持原狀，顯示既有的儲存錯誤訊息，並重新啟用按鈕。

**Acceptance criteria:** 前端控制器測試須驗證成功完成與成功取消完成的可見文字、`aria-label`、完成類別及按鈕重新啟用；Django 月曆測試繼續驗證初次渲染時兩種文字。靜態檔收集後，來源與部署 JavaScript 都不得以 `↶` 或 `✓` 更新完成切換按鈕。

**Scope boundaries:** 範圍包含月曆前端控制器、其測試與該控制器的收集靜態檔；不包含伺服器端切換邏輯、刪除行為、資料遷移或視覺重設計。

## Risks / Trade-offs

- [手動修改收集輸出後未同步來源] → 先更新來源，再使用 Django 靜態檔收集流程產生並檢查輸出。
- [測試模擬的 DOM 未提供切換所需節點] → 擴充測試替身，使其能觀察文字、屬性與 CSS 類別的狀態變化。
- [瀏覽器快取舊 JavaScript] → 依現有靜態檔發佈流程發佈已同步的輸出；本變更不另建快取策略。

## Migration Plan

1. 更新來源控制器與其測試，使成功回應後使用可見文字。
2. 透過 Django 的靜態檔收集流程重建受影響輸出，確認收集檔沒有符號更新邏輯。
3. 執行前端控制器與 Django 月曆測試，再在瀏覽器手動確認完成與取消完成切換。
4. 若需要回復，還原來源控制器與同步產物至先前已驗證版本；不涉及資料遷移或資料回滾。

## Open Questions

無。
