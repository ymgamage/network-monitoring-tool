import subprocess
import requests
import time

# List of Servers/IPs to monitor
TARGET_SERVERS = [
    {"name": "Google DNS", "host": "8.8.8.8"},
    {"name": "Cloudflare DNS", "host": "1.1.1.1"},
    {"name": "Local Gateway", "host": "192.168.1.1"}
]

# Optional: Add your Telegram Bot credentials here for notifications
TELEGRAM_BOT_TOKEN = ""  # Your Bot Token
TELEGRAM_CHAT_ID = ""    # Your Chat ID

def send_telegram_alert(message):
    if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message}
        try:
            requests.post(url, json=payload)
        except Exception as e:
            print(f"Failed to send alert: {e}")

def ping_server(host):
    # Command for Windows (-n 1) or Linux/Mac (-c 1)
    command = ["ping", "-n", "1", host]
    try:
        output = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return output.returncode == 0
    except Exception:
        return False

def run_monitor():
    print("=== Starting Network Health Monitor ===")
    for server in TARGET_SERVERS:
        status = ping_server(server["host"])
        if status:
            print(f"[ONLINE]  {server['name']} ({server['host']}) is reachable.")
        else:
            alert_msg = f"⚠️ ALERT: {server['name']} ({server['host']}) is DOWN!"
            print(f"[OFFLINE] {alert_msg}")
            send_telegram_alert(alert_msg)

if __name__ == "__main__":
    run_monitor()