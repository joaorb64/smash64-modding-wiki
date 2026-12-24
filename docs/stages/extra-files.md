---
description: "Load extra models, item data and sounds in a Smash 64 stage, with Suzaku Castle's signs as the example."
---

# Extra files and items

A stage can carry more than its three main files: models, item data and sounds that `hazards.asm` loads and uses. We'll look at **Suzaku Castle**, whose two breakable signs are an extra model spawned as items.

## What's in the folder

```
SuzakuCastle/
  config.yaml
  hazards.asm            the sign code
  sign.bin               the sign model
  sign_hitbox.bin        its item data (size, no hurtbox)
  sign_hitbox_reqlist.txt
```

## Declare the files

In `config.yaml`, `files:` lists each extra `.bin` in the folder:

```yaml
files:
  - [sign, "049C", "3FFFC", { footer: sign_hitbox }]
  - [sign_hitbox, "3FFFC", "0040"]
```

Each entry is `[name, tableOffset, resourceOffset]`. `footer:` ties the model to the item data that goes with it. Optional `<name>_reqlist.txt` files are used if present.

The build gives `hazards.asm` constants for each file: `FILES.SIGN.id`, `FILES.SIGN.ptr`, and the offsets found inside the model (textures, objects, sprites).

## Load them

In the stage's `setup:` in `hazards.asm`:

```
resolve_stage_file(FILES.SIGN_HITBOX.id, FILES.SIGN_HITBOX.ptr)
resolve_stage_file(FILES.SIGN.id, FILES.SIGN.ptr)
```

This loads the file and stores its address in `.ptr`. Then spawn what you need: Suzaku's signs are items spawned at two positions, which break when a fighter is knocked into them, then fade back in after 15 seconds.

To load a file together with the stage, put `${SIGN}` in `header_reqlist.txt`.

## Edit the model

Models are edited in Blender like the stage itself, by naming the file:

```
python3 scripts/ssb64_model/ssb64_model.py export extra_stages/SuzakuCastle sign OUT_SIGN
```

![The sign and its collision size in Blender](suzaku_sign.png)

The diamond is the item's collision size, which you can edit like a fighter's ECB. Write it back with **Write Game Files**, which writes into the `SuzakuCastle` folder.

## Sounds

`sounds:` works like a character's: each key is a `sounds/<name>.wav` (or `.aifc`) in the stage folder, converted at build time. It becomes `FGM.<NAME>` in `hazards.asm`, played with `jal FGM.play_`. See [Sounds](../characters/sounds.md) for the settings.

```yaml
sounds:
  custom_sfx: { sample_rate: 16000, fgm_type: VOICE }
```
