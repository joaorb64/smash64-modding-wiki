---
description: "Make a Smash 64 projectile from sprite frames and a hitbox YAML with projectile_builder.py."
---

# Projectiles

A projectile is a few sprite frames plus a hitbox. A script turns them into two files the character loads.

## What you'll need

- 2D frames, as `.bmp` or `.png` (e.g. 16x16).
- A small YAML spec.

## Build the files

From the +Extra folder, using the spinning shuriken from `templates/shuriken_projectile/`:

![Shuriken frames](../shuriken_frames.png)

```bash
python3 appender/scripts/projectile_builder.py templates/shuriken_projectile/shuriken_projectile.yaml
```

```yaml
output_gfx: OUT_MARIO/fireball_gfx.bin       # mandatory
output_hitbox: OUT_MARIO/fireball_hitbox.bin # mandatory
frames:                                      # mandatory
  - OUT_MARIO/fireball1.bmp
  - OUT_MARIO/fireball2.bmp
frame_wait: 3                                # optional: frames per image, or a list
hitbox:                                      # mandatory
  size: 200
  angle: 361
  damage: 6
  knockback_base: 20
  knockback_scale: 25
  sfx: 28
```

The template lists every `hitbox:` field: element, shield damage, priority, and whether it can be reflected, absorbed or shielded. Copy it and change what you need.

## Add them to the character

Copy both `.bin` files into the character folder and list them under `files:` in `config.yaml`. Ryu's Hadouken:

```yaml
files:
  [
    ["hadouken_hitbox", "3FFFC", "0000"],
    ["hadouken_gfx", "0058", "3FFFC"],
  ]
```

`files:` is optional. Add `tag_team_preloads: ["hadouken_hitbox"]` only if the character is used in Tag Team.

## Spawn it

The projectile is spawned by the special move's code (see Ryu's `RyuSpecial.asm`), then moved and hit like any item. The moveset only triggers the move. This part is assembly, so start from the Ryu files.

!!! note
    A projectile is only in memory while its character is loaded.
