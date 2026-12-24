# Testing

## Emulators

- **PC:** [RMG-K](https://github.com/Jay-Day/RMG-K/releases/latest) (also does online with rollback)
- **Android:** Mupen64Plus-AE nightly. The ROM is over 64 MB, so the emulator must support that.

Load `ssb64asm_extra.z64`.

## Build only what you're working on

A full build adds every extra character and stage. To go faster, build one:

| What | Windows | Linux |
|---|---|---|
| One character | `build_single_character.bat Name` | `./build.sh --single_character Name` |
| One stage | `build_single_stage.bat Name` | `./build_single_stage.sh Name` |

Leave out `Name` to pick from a list.

## When it breaks

- Logs are in `build/` (`build.log`, `bass.log`).
- Rebuild from scratch: `SMASHREMIX_NO_CACHE=1 ./build.sh`.
