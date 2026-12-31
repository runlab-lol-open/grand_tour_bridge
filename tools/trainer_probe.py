"""Show what a Bluetooth trainer or power meter offers. Reads only.

    python trainer_probe.py scan
    python trainer_probe.py read ADDRESS [--listen 10] [--output trainer.txt]

It writes no trainer command and uses no internet. "read" subscribes to the
device's normal data messages for a few seconds. Its result leaves out the
device's name, address and serial number; "scan" shows names and addresses on
the screen only. Needs bleak, which the Bridge's own Python already has.
SPDX-License-Identifier: Apache-2.0
"""
from __future__ import annotations

import argparse
import asyncio
import sys
from pathlib import Path


def uuid16(value: int) -> str:
    return f"0000{value:04x}-0000-1000-8000-00805f9b34fb"


FEC, FEC_NOTIFY, FEC_WRITE = (f"6e40fec{n}-b5a3-f393-e0a9-e50e24dcca9e" for n in (1, 2, 3))
CPS, CPS_DATA = uuid16(0x1818), uuid16(0x2A63)
FTMS, FTMS_FEATURE, FTMS_DATA, FTMS_CONTROL = map(uuid16, (0x1826, 0x2ACC, 0x2AD2, 0x2AD9))
FITNESS = {FEC, CPS, FTMS, uuid16(0x1816), uuid16(0x180D)}
# Read as text. The serial number (0x2A25) is left out on purpose.
ABOUT = (("maker", 0x2A29), ("model", 0x2A24), ("firmware", 0x2A26), ("hardware", 0x2A27))
RANGES = (("FTMS resistance range", 0x2AD6), ("FTMS power range", 0x2AD8))
STREAMS = (("FE-C", FEC_NOTIFY), ("FTMS bike data", FTMS_DATA), ("Cycling Power", CPS_DATA))
FEC_SERIAL_PAGE = 0x51  # ANT+ common page 81 carries the serial number.
KEEP = 6  # Different messages kept per stream.


def fec_page(data: bytes) -> int | None:
    """The page number of one ANT message (sync, length, id, channel, page...)."""
    return data[4] & 0x7F if len(data) >= 5 and data[0] == 0xA4 else None


def shareable(stream: str, data: bytes) -> bool:
    return stream != "FE-C" or fec_page(data) not in (None, FEC_SERIAL_PAGE)


def yes(value: bool) -> str:
    return "yes" if value else "no"


def verdict(
    properties: dict[str, list[str]], services: set[str], feature: bytes | None,
) -> list[str]:
    fec = FEC in services and "notify" in properties.get(FEC_NOTIFY, [])
    ftms = FTMS in services and "notify" in properties.get(FTMS_DATA, [])
    cps = CPS in services and "notify" in properties.get(CPS_DATA, [])
    lines = [f"FE-C over Bluetooth: {yes(fec)} "
             f"(write characteristic: {yes(FEC_WRITE in properties)})",
             f"FTMS: {yes(ftms)} (control point: {yes(FTMS_CONTROL in properties)})"]
    if FTMS in services:
        # Two little-endian words: what is measured, then which targets can be set.
        for label, bit, start in (("power bit 14", 14, 0), ("simulation bit 13", 13, 4)):
            state = "unknown"  # Not readable, or not the 8 bytes the standard asks for.
            if feature is not None and len(feature) == 8:
                word = int.from_bytes(feature[start:start + 4], "little")
                state = "on" if word >> bit & 1 else "off"
            lines.append(f"FTMS {label}: {state}")
    lines.append(f"Cycling Power: {yes(cps)}")
    return lines


async def scan(seconds: float) -> int:
    from bleak import BleakScanner

    found = await BleakScanner.discover(timeout=seconds, return_adv=True)
    rows = [(adv.rssi, device.address, adv.local_name or device.name or "(no name)")
            for device, adv in found.values() if FITNESS & {u.lower() for u in adv.service_uuids}]
    for rssi, address, name in sorted(rows, reverse=True):
        print(f"{address}  {rssi} dBm  {name}")
    print(f"{len(rows)} fitness device(s). Do not publish this list.")
    return 0 if rows else 1


