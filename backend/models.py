from dataclasses import dataclass
from backend.configs import SETTINGS_DATA, SETTINGS_FILE, FFMPEG, DOWNLOADS_FOLDER


@dataclass(slots=True, frozen=True)
class Info:
    languages: list[str]
    heights: list[str] = ["1080"]
    title: str = ""
    duration: str = "0:00"
    views: str = "0"
    thumbnail: str = ""
    uploader: str = "Unknown"

    @classmethod
    def fromRawData(cls, d: dict):
        return cls(
            title=d.get("title", ""),
            duration=d.get("duration_string", "0:00"),
            views=d.get("view_count") or 0,
            thumbnail=d.get("thumbnail", ""),
            uploader=d.get("uploader") or "",
            heights = sorted({str(f["height"]) for f in d["formats"] if f.get("height") and f.get("vcodec") != "none"}),
            languages = sorted({f["language"] for f in d["formats"] if f.get("language") and f.get("vcodec") == "none"})

@dataclass(slots=True, frozen=True)
class options:
    height: str = "1080"
    lang: str
    playlist: bool
    fragments: int = 8
    format: str
    output_format: str # "mp4" for video and mp4a for audio
    thumbnail: bool
    path: str = DOWNLOADS_FOLDER
    template: str

    @classmethod
    def provideDict(cls):
        options_dict: dict
        options_dict["ffmpeg_location"] = FFMPEG
        options_dict["merge_output_format"] = output_format
        options_dict["writethumbnail"] = thumbnail
        options_dict["noplaylist"] = not playlist
        options_dict["concurrent_fragment_downloads"] = fragments
        options_dict["outtmpl"] = "%(title)s [%(height)sp].%(ext)s"


        # options_dict[] =

        if vid_aud:
            options_dict["format"] = f"bv*[height<={height}]+ba[language^={lang}]/bv*[height<={height}]+ba/b"
            options_dict["postprocessors"] =[
                {"key": "FFmpegThumbnailsConvertor", "format": "jpg"},
                {"key": "EmbedThumbnail"},]
        else:
            options_dict["format"] = "ba/b"
            options_dict["postprocessors"]: [
                    {"key": "FFmpegExtractAudio", "preferredcodec": "m4a"},
                    {"key": "FFmpegMetadata"},
                    {"key": "EmbedThumbnail"},
                ]
        return options_dict
