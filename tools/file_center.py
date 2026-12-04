from pathlib import Path
from device.adb_manager import execute


def list_files(serial, remote_path="/sdcard/Download"):
    return execute([
        "adb", "-s", serial, "shell", "ls", "-lah", remote_path
    ])


def pull_file(serial, remote_path, local_path):
    destination = Path(local_path).expanduser()
    destination.parent.mkdir(parents=True, exist_ok=True)

    import subprocess

    try:
        result = subprocess.run(
            ["adb", "-s", serial, "pull", remote_path, str(destination)],
            capture_output=True,
            text=True,
            timeout=120
        )
        return result.returncode == 0, result.stdout or result.stderr
    except Exception as error:
        return False, str(error)
