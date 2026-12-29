---
description: "Run your Smash 64 +Extra build in an emulator, build only one character or stage, and read the build logs."
---

# Testing

## Emulators

- **PC:** [RMG-K](https://github.com/Jay-Day/RMG-K/releases/latest) (also does online with rollback)
- **Android:** [Joey64](https://github.com/JoeysRetroHandhelds/Joey64)

Load `ssb64asm_extra.z64`. The default build is over 64 MiB, so use an emulator that takes large ROMs.

## Build only what you're working on

A full build adds every extra character and stage. To go faster, build one:

| What | Windows | Linux |
|---|---|---|
| One character | `build_single_character.bat Name` | `./build.sh --single_character Name` |
| One stage | `build.bat --single_stage Name` | `./build.sh --single_stage Name` |

`build_single_character.bat` asks for the name if you leave it out.

## What the build writes

The build never edits your files. It generates its own copies under `build/`:

- **`main.asm`:** your character's `main.asm` is wrapped in a scope named after it, with generated code added: a `MovesetFile` scope for your moveset files, animation names (`File.<CHAR>_ANIM_<NAME>`), charge smash data, and so on. Open `build/extra_characters/<Name>/main.asm` to see what the game really gets.
- **Logs:** `build.log` (what was added, with file IDs) and `build.warnings.log` (only the warnings), in `build/extra_characters/<Name>/`. Stages, items and songs have their own logs in their `build/` folders.
- **Other output:** the processed `config.yaml`, `main_reqlist.txt` / `character_reqlist.txt` and the final `.bin` files, handy to check what was packed.

## When it breaks

- Check the logs above first, then `bass.log` in `build/`.
- Rebuild from scratch: see [Build options](setup.md#build-options).
