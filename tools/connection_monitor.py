import time
from device.adb_manager import list_devices


def monitor(interval=3):
    print("Monitor USB/ADB iniciado. CTRL+C para encerrar.")

    previous = None

    try:
        while True:
            current = list_devices()
            current = current or "ADB indisponível"

            if current != previous:
                print("\n[ALTERAÇÃO DETECTADA]")
                print(current)
                previous = current

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nMonitor encerrado.")
