# Spotify Track Dataset from Genre and Year Searches

## Overview
This project curates an original dataset of Spotify tracks using the **Spotify Web API**. The dataset was created by collecting tracks returned from multiple Spotify search queries, including both **year-based searches** (e.g., `year:2024`) and **genre-based searches** (e.g., `genre:pop`, `genre:rock`, `genre:hip-hop`).

The goal of the project is to demonstrate how APIs can be used to gather and curate a dataset for data analysis.

---

## Motivating Question
How do characteristics of Spotify tracks—such as duration, explicitness, and release year—vary across different search categories (genre searches vs. year searches)?

---

## Data Source

**Spotify Web API**  
<https://developer.spotify.com/documentation/web-api/>

Data was collected using the Spotify `search` endpoint via the Python library **Spotipy**.

---

## Dataset Description
The dataset contains **500+ Spotify tracks** collected from multiple search queries.

Each row represents a single track returned by the Spotify API.

### Variables

| Variable | Description |
|--------|-------------|
| `track_id` | Unique Spotify identifier for the track |
| `track_name` | Name of the track |
| `artist` | Artist name(s) |
| `album` | Album the track belongs to |
| `release_date` | Original release date of the track |
| `duration_ms` | Track duration in milliseconds |
| `explicit` | Whether the track is marked explicit (1 = yes, 0 = no) |
| `search_query` | The search query used to retrieve the track |
| `release_year` | Year extracted from the release date |
| `duration_min` | Track duration converted to minutes |

### Dataset Size

- **Observations:** 535 tracks  
- **Variables:** 9 features  


---

## Data Collection
Tracks were collected using the Spotify API search endpoint. Multiple queries were used to increase dataset diversity, including:

- `year:2024`
- `year:2023`
- `year:2022`
- `genre:pop`
- `genre:rock`
- `genre:jazz`
- `genre:hip-hop`

For each query, multiple pages of results were retrieved using API offsets to gather several hundred tracks.

Duplicate tracks were removed using the `track_id`.

---

## Data Cleaning and Transformations
The following steps were performed to produce the cleaned dataset:

- Removed duplicate tracks using `track_id`
- Extracted `release_year` from the `release_date`
- Converted track duration from milliseconds to minutes (`duration_min`)
- Converted the `explicit` variable to a numeric indicator (0/1)
- Removed rows with missing core metadata


---

## Reproducibility

### 1. Create a Spotify Developer App
Create an app at the Spotify Developer Dashboard to obtain:

- `SPOTIFY_CLIENT_ID`
- `SPOTIFY_CLIENT_SECRET`

Store them in a `.env` file:
