from src.auth import get_spotify_client

def get_top_tracks(limit=20, time_range="medium_term"):
    """
    time_range options: 'short_term' (~4 weeks), 'medium_term' (~6 months), 'long_term' (years)
    """
    sp = get_spotify_client()
    results = sp.current_user_top_tracks(limit=limit, time_range=time_range)
    tracks = []
    for item in results["items"]:
        tracks.append({
            "id": item["id"],
            "name": item["name"],
            "artist": item["artists"][0]["name"],
            "artist_id": item["artists"][0]["id"]
        })
    return tracks

def get_recently_played(limit=20):
    sp = get_spotify_client()
    results = sp.current_user_recently_played(limit=limit)
    tracks = []
    for item in results["items"]:
        track = item["track"]
        tracks.append({
            "id": track["id"],
            "name": track["name"],
            "artist": track["artists"][0]["name"],
            "artist_id": track["artists"][0]["id"],
            "played_at": item["played_at"]
        })
    return tracks

def get_artist_genres(artist_ids):
    sp = get_spotify_client()
    genre_map = {}
    unique_ids = list(set(artist_ids))
    for artist_id in unique_ids:
        artist = sp.artist(artist_id)
        genre_map[artist_id] = artist.get("genres", [])
    return genre_map