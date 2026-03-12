import os
import spotipy
import pandas as pd
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

client_id = os.getenv("SPOTIPY_CLIENT_ID")
client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")

auth_manager = SpotifyClientCredentials(
    client_id=client_id,
    client_secret=client_secret
)

sp = spotipy.Spotify(auth_manager=auth_manager)

results = sp.search(q="year:2023", type="track", limit=10)

tracks = []

for track in results["tracks"]["items"]:
    tracks.append({
        "track_name": track.get("name"),
        "artist": track.get("artists", [{}])[0].get("name"),
        "album": track.get("album", {}).get("name"),
        "track_id": track.get("id"),
        "duration_ms": track.get("duration_ms"),
        "popularity": track.get("popularity")
    })

df = pd.DataFrame(tracks)

df.to_csv("data/raw/spotify_tracks.csv", index=False)

print("Saved dataset with", len(df), "tracks")
print(df.head())