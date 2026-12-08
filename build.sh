#!/bin/sh
set -e
if command -v podman >/dev/null; then podman build -o ./out .
else docker buildx build --output type=local,dest=./out .; fi
echo "Done: out/cstrike-port.zip"
