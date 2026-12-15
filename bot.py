import os
import time
import requests
from datetime import datetime, timedelta

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
API_URL = "https://rest.ft.42.space/api/v1/markets"

def to_vn_time(utc_str):
    if not utc_str:
        return "N/A"
    try:
        clean = utc_str[:19].replace("T", " ")
        dt = datetime.strptime(clean, "%Y-%m-%d %H:%M:%S")
        vn = dt + timedelta(hours=7)
        return vn.strftime("%Y-%m-%d %H:%M:%S")
    except:
        return utc_str

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": False
    }
    try:
        r = requests.post(url, json=payload, timeout=10)
        print("Telegram status:", r.status_code)
    except Exception as e:
        print("Telegram error:", e)

def fetch_markets():
    try:
        r = requests.get(API_URL, params={
            "order": "created_at",
            "ascending": "false",
            "limit": 3
        }, timeout=15)
        data = r.json()
        return data.get("data", data.get("markets", []))
    except Exception as e:
        print("API error:", e)
        return []

def format_msg(m):
    address = m.get("address", "")
    question = m.get("question", "No title")
    status = m.get("status", "").upper()
    created = to_vn_time(m.get("createdAt", ""))
    start = to_vn_time(m.get("startDate", ""))
    volume = m.get("volume", 0)
    cats = ", ".join(m.get("categories", [])) or "N/A"
    market_link = f"https://42.space/market/{address}"

    return (
        f"🆕 <b>Market mới trên 42</b>\n\n"
        f"<b>{question}</b>\n\n"
        f"Status: <code>{status}</code>\n"
        f"Created: <code>{created}</code> (VN)\n"
        f"Live lúc: <code>{start}</code> (VN)\n"
        f"Volume: <code>{volume:.1f}</code>\n"
        f"Category: <code>{cats}</code>\n\n"
        f'<a href="{market_link}">🔗 Mở market</a>\n'
        f"<code>{address}</code>"
    )

def main():
    print("TEST MODE: Sending latest markets with link...")
    markets = fetch_markets()

    if not markets:
        print("No markets found")
        return

    for m in markets[:3]:
cd ~/42-bot && cat > bot.py << 'EOF'
import os
import time
import requests
from datetime import datetime, timedelta

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
API_URL = "https://rest.ft.42.space/api/v1/markets"

def to_vn_time(utc_str):
    if not utc_str:
        return "N/A"
    try:
        clean = utc_str[:19].replace("T", " ")
        dt = datetime.strptime(clean, "%Y-%m-%d %H:%M:%S")
        vn = dt + timedelta(hours=7)
        return vn.strftime("%Y-%m-%d %H:%M:%S")
    except:
        return utc_str

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": False
    }
    try:
        r = requests.post(url, json=payload, timeout=10)
        print("Telegram status:", r.status_code)
    except Exception as e:
        print("Telegram error:", e)

def fetch_markets():
    try:
        r = requests.get(API_URL, params={
            "order": "created_at",
            "ascending": "false",
            "limit": 3
        }, timeout=15)
        data = r.json()
        return data.get("data", data.get("markets", []))
    except Exception as e:
        print("API error:", e)
        return []

def format_msg(m):
    address = m.get("address", "")
    question = m.get("question", "No title")
    status = m.get("status", "").upper()
    created = to_vn_time(m.get("createdAt", ""))
    start = to_vn_time(m.get("startDate", ""))
    volume = m.get("volume", 0)
    cats = ", ".join(m.get("categories", [])) or "N/A"
    market_link = f"https://42.space/market/{address}"

    return (
        f"🆕 <b>Market mới trên 42</b>\n\n"
        f"<b>{question}</b>\n\n"
        f"Status: <code>{status}</code>\n"
        f"Created: <code>{created}</code> (VN)\n"
        f"Live lúc: <code>{start}</code> (VN)\n"
        f"Volume: <code>{volume:.1f}</code>\n"
        f"Category: <code>{cats}</code>\n\n"
        f'<a href="{market_link}">🔗 Mở market</a>\n'
        f"<code>{address}</code>"
    )

def main():
    print("TEST MODE: Sending latest markets with link...")
    markets = fetch_markets()

    if not markets:
        print("No markets found")
        return

    for m in markets[:3]:
        print("Sending:", m.get("question")[:60])
        send_telegram(format_msg(m))
        time.sleep(1)

    print("Test finished. Check Telegram.")
    
    while True:
        time.sleep(3600)

if __name__ == "__main__":
    main()
