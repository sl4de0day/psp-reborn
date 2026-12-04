# psp-reborn

**The only repo a stock PSP owner needs.**

psp-reborn is an open source project that turns a stock PSP (official firmware, nothing installed) into a **smoother, more stable device that can get back online**. It bundles the solutions the community has already built (ARK-5 CFW, WPA2 Wi-Fi, PRO Online and more) into a single package, and fills the remaining gaps with our own tools and plugins.

> **Status: early development.** There is no installable release yet. Follow progress in the [roadmap](docs/ROADMAP.md).
>
> **Quick start:** to install ARK-5 custom firmware on a stock PSP today, see the [installation guide](docs/INSTALL.md) (draft, being verified on hardware).

---

## To-Do
Work happens in this order. The full task list with every sub-task is in the [roadmap](docs/ROADMAP.md).

### Phase 0: Preparation
- [x] Repository, license (GPL-3.0) and README
- [x] Draft installation guide for a stock PSP ([INSTALL.md](docs/INSTALL.md))
- [x] Docker-based PSPSDK development environment ([DEVELOPMENT.md](docs/DEVELOPMENT.md))
- [x] Automated builds with GitHub Actions
- [x] Collect bundled components and verify their licenses ([third_party](third_party/README.md))
- [ ] Verify the installation guide on the test device (PSP-3004, 6.61)

### Phase 1: Install and It Works (v0.1)
- [ ] PC setup wizard (stock PSP to ARK-5 to psp-reborn package): [command-line v0.1](installer-pc/README.md) done; hardware test, GUI and `.exe` pending
- [ ] On-device one-click installer
- [ ] Tested plugin bundle with safe mode and WPA2 enabled by default
- [ ] Per-game CPU profiles
- [ ] Wi-Fi / router setup guide and troubleshooting FAQ

### Phase 2: Back Online (v0.5)
- [ ] PSP Bridge: PSP-compatible hotspot, HTTPS proxy and DNS server
- [ ] Network diagnostics tool
- [ ] PRO Online preconfigured and DNS profiles for revived game servers
- [ ] Save sync between PSP, PC and PPSSPP

### Phase 3: Smooth and Stable (v1.0)
- [ ] XMB game list cache and faster Memory Stick reads
- [ ] Crash logger and plugin compatibility database
- [ ] Analog stick calibration (drift) and button remapping
- [ ] Homebrew store and system monitor

### Phase 4: Next Generation (v2.0+)
- [ ] TLS 1.2/1.3 on the PSP and a modern web browser
- [ ] 60 FPS patches verified on real hardware
- [ ] Virtual second analog stick and external controller input

### Hardware Guides
- [ ] microSD adapters, battery, analog stick, UMD drive and screen replacement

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
| [`examples/`](examples/) | Minimal homebrew examples |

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
