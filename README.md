# Counter-Strike 1.6 for goodluckOS

A Counter-Strike 1.6 port for Allwinner A23/A33 handhelds (tested on a GA36-MB) running [goodluckOS](https://github.com/CodeZombie/goodluckOS). No game data is included. You bring your own copy.

**Beta.** Things can break.

## Install

1. Download the zip from Releases and unzip it with [7-Zip](https://www.7-zip.org/) into the root of the SD card HOME partition.
2. Copy the valve and cstrike folders from your own Steam Half-Life folder into `ports/cstrike` (skip the _hd folders). If asked to replace client.so, cs.so or the menu files, choose Skip.
3. Start one of the two new entries in the Ports menu:
   - Counter-Strike 1.6 (full game)
   - CS 1.6 Quick Play (dust_2 deathmatch with bots)

If the sky is black, convert the 32-bit .tga files in cstrike/gfx/env to 24-bit RGB.

## Controls (please read before playing)

**The button layout is different from a normal game, and you need it to pick a team, buy weapons and add bots.**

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

## Known issues

- Player and weapon models show without textures.
- Bots are ready on dust_2 and learn other maps the first time you load them.

## What is in here

- run.sh, the two .puppy launchers, data/userconfig.cfg (button layout) and data/listenserver-block.cfg (bot and deathmatch-style server settings).
- Dockerfile, toolchain-armhf.cmake and build.sh to cross-compile the armhf client libraries.
- tools/make-release.py builds a clean release zip from a working SD card (leaves out the game files).

## Credits and licenses

Built on [Xash3D FWGS](https://github.com/FWGS/xash3d-fwgs), [cs16-client](https://github.com/Velaron/cs16-client) and ReGameDLL. These projects have their own licenses, see their repositories for the source code. Counter-Strike and Half-Life belong to Valve. This project is not affiliated with Valve.

Made with the help of Claude.
