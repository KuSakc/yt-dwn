from yt_dlp import YoutubeDL
from pathlib import Path

from models import Info

getDetails(url):
    with YoutubeDL({"quiet": True, "noplaylist": True}) as ydl:
        data = ydl.extract_info(url, download=False)
        return Info.fromRawData(data)
    }
