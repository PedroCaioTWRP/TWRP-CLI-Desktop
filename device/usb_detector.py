def list_usb_devices():
    try:
        import usb.core
    except ImportError:
        return None

    try:
        devices = list(usb.core.find(find_all=True) or [])
        result = []

        for item in devices:
            result.append({
                "vendor_id": f"{item.idVendor:04X}",
                "product_id": f"{item.idProduct:04X}"
            })

        return result
    except Exception as error:
        return str(error)
