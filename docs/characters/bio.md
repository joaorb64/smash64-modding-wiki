---
description: "Write the data screen bio, name and games for a Smash 64 character in config.yaml."
---

# Bio and data screen

*Optional.* The data screen shows the character's name, a bio, the games they appear in, and their specials.
Write the text in `config.yaml`. The build draws the images.

```yaml
data_screen:
  bio: "A student of the Shotokan school of karate, Ryu has developed into a pure warrior..."
  works:
    - game: "Street Fighter II"
      platform: "SNES"
    - game: "Super Street Fighter II"
      platform: "SNES"
  specials:
    usp: "Dragon Punch"
    nsp: "Fireball"
    dsp: "Hurricane Kick"
```

![Generated data screen images](datascreen.png)

| Image | From |
|---|---|
| `name.png` | The character's name |
| `bio.png` | `bio` |
| `works.png` | `works` |
| `special_u.png`, `special_n.png`, `special_d.png` | `specials` |

## Draw your own

Put PNGs with those names in a `datascreen/` folder in the character folder. They are used instead.

## Move previews

The data screen also shows the character's moves. Ryu's config lists them under `actions`
(`["JAB", "Ryu.Action.JAB_L", 666]`: type, action, frames).
