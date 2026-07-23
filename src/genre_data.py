import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

LASTFM_API_KEY = os.getenv("LASTFM_API_KEY")
BASE_URL = "http://ws.audioscrobbler.com/2.0/"

def get_artist_tags(artist_name, limit=5):
    """
    Fetches top community tags for an artist from Last.fm.
    Returns a list of lowercase tag strings, e.g. ['pop', 'dance pop', 'edm'].
    """
    params = {
        "method": "artist.getTopTags",
        "artist": artist_name,
        "api_key": LASTFM_API_KEY,
        "format": "json"
    }
    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        return []

    data = response.json()
    tags = data.get("toptags", {}).get("tag", [])
    return [t["name"].lower() for t in tags[:limit]]


def get_tags_for_artists(artist_names):
    """
    Takes a list of artist names, returns a dict mapping artist_name -> tags.
    Includes a small delay between calls to respect Last.fm's rate limits.
    """
    tag_map = {}
    for name in set(artist_names):
        tag_map[name] = get_artist_tags(name)
        time.sleep(0.25)  # Last.fm asks for max ~5 requests/second; this keeps us well under
    return tag_map