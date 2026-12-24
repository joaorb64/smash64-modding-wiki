---
description: "Export a Smash 64 character from the ROM to a Blender file with ssb64_model, using Mario as the example."
---

# Export a model

Example: Mario, straight from the ROM.

## What you'll need

- [Blender](https://www.blender.org/)
- Your ROM at `smashremix/roms/ssb.rom`

## Make a character folder

```
python3 scripts/ssb64_model/ssb64_model.py new MARIO extra_characters/MyMario
```

This creates a new character that starts as a copy of Mario.

## Export

```
python3 scripts/ssb64_model/ssb64_model.py export extra_characters/MyMario OUT_MARIO
```

This writes `OUT_MARIO/model.blend`, plus the textures and previews. It takes about 20 seconds.

!!! tip
    To only look at a vanilla fighter, export it straight from the ROM:
    `export smashremix/roms/ssb.rom MARIO OUT_MARIO`. To write changes back, you need a character folder like the one above.

## Open it

Open `OUT_MARIO/model.blend` in Blender. Press **N** in the 3D view and pick the **N64** tab.

![Mario in Blender](mario_blend.png)

The N64 Fighter panel is where you work:

![N64 Fighter panel](n64_fighter_panel.png)

| Control | Does |
|---|---|
| High / Low / Skeleton | Switch which model you see |
| Costume | Pick, add or remove costumes |
| Reload Textures | Re-read textures you edited |
| Model parts | Alternate meshes |

Next: [write it back](import.md).
