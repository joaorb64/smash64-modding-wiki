---
description: "Every field of the Smash 64 item attributes footer: hit, reactions, body and drawing."
---

# Item attributes

Every item has a **footer** of `0x48` bytes in its hitbox file (`..._hitbox.bin`) that holds its stats. The `attributes:` block in the item's [config.yaml](../items/config.md) writes into it at build time. A field you leave out keeps the value in the file.

```yaml
attributes:
  file: my_item_hitbox      # which file holds the footer
  offset: 0x0               # where the footer starts in it
  damage: 4
  size: 160
```

For several footers (one per file), make `attributes:` a list of these blocks. `weight` and `type` accept names. Flags take `0` or `1`.

## Hit

| Field | Meaning |
|---|---|
| `damage` | Damage |
| `angle` | Knockback angle (361 is the Sakurai angle) |
| `knockback_base`, `knockback_scale`, `knockback_weight` | Base, growth and fixed knockback |
| `element` | Hit element (normal, fire, electric...) |
| `shield_damage` | Extra damage to shields |
| `attack_count` | How many hitboxes (0 to 2) |
| `size` | Hitbox diameter |
| `attack_offset0_x/y/z`, `attack_offset1_x/y/z` | Hitbox positions |
| `priority` | Which hit wins when two hitboxes meet |
| `hit_sfx` | Sound on hit |
| `hitstatus` | Whether the item can be hit |

## Reactions

| Field | Meaning |
|---|---|
| `can_setoff` | Clanks with other hitboxes |
| `can_rehit_item`, `can_rehit_fighter` | Hits again after the first hit |
| `can_hop` | Bounces off a fighter |
| `can_reflect` | Reflectors turn it around |
| `can_shield` | Shields block it |
| `is_give_hitlag` | Gives hitlag on a hit |

## Body

| Field | Meaning |
|---|---|
| `weight` | `light` or `heavy` |
| `type` | `melee`, `shoot`, `throw`, `collision` or `other` |
| `hurtbox_offset`, `hurtbox_size` | Where the item can be hit |
| `map_coll` | The stage collision box: `top`, `center`, `bottom`, `width` |
| `vel_scale` | Thrown speed (%) |
| `spin_speed` | Spin |
| `drop_sfx`, `throw_sfx`, `smash_sfx` | Sounds |

## Drawing

| Field | Meaning |
|---|---|
| `is_display_xlu` | Drawn with transparency |
| `is_item_dobjs` | The model is made of display objects |
| `is_display_colanim` | Colour animation is drawn |
