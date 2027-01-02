---
description: "Custom damage types for Smash 64: your own hit spark, color flash, hitlag and on-hit code for characters, items and stages."
---

# Damage types

*Optional.* Make your own kind of hit, with its own spark, color flash, hitlag or code. It works for characters, items and stages.

## Declare one

At the top of `main.asm`, outside any scope:

```asm
DamageTypes.add_fixed(ICE_TRAP, 0x50)
DamageTypes.set_spark(ICE_TRAP, DamageTypes.SPARK.ELECTRIC)
DamageTypes.set_color_scripts(ICE_TRAP, DamageTypes.ICE_COLORS)
DamageTypes.set_hitlag(ICE_TRAP, 0x3FC0)    // 1.5x
```

- `add_fixed(NAME, id)`: you pick the id, `0x50`-`0x8F`. Use it for moveset `.bin` files.
- `add(NAME)`: takes the next free id. Enough for `.asm` code.

A new type behaves like a normal hit until you change it.

## Use it

| On | How |
|---|---|
| Moveset hitbox | `E00Y00ZZ` after the hitbox command (`Y` hitbox, `ZZ` type). `E01000ZZ` sets all of them |
| Hitbox in `.asm` | `DamageTypes.HITBOX(0, ICE_TRAP)` or `DamageTypes.ALL_HITBOXES(ICE_TRAP)` |
| Projectile | `DamageTypes.set_projectile(projectile_id, ICE_TRAP)` |
| Item | `DamageTypes.set_item(item_id, ICE_TRAP)` |

## What you can set

| Macro | Changes |
|---|---|
| `set_spark` | Hit spark: `NORMAL`, `SLASH`, `FIRE`, `ELECTRIC`, `COIN`, `SHADOW`, or your routine |
| `set_color`, `set_color_scripts` | Color flash on the victim |
| `set_screen_flash` | Screen flash on very strong hits |
| `set_hitlag` | Hitlag multiplier. One set on the hitbox or projectile wins |
| `set_status` | Code that runs instead of knockback |
| `set_on_hit` | Code that runs after a damaging hit |

Throws don't run `set_status` or `set_on_hit`.

`DamageTypes.asm` in `extra_imports/` documents every option and ends with a full example.
Custom damage types were added by FraySSB.
