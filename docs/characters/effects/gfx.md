---
description: "Make Smash 64 particle effects (GFX) from PNG frames: emit scripts, events, colors and where to put them."
---

# Effects

An effect (GFX) is a burst of particles. Each particle is a sprite with its own speed, lifetime, size and color.

## Make one

An effect is a folder with a `config.yaml` and its PNGs. Where the folder lives decides who can use it:

| Folder | Name in the game |
|---|---|
| `extra_gfx/<Name>/` | `GFX.<Name>`, for everyone |
| `extra_characters/<Char>/gfx/<Name>/` | `GFX.<Char>_<Name>` |
| `extra_stages/<Stage>/gfx/<Name>/` | `GFX.<Stage>_<Name>` |
| `extra_items/<Item>/gfx/<Name>/` | `GFX.<Item>_<Name>` |

A folder starting with `_` is ignored.

Easiest: copy a folder from `appender/templates/gfx/`:

- `ring_burst`: 8 particles flying outward.
- `fading_spark`: one particle that shrinks and fades.
- `smoke_puff`: grows and fades.
- `debris`: random velocity with gravity.

## A particle

![Orb sprite](../orb.png)

```yaml
emit:                                  # mandatory: one entry per particle
  - script:                            # mandatory
      - velocity: [45, 0, 0]
      - lifetime: 90
      - size: 200.0
      - loop:
          - frame: [orb.png, 3]        # image, frames shown
base_gfx: 0x1C                         # optional
always_loaded: true                    # optional, characters only
```

The script runs top to bottom. `loop` repeats until the lifetime ends. Without it the script plays once and the particle dies.

Common events: `frame`, `wait`, `velocity`, `gravity`, `friction`, `size`, `lifetime`, `color`, `position_rand`, `death_chance`. `size` and `color` can fade: `color: {to: [255,255,255,0], over: 30}`. See `appender/gfx_guide.md` for all of them.

Per-particle options (optional): `format` (`rgba5551` default, `rgba32` for smooth alpha, `ia8`, `i8`), `width`, `height`.

## Use it

In a moveset, a GFX command id is a placeholder. Map it to your effect in the character's `config.yaml`:

```yaml
gfx:
  "1FF": MyBurst      # GFX command 1FF -> GFX.<Char>_MyBurst
```

Assembly can use `GFX.<Name>.ID` directly.

The original game's own effects, with previews, are listed on the [effect command table](../../legacy-tools/characters/gfx.md). Use its ids in a moveset to play them.

## Good to know

- A character's effect textures load with the character. If another character or a stage spawns it, add `always_loaded: true`.
- `base_gfx` picks which vanilla effect routine the GFX borrows. Leave it unless an effect misbehaves.
