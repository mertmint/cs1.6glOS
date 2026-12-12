# Troubleshooting

**The launcher closes right away or says "Missing game files"**
The valve and cstrike folders must both be inside `ports/cstrike`, each with its `liblist.gam`.

**No bots on a map**
Bots learn each new map the first time you load it. Give the first load some time. dust_2 is prepared in advance.

**Player and weapon models have no textures**
Known issue in this beta. The game is playable.

**I cannot change my name or settings**
There is no keyboard on the device. Edit `ports/cstrike/cstrike/userconfig.cfg` on the SD card from a computer. See the settings table in the [README](../README.md#settings-you-can-change).

**Team selection or buying does nothing**
Use the button layers: hold B for teams and bots, hold R2 for buying. See [Controls](../README.md#controls-please-read-before-playing).

**The SD card is read-only or "busy" when ejecting from Linux**
Close any terminal that is inside the card folder, then run `sync` and eject again.

## Reporting a bug

[Open an issue](../../../issues/new/choose) and include your device, goodluckOS version, what you did and what happened. If the game wrote a log file in `ports/cstrike`, attach it.
