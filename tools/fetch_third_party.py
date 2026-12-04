#!/usr/bin/env python3
"""Download pinned third-party components and verify their SHA-256 checksums.

Components are listed in third_party/components.json. Files are saved to
third_party/downloads/ (ignored by git). A file that is already present
with the correct checksum is not downloaded again.

Usage:
    python tools/fetch_third_party.py              # default components
    python tools/fetch_third_party.py --all        # every component
    python tools/fetch_third_party.py aemu         # specific components by id
    python tools/fetch_third_party.py --list       # show components
    python tools/fetch_third_party.py --verify     # only check existing files

Only the Python standard library is used.
"""

import argparse
import hashlib
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "third_party" / "components.json"
DOWNLOADS = ROOT / "third_party" / "downloads"
CHUNK = 1024 * 256


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(CHUNK), b""):
            digest.update(block)
    return digest.hexdigest()


def load_components():
    with open(MANIFEST, encoding="utf-8") as handle:
        data = json.load(handle)
    return data["components"]


def download(component, dest):
    tmp = dest.with_suffix(dest.suffix + ".part")
    request = urllib.request.Request(component["url"], headers={"User-Agent": "psp-reborn-fetch"})
    with urllib.request.urlopen(request, timeout=60) as response, open(tmp, "wb") as out:
        total = int(response.headers.get("Content-Length") or component.get("size") or 0)
        done = 0
        show_progress = sys.stdout.isatty() and total
        for block in iter(lambda: response.read(CHUNK), b""):
            out.write(block)
            done += len(block)
            if show_progress:
                print(f"\r  {done * 100 // total:3d}% of {total // 1024} KiB", end="", flush=True)
    if show_progress:
        print()
    return tmp


def fetch(component, verify_only):
    dest = DOWNLOADS / component["file"]
    label = f"{component['id']} ({component['version']})"

    if dest.exists():
        if sha256_of(dest) == component["sha256"]:
            print(f"[ok]      {label}: {dest.name} already present and verified")
            return True
        print(f"[warn]    {label}: {dest.name} has the wrong checksum")
        if verify_only:
            return False
        dest.unlink()
    elif verify_only:
        print(f"[missing] {label}: {dest.name}")
        return False

    print(f"[get]     {label}: {component['url']}")
    tmp = download(component, dest)
    actual = sha256_of(tmp)
    if actual != component["sha256"]:
        tmp.unlink()
        print(f"[fail]    {label}: checksum mismatch")
        print(f"          expected {component['sha256']}")
        print(f"          got      {actual}")
        return False
    os.replace(tmp, dest)
    print(f"[ok]      {label}: saved to {dest.relative_to(ROOT)}")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("ids", nargs="*", help="component ids to fetch")
    parser.add_argument("--all", action="store_true", help="fetch every component")
    parser.add_argument("--list", action="store_true", help="list components and exit")
    parser.add_argument("--verify", action="store_true", help="only verify files that are already downloaded")
    args = parser.parse_args()

    components = load_components()
    by_id = {c["id"]: c for c in components}

    if args.list:
        for c in components:
            mark = "default" if c.get("default") else ""
            print(f"{c['id']:<16} {c['version']:<12} {c['size'] // 1024:>7} KiB  {mark}")
            print(f"{'':<16} {c['purpose']}")
        return 0

    if args.ids:
        unknown = [i for i in args.ids if i not in by_id]
        if unknown:
            print(f"Unknown component id(s): {', '.join(unknown)}. Use --list.", file=sys.stderr)
            return 2
        selected = [by_id[i] for i in args.ids]
    elif args.all:
        selected = components
    else:
        selected = [c for c in components if c.get("default")]

    DOWNLOADS.mkdir(parents=True, exist_ok=True)
    results = [fetch(c, args.verify) for c in selected]
    failed = results.count(False)
    print(f"\n{len(results) - failed} of {len(results)} component(s) ready in {DOWNLOADS.relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
