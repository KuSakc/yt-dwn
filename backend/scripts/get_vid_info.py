import yt_dlp

url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

with yt_dlp.YoutubeDL({"quiet": True, "noplaylist": True}) as ydl:
    info = ydl.extract_info(url, download=False)

print(info["title"])
print(info["duration_string"])
print(info["view_count"])
print(info["thumbnail"])
print(info["uploader"])

# available video resolutions
heights = sorted({f["height"] for f in info["formats"]
                  if f.get("height") and f.get("vcodec") != "none"})
print(heights)  # e.g. [144, 240, 360, 720, 1080]

languages = sorted({f["language"] for f in info["formats"] if f.get("language") and f.get("vcodec") == "none"})
print(languages)
