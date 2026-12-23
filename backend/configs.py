from dataclasses import dataclass
from pathlib import Path
import json

APP_NAME =
VERSION =

SETTINGS_FILE = Path(__file__).parent.joinpath("settigns.json")
SETTINGS_DATA = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))

FFMPEG = SETTINGS_DATA.get("ffmpeg_path")

PROGRAM_PATH = Path(__file__).parent.parent
DOWNLOADS_FOLDER = Path.home().joinpath("Downloads").resolve()
USER_SET_PATH = SETTINGS_DATA.get("working_dir")

@dataclass(frozen=True)
class
