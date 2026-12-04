import platform
import sys


def get_platform_info():
    return {
        "system": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor() or "Unknown",
        "python": sys.version.split()[0],
        "architecture": platform.architecture()[0]
    }
