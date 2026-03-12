# Spotify Song Popularity Dataset

## Overview
This project curates an original dataset using the Spotify API to explore what song characteristics are associated with popularity.

## Motivating Question
What audio features seem most related to song popularity on Spotify?

## Data Source
- Spotify Web API

## Dataset
This dataset includes songs collected from Spotify along with metadata and audio features.

Example variables:
- track_name
- artist_name
- album_name
- popularity
- danceability
- energy
- valence
- tempo
- speechiness
- acousticness
- instrumentalness
- duration_ms

The final dataset will contain at least 200 observations and 5+ variables.

## Repo Structure
- `data/` contains raw and processed data
- `src/` contains Python scripts for data collection and cleaning
- `notebooks/` contains exploration notebooks

## Reproducibility
1. Create a Spotify developer app and get your API credentials.
2. Store credentials in a `.env` file.
3. Install required packages:
   ```bash
   pip install -r requirements.txt