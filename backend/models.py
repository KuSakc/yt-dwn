from dataclasses import dataclass

from backend.configs import SETTINGS_DATA, SETTINGS_FILE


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

def set_working_dir(path):
    path = Path(path).resolve()
    if not path.is_dir():
        raise ValueError(f"Not a folder: {path}")
    data = SETTINGS_DATA
    data["working_dir"] = str(path)
    SETTINGS_FILE.write_text(json.dumps(data, indent=4), encoding="utf-8")
