import requests
import time
import random

URL = "http://127.0.0.1:8000/logs/"

levels = ["INFO", "WARNING", "ERROR"]

while True:
    log = {
        "level": random.choice(levels),
        "message": "Random log message",
        "service": "auth",
        "timestamp": int(time.time())
    }

    try:
        requests.post(URL, json=log)
        print("Sent:", log)
    except:
        print("API not running")

    time.sleep(1)