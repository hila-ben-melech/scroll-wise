import os

import httpx
from dotenv import load_dotenv

load_dotenv()                              # reads .env into environment variables
API_KEY = os.getenv("YOUTUBE_API_KEY")     # gets the value, or None if it's missing

API_URL = "https://www.googleapis.com/youtube/v3"


def get_uploads_playlist(handle):
    response = httpx.get(
        f"{API_URL}/channels",
        params={
            "part": "contentDetails",
            "forHandle": handle,
            "key": API_KEY,
        },
    )
    
    response.raise_for_status()
    data = response.json()

    items = data.get("items", [])
    if not items:
        raise ValueError(f"YouTube channel not found: {handle}")
    
    return items[0]["contentDetails"]["relatedPlaylists"]["uploads"]


def get_latest_videos(playlist_id, max_results=5):
    response = httpx.get(
        f"{API_URL}/playlistItems",
        params={
            "part": "snippet",
            "playlistId": playlist_id,
            "maxResults": max_results,
            "key": API_KEY,
        },
    )
    response.raise_for_status()
    data = response.json()

    videos = []
    for item in data.get("items", []):
        snippet = item["snippet"]
        video_id = snippet["resourceId"]["videoId"]
        videos.append(
            {
                "id": video_id,
                "title": snippet["title"],
                "url": f"https://www.youtube.com/shorts/{video_id}",
            }
        )
    return videos


if __name__ == "__main__":
    uploads_id = get_uploads_playlist("@kurzgesagt")
    shorts_id = "UUSH" + uploads_id[2:]
    for video in get_latest_videos(shorts_id):
        print(video["title"])
        print(video["url"])
        print()