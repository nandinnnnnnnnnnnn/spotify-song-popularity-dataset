import os
import time
import pandas as pd
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

if not CLIENT_ID or not CLIENT_SECRET:
    raise ValueError("Missing SPOTIFY_CLIENT_ID or SPOTIFY_CLIENT_SECRET in .env file")

sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET
    )
)
os.makedirs("data/raw", exist_ok=True)

queries = [
    "year:2024",
    "year:2023",
    "year:2022",
    "genre:pop",
    "genre:rock",
    "genre:hip-hop",
    "genre:jazz",
    "genre:indie",
    "genre:electronic",
    "genre:r-n-b"
]

tracks = []
seen_ids = set()

for query in queries:
    print(f"Collecting tracks for query: {query}")

    # offset lets you grab more than 50 results per query
    for offset in range(0, 1000, 50):   # 0, 50, 100, ..., 950
        try:
            results = sp.search(q=query, type="track", limit=50, offset=offset)
            items = results["tracks"]["items"]

            if not items:
                break

            for item in items:
                track_id = item["id"]

                # Skip duplicates
                if track_id in seen_ids:
                    continue
                seen_ids.add(track_id)

                artist_names = ", ".join([artist["name"] for artist in item["artists"]])

                tracks.append({
                    "track_id": track_id,
                    "track_name": item["name"],
                    "artist": artist_names,
                    "album": item["album"]["name"],
                    "release_date": item["album"]["release_date"],
                    "duration_ms": item["duration_ms"],
                    "popularity": item["popularity"],
                    "explicit": item["explicit"],
                    "query_used": query
                })

            print(f"  Collected so far: {len(tracks)} tracks")

            time.sleep(0.2)

        except Exception as e:
            print(f"Error on query '{query}' with offset {offset}: {e}")
            break

# Convert to DataFrame
df = pd.DataFrame(tracks)

# Save raw data
output_path = "data/raw/spotify_tracks.csv"
df.to_csv(output_path, index=False)

print("\nDone.")
print(f"Saved dataset to: {output_path}")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")