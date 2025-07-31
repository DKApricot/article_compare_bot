import os
import requests
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Calculate dates
end_date = datetime.utcnow().date()
start_date = end_date - timedelta(days=3)

# Format dates for API
start = start_date.strftime("%Y-%m-%d")
end = end_date.strftime("%Y-%m-%d")

headers = {
    "Authorization": f"Bearer {api_key}"
}

url = f"https://api.openai.com/v1/dashboard/billing/usage?start_date={start}&end_date={end}"
response = requests.get(url, headers=headers)
data = response.json()

# Cost is in cents (USD)
cost = data.get("total_usage", 0) / 100

print(f"OpenAI usage from {start} to {end}: ${cost:.2f}")
