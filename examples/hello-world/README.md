# hello-world

Minimal PSP homebrew used to check that the development environment and the CI build work.

Build it from the repository root:

```sh
./tools/psp-dev.sh make -C examples/hello-world
```

Copy the resulting `EBOOT.PBP` to `PSP/GAME/hello/` on the Memory Stick, or open it in PPSSPP.
