# third_party

Existing community solutions that psp-reborn uses. Their authors are credited in [CREDITS.md](../CREDITS.md).

## Policy: download from upstream, never commit
psp-reborn **does not store third-party files in this repository.** Instead:

1. Every component is pinned in [`components.json`](components.json): exact release, download URL, file size and **SHA-256 checksum**.
2. [`tools/fetch_third_party.py`](../tools/fetch_third_party.py) downloads the files from the official upstream release into `third_party/downloads/` (ignored by git) and rejects any file whose checksum does not match.
3. Installers and release packages are built from those verified downloads.

Why:
- **Licensing.** Some components (for example FasterARK) do not state a license, which means they cannot be redistributed without permission. Downloading from upstream respects that.
- **Safety.** Checksums guarantee every user installs exactly the files that were tested, and that nothing was tampered with.
- **Credit.** Users download from the original projects, so download counts and support stay with their authors.

Sony files (firmware updates, flash dumps, keys) are **never** listed, downloaded or stored.

## Usage
```sh
python tools/fetch_third_party.py --list     # show components
python tools/fetch_third_party.py            # download the default components
python tools/fetch_third_party.py --all      # download everything
python tools/fetch_third_party.py --verify   # check existing downloads
```

## Components
| Id | Version | License | Redistributable | Notes |
|---|---|---|---|---|
| `fasterark-full` (default) | ARK-5.3.0 | Not stated (contains GPL-3.0 parts) | No, download only | ARK-5 installer, CustomIPL, DC10, VSH Menu |
| `fasterark-lite` | ARK-5.3.0 | Not stated (contains GPL-3.0 parts) | No, download only | ARK-5 installer and CustomIPL only |
| `aemu` | 2026-11-15 | GPL-3.0 | Yes | PRO Online ad-hoc over the internet |

CustomIPL and DC10 have their own repositories, but their standalone releases use a rolling `latest` tag that cannot be pinned. psp-reborn uses the copies bundled in FasterARK Full instead.

## Updating a component
1. Pick the new upstream release.
2. Update `version`, `released`, `url`, `file`, `size` and `sha256` in `components.json` (`sha256sum <file>` or `Get-FileHash <file>`).
3. Run `python tools/fetch_third_party.py --all` and re-test on hardware before releasing.
