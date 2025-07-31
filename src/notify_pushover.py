import os
import http.client
from urllib.parse import urlencode
from dotenv import load_dotenv
from src.utils import safe_print

load_dotenv()

def send_notification(message):
    conn = http.client.HTTPSConnection("api.pushover.net", 443)
    conn.request("POST", "/1/messages.json",
      urlencode({
        "token": os.getenv("PUSHOVER_API_TOKEN"),
        "user": os.getenv("PUSHOVER_USER_KEY"),
        "message": message,
      }), { "Content-type": "application/x-www-form-urlencoded" })
    response = conn.getresponse()
    if response.status != 200:
        safe_print(f"\u274c Pushover failed: {response.status} {response.reason}")
    else:
        safe_print("✅ Pushover sent successfully")

