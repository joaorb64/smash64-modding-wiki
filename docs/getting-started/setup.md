---
description: "Install the tools and build your first Smash 64 +Extra ROM, with build options for compression and ROM size."
---

# Setup and build

## What you'll need

- A legal **Smash 64 (USA)** ROM
- [Git](https://git-scm.com/)
- [Blender](https://www.blender.org/) (for models)
- **Windows:** nothing else. `build.bat` downloads uv, Python and the packages on its own.
- **Linux:** [uv](https://docs.astral.sh/uv/getting-started/installation/) and `xdelta3`.


## Get the code

```
git clone https://github.com/joaorb64/smashremix-plus-extra
```

## Add your ROM

Copy the ROM to `smashremix/roms/ssb.rom` (rename `.z64` to `.rom`).
If the folder isn't there yet, run the build once. It downloads Smash Remix and tells you where the ROM goes.

## Build

| OS | Command |
|---|---|
| Windows | `build.bat` |
| Linux | `./build.sh` |

The ROM is written to the repo root as `ssb64asm_extra.z64`.

The first build takes a few minutes because it compresses and caches your files.
Later builds only redo what changed, so they are much faster.

## Made for console

+Extra has a lot more content than the original ROM, so it ships with:

- **Compression.** Vanilla, Remix and extra files are re-compressed, which keeps the ROM at about 58 MB and fits a real cartridge.
- **Deferred loading.** Stage and character previews load in the background on the select screens, so the cursor stays smooth even with slower decompression.

Both are on by default.

## Build options

Set them in `build_options.yaml`, or pass the same name as a flag (`./build.sh --no_dk_rap`).

| Option | Effect |
|---|---|
| `compression` | Codec per file group: `none`, `lz4` (fast), `aplib` (smaller). The default fits in 64 MiB, which only matters on a real console |
| `rgba16_clear_images` | 1P clear images at half the size (on by default) |
| `half_clear_images` | Half-resolution clear images, blurrier but smaller |
| `no_clear_images` | Blank clear images |
| `no_dk_rap` | Remove the DK Rap voice, saves 1.2 MB |
| `no_opening_movie` | Remove the unused intro movie, saves 0.7 MB |

To rebuild from scratch, ignore the cache with `SMASHREMIX_NO_CACHE=1`.
