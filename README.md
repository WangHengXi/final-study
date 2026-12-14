# StudyTrack Docker 環境

此設定會啟動 PostgreSQL、Redis、Django/Gunicorn 與 Cloudflare Tunnel。資料庫、Redis、靜態檔與匯入備份皆保存在 Docker volumes。

## 準備環境變數

先建立本機 `.env`，它不會被建置進 Docker 映像：

```sh
cp .env.example .env
```

在 `.env` 設定 `DJANGO_SECRET_KEY` 與 `CLOUDFLARE_TUNNEL_TOKEN`，再建立展示用的資料庫設定：

```sh
./scripts/ensure_presentation_env.sh
```

## 啟動並手動測試

```sh
docker compose up --build
```

開啟 http://localhost:8000。`init` 會先執行 migration 與 collectstatic，成功後才啟動 Web 與 Cloudflare Tunnel。

以背景模式執行時，可用下列指令查看 Web 日誌：

```sh
docker compose up --build -d
docker compose logs -f web
```

## 本機 Django 開發與讀書計時驗證

若要直接修改 Django 程式而非使用 Docker，請只保留一個 `runserver`
實例，避免瀏覽器連到舊的工作區版本：

```sh
lsof -nP -iTCP:8000 -sTCP:LISTEN
uv run python manage.py runserver 8000
```

第一個指令只會列出正在使用 8000 連接埠的行程，不會停止任何服務。若它
顯示舊行程，請先確認該行程不再需要，再由你自行停止它；接著從本專案根目錄
執行第二個指令。瀏覽器請開啟 `http://127.0.0.1:8000/learning/timer/`，依序驗證：

1. 建立至少一門課程後，計時頁可選擇課程與模式。
2. 開始計時並按「結束並儲存」後，頁面顯示儲存提示。
3. 開啟 `http://127.0.0.1:8000/learning/study-time/`，確認本月時數與課程分組出現。

## 清除測試資料

下列指令會停止服務並刪除 SQLite、上傳媒體與 Redis 資料。下一次啟動會建立新的空白資料庫並重新執行 migration：

```sh
docker compose down -v
```
