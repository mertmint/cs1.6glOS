# Install guide

## What you need

- A handheld running [goodluckOS](https://github.com/CodeZombie/goodluckOS) (Allwinner A23/A33).
- A computer with [7-Zip](https://www.7-zip.org/) and a card reader.
- Your own copy of Counter-Strike, for example the Steam version.

## Steps

1. **Download** `cstrike-port-temiz.zip` from the [Releases](../../../releases) page.
2. **Unzip with 7-Zip** into the root of the SD card HOME partition. The archive is packed so that `ports/` and the launcher entries land in the right places. Other tools may break the folder structure.
3. **Add your game files.** In your Steam folder, open `Half-Life`. Copy the `valve` and `cstrike` folders into `ports/cstrike` on the card. Do not copy the _hd folders.
4. **Skip the port's own files.** If your file manager asks about replacing `client.so`, `cs.so` or the menu files, choose Skip. Those are the ARM versions made for this port.
5. **Eject safely** and put the card in the device.
6. Open the Ports menu and start **Counter-Strike 1.6** or **CS 1.6 Quick Play**.

## Folder check

Before the first start, `ports/cstrike` should contain the engine files, `run.sh`, and the folders `cstrike` and `valve`. If `valve` or `cstrike` is missing, the launcher stops with a "Missing game files" message.

Next: [Controls](../README.md#controls-please-read-before-playing).
