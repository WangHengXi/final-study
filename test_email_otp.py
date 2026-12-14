# test_email_otp.py
import os
import secrets

import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("RESEND_API_KEY")

if not api_key:
    raise RuntimeError("找不到 RESEND_API_KEY，請確認它已寫入 .env。")

# 必須是 Resend 已驗證的網域
FROM_EMAIL = "StudyTrack 通知 <noreply@test.studytrack.fun>"
TO_EMAIL = "cp29931123@gmail.com"

# 僅供寄信版面測試；正式 OTP 還需要資料庫、有效期限及驗證流程。
otp_code = f"{secrets.randbelow(1_000_000):06d}"

params = {
    "from": FROM_EMAIL,
    "to": [TO_EMAIL],
    "subject": "StudyTrack｜你的驗證碼",
    "text": (
        f"你的 StudyTrack 驗證碼是：{otp_code}\n\n"
        "此驗證碼將在 10 分鐘後失效。"
        "若不是你本人操作，請忽略這封信，且不要把驗證碼提供給其他人。"
    ),
    "html": f"""
    <!doctype html>
    <html lang="zh-Hant">
      <body style="margin:0;padding:0;background:#f8f6fa;font-family:Arial,'Noto Sans TC',sans-serif;color:#393741;">
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background:#f8f6fa;padding:36px 16px;">
          <tr>
            <td align="center">
              <table role="presentation" width="100%" cellspacing="0" cellpadding="0"
                     style="max-width:560px;background:#ffffff;border:1px solid #ded7e4;border-radius:18px;overflow:hidden;">

                <tr>
                  <td style="padding:28px 32px;background:#82748e;color:#ffffff;">
                    <div style="font-size:22px;font-weight:700;letter-spacing:.5px;">StudyTrack</div>
                    <div style="font-size:14px;margin-top:6px;opacity:.9;">帳號安全驗證</div>
                  </td>
                </tr>

                <tr>
                  <td style="padding:36px 32px;">
                    <h1 style="margin:0 0 16px;font-size:26px;color:#393741;">你的驗證碼</h1>

                    <p style="margin:0 0 24px;line-height:1.8;color:#5d5765;">
                      我們收到一項需要驗證的操作。請回到 StudyTrack，
                      並輸入下方六位數驗證碼。
                    </p>

                    <div style="margin:0 0 24px;padding:22px;text-align:center;background:#eeeaf2;border:1px solid #ded7e4;border-radius:14px;">
                      <span style="font-size:34px;letter-spacing:9px;font-weight:700;color:#82748e;">
                        {otp_code}
                      </span>
                    </div>

                    <p style="margin:0 0 12px;line-height:1.8;color:#5d5765;">
                      此驗證碼將在 <strong style="color:#393741;">10 分鐘後失效</strong>。
                    </p>

                    <p style="margin:0;color:#82748e;font-size:14px;line-height:1.8;">
                      若不是你本人操作，請忽略這封信；請勿將驗證碼提供給任何人。
                    </p>
                  </td>
                </tr>

                <tr>
                  <td style="padding:18px 32px;background:#f8f6fa;color:#82748e;font-size:12px;">
                    此為 StudyTrack 系統自動寄出的測試信，請勿直接回覆。
                  </td>
                </tr>

              </table>
            </td>
          </tr>
        </table>
      </body>
    </html>
    """,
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
print(f"本次測試 OTP：{otp_code}")