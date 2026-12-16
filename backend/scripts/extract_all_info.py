from pathlib import Path
import json
import yt_dlp

download_path = str(Path.home() / "Desktop")
vid = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
    info = ydl.extract_info(vid, download=False)
    info = ydl.sanitize_info(info)

# See every key at the top level
print(list(info.key()))

# Full dump, readable
print(json.dumps(info, indent=2, ensure_ascii=False))

# # Or save it to a file so you can scroll through it
# with open(f"{download_path}/info.json", "w", encoding="utf-8") as f:
#     json.dump(info, f, indent=2, ensure_ascii=False)
