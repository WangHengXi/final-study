## Why

目前月曆會將分類全名、長標題與操作文字擠在同一個裁切區域，使完成與刪除操作可能看不到；標記完成還會整頁重新載入，造成明顯跳閃。課程亦缺少由建立者自行安全刪除的入口，讓不再需要的課程與其學習資料無法整理。

## What Changes

- 在課程詳情提供僅限建立者的刪除操作與二次確認；刪除課程時一併永久刪除其章節、錯題、題目圖片、學習設定與重做紀錄，而關聯的行程保留並解除課程關聯。
- 將月曆行程的分類顯示改為固定的英文三字縮寫 `GEN`、`STD`、`EXM`、`WRK`、`LIF`，保留中文分類的無障礙名稱。
- 讓行程標題成為唯一可裁切的內容，並將完成與刪除改為固定可見、可鍵盤操作的圖示按鈕。
- 讓月曆上的完成切換以背景請求更新，成功時只更新該行程的完成狀態而不重新載入月曆；失敗時還原畫面並告知使用者。

## Capabilities

### New Capabilities

- `course-deletion`: 課程建立者可在了解連帶資料影響後刪除自己的課程。

### Modified Capabilities

- `study-calendar`: 月曆行程的緊湊操作方式與完成狀態更新行為。

## Impact

- `apps/learning/views.py`、`apps/learning/urls.py`：課程刪除與月曆完成狀態的 JSON 回應。
- `apps/learning/templates/learning/course_detail.html`、`apps/learning/templates/learning/study_calendar.html`：課程刪除確認與行程操作標記。
- `static/final-study/css/study-calendar.css`、新增的月曆互動 JavaScript：固定操作區、英文縮寫與無重新載入的完成切換。
- `apps/learning/tests.py`：權限、連帶刪除、行程解除關聯、JSON 回應與月曆呈現驗證。
