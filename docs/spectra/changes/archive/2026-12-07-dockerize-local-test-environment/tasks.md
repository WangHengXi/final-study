## 1. 開發資料隔離設定

- [x] 1.1 在 `config/settings/dev.py` 與 `.env.example` 增加可選的開發資料目錄設定，使未設定時仍使用目前專案根目錄的 SQLite、`media` 與 `private-media` 路徑，而 Compose 設定時將三者移至容器資料目錄；以 Django settings 載入檢查及直接執行 `python manage.py check` 驗證兩種路徑皆可載入。

## 2. 容器映像與建置內容

- [x] 2.1 建立 `Dockerfile`，以 Python 3.12 和 `uv.lock` 安裝鎖定的專案相依套件，並能在映像內執行 `python manage.py`；以 `docker build` 成功完成並以容器中的 `python --version` 與 `python manage.py check` 驗證。
- [x] 2.2 建立 `.dockerignore`，使建置內容不包含 `.env`、`.venv`、`db.sqlite3`、媒體檔與 `staticfiles` 產物；以檢閱 Docker build context 或建置輸出確認敏感設定與本機產物不會被複製。

## 3. Compose 手動測試流程

- [x] 3.1 [after: 1.1] [after: 2.1] 新增 `docker-compose.yml`，啟動 `web` 與不對主機公開的 `redis` 服務，將 Web 的 Redis 位址指向 `redis`，掛載原始碼與專用 named volume，並將主機 8000 映射至 Django 開發伺服器；以 `docker compose up --build`、`http://localhost:8000` 回應及原始碼修改後的 Django 重載驗證。
- [x] 3.2 [after: 3.1] 在 Web 啟動命令中先執行 `python manage.py migrate --noinput` 再執行 `python manage.py runserver 0.0.0.0:8000`，使空白 named volume 可自動建立資料庫且 migration 失敗時不啟動伺服器；以 Compose logs 與管理頁面確認 migration 完成。
- [x] 3.3 [after: 3.2] 更新 `README.md`，說明 `.env` 建立、`docker compose up --build`、瀏覽位址和 `docker compose down -v` 完全清除指令；建立一筆資料或上傳檔後執行清除與再次啟動，確認不保留既有資料且文件步驟可重現此結果。
