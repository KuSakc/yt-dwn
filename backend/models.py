from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Info:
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
            views=d.get("view_count") or 0,     # can be None
            thumbnail=d.get("thumbnail", ""),
            uploader=d.get("uploader") or "",
