from os import chdir
import yt_dlp as yt
# from yt_dlp.YoutubeDL import _Params


chdir("C:/Users/KasualKoder/Desktop")
# parameters: _Params = {"quiet": True, "skip_download": True, "noplaylist": True}
url = "https://www.youtube.com/watch?v=HqBbLC34p5E"
# def fetch_info(url: str) -> dict:
#     opts = {"quiet": True, "skip_download": True, "noplaylist": True}
#     with yt.YoutubeDL({"quiet": True, "skip_download": True, "noplaylist": True}) as ydl:
#         print(ydl.extract_info(url, download=False))

# with  yt.YoutubeDL({"quiet": True, "skip_download": True, "noplaylist": True}) as ydl:
#     print(ydl.extract_info(url, download=False))

ydl = yt.YoutubeDL(params={"quiet": True, "skip_download": True, "noplaylist": True})  # pyright: ignore[arg-type]
print(ydl.extract_info(url, download=False))
