import requests
from  bs4 import BeautifulSoup
from ytmusicapi import YTMusic

date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD:")

url = f"https://appbrewery.github.io/bakeboard-hot-100/{date}/"
response = requests.get(url)
response.raise_for_status()  # will show error if still 403

soup = BeautifulSoup(response.text, "html.parser")
best_music = soup.find_all("h3", class_="chart-entry__title")
rank_spans = soup.find_all("span", class_="chart-entry__rank-number")

with open("music_playlist.txt", "w", encoding="utf-8") as kamo:
    for rank_tag, title_tag in zip(rank_spans, best_music):
        rank = rank_tag.get_text(strip=True)
        list_music = title_tag.get_text(strip=True)
        kamo.write(f"{rank}. {list_music}\n")

yt = YTMusic("browser.json")
playlist_name = f"{date} Billboard 100"

playlist_id = yt.create_playlist(
    title= playlist_name,
    description=f"Billboard Hot 100 for {date}",
    privacy_status = "PRIVATE"
)

songs = []
with open("music_playlist.txt", "r", encoding="utf-8") as kamo:
    for line in kamo:
        title = line.strip()

        if ". " in title:
            title = title.split(". ", 1)[1]
        if title:
            songs.append(title)
print(f"Loaded {len(songs)} songs")
video_ids = []
failed = []

for title in songs:
    try:
        results = yt.search(title, filter="songs", limit=1)

        if results:
            video_id = results[0]["videoId"]
            video_ids.append(video_id)
            print(f"✓ {title}")
        else:
            failed.append(title)
            print(f"✗ Not found: {title}")
    except Exception as e:
        failed.append(title)
        print(f"✗ Error: {title} -> {e}")
        continue

if video_ids:
    yt.add_playlist_items(playlist_id, video_ids)

print(f"\nDone! Added {len(video_ids)}/{len(songs)} songs")
print(f"Skipped {len(failed)} songs")
print(f"Link: https://music.youtube.com/playlist?list={playlist_id}")


