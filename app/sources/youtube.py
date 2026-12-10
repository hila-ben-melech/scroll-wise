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


if __name__ == "__main__":
    print(get_uploads_playlist("@kurzgesagt"))
