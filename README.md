<p align="center">
  <img src="assets/banner.svg" alt="Counter-Strike 1.6 for goodluckOS" width="100%">
</p>

<p align="center">
  <img alt="status" src="https://img.shields.io/badge/status-beta-orange">
  <img alt="platform" src="https://img.shields.io/badge/platform-goodluckOS%20(armhf)-blue">
  <img alt="engine" src="https://img.shields.io/badge/engine-Xash3D%20FWGS-green">
  <img alt="game files" src="https://img.shields.io/badge/game%20files-not%20included-lightgrey">
</p>

A Counter-Strike 1.6 port for [goodluckOS](https://github.com/CodeZombie/goodluckOS), the firmware for Allwinner A23/A33 handhelds. Tested on a GA36-MB. **No game data is included.** You bring your own copy.

**[Download](../../releases)** · [Install guide](docs/INSTALL.md) · [Controls](#controls-please-read-before-playing) · [Troubleshooting](docs/TROUBLESHOOTING.md) · [Build from source](docs/BUILD.md)

## Highlights

- Two launchers in the Ports menu: the full game, and a one-button Quick Play.
- Gamepad layout designed for a handheld, with layers for team selection, buying and bots.
- Bots included. dust_2 is ready, other maps are learned on first load.
- Everything unpacks into the right folders with a single 7-Zip extract.

## Quick start

1. Download the zip from [Releases](../../releases) and unzip it with [7-Zip](https://www.7-zip.org/) into the root of the SD card HOME partition.
2. Copy the valve and cstrike folders from your own Steam Half-Life folder into `ports/cstrike` (skip the _hd folders). If asked to replace client.so, cs.so or the menu files, choose Skip.
3. Start one of the two new entries in the Ports menu.

More detail, with screenshots of the folder layout in text form, is in the [install guide](docs/INSTALL.md).

## Game modes

| Launcher | What it does |
|---|---|
| Counter-Strike 1.6 | Full game with the complete menu. Create a game, pick a map, play. |
| CS 1.6 Quick Play | Starts straight on dust_2 as a local game with bots. Server settings are in [data/listenserver-block.cfg](data/listenserver-block.cfg). |

## Controls (please read before playing)

**You need this layout to pick a team, buy weapons and add bots.**

Hold B for the team and bot layer, hold R2 for the buy layer.

| Button | Normal | Hold B (team / bots) | Hold R2 (buy) |
|---|---|---|---|
| R1 | Fire | - | - |
| L2 | Secondary fire | - | - |
| L1 | Crouch | - | - |
| A | Jump | Add bot | Primary weapon (AK47 / M4A1) |
| X | Use | Drop weapon | Armor + helmet |
| Y | Reload | Rebuy last purchase | Buy ammo |
| Left stick click | Walk (silent) | Kick bots | Autobuy |
| Right stick click | Last weapon | - | Pistol (Deagle) |
| D-pad up | Weapon 1 | Join Terrorists | HE grenade |
| D-pad right | Weapon 2 | Join Counter-Terrorists | Flashbang |
| D-pad down | Weapon 3 (knife) | Weapon 5 (C4) | Smoke grenade |
| D-pad left | Weapon 4 (grenade) | Auto-assign team | Defuse kit |
| Back | Scoreboard | - | - |

## Settings you can change

Edit `ports/cstrike/cstrike/userconfig.cfg` on the SD card:

| Setting | Default | Meaning |
|---|---|---|
| `name` | Player | Your in-game name. There is no keyboard on the device, so set it here. |
| `default_fov` | 100 | Field of view. Lower values zoom in. |
| `joy_yaw`, `joy_pitch` | 100, 70 | Right stick sensitivity (horizontal, vertical). |
| `fps_max` | 60 | Frame rate cap. |

Bot and server settings for Quick Play live in `ports/cstrike/cstrike/listenserver.cfg`.

## Known issues

- Player and weapon models show without textures.
- Bots are ready on dust_2 and learn other maps the first time you load them.

More in [Troubleshooting](docs/TROUBLESHOOTING.md). Found something new? [Open an issue](../../issues/new/choose).

## What is in the release

```
ports/cstrike/
  xash3d, libxash.so, libref_*.so, libmenu.so ...   engine
  run.sh                                            launcher script
  cstrike/
    cl_dlls/client.so   dlls/cs.so                  CS client and server libraries
    userconfig.cfg      listenserver.cfg            controls and server settings
    BotProfile.db       maps/de_dust2.nav           bot data
.local/share/applications/                          the two Ports entries
.local/share/icons/                                 launcher icon
```

The valve and cstrike game folders are yours to add. They are never part of this project.

## Repository layout

| Path | Purpose |
|---|---|
| `run.sh`, `*.puppy` | Launcher script and Ports menu entries |
| `data/` | Controls and server settings |
| `Dockerfile`, `toolchain-armhf.cmake`, `build.sh` | Cross-compile the armhf libraries |
| `tools/make-release.py` | Builds a clean release zip from a working SD card |
| `docs/` | Install, troubleshooting and build guides |

## Contributing

Bug reports and pull requests are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits and licenses

Built on [Xash3D FWGS](https://github.com/FWGS/xash3d-fwgs), [cs16-client](https://github.com/Velaron/cs16-client) and ReGameDLL. These projects have their own licenses, see their repositories for the source code. The launcher scripts and configs in this repository are under the [MIT license](LICENSE).

Counter-Strike and Half-Life belong to Valve. This project is not affiliated with Valve.

Made with the help of Claude.
