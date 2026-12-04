#!/usr/bin/env python3
"""psp-reborn PC setup wizard.

Prepares a PSP Memory Stick for installing ARK-5 custom firmware:

  1. finds the Memory Stick (or uses --target),
  2. checks it for leftovers of an older custom firmware,
  3. downloads FasterARK from upstream and verifies its SHA-256 checksum,
  4. backs up saves and plugins from the Memory Stick to the computer,
  5. copies FasterARK onto the Memory Stick,
  6. verifies the result and prints the steps to do on the PSP.

Nothing is written to the Memory Stick without confirmation (or --yes).
Use --dry-run to see what would happen without changing anything.

Only the Python standard library is used.
"""

import argparse
import datetime
import os
import platform
import shutil
import string
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import fetch_third_party as fetch  # noqa: E402

VERSION = "0.1.0"
SUPPORTED_FIRMWARE = ("6.60", "6.61")
VARIANTS = {"full": "fasterark-full", "lite": "fasterark-lite"}
DEFAULT_BACKUP_DIR = Path.home() / "psp-reborn-backups"
SPACE_MARGIN = 5 * 1024 * 1024  # keep 5 MiB free on top of the package size

# Folders that FasterARK creates. Used to verify the copy.
EXPECTED_PATHS = {
    "full": [
        "PSP/GAME/FasterARK/EBOOT.PBP",
        "PSP/GAME/CustomIPL",
        "PSP/GAME/DC10",
        "PSP/SAVEDATA/ARK_01234",
    ],
    "lite": [
        "PSP/GAME/FasterARK/EBOOT.PBP",
        "PSP/GAME/CustomIPL",
        "PSP/SAVEDATA/ARK_01234",
    ],
}

# Folders on the Memory Stick that point to an existing custom firmware.
# (relative path, what it most likely means)
CFW_MARKERS = [
    ("PSP/GAME/PROUPDATE", "PRO CFW installer (PROUPDATE)"),
    ("PSP/GAME/FastRecovery", "PRO CFW launcher (Fast Recovery)"),
    ("PSP/GAME/ARK_Loader", "ARK-4 loader"),
    ("PSP/GAME/Infinity", "Infinity (permanent CFW for 6.61)"),
    ("PSP/GAME/cIPL_Flasher", "cIPL flasher (permanent CFW)"),
    ("SEPLUGINS", "plugins from an existing custom firmware"),
]

# Folders that are backed up before anything is written.
BACKUP_PATHS = ["PSP/SAVEDATA", "SEPLUGINS"]


class SetupError(Exception):
    """A problem that stops the setup with a clear message."""


# ---------------------------------------------------------------------------
# Paths on FAT32 Memory Sticks may use any letter case, especially on Linux.
# ---------------------------------------------------------------------------

def find_ci(base, relative):
    """Return the existing path for `relative` under `base`, ignoring case, or None.

    The returned path uses the names as they are stored on disk, also on
    case-insensitive file systems (Windows, macOS).
    """
    current = Path(base)
    for part in Path(relative).parts:
        if not current.is_dir():
            return None
        children = {child.name: child for child in current.iterdir()}
        match = children.get(part)
        if match is None:
            lowered = part.lower()
            match = next((c for name, c in children.items() if name.lower() == lowered), None)
        if match is None:
            return None
        current = match
    return current


# ---------------------------------------------------------------------------
# Finding the Memory Stick
# ---------------------------------------------------------------------------

def _windows_drives():
    import ctypes

    kernel32 = ctypes.windll.kernel32
    drive_removable = 2
    bitmask = kernel32.GetLogicalDrives()
    drives = []
    for index, letter in enumerate(string.ascii_uppercase):
        if not bitmask & (1 << index):
            continue
        root = f"{letter}:\\"
        if kernel32.GetDriveTypeW(ctypes.c_wchar_p(root)) == drive_removable:
            drives.append(Path(root))
    return drives


