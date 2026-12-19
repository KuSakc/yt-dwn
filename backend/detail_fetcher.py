from yt_dlp import YoutubeDL

from models import Info

getDetails(url):
    with YoutubeDL({"quiet": True, "noplaylist": True}) as ydl:
        data = ydl.extract_info(url, download=False)
        return Info.fromRawData(data)
    }
