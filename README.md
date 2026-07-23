# Taste Engine

A real-time song recommendation system built on the Spotify Web API and Last.fm, using tag-based similarity to surface new artists based on your actual listening history.

Since Spotify restricted their developer access, removing fields like track/artist popularity and genre, this project sources genre/style signal from **Last.fm's community tagging data**, while still using the user's real Spotify listening history (top tracks, recently played) as the input. This is a practical example of adapting to third-party API changes to provide a solution in a project.

## How it works

1. **Authenticate** with Spotify via OAuth to access the user's top tracks
2. **Tag lookup** — fetch community tags per artist from Last.fm (`artist.getTopTags`)
3. **Build a taste profile** — aggregate and weight tags across the user's top artists
4. **Discover candidates** — pull similar artists per top artist via Last.fm (`artist.getSimilar`)
5. **Score candidates** — weighted tag-overlap scoring against the taste profile
6. **Recommend songs** — fetch each top-scoring artist's most popular track
7. **Display** — results shown in a Flask web app

## Tech stack

- Python
- Flask
- Spotipy (Spotify Web API wrapper)
- Last.fm API (`requests`)
- OAuth 2.0

## Setup

1. Clone this repo
2. Create a virtual environment and install dependencies:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
3. Get credentials:
   - [Spotify Developer Dashboard](https://developer.spotify.com/dashboard) — Client ID & Secret
   - [Last.fm API account](https://www.last.fm/api/account/create) — API key
4. Create a `.env` file:
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
LASTFM_API_KEY=your_lastfm_api_key
5. Run the app:
python app.py
6. Visit `http://127.0.0.1:5000`

## Future improvements

- Cache Last.fm responses to reduce load time on repeat visits
- Swap simple tag-overlap scoring for cosine similarity or TF-IDF weighting
- Add a hybrid mode blending discovery with the user's saved library