async def inspect(address: str, seconds: float) -> list[str]:
    from bleak import BleakClient

    async with BleakClient(address, timeout=30.0) as client:
        properties: dict[str, list[str]] = {}
        table = []
        for service in client.services:
            table.append(f"service {service.uuid.lower()}")
            for item in service.characteristics:
                properties[item.uuid.lower()] = list(item.properties)
                table.append(f"  {item.uuid.lower()}  {', '.join(item.properties)}")
        services = {service.uuid.lower() for service in client.services}

        async def read(uuid: str) -> bytes | None:
            if "read" not in properties.get(uuid, []):
                return None
            try:
                return bytes(await asyncio.wait_for(client.read_gatt_char(uuid), 5.0))
            except Exception as error:  # One refused value must not hide the rest.
                table.append(f"read of {uuid} failed: {type(error).__name__}")
                return None

        about = []
        for label, number in ABOUT:
            if (raw := await read(uuid16(number))) is not None:
                text = raw.decode("utf-8", "replace").strip("\0 ")
                about.append(f"{label}: {''.join(c for c in text if c.isprintable())[:60]}")
        feature = await read(FTMS_FEATURE)
        values = [f"FTMS feature: {feature.hex(' ')}"] if feature is not None else []
        for label, number in RANGES:
            if (raw := await read(uuid16(number))) is not None:
                values.append(f"{label}: {raw.hex(' ')}")

        seen: dict[str, list[str]] = {}
        started = []
        for stream, uuid in STREAMS:
            if "notify" not in properties.get(uuid, []):
                continue
            kept = seen.setdefault(stream, [])

            def received(_sender: object, data: bytearray, stream=stream, kept=kept) -> None:
                text = bytes(data).hex(" ")
                if shareable(stream, bytes(data)) and text not in kept and len(kept) < KEEP:
                    kept.append(text)

            try:
                await client.start_notify(uuid, received)
                started.append(uuid)
            except Exception as error:
                kept.append(f"could not subscribe: {type(error).__name__}")
        if started:
            await asyncio.sleep(seconds)
        for uuid in started:
            try:
                await client.stop_notify(uuid)
            except Exception:
                pass  # Closing the connection ends it too.

    data = [f"{stream}: {row}" for stream, kept in seen.items()
            for row in kept or ["no data received"]]
    return ["GrandTourBridge trainer check, format 1", "", "[device]", *about, "", "[summary]",
            *verdict(properties, services, feature), "", "[values]", *values, "", "[data]", *data,
            "", "[services]", *table]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Show what a trainer offers. Reads only.")
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("scan", help="list fitness devices nearby (screen only)")
    find.add_argument("--seconds", type=float, default=10.0)
    look = commands.add_parser("read", help="connect to one device and describe it")
    look.add_argument("address")
    look.add_argument("--listen", type=float, default=10.0, help="seconds to receive data")
    look.add_argument("--output", type=Path, help="also write the result to this new file")
    args = parser.parse_args(argv)
    if args.command == "read" and args.output and args.output.exists():
        parser.error(f"{args.output} already exists")
    # A device name may hold a character this console cannot show.
    sys.stdout.reconfigure(errors="replace")
    try:
        if args.command == "scan":
            return asyncio.run(scan(args.seconds))
        text = "\n".join(asyncio.run(inspect(args.address, args.listen))) + "\n"
    except ImportError:
        print("bleak is missing. Use the Python in the Bridge's program folder.", file=sys.stderr)
        return 2
    except Exception as error:
        # The message can hold the address, so only its kind is shown.
        print(f"The check failed: {type(error).__name__}. Is Bluetooth on, the device awake, "
              "and every other app that uses it closed?", file=sys.stderr)
        return 1
    print(text)
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
