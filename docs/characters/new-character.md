---
description: "Create a new Smash 64 character from a copy of Mario with ssb64_model and build it into a ROM."
---

# New character

Start from a copy of Mario, then change it step by step.

## Create it

```
python3 scripts/ssb64_model/ssb64_model.py new MARIO extra_characters/MyMario --name "My Mario"
```

This makes `extra_characters/MyMario` with Mario's model, moves and animations:

```
MyMario/
  config.yaml
  main.bin
  character.bin
  main_reqlist.txt
  main.asm
```

## config.yaml

The file is short:

```yaml
definitions:
  base_character: MARIO   # moves and animations come from this fighter
  select_pose: 4

name: "My Mario"
num_costumes: 5
```

| Key | Meaning |
|---|---|
| `base_character` | The vanilla fighter this one copies |
| `name` | Name shown in the menus |
| `num_costumes` | How many costumes (see [Models](../blender-tools/export.md)) |
| `offsets`, `files` | Written by the tools. Leave them alone |

## Build and play

```
./build.sh --single_character MyMario
```

A single-character build takes under a minute. Load `ssb64asm_extra.z64`. **My Mario** is on the character select screen and plays like Mario.

!!! note
    Portraits, name plate and series logo are generated for you. You can replace them later.

## Next

Change the look: [export the model](../blender-tools/export.md), edit it, [write it back](../blender-tools/import.md).

!!! warning "Check the item joint before animating"
    Place and rotate the item joint (`joint_13` light, `joint_24` heavy) using the [reference items](animation/reference.md) first. If you change it later, the item will be misplaced in every animation where the character holds one.
