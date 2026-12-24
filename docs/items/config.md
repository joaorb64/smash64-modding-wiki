# config.yaml

```yaml
files:                           # REQUIRED: the model and its item data
  - [my_item, "08F4", "3FFFC"]
  - [my_item_hitbox, "3FFFC", "0000"]

name: "My Item"
rate: 5

attributes:
  file: my_item_hitbox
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
| `attributes` | Optional | Damage, knockback, size, weight, sounds and so on. Anything left out keeps what's in the file |
| `sounds` | Optional | Sound effects, played with `FGM.<NAME>` |
| `name_images` | Optional | Your own PNGs instead of the generated name images |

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

The names are drawn at build time with the fonts the game used: Myriad for the Item Switch and Training menu, Quartz for the held-item display. A name wider than 86 px takes two lines in the Training menu. A character the font lacks fails the build, so give your own PNGs in `name_images:` then.
