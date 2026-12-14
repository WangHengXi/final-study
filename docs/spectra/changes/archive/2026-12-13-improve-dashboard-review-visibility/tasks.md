## 1. 調整首頁欄位結構

- [x] 1.1 在 apps/core/templates/core/dashboard.html 與 static/final-study/css/home.css 實作「Dashboard keeps the daily review section adjacent to daily tasks」：桌面版讓今日待辦與今日複習成為左欄連續區塊、本週計畫保留右欄，且窄螢幕依序顯示今日待辦、今日複習、本週計畫；以登入使用者在桌面與窄螢幕開啟 `/overview/` 的人工版面檢查驗證，並確認原有到期題數、開始複習連結與空狀態仍可見。

## 2. 驗證首頁結構

- [x] 2.1 [after: 1.1] 擴充 apps/core/tests.py 的 dashboard 測試，使回應 HTML 證明今日複習位於今日待辦的同一左欄容器且本週計畫為另一欄，並保留今日複習題數、連結與空狀態斷言；以 `python manage.py test apps.core.tests` 驗證。
