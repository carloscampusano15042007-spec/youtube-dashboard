import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")

url = (
    "https://www.googleapis.com/youtube/v3/channels"
    "?part=statistics"
    "&id=UC_x5XG1OV2P6uZZ5FSM9Ttw"
    f"&key={API_KEY}"
)

response = requests.get(url)

print(response.status_code)
print(response.json())