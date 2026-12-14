## Why

目前專案需依賴本機安裝的 Python、Redis 與環境設定才能進行瀏覽器手動測試，初次建立測試環境與重置資料的步驟不一致。提供可重複建立的容器化開發環境，讓開發者以單一 Compose 指令啟動 Django 與必要的 Redis，並能在清除容器資料後回到空白測試狀態。

## What Changes

- 新增以 Python 3.12 與 `uv.lock` 安裝相依套件的 Dockerfile，作為 Django 本機開發容器映像。
- 新增 Docker Compose 設定，啟動 Django Web 服務與 Redis 快取服務；Web 服務以 Compose 服務名稱連線 Redis。
- 將專案原始碼掛載至 Web 容器，以 Django 開發伺服器提供即時重載與瀏覽器手動測試。
- 擴充開發設定，使 SQLite、公開媒體與私人題目圖片能依環境變數存放到容器專用資料目錄，而不落在原始碼掛載目錄。
- 讓 Web 服務在啟動時執行資料庫 migration，然後以 `runserver 0.0.0.0:8000` 提供應用程式；不載入任何初始或測試資料。
- 將容器資料目錄放在可刪除的 Compose named volume，使 `docker compose down -v` 後的下一次啟動建立空白 SQLite 資料庫與媒體檔。
- 新增 `.dockerignore`，避免將 `.env`、本機虛擬環境、SQLite 資料庫、媒體檔與已收集的靜態檔送入建置內容。
- 補充 README 的環境變數、啟動、瀏覽位址與清除測試資料指令。

## Non-Goals (optional)

- 不調整 Django 的功能、資料模型、既有測試或正式環境設定。
- 不在此變更加上 PostgreSQL、Celery worker、Celery beat 或正式環境 WSGI 部署。
- 不把密鑰、API 金鑰或實際 `.env` 內容寫入映像檔或版本控制。
- 不保存跨 `docker compose down -v` 的測試資料，也不提供預載資料。

## Impact

- Affected specs: none
- Affected code:
  - New: `Dockerfile`, `docker-compose.yml`, `.dockerignore`
  - Modified: `config/settings/dev.py`, `README.md`, `.env.example`
  - Removed: (none)
- Compatibility: no capability-level observable behavior changes
