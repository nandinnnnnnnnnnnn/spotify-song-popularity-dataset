import os
import pandas as pd

if os.path.exists("data/processed") and not os.path.isdir("data/processed"):
    raise ValueError("data/processed exists as a file, not a folder")

os.makedirs("data/processed", exist_ok=True)

# Load raw data
df = pd.read_csv("data/raw/spotify_tracks.csv")

print("Raw shape:", df.shape)
print("\nMissing values:")
print(df.isna().sum())

df = df.drop_duplicates(subset="track_id")
df["release_year"] = pd.to_numeric(df["release_date"].astype(str).str[:4], errors="coerce")
df["explicit"] = df["explicit"].astype("Int64")
df["duration_min"] = df["duration_ms"] / 60000

df = df.dropna(subset=["track_id", "track_name", "artist", "duration_ms", "release_date"])
df = df.reset_index(drop=True)

# Save cleaned data
output_path = "data/processed/spotify_clean.csv"
df.to_csv(output_path, index=False)

print("\nCleaned shape:", df.shape)
print(df.head())
print(f"\nSaved to {output_path}")