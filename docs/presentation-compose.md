# 課堂展示用多容器環境

`docker-compose.yml` 是展示環境的唯一 Compose 設定。它使用 PostgreSQL、Redis、Django/Gunicorn 和 Cloudflare Tunnel；目前專案沒有 Celery task 或 CSV 匯出功能，因此刻意不啟動 Celery worker 與 Beat。

## 首次設定與 SQLite 匯入

1. 建立展示專用密鑰檔。此指令只在 `.env.presentation` 不存在時產生 PostgreSQL 與 Redis 的安全密碼；若檔案已存在，會保留原值。它會使用既有 `.env` 中的 Django、R2、Resend 和 Tunnel 設定，且不會列印密鑰。

   ```sh
   ./scripts/ensure_presentation_env.sh
   ```

2. 匯入現有 SQLite 資料。這個命令會先啟動 PostgreSQL、Redis 與初始化服務，對 PostgreSQL 建立 custom-format 備份，再確認目標沒有應用程式資料，然後從 `db.sqlite3` 產生 JSON 並載入 PostgreSQL。它比對匯入前後使用者數量、將 `SITE_ID` 指向的 Site 更新為展示網域，並把既有 Google SocialApp 關聯到該 Site；不會建立或修改 OAuth client ID 與 secret。

   ```sh
   docker compose --profile import up --build \
     --abort-on-container-exit --exit-code-from sqlite-import sqlite-import
   ```

   若目標 PostgreSQL 已有使用者、課程、題目、任務或個人檔案資料，匯入會停止；備份仍會保存在 `presentation-postgres-backups` volume。不要以清空目標資料庫的方式繞過這個保護。

3. 啟動展示環境。

   ```sh
   docker compose up --build -d
   ```

   `init` 會先完成 `migrate` 與 `collectstatic`。兩者都成功後才啟動 Gunicorn；Gunicorn 的首頁健康檢查成功後才啟動 Cloudflare Tunnel。PostgreSQL 與 Redis 沒有主機連接埠，無法直接從外網連線。網站僅將本機 `127.0.0.1:8001` 對應到容器 `8000`，供課堂本機檢查使用。

## Cloudflare Tunnel 後台

Tunnel token 必須屬於同一個 Cloudflare Tunnel。Compose 會從既有 `.env` 讀取它並以 Docker secret 檔案掛載給 Cloudflared，不會把 token 注入 Cloudflared 的環境變數。在 Cloudflare Zero Trust 的 Tunnel 設定中新增 Public Hostname：

- Hostname：`test.studytrack.fun`
- Service type：`HTTP`
- URL：`web:8000`

Cloudflare 會將公開主機名稱路由至 Tunnel；不要把 PostgreSQL 或 Redis 設為 Public Hostname。`.env.presentation` 已將 Django 設為接受 `test.studytrack.fun`，並把該 HTTPS 位址設為 CSRF trusted origin。正式設定也會信任 Cloudflare 傳入的 `X-Forwarded-Proto: https`，避免 HTTPS 重新導向迴圈。

## 狀態、停止與資料生命週期

```sh
docker compose ps
docker compose logs -f web cloudflared
docker compose down
```

Docker Desktop 顯示 `postgres`、`redis`、`web` 與 `cloudflared` 為執行中才是正確狀態。`init` 在成功完成 migration 與 collectstatic 後會顯示 `Exited (0)`；`sqlite-import` 在成功完成一次性的 SQLite 匯入後也會顯示 `Exited (0)`。這兩個服務不是常駐服務。匯入完成後可安全移除已停止的匯入容器，資料與備份 volume 不會受影響：

```sh
docker compose rm -f sqlite-import
```

一般 `down` 會保留 PostgreSQL、Redis、靜態檔與資料庫備份 volumes，重新啟動後資料仍存在。`down -v` 會刪除所有展示環境 volumes，包含 PostgreSQL 資料與匯入前備份；只有確定不再需要資料時才能使用。

## 驗證項目

- PostgreSQL、Redis、Web 與 Tunnel：以 `docker compose ... ps` 檢查 health 狀態；Web 健康檢查會使用正式 Host 與 HTTPS 代理標頭呼叫首頁。
- 本機首頁、登入頁與靜態檔：開啟 `http://127.0.0.1:8001/`，或使用 `curl -H 'Host: test.studytrack.fun' -H 'X-Forwarded-Proto: https' http://127.0.0.1:8001/accounts/login/`。登入頁應回應而非 500；Google SocialApp 數量由匯入腳本回報。
- Cloudflare HTTPS：在 Public Hostname 生效後執行 `curl -I https://test.studytrack.fun/`。這需要實際 DNS、Tunnel token 與外網，無法由本機離線驗證代替。
- 初始化失敗保護：暫時在另一個測試副本使 `collectstatic` 失敗，然後執行 `up`；`init` 會非零結束，`web` 與 `cloudflared` 因 `service_completed_successfully` 依賴而不會啟動。
- 資料保留：建立一筆資料，執行一般 `down` 與 `up -d` 後確認資料仍在；不要用 `down -v` 作為這項測試。

## 資料與外部服務限制

SQLite 匯入只搬移資料庫紀錄。R2 中既有物件會由原本的鍵繼續被讀取；本機 `media/` 或 `private-media/` 的實體檔案不會自動上傳至 R2，需另行遷移。專案目前沒有 Celery task、worker、Beat 或 CSV 匯出下載功能，因此不存在可驗證的 worker CSV 共享流程。R2 上傳、完整 Google OAuth 登入，以及外網 HTTPS 連線都需要真實的外部設定，未在本機驗證前不得視為已通過。
