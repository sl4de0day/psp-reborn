# Run a command inside the pinned PSPSDK Docker image, with the repository
# mounted at /src. Example: .\tools\psp-dev.ps1 make -C examples/hello-world
$Image = "pspdev/pspdev:v20261101"
$Root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path

if ($args.Count -eq 0) {
    docker run --rm -it -v "${Root}:/src" -w /src $Image sh
} else {
    docker run --rm -v "${Root}:/src" -w /src $Image @args
}
exit $LASTEXITCODE
