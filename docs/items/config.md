---
description: "The Smash 64 item config.yaml: mandatory and optional keys, attributes and name images."
---

# config.yaml

```yaml
files:                           # REQUIRED: the model and its item data
  - [banana, "08F4", "3FFFC"]
  - [banana_hitbox, "3FFFC", "0000"]

name: "Banana Peel"
rate: 5

attributes:
  file: banana_hitbox
  weight: light                  # light | heavy
  type: throw                    # melee | shoot | throw | collision | other
  damage: 8
  size: 200
  map_coll: { top: 80, center: 0, bottom: -50, width: 100 }
```

**Required:** `files:` (the item's asm uses them). Everything else is optional, and a config with only `files:` builds.

| Key | Required? | What it does |
|---|---|---|
| `files` | **Required** | The model and item data `.bin` files, `[name, tableOffset, resourceOffset]` |
| `name` | Optional | Name on the Item Switch and in Training mode |
| `training_name` | Optional | Training menu text, with `\n` to pick the line split |
| `rate` | Optional | Spawn weight on every stage (Remix's items use 5) |
| `attributes` | Optional | (all fields in [Item attributes](../reference/item-attributes.md)) Damage, knockback, size, weight, sounds and so on. Anything left out keeps what's in the file |
| `sounds` | Optional | Sound effects, played with `FGM.<NAME>` |
| `name_images` | Optional | Your own PNGs instead of the generated name images |

## Code, toggles and music

*Optional.* Keep everything an item needs in its folder:

| File | What it is |
|---|---|
| `global.asm` | Top-level code, outside the item's scope: patches, [damage types](../characters/damage-types.md) |
| `css_toggles/<Toggle>.asm` | Character select menu items, as in `extra_toggles/css/` |
| `music/<song>.yaml` + `.mid` or `.bin` | Songs, like a stage's `music/`, with `game:` and `game_name:` |

Don't name any other file `<sub>/<sub>.asm`. The build reads that as an item part.

## Attributes

| Field | Meaning |
|---|---|
| `weight` | `light` or `heavy` |
| `type` | `melee`, `shoot`, `throw`, `collision` or `other` |
| `damage`, `angle`, `knockback_scale`, `knockback_base` | The thrown hit |
| `size` | Hitbox diameter |
| `can_reflect`, `can_shield`, `can_setoff`, `can_hop` | How it reacts to shields, reflectors, clanks and bounces |
| `vel_scale`, `spin_speed` | Thrown speed (%) and spin |
| `hit_sfx`, `drop_sfx`, `throw_sfx`, `smash_sfx` | Sound ids |
| `map_coll` | The collision box: `top`, `center`, `bottom`, `width` |

## Name images

The names are drawn at build time with the fonts the game used: Myriad for the Item Switch and Training menu, Quartz for the held-item display. A name wider than 86 px takes two lines in the Training menu. A character the font lacks fails the build, so give your own PNGs in `name_images:` then:

```yaml
name_images:
  item_switch: item_switch.png     # up to 112 x 12, white text on transparent
  training: training.png           # up to 100 x 19
  training_hud: training_hud.png   # up to 100 x 16
```

The generated ones are written to `build/extra_items/<Name>/name_*.png` on every build, a good starting point to edit.
