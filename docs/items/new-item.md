---
description: "Create a new Smash 64 item, using Banana Peel as the example, with its generated menu name images."
---

# New item

We'll use **Banana Peel** as the example: a finished item that behaves like Ultimate's. A thrown peel hits weakly, and a fighter who was on the ground when it connected slips instead.

## What you'll need

[Setup and build](../getting-started/setup.md) done, and Blender with the N64 tools.

## Create it

The project has a working template, `_ExampleItem`: a throwable item that falls, lands, can be picked up, hits when thrown, bounces off fighters and shields, can be reflected and breaks after 3 hits. Copy it under a new name:

```
python3 scripts/new_from_template.py extra_items/_ExampleItem extra_items/BananaPeel
```

Use a CamelCase name (`BananaPeel`, for example). It becomes the item's code scope, so it must be unique among items. Folders starting with `_` are skipped by the build, so the template itself never ends up in the game.

## Build it

```
./build.sh
```

It's ON by default with the template's spawn rate. In Training mode, the item menu spawns it on demand. A build of one stage or character includes your items too, so those are faster.

## Edit it

| What | Where |
|---|---|
| Name | `name:` in `config.yaml` |
| Damage, knockback, size, weight, sounds | `attributes:` in `config.yaml` |
| Model and collision box | Blender, below |
| What it does | `BananaPeel.asm`, see [Behaviour](behaviour.md) |
| Sounds | `sounds/*.wav` listed under `sounds:` |

### The model

```
python3 scripts/ssb64_model/ssb64_model.py export extra_items/BananaPeel banana OUT_BANANA
```

Open `OUT_BANANA/model.blend`, edit, then **Write Game Files** (it writes into `BananaPeel`) or:

```
python3 scripts/ssb64_model/ssb64_model.py import OUT_BANANA
```

![Banana Peel in Blender, with its collision box](item_blender.png)

The diamond is the item's collision box, which you edit like a fighter's [ECB](../characters/rig.md). Banana Peel's model is a flat sprite that always faces the camera. A real 3D model needs `BILLBOARD` set to 0 in the asm.

If the import prints a new chain head, copy it into the first `files:` entry in `config.yaml`.

## The names

On the Item Switch screen and in Training mode your item's name is drawn with the game's own fonts. You don't make these, the build does:

![Generated name images for Banana Peel](name_images.png)

From top to bottom: the Item Switch row, the Training mode menu, and the Training held-item display. They're saved as `name_item_switch.png`, `name_training.png` and `name_training_hud.png` in `build/extra_items/<Name>/`, so you can check them. To use your own, see [name images](config.md#name-images).

Next: [config.yaml](config.md), [Behaviour](behaviour.md).
