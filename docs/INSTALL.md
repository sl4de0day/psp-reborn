# Installation Guide: Stock PSP to ARK-5

> **Status: DRAFT, not yet verified on hardware.** This guide is written from the official ARK-5 / FasterARK documentation and is being verified step by step on the project's test device (PSP-3004, official firmware 6.61). Each step has a verification status at the end of this page. Until every step is marked verified, follow it at your own risk.

This guide takes a **stock PSP** (official Sony firmware, nothing installed) to **ARK-5 custom firmware** that loads automatically on every boot.

---

## What you need
- A PSP-1000, 2000, 3000 or Street (PSP Go instructions will be added later)
- Official firmware **6.60 or 6.61** (6.60 TT and 6.60 DT are also supported)
- A Memory Stick Pro Duo (or a microSD adapter) with at least 100 MB free
- A USB cable and a computer
- A fully charged battery, with the charger connected during installation (our recommendation; the ARK-5 docs do not state a minimum level)

## Before you start
1. **Check your firmware version:** Settings > System Settings > System Information > System Software.
   - If it shows **6.61** or **6.60**, continue.
   - If it is older, install the official 6.61 update first. psp-reborn does not host Sony files.
2. **Back up your Memory Stick.** Connect the PSP over USB (Settings > USB Connection) and copy the whole `PSP` folder to your computer. Your saves are in `PSP/SAVEDATA`.

---

> **Shortcut:** the [PC setup wizard](../installer-pc/README.md) does Steps 1 and 2 for you (download, checksum check, backup, copy):
> `python installer-pc/psp_reborn_setup.py`

## Step 1: Download FasterARK
FasterARK is the official ARK-5 installer for PSPs on official firmware.

1. Open the latest release: https://github.com/PSP-Arkfive/FasterARK/releases/latest (version **ARK-5.3.0** at the time of writing).
2. Download **`FasterARK_psp_full.zip`** (recommended).
   - The Full variant includes **DC10**, the recovery tool you need if anything ever goes wrong, plus the VSH Menu, Time Machine, Custom Launcher and translations.
   - `FasterARK_psp_lite.zip` is the smaller variant without these extras.
   - Do **not** use `ARK_UPDATE.zip` (for existing ARK-4 users) or `FasterARK_psvita.vpk` (PS Vita).

## Step 2: Copy it to the Memory Stick
1. On the PSP, open Settings > USB Connection and connect the cable.
2. Extract the zip to the **root** of the Memory Stick. Merge folders if asked.
3. Check that these folders now exist:
   ```
   PSP/GAME/FasterARK/
   PSP/GAME/CustomIPL/
   PSP/SAVEDATA/ARK_01234/
   PSP/GAME/DC10/          (Full variant only)
   ```
4. Safely eject the Memory Stick on the computer, then exit USB mode on the PSP.

## Step 3: Run FasterARK (temporary CFW)
1. On the PSP, go to **Game > Memory Stick**.
2. Start **FasterARK** and let it work. Do not press any buttons or turn the PSP off while it runs.
3. ARK-5 is now running until the next reboot.

## Step 4: Install CustomIPL (permanent CFW)
CustomIPL ("New cIPL") makes ARK-5 load automatically every time the PSP is turned on. According to the ARK documentation, the new cIPL requires firmware 6.60 or 6.61 and works on all retail PSP models.

1. Go to **Game > Memory Stick** and start **CustomIPL**.
2. Follow the on-screen prompts to install it. Do not turn the PSP off during installation.
3. Turn the PSP off completely, then turn it back on.
4. Check Settings > System Settings > System Information. The System Software line should now mention ARK.

## Step 5: Enable WPA2 Wi-Fi support
Modern routers often use WPA2, which the stock PSP cannot join. ARK-5 includes a fix.

1. In the XMB, open the **ARK settings** entry. It is in the **Extras** section, or in the **Game** section if there is no Extras section.
2. Enable **WPA2 Support**.
3. Restart the PSP.

> The PSP's Wi-Fi chip only supports 2.4 GHz 802.11b. If it still cannot connect, see the router setup guide (coming soon).

---

## Recovery: if something goes wrong
| Problem | What to do |
|---|---|
| A plugin breaks booting | Hold **Start** while turning the PSP on (or starting a game). All plugins are disabled for that boot. |
| A CFW setting breaks booting | Hold **Select** while turning the PSP on. CFW settings are disabled for that boot. |
| The system does not boot at all | Hold **L** while turning the PSP on to boot into **DC-ARK** (DC10). It can reinstall 6.61 with ARK or restore stock 6.61. This requires CustomIPL to be installed. |
| CustomIPL is missing or damaged and the PSP does not boot | A Pandora Battery or Baryon Sweeper is needed. Ask in the community before trying anything else. |

In the XMB, pressing **Select** opens the VSH Overlay (and the VSH Menu with the Full variant).

---

## Verification on the test device (PSP-3004, 6.61)
| Step | Status |
|---|---|
| Before you start (firmware check) | Verified: 6.61 |
| Step 1: Download FasterARK | Pending |
| Step 2: Folder layout on the Memory Stick | Verified against the ARK-5.3.0 release zip; pending on device |
| Step 3: FasterARK runs, XMB name and location | Pending |
| Step 4: CustomIPL installs, ARK loads after a cold boot | Pending |
| Step 5: WPA2 Support setting name and location | Pending |
| Recovery: Start / Select / L button combos | Pending |
| Motherboard revision recorded | Pending |

---

## References
- [FasterARK](https://github.com/PSP-Arkfive/FasterARK) and its [releases](https://github.com/PSP-Arkfive/FasterARK/releases)
- [ARK-5](https://github.com/PSP-Arkfive/ARK-5) and its [wiki](https://github.com/PSP-Arkfive/ARK-5/wiki) (Recovery, Custom Firmware Settings, The XMB, Plugin Management)
- [CustomIPL](https://github.com/PSP-Arkfive/CustomIPL)
- [DC10 (Despertar del Cementerio)](https://github.com/PSP-Arkfive/Despertar-Del-Cementerio)
- [ARK-4 wiki: cIPL](https://github.com/PSP-Archive/ARK-4/wiki/cIPL) (archived, source of the "new cIPL works on all PSP models" note)
