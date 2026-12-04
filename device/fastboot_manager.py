import shutil
import subprocess


def list_devices():
    if not shutil.which("fastboot"):
        return None

    try:
        result = subprocess.run(
            ["fastboot", "devices"],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout.strip() or "No Fastboot devices found."
    except Exception:
        return "Fastboot detection failed."
