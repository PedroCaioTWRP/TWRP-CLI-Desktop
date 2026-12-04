from device import adb_manager, fastboot_manager, usb_detector


def discover_devices():
    return {
        "usb": usb_detector.list_usb_devices(),
        "adb": adb_manager.list_devices(),
        "fastboot": fastboot_manager.list_devices()
    }
