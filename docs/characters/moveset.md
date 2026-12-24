---
description: "Move scripts for a Smash 64 character: hitboxes, sounds, effects and timing, edited with the Moveset Editor."
---

# Moveset files

*Optional.* A move is a `.bin` file in the character's `moveset/` folder: hitboxes, sounds, effects and timing for one action.

```
MyMario/
  moveset/
    JAB1.bin
    BAIR.bin
    DASH_ATTACK.bin
```

A new character starts as a copy of its base fighter, so every action plays the base's moves
until you give it its own.

## Edit a moveset

Use the **[Moveset Editor](https://github.com/joaorb64/ssb64-moveset-file-editor)**:

1. Open the `.bin` from the `moveset/` folder.
2. Change the hitboxes, timing and events.
3. Save over the same file.

## Use it in code

The build adds each file to the character's `main.asm` scope. Reference one as `MovesetFile.<name>`:

```asm
MovesetFile.BAIR
```

## Sounds and effects

Sound events in a moveset use placeholder ids like `FFF0`. The `sounds` section of
[config.yaml](config.md) says which file each id plays. See [Sounds](sounds.md).
