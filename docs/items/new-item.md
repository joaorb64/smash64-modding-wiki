# New item

## What you'll need

[Setup and build](../getting-started/setup.md) done, and Blender with the N64 tools.

## Create it

The project has a working template, `_ExampleItem`: a throwable item that falls, lands, can be picked up, hits when thrown, bounces off fighters and shields, can be reflected and breaks after 3 hits. Copy it under a new name:

```
python3 scripts/new_from_template.py extra_items/_ExampleItem extra_items/MyItem
```

Use a CamelCase name. It becomes the item's code scope, so it must be unique among items. Folders starting with `_` are skipped by the build, so the template itself never ends up in the game.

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
| What it does | `MyItem.asm`, see [Behaviour](behaviour.md) |
| Sounds | `sounds/*.wav` listed under `sounds:` |

### The model

```
python3 scripts/ssb64_model/ssb64_model.py export extra_items/MyItem my_item OUT_MYITEM
```

Open `OUT_MYITEM/model.blend`, edit, then **Write Game Files** (it writes into `MyItem`) or:

```
python3 scripts/ssb64_model/ssb64_model.py import OUT_MYITEM
```

![The template item in Blender, with its collision box](item_blender.png)

The diamond is the item's collision box, which you edit like a fighter's [ECB](../characters/rig.md). The template's model is a flat sprite. A real 3D model needs `BILLBOARD` set to 0 in the asm.

If the import prints a new chain head, copy it into the first `files:` entry in `config.yaml`.

Next: [config.yaml](config.md), [Behaviour](behaviour.md).
