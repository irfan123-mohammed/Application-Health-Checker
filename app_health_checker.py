#!/usr/bin/env python3
import requests
import datetime

URL = "https://example.com"  # Replace with your application URL
LOG_FILE = "/var/log/app_health.log"

def log_message(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {message}\n")
    print(message)

def check_app_health():
    try:
        response = requests.get(URL, timeout=5)
        if response.status_code == 200:
            log_message(f"✅ Application is UP ({response.status_code})")
        else:
            log_message(f"⚠️ Application returned error code: {response.status_code}")
    except requests.exceptions.RequestException as e:
        log_message(f"❌ Application DOWN - Error: {e}")

if __name__ == "__main__":
    check_app_health()
