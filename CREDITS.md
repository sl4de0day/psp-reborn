# Credits

psp-reborn is built on the work of the projects and developers below. Each component is subject to its own license. Third-party files are downloaded from the original projects and are not stored in this repository (see [third_party/README.md](third_party/README.md)).

## Components used by psp-reborn
| Project | Used for | Source | License | Pinned version |
|---|---|---|---|---|
| ARK-5 | Custom firmware (base) | [PSP-Arkfive/ARK-5](https://github.com/PSP-Arkfive/ARK-5) | GPL-3.0 | 5.3.0 (via FasterARK) |
| FasterARK | ARK-5 installer for official firmware 6.60/6.61 | [PSP-Arkfive/FasterARK](https://github.com/PSP-Arkfive/FasterARK) | Not stated (download only) | ARK-5.3.0 |
| CustomIPL | Permanent CFW (New cIPL) | [PSP-Arkfive/CustomIPL](https://github.com/PSP-Arkfive/CustomIPL) | GPL-3.0 | bundled in FasterARK ARK-5.3.0 |
| DC10 (Despertar del Cementerio) | Recovery / unbricking tool | [PSP-Arkfive/Despertar-Del-Cementerio](https://github.com/PSP-Arkfive/Despertar-Del-Cementerio) | GPL-3.0 | bundled in FasterARK ARK-5.3.0 (Full) |
| aemu (PRO Online) | Ad-hoc multiplayer over the internet | [kethen/aemu](https://github.com/kethen/aemu) | GPL-3.0 | 2026-11-15 |
| PSPSDK / pspdev | Development toolchain | [pspdev/pspdev](https://github.com/pspdev/pspdev) | MIT | Docker image v20261101 |

## Services
| Project | Used for | Source |
|---|---|---|
| Prometheus Online (pro.coldbird.net) | Default aemu server | [aemu](https://github.com/kethen/aemu) |
| PS Rewired | Revived game servers (DNS) | [PPSSPP docs](https://ppsspp.org/docs/multiplayer/infrastructure-servers) |

## Built into ARK-5 (credited through ARK-5)
| Feature | Origin |
|---|---|
| WPA2 Support setting | wpa2psp plugin |
| Inferno 2 ISO/CSO driver | ARK / PRO CFW |

## Reference and future candidates (not used yet)
| Project | Possible use | Source | License |
|---|---|---|---|
| ARK-4 | Previous CFW, reference only | [PSP-Archive/ARK-4](https://github.com/PSP-Archive/ARK-4) (archived) | Not stated by the repository |
| PSP Sidecar | XMB game list cache | [GameBrew](https://www.gamebrew.org/wiki/PSP_Sidecar) | To be verified |
| CWCheat | Cheat / patch engine | To be found | To be verified |
| DS3Remapper, JoySens, MacroFire | Button remapping, analog sensitivity | [GameBrew](https://www.gamebrew.org/wiki/List_of_PSP_plugins) | To be verified |
