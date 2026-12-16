from pathlib import Path
import yt_dlp

download_path = str(Path.home() / "Desktop")
vid = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"


def progress_hook(d):
    if d["status"] == "downloading":
        print(f"\r{d.get('_percent_str', '').strip()} at {d.get('_speed_str', '').strip()}", end="")
    elif d["status"] == "finished":
        print(f"\nDownloaded: {d['filename']}")


ydl_opts = {
    "format": "bestvideo[height<=1080]+bestaudio/best",  # -f
    "paths": {"home": download_path},                    # -P (output folder)
    "outtmpl": "%(title)s [%(id)s].%(ext)s",             # -o (filename template)
    "merge_output_format": "mp4",                        # --merge-output-format
    "noplaylist": True,                                  # --no-playlist
    "progress_hooks": [progress_hook],                   # callbacks
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([vid])