def _posix_mounts():
    candidates = []
    user = os.environ.get("USER", "")
    for base in (Path("/Volumes"), Path("/media") / user, Path("/run/media") / user, Path("/media")):
        if base.is_dir():
            try:
                candidates.extend(p for p in base.iterdir() if p.is_dir())
            except PermissionError:
                continue
    # Keep order, drop duplicates.
    seen = set()
    unique = []
    for path in candidates:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def filesystem_name(path):
    """Return the filesystem name (for example FAT32) on Windows, or None elsewhere."""
    if platform.system() != "Windows":
        return None
    import ctypes

    fs_name = ctypes.create_unicode_buffer(32)
    ok = ctypes.windll.kernel32.GetVolumeInformationW(
        ctypes.c_wchar_p(str(Path(path).anchor)), None, 0, None, None, None, fs_name, len(fs_name)
    )
    return fs_name.value if ok else None


def find_memory_sticks():
    """Return mounted removable drives that look like a PSP Memory Stick."""
    if platform.system() == "Windows":
        drives = _windows_drives()
    else:
        drives = _posix_mounts()
    sticks = []
    for drive in drives:
        try:
            if find_ci(drive, "PSP") is not None:
                sticks.append(drive)
        except OSError:
            continue
    return sticks


# ---------------------------------------------------------------------------
# Inspecting the Memory Stick
# ---------------------------------------------------------------------------

def detect_existing_cfw(target):
    """Return (path, meaning) pairs for signs of an existing custom firmware."""
    findings = []
    for relative, meaning in CFW_MARKERS:
        found = find_ci(target, relative)
        if found is not None:
            findings.append((relative, meaning))

    # ARK_01234 is created by ARK-4 and by FasterARK. Without a FasterARK
    # folder next to it, it most likely belongs to ARK-4.
    ark_save = find_ci(target, "PSP/SAVEDATA/ARK_01234")
    fasterark = find_ci(target, "PSP/GAME/FasterARK")
    if ark_save is not None and fasterark is None:
        findings.append(("PSP/SAVEDATA/ARK_01234", "ARK-4 or ARK-5 files"))
    return findings


def previous_fasterark_copy(target):
    return find_ci(target, "PSP/GAME/FasterARK") is not None


def unpacked_size(zip_path):
    with zipfile.ZipFile(zip_path) as archive:
        return sum(info.file_size for info in archive.infolist())


# ---------------------------------------------------------------------------
# Download
# ---------------------------------------------------------------------------

def component_by_id(component_id):
    for component in fetch.load_components():
        if component["id"] == component_id:
            return component
    raise SetupError(f"Component {component_id!r} is missing from third_party/components.json.")


def get_component_file(component, downloads_dir, log=print):
    """Return the verified local file for `component`, downloading it if needed."""
    downloads_dir = Path(downloads_dir)
    downloads_dir.mkdir(parents=True, exist_ok=True)
    dest = downloads_dir / component["file"]

    if dest.exists():
        if fetch.sha256_of(dest) == component["sha256"]:
            log(f"  Using verified download: {dest}")
            return dest
        log(f"  {dest.name} has the wrong checksum, downloading it again.")
        dest.unlink()

    log(f"  Downloading {component['name']} {component['version']} from {component['url']}")
    tmp = fetch.download(component, dest)
    if fetch.sha256_of(tmp) != component["sha256"]:
        tmp.unlink()
        raise SetupError(
            f"The downloaded {component['file']} does not match the expected checksum. "
            "Nothing was written to the Memory Stick. Try again later, or report it as an issue."
        )
    os.replace(tmp, dest)
    log(f"  Download verified: {dest}")
    return dest


# ---------------------------------------------------------------------------
# Backup
# ---------------------------------------------------------------------------

def backup(target, backup_dir, now=None, log=print):
    """Zip the folders in BACKUP_PATHS into backup_dir. Return the zip path, or None."""
    sources = [(rel, find_ci(target, rel)) for rel in BACKUP_PATHS]
    sources = [(rel, path) for rel, path in sources if path is not None]
    if not sources:
        log("  Nothing to back up (no saves or plugins found).")
        return None

    now = now or datetime.datetime.now()
    backup_dir = Path(backup_dir)
    backup_dir.mkdir(parents=True, exist_ok=True)
    zip_path = backup_dir / f"psp-backup-{now:%Y%m%d-%H%M%S}.zip"

    count = 0
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for relative, source in sources:
            for file in sorted(p for p in source.rglob("*") if p.is_file()):
                archive.write(file, Path(relative) / file.relative_to(source))
                count += 1
    log(f"  Backed up {count} file(s) to {zip_path}")
    return zip_path


