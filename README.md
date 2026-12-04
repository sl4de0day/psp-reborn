# psp-reborn

**The only repo a stock PSP owner needs.**

psp-reborn is an open source project that turns a stock PSP (official firmware, nothing installed) into a **smoother, more stable device that can get back online**. It bundles the solutions the community has already built (ARK-5 CFW, WPA2 Wi-Fi, PRO Online and more) into a single package, and fills the remaining gaps with our own tools and plugins.

> **Status: early development.** There is no installable release yet. Follow progress in the [roadmap](docs/ROADMAP.md).

---

## Goals
- **One-step setup:** stock PSP to CFW to the psp-reborn package
- **Connectivity:** join modern Wi-Fi networks (WPA2), an HTTPS bridge (PSP Bridge), revived online game servers
- **Performance:** per-game CPU profiles, faster XMB and game loading
- **Stability:** a tested plugin bundle, safe mode, crash logger
- **Controls:** analog stick calibration (drift), button remapping
- **Guides:** step-by-step documentation, including hardware issues

## Supported Models
| Model | Status |
|---|---|
| **PSP-3000 series** (test device: **PSP-3004**) | Primary test device |
| PSP-1000 / 2000 / Go / Street (E1000) | Looking for community testers |

## Repository Layout
| Folder | Contents |
|---|---|
| [`installer-pc/`](installer-pc/) | PC setup wizard (starts from a stock PSP) |
| [`installer-psp/`](installer-psp/) | On-device installer and updater |
| [`plugins/`](plugins/) | psp-reborn plugins (C, PSPSDK) |
| [`third_party/`](third_party/) | Bundled existing community solutions |
| [`bridge/`](bridge/) | PSP Bridge: hotspot, HTTPS proxy, DNS, save sync |
| [`configs/`](configs/) | Tested plugin settings and CPU profiles |
| [`db/`](db/) | Game compatibility, online status and patch databases |
| [`docs/`](docs/) | Guides and the [roadmap](docs/ROADMAP.md) |
| [`tools/`](tools/) | Development environment and helper tools |

## Contributing
Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## Legal
- This project **does not distribute any Sony firmware files or other copyrighted Sony content.**
- No game files (ISO/CSO) are shared. Only use backups of games you own.
- "PlayStation" and "PSP" are registered trademarks of Sony Interactive Entertainment. This project is not affiliated with Sony.
- Installing custom firmware carries a risk of damaging your device. You do everything at your own risk.

## Credits
psp-reborn is built on years of work by the PSP homebrew community. See [CREDITS.md](CREDITS.md) for the bundled projects and their authors.

## License
[GPL-3.0](LICENSE)
