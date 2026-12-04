from device.adb_manager import execute


PROPERTIES = {
    "Fabricante": "ro.product.manufacturer",
    "Marca": "ro.product.brand",
    "Modelo": "ro.product.model",
    "Dispositivo": "ro.product.device",
    "Android": "ro.build.version.release",
    "Versão de segurança": "ro.build.version.security_patch",
    "Build": "ro.build.display.id",
    "Arquitetura": "ro.product.cpu.abi"
}


def get_details(serial):
    details = {}

    for label, prop in PROPERTIES.items():
        details[label] = execute([
            "adb", "-s", serial, "shell", "getprop", prop
        ]) or "Indisponível"

    return details
