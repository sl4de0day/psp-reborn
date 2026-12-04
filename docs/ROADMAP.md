# psp-reborn Roadmap

> **Vision:** The **only repo** a stock PSP owner (official firmware, nothing installed) needs. Everything from setup to connectivity, performance and stability in one place.
>
> **Goal:** Make the PSP **smoother, more stable and able to get back online**. The base is the **ARK-5** custom firmware.
>
> **Tags:** each task is labeled with difficulty (`Easy` / `Medium` / `Hard`) and impact (`Low` / `Medium` / `High`).

---

## Test Device
| Property | Value |
|---|---|
| Model | **PSP-3004** (PSP-3000 series, Europe/PAL region) |
| Software state | **6.61 PRO-C2** (PRO CFW installed with PROUPDATE, started with Fast Recovery). Whether a permanent patch is present is to be checked with a cold boot. Will be returned to stock before testing the install guide. |
| Firmware version | **6.61** (base version; whether custom firmware is still active is to be checked) |
| Motherboard revision | To be checked (TA-090v2 / TA-092 / TA-093 / TA-095), readable once CFW is installed |
| RAM | 64 MB |
| Wi-Fi | 802.11b, 2.4 GHz |

> The project **always assumes the user starts from a stock PSP.** Every guide and installer is written for someone starting from scratch. Users whose PSP already has custom firmware (PRO, LME, ARK-4, Infinity) get a separate migration path.

---

## Starting Point: Stock PSP to psp-reborn
The path a user follows (our installers will automate it):

1. **Check the firmware.** If it is not 6.61, install the official 6.61 update. We do not host Sony files; the installer downloads from the official source or points the user to it.
2. **Prepare the Memory Stick** (format on the PSP, folder layout).
3. **Launch temporary CFW** with FasterARK (the ARK-5 installer).
4. **Make CFW permanent** with CustomIPL ("New cIPL", the method ARK-5 recommends; requires 6.60 or 6.61 and is documented to work on all retail PSP models).
5. **Install the psp-reborn package** (plugins, settings, tools).
6. **Set up Wi-Fi** (WPA2 plugin plus router guide, or PSP Bridge).

---

## Bundled Existing Solutions
We do not rewrite problems that have already been solved. Existing solutions are bundled **in compliance with their licenses** and their authors are credited in [CREDITS.md](../CREDITS.md).

| Problem | Existing solution | How it is included |
|---|---|---|
| Custom firmware | **ARK-5** | Official release bundled (or git submodule) |
| Permanent CFW | **CustomIPL** (New cIPL, bundled with FasterARK) | Official release |
| Installer and recovery | **FasterARK** and **DC10** (unbricking tool) | Official release (Full variant) |
| WPA2 Wi-Fi | **WPA2 Support** setting (built into ARK-5, based on wpa2psp) | Enabled by default |
| Ad-hoc multiplayer over the internet | **PRO Online / aemu** | Preconfigured plugin |
| Shut-down game servers | **PS Rewired**, AG Racing Foundation, etc. | Ready-made DNS profiles |
| CPU speed | ARK-5 built-in overclock | Per-game profiles |
| ISO / CSO support | **Inferno 2** driver (in ARK) | Included |
| Slow XMB game list | **PSP Sidecar** (idea/code) | ARK-5 compatibility to be tested, rewritten if needed |
| Button remapping, analog sensitivity | **DS3Remapper, JoySens, MacroFire** | To be tested and selected |
| Cheats / 60 FPS codes | **CWCheat** plus community codes | Preconfigured |
| Retro emulators | Community emulators (NES, SNES, GBA, Genesis) | To be selected and tested |
| Themes | CTF/PTF theme community | Curated selection |

---

## Phase 0: Preparation

### Repository
- [x] Create the GitHub repository (`psp-reborn`) and folder layout - Easy
- [x] README: vision ("the only repo a stock PSP owner needs"), supported models, quick start - Easy, High impact
- [x] Choose a license: **GPL-3.0** (compatible with ARK-5 and bundled components) - Easy
- [x] Docker-based PSPSDK development environment ([DEVELOPMENT.md](DEVELOPMENT.md)) - Easy, Medium impact
- [x] Automated builds with GitHub Actions (releases to be added with the first package) - Easy, Medium impact

