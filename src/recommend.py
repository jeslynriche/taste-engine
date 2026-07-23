from collections import Counter
from src.fetch_data import get_top_tracks
from src.genre_data import get_tags_for_artists, get_similar_artists, get_top_track_for_artist

def build_taste_profile(artist_tags):
    """
    Aggregates all tags across your top artists into a single weighted profile.
    More frequent tags = stronger signal of your taste.
    Returns a Counter, e.g. Counter({'pop': 4, 'house': 3, 'dance': 3, ...})
    """
    profile = Counter()
    for tags in artist_tags.values():
        profile.update(tags)
    return profile


def score_candidate(candidate_tags, taste_profile):
    """
    Scores a candidate artist by summing the taste-profile weight
    of every tag they share with your profile.
    """
    return sum(taste_profile.get(tag, 0) for tag in candidate_tags)


def get_recommendations(num_recommendations=10, top_track_limit=10):
    # Step 1: your current top tracks/artists
    top = get_top_tracks(limit=top_track_limit)
    your_artists = set(t["artist"] for t in top)

    # Step 2: build your taste profile from their tags
    artist_tags = get_tags_for_artists(list(your_artists))
    taste_profile = build_taste_profile(artist_tags)

    # Step 3: gather candidate artists via Last.fm's similar-artist data
    candidates = set()
    for artist in your_artists:
        similar = get_similar_artists(artist, limit=10)
        candidates.update(similar)

    # Remove artists you already listen to — we want discovery, not repeats
    candidates -= your_artists

    # Step 4: score each candidate by tag overlap with your taste profile
    candidate_tags = get_tags_for_artists(list(candidates))
    scored = []
    for artist, tags in candidate_tags.items():
        score = score_candidate(tags, taste_profile)
        if score > 0:
            scored.append((artist, score))

    # Step 5: rank and take the top N
    scored.sort(key=lambda x: x[1], reverse=True)
    top_candidates = scored[:num_recommendations]

    # Step 6: get an actual song for each recommended artist
    recommendations = []
    for artist, score in top_candidates:
        track = get_top_track_for_artist(artist)
        if track:
            recommendations.append({
                "artist": artist,
                "track": track,
                "score": score
            })

    return recommendations