"""
Project 3: Bluetooth Device Finder Using Python
Scans nearby Bluetooth Low Energy (BLE) devices using the `bleak` library
and displays device name, MAC/UUID address, and signal strength (RSSI).
"""

import asyncio


async def scan_bluetooth_devices(timeout: float = 8.0):
    try:
        from bleak import BleakScanner
    except ImportError:
        print("The 'bleak' library is required. Install it with: pip install bleak")
        return []

    print(f"Scanning for nearby Bluetooth devices for {timeout} seconds...")
    devices = await BleakScanner.discover(timeout=timeout, return_adv=True)

    found = []
    for address, (device, adv_data) in devices.items():
        name = device.name or adv_data.local_name or "Unknown Device"
        rssi = adv_data.rssi
        found.append({"name": name, "address": address, "rssi": rssi})

    found.sort(key=lambda d: (d["rssi"] if d["rssi"] is not None else -999), reverse=True)
    return found


def display_devices(devices: list):
    if not devices:
        print("No Bluetooth devices found. Ensure Bluetooth is turned ON.")
        return
    print(f"\nFound {len(devices)} nearby Bluetooth device(s):")
    print(f"{'#':<4} {'Device Name':<30} {'Address':<22} {'RSSI (dBm)'}")
    print("-" * 70)
    for i, d in enumerate(devices, 1):
        print(f"{i:<4} {d['name'][:28]:<30} {d['address']:<22} {d['rssi']}")


if __name__ == "__main__":
    results = asyncio.run(scan_bluetooth_devices(timeout=8.0))
    display_devices(results)
