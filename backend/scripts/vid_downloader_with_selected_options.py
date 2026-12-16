from pathlib import Path
import yt_dlp


url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
fullPlaylist = False
output_format = "mp4"
height = 1080
fragents = 16
working_path = {"home": str(Path.home() / "Desktop"), "temp": str(Path.home() / "Desktop")}

opts = {
    "ffmpeg_location": "C://Program Files//Ffmpeg//bin",
    "format": f"bv*[height<={height}][ext=mp4]+ba[ext=m4a]/b[height<={height}][ext=mp4]",
    "merge_output_format": output_format,
    "paths": working_path,
    "outtmpl": "%(title)s [%(height)sp].%(ext)s",
    "writethumbnail": True,
    "postprocessors": [
        {"key": "FFmpegThumbnailsConvertor", "format": "jpg"},
        {"key": "EmbedThumbnail"},
    ],
    "noplaylist": fullPlaylist,
    "concurrent_fragment_downloads": fragents,
}

with yt_dlp.YoutubeDL(opts) as ydl:
    ydl.download([url])