### Collecting existing solutions
- [x] Find and download the latest release of every component in the "Bundled Existing Solutions" table ([components.json](../third_party/components.json)) - Easy, High impact
- [x] Check every component's license (can it be redistributed, is source required?) - Easy, High impact
- [x] For components that cannot be redistributed, define a "download link plus install step" approach (all components are downloaded from upstream and checksum-verified) - Easy, Medium impact
- [x] `CREDITS.md`: author, link and license of every component - Easy, Medium impact
- [x] `third_party/` folder with pinned versions and SHA-256 checksums - Easy, Medium impact

### Test device: PSP-3004 (stock)
> **On hold (2026-12-04):** the battery is empty and the charger is missing. Device tasks resume once it can be powered; work continues on tasks that do not need the device.
- [x] Record the firmware version (6.61) - Easy
- [ ] Back up saves and the Memory Stick - Easy
- [x] Identify the custom firmware already on the device: 6.61 PRO-C2 (PROUPDATE, FastRecovery) - Easy, High impact
- [ ] Cold boot check: does System Information show plain 6.61 after a full power-off? (rules out a permanent patch) - Easy, High impact
- [ ] Return the device to stock 6.61: uninstall PRO with PROUPDATE, then optionally reflash official 6.61 (Chronoswitch) for a fully clean flash0 - Medium, High impact
- [ ] Document known stock issues (Wi-Fi connection, boot time, XMB speed) for before/after comparison - Easy, Medium impact
- [x] Install the official 6.61 update if needed (not needed, already on 6.61) - Easy
- [ ] **Walk through the install path on this device step by step and turn it into a guide** (FasterARK, CustomIPL); draft in [INSTALL.md](INSTALL.md) - Easy, High impact
- [ ] Record the motherboard revision - Easy
- [ ] Take a full backup after CFW (flash dump) - Medium
- [ ] Later: find community testers for other models (1000, 2000, Go, Street) - Easy, Medium impact

### Community
- [ ] Join the community: PSP Homebrew Discord, GBAtemp, r/PSP - Easy
- [ ] Notify / ask permission from authors of bundled components - Easy, Medium impact

---

## Phase 1: "Install and It Works" (v0.1)

### Installation
- [x] **PC setup wizard v0.1** (command line, Windows/Linux/macOS): finds the Memory Stick, checks for an existing CFW, downloads and verifies FasterARK, backs up saves, copies and verifies files ([installer-pc](../installer-pc/README.md)) - Easy, High impact
- [ ] PC setup wizard: test with a real Memory Stick and PSP (on hold with the test device) - Easy, High impact
- [ ] PC setup wizard: graphical interface - Medium, High impact
- [ ] PC setup wizard: single-file Windows `.exe` and macOS/Linux builds in CI - Medium, High impact
- [ ] Firmware version detector ("update to 6.61 first" warning) - Easy, Medium impact
- [ ] Detect existing custom firmware (PRO, LME, ARK-4, Infinity) and offer a migration path - Medium, High impact
- [ ] Migration guide: PSPs that already have PRO, LME, ARK-4 or Infinity - Easy, High impact
- [ ] Automatic backup before installation - Medium, High impact
- [ ] **On-device one-click installer** (FasterARK, CustomIPL, package) - Medium, High impact

### Plugin bundle and stability
- [ ] Select and test plugins together (WPA2, PRO Online, CPU, remap, CWCheat) - Easy, High impact
- [ ] Build a plugin conflict matrix - Easy, Medium impact
- [ ] **Safe mode:** disable all plugins when a key is held at boot - Easy, High impact
- [ ] Enable the WPA2 plugin by default - Easy, High impact

### Performance
- [ ] **Per-game CPU profiles** (list of games that need 333 MHz, applied automatically) - Easy, High impact
- [ ] Faster boot (skip intro, avoid loading unneeded modules) - Easy, Medium impact
- [ ] Battery saver profile (low CPU in menus, brightness settings) - Easy, Medium impact

### Documentation
- [ ] **Wi-Fi / router setup guide** (enable 802.11b, mixed WPA/WPA2 mode, separate 2.4 GHz SSID) - Easy, High impact
- [ ] Installation guide - Easy, High impact
- [ ] Troubleshooting / FAQ page - Easy, Medium impact

