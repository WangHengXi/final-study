## Context

StudyTask 已保存 owner、scheduled_date、title、可選 course、notes、is_completed 與時間戳記。行事曆會以 owner 與月份查詢事項，建立和編輯表單的課程選單也已限制為目前使用者的 Course。備考首頁則把今日事項分成未完成與已完成清單，但沒有直接操作完成狀態的控制。

本次需把面向使用者的「讀書」語言改為通用事項，同時不重命名資料表、既有路由名稱或既有日期欄位，確保已建立的事項可保留並使舊連結繼續有效。視覺必須沿用既有紫白、低飽和莫蘭迪系統。

## Goals / Non-Goals

**Goals:**

- 支援私人通用事項：可沒有課程關聯、可有分類，且原有事項在 migration 後仍可正常顯示。
- 讓月曆在每個日期提供該日期預填的建立入口，且頁面建立入口預填今天。
- 讓 overview 顯示今日所有事項，並可在同頁提交完成／未完成切換。
- 在月曆和 overview 以一致、可辨識而低飽和的分類標籤呈現狀態。
- 保留登入要求、owner 資料隔離、CSRF 保護與課程擁有者驗證。

**Non-Goals:**

- 不增加第三方同步、通知、重複排程、時間區段、拖曳排序、共享事項或 AJAX 專用 API。
- 不更名 StudyTask 資料表、scheduled_date、notes 或既有 URL name。
- 不提交 collectstatic 產物或改動公開首頁、登入流程及導航資訊架構。

## Decisions

### Keep the compatible StudyTask schema and add fixed categories

保留 StudyTask 作為技術模型名稱，保留 scheduled_date 與 notes 欄位，僅新增不可為空的 category。值採固定 choices：general、study、exam、assignment、life；預設 general，讓既有資料在 migration 時安全填入「一般事項」。

使用固定 choices 而非獨立分類模型，因為目前分類是有限且產品已明確定義的五種類型；避免產生分類管理、跨使用者分類所有權與額外 UI。

### Keep owner-scoped forms and mutations as the security boundary

所有月曆與 overview 查詢一律以 owner=request.user 篩選。建立時由伺服器指派 owner；表單 course queryset 僅包含目前使用者課程；編輯、切換、刪除均經由 owner 篩選的 get_task 取得事項。course 保持 null 與 blank 允許，且表單顯示「關聯課程（選填）」。

不以客戶端隱藏或提交的 owner/course 名稱做授權決策，避免未選課程或竄改 course id 造成跨使用者資料外洩。

### Use named return targets for completion toggles

保留既有 study-task-toggle POST route 與資料庫 is_completed 切換。表單透過隱藏 return_to 值表達回到 overview 或 calendar；view 只接受固定的伺服器命名目標，未知值回退到該事項月份的月曆，不接受任意 URL。

這比直接讀取任意 next URL 更安全，並能讓今日頁的切換完成後仍回到今天的清單。

### Render category and completion as composable presentation states

事項模板輸出穩定的分類 class 或 data attribute，CSS 從既有紫白主題 token 延伸五個低飽和彩色 token：灰紫、霧紫、豆沙紅、藍灰、鼠尾草綠。月曆日期格使用緊湊標籤／小卡片；overview 使用相同分類標籤和圓形完成控制。is_completed 額外套用完成 class，使文字刪除線、降低對比與完成圖示可同時呈現，而不會抹去分類色別。

不加入前端暫時狀態或鮮豔色彩；每次切換均以 CSRF 保護的 POST 寫入資料庫，再重新渲染頁面。

### Expand weekly recurrence into independent private tasks

每週重複是建立表單的暫時設定，不新增重複系列模型。選擇「每週重複」時，表單要求至少一個星期與不早於安排日期的結束日期；view 在 transaction.atomic 區塊內，為起訖日（含）之間的每一個所選星期建立一筆 StudyTask。單次預計建立超過 366 筆時，整份表單拒絕且不寫入事項。

每一筆結果儲存相同 owner、title、category、course 與 notes，但各自的 scheduled_date 和 is_completed 均獨立；完成一日不會影響其他日期。

### Query one private Monday-to-Sunday plan for the overview

Overview 以今天回推到週一，查詢至下個週一（不含）為止的 owner-only StudyTask，並組成七天資料。桌面版為左側今日待辦、右側本週計畫；空日顯示「尚無安排」，窄螢幕則改為垂直堆疊。

### Render a compact dashboard without changing planner behavior

Overview 保持既有 today_tasks、week_plan 和 completion POST 合約，只更換 HTML/CSS 呈現。桌面使用約 58/42 的兩欄卡片；左欄以可操作的獨立待辦列呈現今日事項，右欄以七列緊湊週摘要呈現每一天，最多展示兩個分類標籤，額外數量以 +N 表示。空日只使用視覺短橫線，不輸出冗長的「尚無安排」文字。

