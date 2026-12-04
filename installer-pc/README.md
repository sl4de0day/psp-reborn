# installer-pc

The psp-reborn PC setup wizard. It prepares a PSP Memory Stick for installing ARK-5 custom firmware, starting from a stock PSP.

> Status: **v0.1, command line.** Tested with unit tests and against a folder that stands in for a Memory Stick. Not yet tested with a real PSP. A graphical version and a single-file Windows `.exe` are planned.

## What it does
1. **Finds the Memory Stick** (a removable drive with a `PSP` folder), or uses `--target`.
2. **Checks for an existing custom firmware** (PRO, ARK-4, Infinity, cIPL, plugins) and stops if it finds one, because installing over it is not tested yet.
3. **Downloads FasterARK** (ARK-5) from the official release and verifies its SHA-256 checksum (see [third_party](../third_party/README.md)).
4. **Backs up** `PSP/SAVEDATA` and `SEPLUGINS` into a zip on your computer (default: `~/psp-reborn-backups`).
5. **Copies FasterARK** onto the Memory Stick, refusing any file that would land outside it.
6. **Verifies** the copied folders and prints the steps to do on the PSP.

Nothing is written to the Memory Stick before you confirm. Sony files are never downloaded.

## Requirements
- Python 3.8 or newer (no extra packages)
- The PSP connected over USB (Settings > USB Connection), or the Memory Stick in a card reader

## Usage
From the repository root:

```sh
python installer-pc/psp_reborn_setup.py --dry-run     # show what would happen, change nothing
python installer-pc/psp_reborn_setup.py               # run the setup
```

| Option | Meaning |
|---|---|
| `--target PATH` | Memory Stick path, for example `E:\` or `/media/user/PSP` (default: detect it) |
| `--variant full\|lite` | `full` (default) includes the DC10 recovery tool |
| `--backup-dir PATH` | Where to save the backup |
| `--no-backup` | Skip the backup |
| `--dry-run` | Change nothing |
| `--yes` | Answer yes to every question |
| `--allow-existing-cfw` | Continue even if an existing custom firmware is found |
| `--list-drives` | List detected Memory Sticks |

## Tests
```sh
python -m unittest discover -s installer-pc/tests -v
```
