# Setup and build

## You need

- A legal **Smash 64 (USA)** ROM
- [Git](https://git-scm.com/)
- [Blender](https://www.blender.org/) (for models)
- Windows, or Linux with [uv](https://docs.astral.sh/uv/getting-started/installation/) and `xdelta3`

Python and the other packages are installed for you on the first build.

## Get the code

```
git clone https://github.com/joaorb64/smashremix-plus-extra
```

!!! tip
    Clone to a normal local folder, not OneDrive.

## Add your ROM

Copy the ROM to `smashremix/roms/ssb.rom` (rename `.z64` to `.rom`).
If the folder isn't there yet, run the build once. It downloads Smash Remix and tells you where the ROM goes.

## Build

| OS | Command |
|---|---|
| Windows | `build.bat` |
| Linux | `./build.sh` |

The first build takes a few minutes. The ROM is written to the repo root as `ssb64asm_extra.z64`.
Later builds reuse a cache and are much faster.

## Smaller ROM

The default is about 58 MB. Options go in `appender/build_options.yaml`, for example `no_dk_rap` or `no_opening_movie`.