日期預填仍由 GET view 的 `initial={"scheduled_date": selected_date}` 處理；DateInput 明確使用 `%Y-%m-%d`，讓 browser 實際接收 HTML date input 所需格式，而不依賴 JavaScript。

### Adopt the reference layout and shared category tokens

參考圖取代先前的 Overview 視覺決策。桌機以最大 1200px 的置中容器、58/42 grid、24px 間距及白色 20px 圓角卡片呈現；只有小於 768px 時才轉單欄。今日事項列不顯示不存在的時間資訊，已完成控制改為綠色圓底白色勾勾。週計畫保留七列、空日只用破折號。

五種分類的背景與文字色是共享語意 token：general #EEEAF2/#756380、study #E6EEF7/#526A85、exam #F7E3E8/#9A5D70、assignment #F7EBDD/#9A704F、life #E6F0E8/#58735D。月曆和 Overview 均以相同 token 呈現，避免頁面間色彩語意不同。

## Implementation Contract

**Behavior**

- 登入使用者在「我的行事曆」只能看到本人當月事項；每一天可進入新增事項頁，且 date query parameter 為 YYYY-MM-DD 時表單的 scheduled_date 預填該值。沒有有效 date 時，建立表單預填今天。
- 建立或編輯事項需要 title 與 scheduled_date，category 預設為 general，可不選 course 與 notes。若提交其他使用者的 course id，表單拒絕而不寫入事項。
- 月曆和 overview 顯示分類、標題與存在時的課程名稱；完成事項仍可辨認原分類，但以刪除線與較淡狀態顯示。
- overview 顯示今天本人全部事項，並用 POST 圓形控制切換 is_completed。切換寫入資料庫、需要 CSRF token、僅能操作本人事項，然後回到 overview。
- overview 桌面版有「今日待辦」與「本週計畫」兩欄；本週資料恰好涵蓋週一到週日，且只含本人事項。
- 建立表單提供不重複（預設）與每週重複。每週重複要求至少選一個星期與結束日期，從安排日期到結束日期（含）建立符合星期的獨立事項，最多 366 筆。
- 編輯、切換與刪除其他使用者事項一律以 404 拒絕；未登入者依 LoginRequiredMixin 導向登入。

**Interface / data shape**

- StudyTask 新增 category CharField，五個固定值與 default general。
- StudyTaskForm 包含 scheduled_date、title、category、course、notes，course 欄位 required 為 false 且 queryset 依 owner 篩選。
- 既有 learning:study-task-create 接受可選 ?date=YYYY-MM-DD；learning:study-task-toggle 接受受限的 POST return_to=overview 或 return_to=calendar。
- 模板與 CSS 以 category value 產生一致的語意 class，並以 is_completed 產生完成狀態 class。

**Failure modes**

- 無效 date query parameter 不造成 500，改以今天作為建立表單日期。
- 無效或他人 course id 產生表單欄位錯誤，且不儲存或重新關聯事項。
- 未知 return_to 不重新導向外部網址，改回該事項月份的月曆。
- 無效表單保留使用者輸入與欄位錯誤，不寫入資料庫。
- 每週重複少選星期、缺少結束日期、結束日期早於安排日期，或預計超過 366 筆時，表單拒絕且不建立部分事項。

**Acceptance criteria**

- Django model/form/view 測試覆蓋預設分類、未選課程建立、他人 course 拒絕、日期預填、月份和 owner 隔離、overview 的完成切換與他人事項拒絕。
- 模板測試驗證通用文字、分類呈現與今日待辦控制存在。
- 執行 python manage.py makemigrations --check、python manage.py check 與 python manage.py test 成功。

**Scope boundaries**

- 範圍包含 model、migration、form、view、URL、calendar／overview template、來源 CSS 與相關測試。
- 範圍不包含新服務、外部 API、背景工作、資料刪除或跨帳號存取。

## Risks / Trade-offs

- [既有事項沒有分類] → migration 以 general 作為不可空欄位預設值，並以 migration 測試確認保留資料。
- [將 course 轉為非必填導致授權鬆動] → 保留 owner 篩選 queryset 與所有 get_task owner 條件，測試竄改他人 course id。
- [完成切換回到錯誤頁面或產生開放重新導向] → 僅接受固定 return_to 值，未知值採月曆回退。
- [分類色彩破壞既有紫白風格] → 僅在標籤與完成狀態使用低飽和 accent，背景、字色與按鈕仍使用現有 theme token。

## Migration Plan

1. 新增 category choices 與 default general，產生並套用 additive migration。
2. 更新 form、查詢、模板與樣式，保持既有 route name 可用。
3. 執行 migration check、Django check、完整測試及手動驗證本人／他人帳號邊界。
4. 若需回復，可先回退應用程式版本；資料庫中的 category 是附加欄位，不刪除既有資料。
