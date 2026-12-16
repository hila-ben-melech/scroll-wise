import os

import httpx
from dotenv import load_dotenv
from app.sources.common import clean_title

load_dotenv()                              # reads .env into environment variables
API_KEY = os.getenv("YOUTUBE_API_KEY")     # gets the value, or None if it's missing

API_URL = "https://www.googleapis.com/youtube/v3"

CHANNELS = [
    "@kurzgesagt",
    "@scishow",
    "@minutephysics",
    "@ScienceShorts",
    "@thedigitalgenome",
    "@algo.monster",
    "@offbyonehq",
    "@GeoGlobeTales",
]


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
                "title": clean_title(snippet["title"]),
                "url": f"https://www.youtube.com/shorts/{video_id}",
            }
        )
    return videos


def get_shorts(handle, max_results=3):
    if not API_KEY:
        raise RuntimeError("YOUTUBE_API_KEY is missing. Add it to the .env file.")
    
    uploads_id = get_uploads_playlist(handle)
    shorts_id = "UUSH" + uploads_id[2:]
    return get_latest_videos(shorts_id, max_results)


if __name__ == "__main__":
    for channel in CHANNELS:
        print(f"=== {channel} ===")
        for video in get_shorts(channel):
            print(video["title"])
            print(video["url"])
            print()