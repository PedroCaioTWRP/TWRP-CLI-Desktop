import platform
import subprocess


def list_processes():
    commands = (
        ["tasklist"] if platform.system() == "Windows"
        else ["ps", "-A", "-o", "pid,comm"]
    )

    try:
        result = subprocess.run(
            commands,
            capture_output=True,
            text=True,
            timeout=15
        )
        return result.stdout or result.stderr or "Nenhum resultado."
    except Exception as error:
        return str(error)
