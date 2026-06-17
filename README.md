# 🎵 Billboard Hot 100 – YouTube Music Playlist Generator

A Python web scraping project that pulls the Billboard Hot 100 chart from any date in history and automatically creates a YouTube Music playlist with the top songs. Just enter a date and let the app do the rest.

## Features

- Scrapes the Billboard Hot 100 chart for any user-specified date
- Extracts all 100 song titles and artists from the chart
- Searches YouTube Music for each track
- Automatically creates a YouTube Music playlist with the found songs
- Handles songs that cannot be found gracefully and skips them

## How to Run

**Requirements:** Python 3.x with the following libraries installed.

```bash
pip install requests beautifulsoup4 ytmusicapi
python Billboard_hot_100.py
```

## Setup

Authenticate with YouTube Music before running:

```bash
ytmusicapi oauth
```

This generates an `oauth.json` file used to authorise playlist creation on your account.

## How to Use

1. Run the script
2. Enter a date when prompted in the format `YYYY-MM-DD`
3. The script scrapes the Billboard Hot 100 for that date
4. A YouTube Music playlist is created in your account named after the date

```
Which year do you want to travel to? Type the date in this format YYYY-MM-DD: 1995-08-12
```

## Project Structure

```
billboard-playlist/
│
├── Billboard_hot_100.py        # All scraping and playlist logic in a single script
└── oauth.json     # Auto-generated YouTube Music authentication file
```

## Example

Entering `1990-07-14` scrapes the Billboard Hot 100 from July 14, 1990 and creates a YouTube Music playlist titled **"1990-07-14 Billboard Hot 100"** in your account.

## About

Built as part of **Dr. Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp**, customised to create YouTube Music playlists instead of Spotify. This project covers web scraping with `BeautifulSoup`, working with REST APIs, and OAuth authentication.
