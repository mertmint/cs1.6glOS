# Building from source

The release contains the engine, the CS client and the server libraries for armhf. This repository cross-compiles the CS libraries inside a container.

## Requirements

- Docker or Podman on a Linux computer
- Internet access (the build downloads Xash3D FWGS and cs16-client)

## Build

```
sh build.sh
```

The result is `out/cstrike-port.zip`. The Dockerfile builds on Debian bookworm with the armhf cross toolchain, using the settings in `toolchain-armhf.cmake` (Cortex-A7, NEON, hard float).

## Making a clean release zip

After you have set up a working SD card, run:

```
python3 tools/make-release.py /path/to/SD/HOME /path/to/Steam/Half-Life
```

The script leaves out your game files and device-specific files and prints a check list at the end. Read the last line: it must say everything is fine before you publish.
