import argparse
import platform
import sys

from core.config import load_config
from core.terminal import Terminal
from desktop.platform_info import get_platform_info
from device import adb_manager, fastboot_manager, usb_detector
from device.discovery import discover_devices
from device.device_info import get_details
from tools.file_center import list_files, pull_file
from tools.screen_center import capture_screen
from tools.process_center import list_processes
from tools.connection_monitor import monitor
from diagnostics.reports import save_report

VERSION = "1.1.0"
CONFIG = load_config()


def header(title):
    print("\n" + "=" * 58)
    print(" TWRP CLI DESKTOP :: " + title)
    print("=" * 58)


def system_info():
    header("SYSTEM CENTER")

    for key, value in get_platform_info().items():
        print(f"{key.upper():18}: {value}")


def usb_scan():
    header("USB DEVICE CENTER")
    devices = usb_detector.list_usb_devices()

    if devices is None:
        print("PyUSB não está instalado.")
        return

    if isinstance(devices, str):
        print(devices)
        return

    if not devices:
        print("Nenhum dispositivo USB encontrado.")
        return

    for number, item in enumerate(devices, 1):
        print(f"\nDispositivo {number}")
        print("VID:", item["vendor_id"])
        print("PID:", item["product_id"])


def adb_scan():
    header("ANDROID DEVICE CENTER")
    output = adb_manager.list_devices()

    if output is None:
        print("ADB não encontrado no PATH.")
        return

    print(output)

    for line in output.splitlines()[1:]:
        parts = line.split()

        if len(parts) >= 2 and parts[1] == "device":
            print("\nINFORMAÇÕES DO APARELHO")
            for key, value in get_details(parts[0]).items():
                print(f"{key:22}: {value}")


def fastboot_scan():
    header("FASTBOOT CENTER")
    output = fastboot_manager.list_devices()
    print(output if output is not None else "Fastboot não encontrado.")


def device_center():
    header("DEVICE DISCOVERY")
    result = discover_devices()

    print("\nUSB:")
    print(result["usb"])

    print("\nADB:")
    print(result["adb"])

    print("\nFASTBOOT:")
    print(result["fastboot"])


def get_adb_serial():
    output = adb_manager.list_devices()

    if not output:
        print("ADB não está disponível.")
        return None

    devices = []

    for line in output.splitlines()[1:]:
        parts = line.split()
        if len(parts) >= 2 and parts[1] == "device":
            devices.append(parts[0])

    if not devices:
        print("Nenhum aparelho autorizado encontrado.")
        return None

    if len(devices) == 1:
        return devices[0]

    print("\nAparelhos disponíveis:")
    for index, serial in enumerate(devices, 1):
        print(f"[{index}] {serial}")

    try:
        selected = int(input("Escolha: ")) - 1
        return devices[selected]
    except (ValueError, IndexError):
        print("Seleção inválida.")
        return None


def file_center():
    header("FILE CENTER")
    serial = get_adb_serial()

    if not serial:
        return

    remote = input("Pasta Android [/sdcard/Download]: ").strip()
    remote = remote or "/sdcard/Download"

    print(list_files(serial, remote))

    choice = input("\nDeseja copiar um arquivo para o PC? (s/N): ")
    if choice.lower() == "s":
        remote_file = input("Caminho do arquivo no Android: ").strip()
        local_file = input("Destino no computador: ").strip()

        success, message = pull_file(serial, remote_file, local_file)
        print(message)
        print("Transferência concluída." if success else "Transferência falhou.")


def screen_center():
    header("SCREEN CENTER")
    serial = get_adb_serial()

    if not serial:
        return

    success, result = capture_screen(serial)
    print("Captura salva:" if success else "Erro:", result)


def process_center():
    header("PROCESS CENTER")
    print(list_processes())


def full_diagnostic():
    header("FULL DIAGNOSTICS")

    data = {
        "project": "TWRP CLI Desktop",
        "version": VERSION,
        "platform": get_platform_info(),
        "devices": discover_devices()
    }

    path = save_report(data, "json")
    print("Relatório JSON salvo em:", path)


def show_menu():
    while True:
        Terminal.banner(VERSION)

        print(" [1] System Center")
        print(" [2] USB Device Center")
        print(" [3] Android Device Center")
        print(" [4] Fastboot Center")
        print(" [5] Device Discovery")
        print(" [6] File Center")
        print(" [7] Screen Center")
        print(" [8] Process Center")
        print(" [9] Connection Monitor")
        print(" [10] Full Diagnostics")
        print(" [0] Exit")
        print("=" * 58)

        choice = input("TWRP-DESKTOP > ").strip()

        actions = {
            "1": system_info,
            "2": usb_scan,
            "3": adb_scan,
            "4": fastboot_scan,
            "5": device_center,
            "6": file_center,
            "7": screen_center,
            "8": process_center,
            "9": monitor,
            "10": full_diagnostic
        }

        if choice == "0":
            print("TWRP CLI Desktop encerrado.")
            break

        action = actions.get(choice)

        if action:
            try:
                action()
            except Exception as error:
                print("Erro:", error)
        else:
            print("Comando inválido.")

        if choice != "0":
            input("\nPressione ENTER para continuar...")


def main():
    parser = argparse.ArgumentParser(
        prog="twrp-desktop",
        description="TWRP CLI Desktop - Android Diagnostic Platform"
    )

    parser.add_argument(
        "command",
        nargs="?",
        choices=["devices", "usb", "adb", "fastboot", "system",
                 "diagnostics", "version"],
    )

    args = parser.parse_args()

    commands = {
        "devices": device_center,
        "usb": usb_scan,
        "adb": adb_scan,
        "fastboot": fastboot_scan,
        "system": system_info,
        "diagnostics": full_diagnostic
    }

    if args.command == "version":
        print("TWRP CLI Desktop", VERSION)
    elif args.command:
        commands[args.command]()
    else:
        show_menu()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPrograma encerrado.")
