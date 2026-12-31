# Trainer compatibility / 訓練台相容性

## What the Bridge needs

| Connection | Power | sim road |
| --- | --- | --- |
| FE-C over Bluetooth | Service `6e40fec1-b5a3-f393-e0a9-e50e24dcca9e` with notify `6e40fec2-…` | Write `6e40fec3-…`, and the trainer reports simulation mode in its FE-C capabilities (page 54) |
| FTMS (Bluetooth) | Service `0x1826`, Indoor Bike Data `0x2AD2`, and Feature `0x2ACC` is 8 bytes with bit 14 (Power Measurement) of the first four bytes on | Control Point `0x2AD9`, and bit 13 (Indoor Bike Simulation) of the last four bytes of Feature on |
| Cycling Power (Bluetooth) | Service `0x1818`, Measurement `0x2A63` | Not possible: this service takes no resistance commands |
| ANT+ FE-C | A USB ANT+ stick and its Windows driver | The trainer supports simulation mode |

A trainer that offers only its maker's own protocol is not supported today. The
check below shows that case, and it is worth an issue.

## Tested

| Trainer | Connection | Bridge version | Result | Source |
| --- | --- | --- | --- | --- |
| ThinkRider X703 | ANT+ FE-C and FE-C over Bluetooth | 0.9.0 betas | Complete rides with sim road. See [Known limits](guide.md#known-limits) for how slopes feel | Maintainers |

Add your trainer with an issue or a pull request. "Works" means a ride from start
to finish; say so if you tried less.

## The Bluetooth check

`tools/trainer_probe.py` lists what a trainer offers over Bluetooth. It reads
only: it sends no resistance command, changes no setting and uses no internet. To
receive data it subscribes to the trainer's normal data messages for a few
seconds. It cannot check ANT+.

It runs on the Python that comes with the Bridge, so nothing has to be installed.

1. Close the Bridge, Zwift, phone apps and anything else that uses the trainer.
2. Get off the bike, then wake the trainer with a few turns of the pedals by hand.
3. In PowerShell, in this repository's folder:

```powershell
$py = "$env:LOCALAPPDATA\Programs\TDF Fitness Bridge\python\python.exe"
& $py -I -B tools\trainer_probe.py scan
& $py -I -B tools\trainer_probe.py read ADDRESS --output trainer.txt
```

`scan` shows the names and Bluetooth addresses of fitness devices nearby, on your
screen only. **Do not publish the scan list.** Copy the address of your trainer
into the second command.

`read` writes the result without the device's name, address or serial number.
Read `trainer.txt` before you share it.

If a data line is missing, turn the pedals by hand while `read` runs.

## Reading the result

| Result | Meaning |
| --- | --- |
| `FE-C over Bluetooth: yes` | Power should work. sim road also needs page 54, which this check does not ask for |
| `FTMS: yes`, `control point: yes`, power bit 14 `on`, simulation bit 13 `on` | Power and sim road should work |
| `FTMS: yes`, power bit 14 `on`, simulation bit 13 `off` | Power only. The panel shows `SIM NOT SUPPORTED` |
| `FTMS: yes`, power bit 14 `off` | The Bridge does not take power over FTMS from this device, whatever bit 13 says. Another line, such as `Cycling Power: yes`, may still give power |
| A bit is `unknown` | The feature value was refused or has the wrong length. Nothing can be predicted; file it with the result |
| Only `Cycling Power: yes` | Power only |
| None of the three | The trainer uses another protocol, or was not awake. Repeat once, then file it |
| "Should work" but the Bridge fails | The most useful report of all. Add the text from REPORT A PROBLEM |

These are expectations from the published services, not a promise that a ride works.

To find a cause, compare the result with the Bridge's own connection code in the
program folder, `python\Lib\site-packages\tdf_bridge\`: `cps_bleak.py`
(Bluetooth), `ftms_measurements.py` (FTMS data) and `fec_codec.py` (FE-C pages).
