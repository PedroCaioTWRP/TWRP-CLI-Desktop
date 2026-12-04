import platform
import subprocess
import shutil


def list_usb_devices():
    try:
        import usb.core
    except ImportError:
        return []

    try:
        devices = list(usb.core.find(find_all=True) or [])
        result = []

        for item in devices:
            try:
                manufacturer = usb.util.get_string(
                    item, item.iManufacturer
                ) if item.iManufacturer else None

                product = usb.util.get_string(
                    item, item.iProduct
                ) if item.iProduct else None

                serial = usb.util.get_string(
                    item, item.iSerialNumber
                ) if item.iSerialNumber else None

                result.append({
                    "vendor_id": f"{item.idVendor:04X}",
                    "product_id": f"{item.idProduct:04X}",
                    "manufacturer": manufacturer,
                    "product": product,
                    "serial": serial,
                    "usb_class": item.bDeviceClass,
                    "usb_subclass": item.bDeviceSubClass,
                    "usb_protocol": item.bDeviceProtocol
                })
            except Exception:
                continue

        return result

    except Exception as error:
        return {"error": str(error)}


def get_adb_devices():
    if not shutil.which("adb"):
        return []

    try:
        output = subprocess.check_output(
            ["adb", "devices", "-l"],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=5
        )

        devices = []

        for line in output.splitlines()[1:]:
            line = line.strip()

            if not line or line.startswith("*"):
                continue

            parts = line.split()
            if len(parts) < 2:
                continue

            devices.append({
                "serial": parts[0],
                "state": parts[1],
                "details": parts[2:]
            })

        return devices

    except Exception as error:
        return {"error": str(error)}


def get_usb_summary():
    return {
        "platform": platform.system(),
        "usb_devices": list_usb_devices(),
        "adb_devices": get_adb_devices()
    }
