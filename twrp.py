import os
import sys
import platform
import subprocess
import shutil

VERSION = "1.0.0"


def run(command, timeout=10):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return result.stdout.strip()
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return ""
    except Exception:
        return ""


def header():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 48)
    print("             TWRP CLI DESKTOP")
    print("                  VERSION", VERSION)
    print("=" * 48)
    print(" System:", platform.system())
    print(" Architecture:", platform.machine())
    print("=" * 48)


def system_info():
    print("\n=== SYSTEM INFORMATION ===")
    print("OS:", platform.platform())
    print("Python:", sys.version.split()[0])
    print("Architecture:", platform.architecture()[0])
    print("Processor:", platform.processor() or "Unknown")


def usb_scan():
    print("\n=== USB DEVICE SCANNER ===")

    try:
        import usb.core
        devices = list(usb.core.find(find_all=True) or [])

        if not devices:
            print("No USB devices detected.")
            return

        for device in devices:
            print(
                f"VID: {device.idVendor:04X} | "
                f"PID: {device.idProduct:04X}"
            )
    except ImportError:
        print("PyUSB is not installed.")
        print("Install with: python -m pip install pyusb")
    except Exception as error:
        print("USB scan error:", error)


def adb_scan():
    print("\n=== ADB DEVICES ===")

    if not shutil.which("adb"):
        print("ADB not found. Install Android Platform Tools.")
        return

    output = run(["adb", "devices", "-l"])

    if not output:
        print("No ADB response.")
        return

    print(output)

    for line in output.splitlines()[1:]:
        parts = line.split()

        if len(parts) >= 2 and parts[1] == "device":
            serial = parts[0]
            print("\n=== ANDROID DEVICE ===")

            properties = {
                "Manufacturer": "ro.product.manufacturer",
                "Brand": "ro.product.brand",
                "Model": "ro.product.model",
                "Device": "ro.product.device",
                "Android": "ro.build.version.release"
            }

            for label, prop in properties.items():
                value = run([
                    "adb", "-s", serial,
                    "shell", "getprop", prop
                ])
                print(f"{label}: {value or 'Unavailable'}")


def fastboot_scan():
    print("\n=== FASTBOOT DEVICES ===")

    if not shutil.which("fastboot"):
        print("Fastboot not found.")
        return

    output = run(["fastboot", "devices"])
    print(output or "No Fastboot device detected.")


def menu():
    while True:
        header()
        print(" [1] System information")
        print(" [2] USB device scanner")
        print(" [3] ADB device recognition")
        print(" [4] Fastboot device recognition")
        print(" [5] Full diagnostic")
        print(" [0] Exit")
        print("=" * 48)

        choice = input("twrp@desktop > ").strip()

        if choice == "1":
            system_info()
        elif choice == "2":
            usb_scan()
        elif choice == "3":
            adb_scan()
        elif choice == "4":
            fastboot_scan()
        elif choice == "5":
            system_info()
            usb_scan()
            adb_scan()
            fastboot_scan()
        elif choice == "0":
            print("TWRP CLI Desktop closed.")
            break
        else:
            print("Invalid option.")

        input("\nPress ENTER to continue...")


if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\nExiting...")
