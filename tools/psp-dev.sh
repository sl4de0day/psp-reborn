#!/bin/sh
# Run a command inside the pinned PSPSDK Docker image, with the repository
# mounted at /src. Example: ./tools/psp-dev.sh make -C examples/hello-world
set -e

IMAGE="pspdev/pspdev:v20261101"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

if [ "$#" -eq 0 ]; then
    set -- sh
    TTY="-it"
else
    TTY=""
fi

# MSYS_NO_PATHCONV stops Git Bash on Windows from rewriting /src.
MSYS_NO_PATHCONV=1 exec docker run --rm $TTY -v "$ROOT:/src" -w /src "$IMAGE" "$@"
