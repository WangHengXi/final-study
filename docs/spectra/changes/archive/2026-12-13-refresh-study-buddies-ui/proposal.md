## Summary

將讀書夥伴列表與一對一互動頁重整為柔和療癒、具清楚資訊層級的社交學習介面，同時保留既有好友邀請、固定讀書動態與存取權限行為。

## Motivation

目前兩個讀書夥伴頁面只輸出裸露的標題、表單與清單；使用者難以辨識搜尋、邀請、夥伴與活動紀錄的關係，空狀態也缺乏可採取的下一步。StudyTrack 已有可切換的共享主題色與圓角卡片語言，但讀書夥伴功能尚未使用它們，因此體驗與其他已登入頁面不一致。

## Proposed Solution

- 為讀書夥伴列表頁與一對一互動頁提供專屬外部樣式表，並透過共享主題角色呈現柔和、低干擾的視覺。
- 將夥伴列表頁組織為頁首、尋找夥伴卡片、收到的邀請卡片與我的夥伴卡片；桌面採易讀的雙欄配置，窄螢幕則堆疊為單欄。
- 將搜尋結果、邀請、夥伴項目與系統訊息改為具頭像、名稱、帳號、可辨識操作與可閱讀狀態的元件；無資料時提供說明與下一步提示。
- 將一對一互動頁組織為夥伴脈絡、三個固定讀書動態快捷操作與時間排序活動紀錄，並讓互動紀錄清楚區分送出者、內容與時間。
- 維持鍵盤焦點、按鈕 hover／focus 回饋、色彩對比與語意標記；不以顏色作為狀態的唯一提示。
- 將既有好友邀請、接受邀請、固定活動、CSRF 保護、未讀提示及成員授權行為保留不變。

## Non-Goals (optional)

- 不新增自由文字聊天室、表情回覆、群組、好友管理或任何新的社交資料模型。
- 不改變好友邀請、接受、活動排序、未讀判定或授權規則。
- 不建立與使用者所選主題脫節的新全域色票，也不重做導覽列或其他學習頁面。

## Alternatives Considered (optional)

- 僅替現有 HTML 加少量間距：成本低，但仍無法建立搜尋、邀請、夥伴與活動之間的資訊層級，且空狀態與行動提示仍會不足。
- 採用高飽和遊戲化的徽章和連勝機制：與使用者選定的柔和療癒方向及既有成熟、低干擾的主題語言不符，也會擴張功能範圍。

## Impact

- Affected specs: study-buddies (new), morandi-purple-white-visual-system (modified)
- Affected code:
  - Modified: apps/social/templates/social/study_buddies.html
  - Modified: apps/social/templates/social/buddy_activity.html
  - Modified: apps/social/test_views.py
  - Modified: apps/core/test_static_assets.py
  - New: apps/social/static/social/study_buddies.css
  - Removed: none
