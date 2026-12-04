from pathlib import Path
import subprocess


def capture_screen(serial, destination=None):
    folder = Path("screenshots")
    folder.mkdir(exist_ok=True)

    if destination is None:
        from datetime import datetime
        name = datetime.now().strftime("screen-%Y%m%d-%H%M%S.png")
        destination = folder / name

    destination = Path(destination).expanduser()

    try:
        result = subprocess.run(
            ["adb", "-s", serial, "exec-out", "screencap", "-p"],
            capture_output=True,
            timeout=30
        )

        if result.returncode != 0 or not result.stdout:
            return False, "Não foi possível capturar a tela."

        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(result.stdout)
        return True, str(destination)

    except Exception as error:
        return False, str(error)