---

## Phase 2: "Back Online" (v0.5)
- [ ] **PSP Bridge: hotspot** (PSP-compatible 2.4 GHz, 802.11b, WPA/WPA2) - Medium, High impact
- [ ] **PSP Bridge: HTTPS to HTTP proxy** - Medium, High impact
- [ ] **PSP Bridge: DNS server** - Medium, High impact
- [ ] Package the Bridge for Raspberry Pi, PC and Android - Medium, Medium impact
- [ ] Page simplification in the Bridge (convert modern sites to lightweight HTML) - Medium, Medium impact
- [ ] **Network diagnostics tool** ("why can't I connect?": encryption, channel, DNS, ping) - Medium, High impact
- [ ] Ship PRO Online / aemu preinstalled and preconfigured - Easy, High impact
- [ ] Ready-made DNS profiles (PS Rewired and server revival projects) - Easy, Medium impact
- [ ] Test whether these DNS profiles work on real PSP hardware - Easy, Medium impact
- [ ] **Online-playable games database** (JSON) - Easy, Medium impact
- [ ] **Save sync:** PSP, PC and PPSSPP (through the Bridge) - Medium, High impact

---

## Phase 3: "Smooth and Stable" (v1.0)

### Performance
- [ ] **XMB game list cache** (Sidecar-like, ARK-5 compatible) - Medium, High impact
- [ ] Memory Stick read speed-up - Medium, Medium impact
- [ ] Memory Stick health and fragmentation check (PC tool) - Easy, Medium impact
- [ ] ISO to CSO/ZSO converter - Easy, Low impact

### Stability
- [ ] **Crash logger:** record the error code and last loaded plugin on a crash - Medium, High impact
- [ ] Plugin compatibility database (game x plugin) - Easy, Medium impact
- [ ] Stable CWCheat build (fix menu freezes) - Medium, Medium impact

### Controls
- [ ] **Analog deadzone / calibration** tool (for drift) - Easy, High impact
- [ ] Per-game button remap profiles - Easy, Medium impact
- [ ] Turbo and macro support - Easy, Low impact

### Interface
- [ ] **Homebrew store** (download from the PSP itself) - Medium, High impact
- [ ] Status bar / system monitor (battery %, temperature, CPU, Wi-Fi) - Medium, Medium impact
- [ ] NTP clock sync in the XMB - Easy, Low impact
- [ ] Screenshot tool - Easy, Low impact
- [ ] Modern XMB themes - Easy, Medium impact
- [ ] Preconfigured retro emulator bundle (NES, SNES, GBA, Genesis) - Easy, Medium impact

### Developer infrastructure
- [ ] Automated tests with PPSSPP - Medium, Medium impact
- [ ] Plugin template and contribution guide - Easy, Medium impact

---

## Phase 4: "Next Generation" (v2.0+)
- [ ] Port a TLS 1.2/1.3 library to the PSP (mbedTLS or BearSSL) - Hard, High impact
- [ ] Modern lightweight PSP web browser - Hard, Medium impact
- [ ] Test 60 FPS patches on real hardware and ship them with a "verified" label - Medium, Medium impact
- [ ] Virtual second analog stick (e.g. L + D-pad as right stick) - Medium, Medium impact
- [ ] External controller input (over Wi-Fi from a phone or PC) - Hard, Low impact
- [ ] Cloud backup (to your own server or the Bridge) - Medium, Medium impact
- [ ] Theme store - Easy, Low impact
- [ ] Game patches that use the extra RAM/VRAM - Hard, Low impact
- [ ] Modern music/video player (FLAC, low-resolution H.264) - Hard, Low impact
- [ ] Use the PSP as a second screen / controller for a PC - Medium, Low impact
- [ ] Translation system (community-contributed languages) - Easy, Medium impact

---