# ---------------------------------------------------------------------------
# Copying FasterARK
# ---------------------------------------------------------------------------

def safe_members(archive, target):
    """Yield (member, destination) pairs, refusing any path that escapes `target`."""
    root = Path(target).resolve()
    for member in archive.infolist():
        name = member.filename.replace("\\", "/")
        if not name or name.endswith("/"):
            continue
        destination = (root / name).resolve()
        if destination != root and root not in destination.parents:
            raise SetupError(f"Unsafe path in archive: {member.filename!r}. Nothing was copied.")
        yield member, destination


def extract(zip_path, target, dry_run=False, log=print):
    """Copy the archive onto the Memory Stick. Return the number of files."""
    with zipfile.ZipFile(zip_path) as archive:
        members = list(safe_members(archive, target))
        if dry_run:
            folders = sorted({str(Path(m.filename).parent).replace("\\", "/") for m, _ in members})
            log(f"  Would copy {len(members)} file(s) into:")
            for folder in folders:
                if folder.count("/") <= 2:
                    log(f"    {folder}/")
            return len(members)
        for member, destination in members:
            destination.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(member) as source, open(destination, "wb") as out:
                shutil.copyfileobj(source, out)
    log(f"  Copied {len(members)} file(s).")
    return len(members)


def verify(target, variant):
    """Return the expected paths that are missing on the Memory Stick."""
    return [rel for rel in EXPECTED_PATHS[variant] if find_ci(target, rel) is None]


# ---------------------------------------------------------------------------
# User interaction
# ---------------------------------------------------------------------------

def ask(question, assume_yes):
    if assume_yes:
        print(f"{question} [y/N] y (--yes)")
        return True
    try:
        answer = input(f"{question} [y/N] ").strip().lower()
    except EOFError:
        return False
    return answer in ("y", "yes")


def choose_target(args):
    if args.target:
        target = Path(args.target)
        if not target.is_dir():
            raise SetupError(f"{target} does not exist or is not a folder.")
        return target

    sticks = find_memory_sticks()
    if not sticks:
        raise SetupError(
            "No PSP Memory Stick found. Connect the PSP over USB (Settings > USB Connection), "
            "or use a card reader, then run this again. You can also pass the path with --target."
        )
    if len(sticks) == 1:
        print(f"  Found a PSP Memory Stick at {sticks[0]}")
        return sticks[0]
    if args.yes:
        raise SetupError(
            "More than one PSP Memory Stick found: "
            + ", ".join(str(s) for s in sticks)
            + ". Choose one with --target."
        )
    print("  More than one PSP Memory Stick found:")
    for number, stick in enumerate(sticks, 1):
        print(f"    {number}. {stick}")
    choice = input("  Which one? ").strip()
    if not choice.isdigit() or not 1 <= int(choice) <= len(sticks):
        raise SetupError("No valid choice made.")
    return sticks[int(choice) - 1]


NEXT_STEPS = """
Next steps on the PSP (full guide: docs/INSTALL.md)
  1. Exit USB mode on the PSP.
  2. Go to Game > Memory Stick and start FasterARK. Let it finish.
  3. Start CustomIPL and install it. This makes ARK-5 load on every boot.
  4. Turn the PSP fully off and on again, then check
     Settings > System Settings > System Information.
  5. In the ARK settings entry (Extras or Game section), enable WPA2 Support.
"""


