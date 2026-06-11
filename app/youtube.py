import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")


def get_uploads_playlist(channel_id):
    url = (
        "https://www.googleapis.com/youtube/v3/channels"
        "?part=contentDetails"
        f"&id={channel_id}"
        f"&key={API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    return data["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]


def get_videos_from_playlist(playlist_id, max_results=10):
    url = (
        "https://www.googleapis.com/youtube/v3/playlistItems"
        "?part=snippet"
        f"&playlistId={playlist_id}"
        f"&maxResults={max_results}"
        f"&key={API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    videos = []

    for item in data.get("items", []):
        videos.append({
            "video_id": item["snippet"]["resourceId"]["videoId"],
            "title": item["snippet"]["title"],
            "published_at": item["snippet"]["publishedAt"]
        })

    return videos


def get_video_stats(video_ids):
    ids = ",".join(video_ids)

    url = (
        "https://www.googleapis.com/youtube/v3/videos"
        "?part=statistics"
        f"&id={ids}"
        f"&key={API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    stats = {}

    for item in data.get("items", []):
        stats[item["id"]] = {
            "views": int(item["statistics"].get("viewCount", 0)),
            "likes": int(item["statistics"].get("likeCount", 0)),
            "comments": int(item["statistics"].get("commentCount", 0))
        }

    return stats


def get_channel_stats(channel_id):
    url = (
        "https://www.googleapis.com/youtube/v3/channels"
        "?part=statistics,snippet"
        f"&id={channel_id}"
        f"&key={API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    channel = data["items"][0]

    return {
        "channel_id": channel["id"],
        "channel_name": channel["snippet"]["title"],
        "subscribers": int(channel["statistics"]["subscriberCount"]),
        "views": int(channel["statistics"]["viewCount"]),
        "videos": int(channel["statistics"]["videoCount"])
    }