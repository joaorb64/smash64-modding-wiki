---
description: "Portraits, nameplates, stock icons and other menu and HUD images for a Smash 64 character, generated or your own."
---

# Menu and HUD images

*All optional.* Most of these are generated. Drop in your own PNG with the same name to replace one.

![Menu images](menu_images.png)

| File | Size | Where it shows |
|---|---|---|
| `portrait.png` | any | A picture the build turns into the two select-screen portraits |
| `portrait_base.png`, `portrait_flash.png` | 32x32 | The finished portraits (use these instead of `portrait.png`) |
| `nameplate.png` | 72x16 | Name on the character select screen |
| `nameplate_singleplayer.png` | 12 tall | Name in 1P mode |
| `series_logo.obj` | - | 3D series logo, also makes `series_logo.png` and `hud.png` |
| `hud.png` | about 28x26 | Emblem next to the damage percent |
| `stock_icon_0.png`... | about 8x10 | Stock icon, one per costume |
| `1p_clear.png` | 300x220 | Picture on the 1P mode clear screen |

Nameplates are generated from the character's name when the file is missing.

## Stock icons

One per costume, `stock_icon_0.png` to `stock_icon_7.png` for eight costumes:

![Stock icons](stock_icons.png)

A costume without its own icon uses `stock_icon_0.png`. The icons share one 16-color texture,
so use at most 15 different color combinations across costumes.

## Series logo

A flat or 3D model of the logo, facing the front, as `series_logo.obj` (or `.gltf`, `.glb`). Ryu's, opened in Blender:

![Ryu's series logo](series_logo_blender.png)

The build scales it to size and draws the PNGs from it. To start from the Mario logo template:

```
python3 scripts/series_logo.py new extra_characters/MyMario
```

How many triangles? The original logos, as a guide:

| Fighter | Logo triangles |
|---|---|
| Mario, Luigi | 92 |
| Kirby | 58 |
| Donkey Kong | 85 |
| Fox | 95 |
| Captain Falcon | 91 |
| Link | 3 |
| Ness | 219 |
| Pikachu, Jigglypuff | 78 |
| Samus | 40 |
| Yoshi | 99 |
| Median | 85 |

Ryu's logo above is 133.

## Victory theme

Put a MIDI file named `victory_theme.mid` in the folder. It plays on the results screen.
Every channel needs a program change before its first note.
