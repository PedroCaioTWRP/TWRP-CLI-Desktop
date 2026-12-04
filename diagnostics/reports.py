from datetime import datetime
from pathlib import Path
import json


def save_report(content, extension="txt"):
    folder = Path("reports")
    folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = folder / f"twrp-desktop-{timestamp}.{extension}"

    if extension == "json":
        path.write_text(
            json.dumps(content, indent=4, ensure_ascii=False, default=str),
            encoding="utf-8"
        )
    else:
        path.write_text(str(content), encoding="utf-8")

    return path
