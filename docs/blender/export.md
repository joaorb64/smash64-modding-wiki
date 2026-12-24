# Export a model

Example: Mario, straight from the ROM.

## What you'll need

- [Blender](https://www.blender.org/)
- Your ROM at `smashremix/roms/ssb.rom`

## Export

```
python3 scripts/ssb64_model/ssb64_model.py export smashremix/roms/ssb.rom MARIO OUT_MARIO
```

This writes `OUT_MARIO/model.blend`, plus the textures and previews. It takes about 20 seconds.

!!! tip
    Characters already in your repo work too: `export extra_characters/Ryu OUT_RYU`.
    Stages and items use the same command, see their pages.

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
