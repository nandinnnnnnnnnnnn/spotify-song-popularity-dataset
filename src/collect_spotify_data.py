import os
import time
import pandas as pd
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=env_path)

client_id = os.getenv("SPOTIFY_CLIENT_ID")
client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")

if not client_id or not client_secret:
    raise ValueError("Missing SPOTIFY_CLIENT_ID or SPOTIFY_CLIENT_SECRET in .env file")

sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=client_id,
        client_secret=client_secret
    )
)

queries = [
    "year:2024",
    "year:2023",
    "year:2022",
    "genre:pop",
    "genre:rock",
    "genre:jazz",
    "genre:hip-hop"
]

tracks = []
seen = set()

for query in queries:
    print(f"Collecting: {query}")

    for offset in range(0, 200, 20):
        try:
            results = sp.search(q=query, type="track", offset=offset)
            items = results.get("tracks", {}).get("items", [])

            if not items:
                break

            for item in items:
                track_id = item.get("id")

                if not track_id or track_id in seen:
                    continue

                seen.add(track_id)

                tracks.append({
                    "track_id": track_id,
                    "track_name": item.get("name"),
                    "artist": ", ".join(a["name"] for a in item.get("artists", [])),
                    "album": item.get("album", {}).get("name"),
                    "release_date": item.get("album", {}).get("release_date"),
                    "duration_ms": item.get("duration_ms"),
                    "popularity": item.get("popularity"),
                    "explicit": item.get("explicit"),
                    "query_used": query
                })

            time.sleep(0.2)

        except Exception as e:
            print(f"Error for query={query}, offset={offset}: {e}")
            break

df = pd.DataFrame(tracks)

os.makedirs("data/raw", exist_ok=True)
df.to_csv("data/raw/spotify_tracks.csv", index=False)

print("Dataset saved to data/raw/spotify_tracks.csv")
print("Rows:", len(df))
print("Columns:", len(df.columns))