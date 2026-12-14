## Context

本專案以 Python 3.12、Django 6 與 `uv.lock` 管理相依套件。`config.settings.dev` 目前將 SQLite 資料庫、`media` 與 `private-media` 置於專案根目錄，且快取設定由 `REDIS_HOST` 等環境變數決定。若直接將整個專案目錄掛載到容器的工作目錄，這些可變資料會回寫到主機，無法符合「刪除 Compose volumes 後回到空白狀態」的測試需求。

## Goals / Non-Goals

目標：以 Docker Compose 一次啟動可在瀏覽器手動測試的 Django 開發伺服器與 Redis；在 Web 容器啟動時完成 migration；讓程式碼變更觸發 Django 重載；並讓 SQLite 和本機媒體資料只存在可刪除的 named volume。

非目標：不改變應用程式功能或正式環境設定；不加入 PostgreSQL、Celery worker、Celery beat、資料 seed、正式 WSGI 伺服器或遠端 R2 設定；不將任何密鑰寫入映像檔。

## Decisions

- 使用 Python 3.12 基底映像，依 `pyproject.toml` 與 `uv.lock` 安裝相依套件。這與專案宣告的最低 Python 版本一致，並使映像建置使用鎖定的依賴版本。
- 使用 Compose 提供 `web` 與 `redis` 兩個服務。`web` 將 `REDIS_HOST=redis`，以 Compose 的服務 DNS 連線現有 Redis 快取設定；Redis 不暴露給主機，因瀏覽器只需存取 Django。
- `web` 將專案原始碼掛載到工作目錄，並以 `python manage.py runserver 0.0.0.0:8000` 啟動。主機埠映射為 8000，使使用者以 `http://localhost:8000` 手動測試。
- Compose 使用 named volume 掛載至容器專用資料目錄。`config/settings/dev.py` 接受明確的開發資料目錄環境變數，將 SQLite、公開媒體與私人題目圖片置於該目錄；未提供時保留目前本機直接執行的路徑。這避免原始碼掛載覆蓋或保存測試資料。
- Web 啟動命令先執行 `python manage.py migrate --noinput`，成功後才執行開發伺服器。缺少必要環境變數或 migration 失敗時容器必須以非零狀態結束，不啟動伺服器。
- 映像不複製 `.env`。Compose 從使用者的 `.env` 載入現有設定，並只覆寫容器必要的 `DJANGO_SETTINGS_MODULE`、Redis 位址與開發資料目錄；`.env.example` 記錄可複製的非秘密預設值。

## Implementation Contract

- 範圍內：`docker compose up --build` 建立並啟動 Web 和 Redis；瀏覽器可透過 `http://localhost:8000` 存取 Django；原始碼修改由 Django 開發伺服器重載；migration 在 Web 啟動前執行；上傳檔與 SQLite 不寫回工作目錄。
- 範圍內：`docker compose down -v` 後再次執行 `docker compose up --build`，會建立空白資料庫並執行所有 migration，不含既有使用者、課程、媒體或預載資料。
- 範圍外：不得改變使用者可見的 Django 功能、HTTP 路由、資料模型、正式環境行為或既有未容器化的本機開發預設路徑。
- 能力層級可觀察行為不變；此變更僅新增本機建置與啟動方式。

## Risks / Trade-offs

- [來源掛載在 macOS/Windows 的檔案事件可能較慢] -> 以 Django `runserver` 的既有重新載入機制為基準；若未偵測到修改，開發者可重啟 `web`，不在本次變更導入額外檔案監看工具。
- [以 SQLite 進行本機測試與正式 PostgreSQL 有差異] -> 本次明確定位為快速手動測試，不宣稱覆蓋正式資料庫相容性；PostgreSQL 整合測試留待獨立變更。
- [自動 migration 會修改容器資料卷] -> 資料卷專供可拋棄測試資料，且 `down -v` 提供明確的完全重置方式。

## Migration Plan

1. 實作者建立容器設定與開發資料目錄覆寫，保留未設定覆寫時的既有本機執行方式。
2. 實作者使用空白 Docker Compose volumes 執行 `docker compose up --build`，確認 migration 完成且 Web 回應可存取。
3. 實作者建立一筆測試資料或上傳檔，再執行 `docker compose down -v` 與 `docker compose up --build`，確認資料不再存在。
4. 若新設定阻礙本機開發，移除容器檔案與開發資料目錄覆寫；既有 `.env` 和直接執行 Django 的設定應可維持使用。

## Open Questions

無；容器化範圍、資料生命週期與啟動行為已由討論確認。