## Hardware Guides (Documentation, Not Software)
- [ ] microSD to Pro Duo adapter guide (which card, which adapter, FAT32 formatting) - Easy, High impact
- [ ] Battery replacement and swelling warnings - Easy, Medium impact
- [ ] Analog stick replacement (1000/2000/3000 parts are not interchangeable) - Easy, Medium impact
- [ ] Moving to ISO loading when the UMD drive fails - Easy, Medium impact
- [ ] PSP-3000 screen interlacing and screen replacement options - Easy, Low impact
- [ ] USB-C charging mod guide (kits for PSP-2000/3000; requires soldering) - Easy, Medium impact
- [ ] IPS screen and large-battery builds: research compatible parts for the PSP-3000 - Easy, Medium impact
- [ ] Overclock above 333 MHz (built into ARK-5, up to 483 MHz): test stability on the PSP-3004 with OC Tester and publish safe per-model values - Medium, High impact

---

## Out of Scope (Not Possible)
- Raising the CPU above 333 MHz or adding RAM
- Bringing back PSN or the PlayStation Store
- Fixing the PSP-3000 screen interlacing in software
- 5 GHz Wi-Fi, WPA3, Bluetooth (no hardware support)
- Distributing Sony firmware files (legal issue)
- Guaranteed 60 FPS in every game

---

## Repository Layout
```
psp-reborn/
├── installer-pc/      # PC setup wizard (starts from a stock PSP)
├── installer-psp/     # On-device installer / updater
├── plugins/           # Our own plugins (C, PSPSDK)
├── third_party/       # Bundled existing solutions (ARK-5, plugins)
├── bridge/            # Hotspot, HTTPS proxy, DNS, save sync
├── configs/           # Tested plugin and CPU settings
├── db/                # Compatibility, online status, 60 FPS patches (JSON)
├── docs/              # Guides and this roadmap
├── tools/             # Docker environment, CSO converter
├── examples/          # Minimal homebrew examples (hello world)
├── CREDITS.md         # Bundled projects and their authors
└── .github/workflows/ # Automated builds
```

---

## References
- [ARK-5](https://github.com/PSP-Arkfive/ARK-5) · [ARK-4 (archived)](https://github.com/PSP-Archive/ARK-4) · [ARK-4 Wiki](https://github.com/PSP-Archive/ARK-4/wiki) · [Wololo: Adrenaline 8 and ARK-5](https://wololo.net/2026/03/19/psp-ps-vita-adrenaline-8-and-ark-5-on-the-horizon/) · [PSPunk ARK guide](https://www.pspunk.com/psp-ark/)
- [Wololo: PSP WPA2 support (2025)](https://wololo.net/2025/02/14/the-20-year-old-psp-can-now-connect-to-wpa2-wifi-networks/) · [Time Extension: WPA2](https://www.timeextension.com/news/2025/02/new-custom-firmware-update-allows-you-to-connect-your-psp-to-wpa2) · [PSP TLS app interview](https://psp-archive.github.io/apps/tls-port-interview.html) · [PSP Homebrew Community: Networking](https://psp-homebrew-community.github.io/wiki/terminology/networking.html)
- [D-Link: PSP WPA issue](https://dlink.com/be/fr/support/faq/access-points-and-range-extenders/why-will-my-psp-playstation-portable-not-connect-to-my-router-when-i-am-using-wpa-auto) · [Netgear community](https://community.netgear.com/t5/Nighthawk-WiFi-Routers/Can-t-connect-my-PSP-to-the-router/m-p/1553353)
- [PPSSPP Multiplayer](https://www.ppsspp.org/docs/multiplayer/) · [PPSSPP infrastructure servers](https://ppsspp.org/docs/multiplayer/infrastructure-servers) · [aemu](https://github.com/kethen/aemu)
- [GameBrew: PSP plugins](https://www.gamebrew.org/wiki/List_of_PSP_plugins) · [PSP Sidecar](https://www.gamebrew.org/wiki/PSP_Sidecar) · [XMB Control](https://www.gamebrew.org/wiki/XMB_Control_FreeCore_PSP)
- [PPSSPP forum: 60 FPS patches](https://forums.ppsspp.org/showthread.php?pid=124880) · [Rockstar: Memory Stick stuttering](https://support.rockstargames.com/articles/2Sbj9agX5FNqW1ft9oxXLf/extreme-stuttering-on-downloadable-version-of-grand-theft-auto-chinatown-wars-for-psp)
- [iFixit: PSP 3000](https://www.ifixit.com/Wiki/PSP_3000_Troubleshooting) · [Kotaku: PSP-3000 screen issue](https://kotaku.com/5071833/that-psp-3000-screen-issue-explained)
