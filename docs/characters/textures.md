---
description: "Edit Smash 64 character textures and add costumes as PNG files, then reload them in Blender."
---

# Textures and costumes

Every texture is a PNG in `OUT_MARIO/textures/`. Edit it in any image editor, then click **Reload Textures** in Blender.

| File | What |
|---|---|
| `mat_000.png` | The image as costume 0 shows it |
| `mat_000_pal1.png` | Costume 1's colors (`pal2`, `pal3`...) |
| `mat_003_img1.png` | An alternate image, like a facial expression |

## Recolor a costume

Each costume is a palette. The five costumes of Mario's overalls cap:

![Mario's palettes](costume_palettes.png)

Open `mat_000_pal1.png`, change the colors, save, and **Reload Textures**.
You only recolor. Each image keeps 16 colors.

## Add a costume

In the N64 Fighter panel, click **Add (copy 0)**. It copies the costume that's showing and makes new `_pal` files to recolor. **Remove Last** undoes it.

## Facial expressions

Expressions are alternate images of the same texture. Mario's eye:

![Mario's expressions](expressions.png)

Edit `mat_003_img1.png` to redraw one. **Add** in the *Alternate textures* panel makes a new one. A moveset event picks it in game.

## Size limits

Texture memory is small. Use powers of two:

| Format | Max size |
|---|---|
| CI4 (16 colors) | 64x64 |
| CI8 (256 colors) | 64x32 |
| RGBA16 (full color) | 64x32 |

Transparent pixels (alpha under 50%) are cut out.
