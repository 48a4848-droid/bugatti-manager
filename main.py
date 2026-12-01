
import os
import time
import requests

TOKEN = os.getenv("BOT_TOKEN")
API = f"https://botapi.rubika.ir/v3/{TOKEN}"

def call(method, data=None):
    response = requests.post(
        f"{API}/{method}",
        json=data or {},
        timeout=30
    )
    response.raise_for_status()
    result = response.json()

    if result.get("status") != "OK":
        print("API error:", result)
    return result

def send(chat_id, text):
    return call("sendMessage", {
        "chat_id": chat_id,
        "text": text
    })

def handle(update):
    message = update.get("new_message") or {}
    chat_id = update.get("chat_id")
    text = (message.get("text") or "").strip()

    if not chat_id or not text:
        return

    if text in ("/start", "شروع"):
        send(
            chat_id,
            "🇮🇷❤️ BUGATTI MANAGER ❤️🇮🇷\n\n"
            "ربات مدیریت کانال شما آماده آزمایش است.\n\n"
            "/help - راهنمای ربات\n"
            "/id - نمایش شناسه حساب و گفتگو"
        )

    elif text in ("/help", "راهنما"):
        send(
            chat_id,
            "راهنمای BUGATTI MANAGER\n\n"
            "/start - شروع\n"
            "/id - دریافت شناسه‌ها\n"
            "/help - راهنما\n\n"
            "امکانات مدیریتی در نسخه‌های بعدی اضافه می‌شوند."
        )

    elif text == "/id":
        sender_id = message.get("sender_id", "نامشخص")
        send(
            chat_id,
            f"شناسه گفتگو:\n{chat_id}\n\n"
            f"شناسه فرستنده:\n{sender_id}"
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است.")

    offset = None
    print("BUGATTI MANAGER started")

    while True:
        try:
            data = {"limit": 10}
            if offset:
                data["offset_id"] = offset

            result = call("getUpdates", data)
            payload = result.get("data", result)

            for update in payload.get("updates", []):
                try:
                    if update.get("type") == "NewMessage":
                        handle(update)
                except Exception as error:
                    print("Update error:", error)

            offset = payload.get("next_offset_id") or offset

            if not payload.get("updates"):
                time.sleep(3)

        except Exception as error:
            print("Connection error:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