def run(args, downloads_dir=None, component=None):
    variant = args.variant
    print(f"psp-reborn setup {VERSION}\n")

    print("[1/6] Memory Stick")
    target = choose_target(args)
    fs = filesystem_name(target)
    if fs and fs.upper() not in ("FAT32", "FAT", "EXFAT"):
        print(f"  Warning: the drive is formatted as {fs}. The PSP needs FAT32. Format it on the PSP itself.")
    if find_ci(target, "PSP") is None:
        print("  Warning: no PSP folder found. Is this really a PSP Memory Stick?")

    print("\n[2/6] Firmware and existing custom firmware")
    if not ask(
        f"  Is your PSP on official firmware {' or '.join(SUPPORTED_FIRMWARE)}? "
        "(Settings > System Settings > System Information)",
        args.yes,
    ):
        raise SetupError(
            "FasterARK needs official firmware 6.60 or 6.61. Update the PSP with the official "
            "6.61 update first, then run this again."
        )

    findings = detect_existing_cfw(target)
    if findings:
        print("  Found signs of an existing custom firmware:")
        for relative, meaning in findings:
            print(f"    - {relative}: {meaning}")
        if not args.allow_existing_cfw:
            raise SetupError(
                "This Memory Stick has files from an existing custom firmware. Installing ARK-5 on top "
                "of it is not tested yet. Return the PSP to stock first (see docs/ROADMAP.md), or run "
                "again with --allow-existing-cfw if you know what you are doing."
            )
        print("  Continuing because --allow-existing-cfw was given.")
    else:
        print("  No existing custom firmware files found.")
    if previous_fasterark_copy(target):
        print("  A previous FasterARK copy was found. Its files will be replaced.")

    print("\n[3/6] Download")
    component = component or component_by_id(VARIANTS[variant])
    zip_path = get_component_file(component, downloads_dir or fetch.DOWNLOADS)

    needed = unpacked_size(zip_path) + SPACE_MARGIN
    free = shutil.disk_usage(target).free
    print(f"  Needs {needed // (1024 * 1024)} MiB, {free // (1024 * 1024)} MiB free.")
    if free < needed:
        raise SetupError("Not enough free space on the Memory Stick.")

    print("\n[4/6] Backup")
    if args.no_backup:
        print("  Skipped (--no-backup).")
    elif args.dry_run:
        print(f"  Would back up {', '.join(BACKUP_PATHS)} to {args.backup_dir}")
    else:
        backup(target, args.backup_dir)

    print("\n[5/6] Copy FasterARK to the Memory Stick")
    if not args.dry_run and not ask(f"  Copy {component['file']} onto {target}?", args.yes):
        raise SetupError("Cancelled. Nothing was copied.")
    extract(zip_path, target, dry_run=args.dry_run)

    print("\n[6/6] Verify")
    if args.dry_run:
        print("  Skipped (dry run).")
        print("\nDry run finished. Nothing was changed.")
        return 0
    missing = verify(target, variant)
    if missing:
        raise SetupError("These files are missing after the copy: " + ", ".join(missing))
    print("  All expected files are on the Memory Stick.")
    print(NEXT_STEPS)
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="psp_reborn_setup",
        description="Prepare a PSP Memory Stick for installing ARK-5 custom firmware.",
    )
    parser.add_argument("--target", help="path of the Memory Stick (default: detect it)")
    parser.add_argument(
        "--variant", choices=sorted(VARIANTS), default="full",
        help="FasterARK variant: full includes the DC10 recovery tool (default: full)",
    )
    parser.add_argument("--backup-dir", type=Path, default=DEFAULT_BACKUP_DIR,
                        help=f"where to store the backup (default: {DEFAULT_BACKUP_DIR})")
    parser.add_argument("--no-backup", action="store_true", help="skip the backup")
    parser.add_argument("--dry-run", action="store_true", help="show what would happen, change nothing")
    parser.add_argument("--yes", action="store_true", help="answer yes to every question")
    parser.add_argument("--allow-existing-cfw", action="store_true",
                        help="continue even if files of an existing custom firmware are found")
    parser.add_argument("--list-drives", action="store_true", help="list detected Memory Sticks and exit")
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.list_drives:
        sticks = find_memory_sticks()
        for stick in sticks:
            print(stick)
        if not sticks:
            print("No PSP Memory Stick found.")
        return 0
    try:
        return run(args)
    except SetupError as error:
        sys.stdout.flush()
        print(f"\nStopped: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        sys.stdout.flush()
        print("\nCancelled.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
