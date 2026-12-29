---
description: "Create a new Smash 64 stage from Dream Land with ssb64_model new-stage and build it."
---

# New stage

We'll make a stage from **Dream Land**.

## What you'll need

[Setup and build](../getting-started/setup.md) done, and Blender with the N64 tools ([Export a model](../blender-tools/export.md)).

## Create it

```
python3 scripts/ssb64_model/ssb64_model.py new-stage DREAMLAND extra_stages/MyDreamLand
```

This copies Dream Land's `header.bin`, `stage.bin` and `background.bin`, and writes `config.yaml` and `header_reqlist.txt`. The spawn points come from the stage's start markers.

Other base stages: `CASTLE`, `ZEBES`, `JUNGLE`, `SECTOR_Z`, `YOSHIS_ISLAND`, `SAFFRON`, `HYRULE`, `FINAL_DESTINATION`, `MUSHROOM_KINGDOM` and more.
Use the one closest to what you want to build.

## Build it

```
./build.sh --single_stage MyDreamLand
```

Windows: `build.bat --single_stage MyDreamLand`. Load `ssb64asm_extra.z64` and pick it on the stage select screen.
It's a plain copy of Dream Land with no hazards, which is the starting point.

## Edit it

```
python3 scripts/ssb64_model/ssb64_model.py export extra_stages/MyDreamLand OUT_DREAMLAND
```

Open `OUT_DREAMLAND/model.blend`, edit, and write back the same way as a character ([Write it back](../blender-tools/import.md)). Export once, import as often as you like.

![Dream Land in Blender](dreamland_blender.png)

Next: [Edit the stage](model.md), [Collision and camera](collision.md), [config.yaml](config.md).
