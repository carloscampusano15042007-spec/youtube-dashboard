from app.youtube import API_KEY
import requests

handle = "@michuf"

url = (
    "https://www.googleapis.com/youtube/v3/search"
    "?part=snippet"
    "&type=channel"
    f"&q={handle}"
    f"&key={API_KEY}"
)

data = requests.get(url).json()

for item in data.get("items", []):
    print("CHANNEL ID:", item["snippet"]["channelId"])
    print("TITLE:", item["snippet"]["title"])
    print("-" * 50)