---
description: "Install the tools and build your first Smash 64 +Extra ROM, for emulators or console, with options for compression and ROM size."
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

## Emulator or console

There are two builds:

| Build | ROM | Windows | Linux |
|---|---|---|---|
| Emulator (default) | Over 64 MiB, loads fast | `build.bat` | `./build.sh` |
| Console | Under 64 MiB, for flash carts limited to that size | `build_console.bat` | `./build_console.sh` |

- The console build compresses many more files, so loading is a bit slower. To hide it, character and stage previews load in the background on the select screens.
- The emulator build also runs on flash carts that take large ROMs, such as the EverDrive-64 Pro and SummerCart64.
- Both write `ssb64asm_extra.z64`: rename it before building the other one.

## Build options

Each build is a profile file: `build_profiles/emulator.yaml` or `console.yaml`.
Edit it, or pass the same name as a flag (`./build.sh --no_dk_rap`).

| Option | Effect |
|---|---|
| `deferred_loading` | Load select screen previews in the background (console) |
| `compression` | Codec per file group: `none`, `vpk0`, `lz4` (fast), `aplib` (smaller), `shrinkler` (smallest, slow) |
| `optimize_extra_stage_dls`, `optimize_remix_stage_dls`, `optimize_vanilla_stage_dls` | Drop wasted drawing commands from stages. Looks the same, on by default |
| `rgba16_clear_images` | 1P clear images at half the size (on by default) |
| `half_clear_images` | Half-resolution clear images, blurrier but smaller |
| `no_clear_images` | Blank clear images |
| `no_dk_rap` | Remove the DK Rap voice, saves 1.2 MB |
| `no_opening_movie` | Remove the unused intro movie, saves 0.7 MB |

The comments in `console.yaml` explain each codec and file group.

To rebuild from scratch, ignore the cache with `SMASHREMIX_NO_CACHE=1`.
