# test_email_text.py
import os

import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("RESEND_API_KEY")

if not api_key:
    raise RuntimeError("找不到 RESEND_API_KEY，請確認它已寫入 .env。")

# 這個寄件網域必須先在 Resend 驗證成功。
FROM_EMAIL = "StudyTrack 通知 <noreply@test.studytrack.fun>"

TO_EMAIL = "cp29931123@gmail.com"
CC_EMAIL = "cp29931123+cc@gmail.com"
BCC_EMAIL = "cp29931123+bcc@gmail.com"

params = {
    "from": FROM_EMAIL,
    "to": [TO_EMAIL],
    "cc": [CC_EMAIL],
    "bcc": [BCC_EMAIL],
    "subject": "[測試] StudyTrack 通知信",
    "text": (
        "嗨！\n\n"
        "這是一封 StudyTrack 的純文字測試信。\n\n"
        "請確認：\n"
        "1. 寄件者顯示為 StudyTrack 通知\n"
        "2. 主收件者與 CC 收件者可看見 CC\n"
        "3. BCC 收件者能收到信，但不會顯示在其他收件者名單\n"
    ),
}

response = requests.post(
    "https://api.resend.com/emails",
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    },
    json=params,
    timeout=20,
)

if not response.ok:
    raise RuntimeError(
        f"Resend 寄信失敗：{response.status_code} {response.text}"
    )

email = response.json()
print(f"寄信成功，Email ID: {email['id']}")