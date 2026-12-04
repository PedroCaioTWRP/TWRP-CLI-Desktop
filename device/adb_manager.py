import shutil
import subprocess


def execute(args, timeout=10):
    try:
        result = subprocess.run(
            args,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return result.stdout.strip()
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return ""
    except Exception:
        return ""


def list_devices():
    if not shutil.which("adb"):
        return None

    output = execute(["adb", "devices", "-l"])
    return output or "No ADB response."


def get_device_info(serial):
    properties = {
        "Manufacturer": "ro.product.manufacturer",
        "Brand": "ro.product.brand",
        "Model": "ro.product.model",
        "Device": "ro.product.device",
        "Android": "ro.build.version.release"
    }

    result = {}

    for label, prop in properties.items():
        result[label] = execute([
            "adb", "-s", serial, "shell", "getprop", prop
        ]) or "Unavailable"

    return result
