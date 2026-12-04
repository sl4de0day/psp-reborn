# Development Environment

psp-reborn code for the PSP (plugins, installers, examples) is built with the [PSPSDK](https://github.com/pspdev/pspdev) toolchain. You do not need to install the toolchain yourself: it runs in Docker.

## Requirements
- [Docker](https://www.docker.com/) (Docker Desktop on Windows and macOS), running
- Git

## Toolchain version
All builds use the pinned image **`pspdev/pspdev:v20261101`** (Alpine Linux, `psp-gcc` 15.2.0). The same image is used locally and in CI, so a build that works on your machine also works in GitHub Actions. To upgrade, change the tag in `tools/psp-dev.sh`, `tools/psp-dev.ps1` and `.github/workflows/build.yml` together.

## Running commands
The helper scripts run any command inside the toolchain container, with the repository mounted at `/src`.

Linux, macOS or Git Bash:
```sh
./tools/psp-dev.sh make -C examples/hello-world
```

Windows PowerShell:
```powershell
.\tools\psp-dev.ps1 make -C examples/hello-world
```

Run the script without arguments to open an interactive shell in the container.

## First build: hello world
[`examples/hello-world`](../examples/hello-world) is a minimal homebrew that checks the environment:

1. Build it with the command above. The output is `examples/hello-world/EBOOT.PBP`.
2. Test it in [PPSSPP](https://www.ppsspp.org/) (File > Load), or copy `EBOOT.PBP` to `PSP/GAME/hello/` on a PSP with custom firmware.
3. Clean up with `make -C examples/hello-world clean`.

## Continuous integration
Every push and pull request runs [`.github/workflows/build.yml`](../.github/workflows/build.yml), which builds every project that has a `Makefile` under `examples/`, `plugins/`, `installer-psp/` and `tools/`, and uploads the resulting `EBOOT.PBP` and `.prx` files as build artifacts.

## Conventions
- Code, comments, docs and commit messages are in English.
- Build output (`*.o`, `*.elf`, `*.prx`, `EBOOT.PBP`, `PARAM.SFO`) is ignored by git and never committed.
