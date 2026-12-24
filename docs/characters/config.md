---
description: "The Smash 64 character config.yaml: which keys are mandatory, which are optional, and what each one does."
---

# config.yaml

Every character folder has a `config.yaml`. `new` writes a working one. Here is Ryu's, shortened (only two parts are required):

```yaml
offsets:                       # REQUIRED. Written by the tools, leave them alone
  main: ["035C", "0000"]
  character: ["0004", "3FFFC"]

definitions:
  base_character: CAPTAIN      # REQUIRED: the fighter it is based on
  variant_type: NA             # needed to appear in Remix 1P

name: "Ryu"

singleplayer:                  # stages for the 1P mode
  stage1: "STAGE_SUZAKUCASTLE"
  stage2: "STAGE_BATTLEHARBOR"
  stage3: "BATTLEFIELD"

attributes:                    # stats that differ from the base fighter
  base_jump_height: 38
  gravity: 3.6

files: [...]                   # extra files, like projectiles
sounds: {...}                  # see Sounds
data_screen: {...}             # see Bio
```

**Required:** `offsets` and `definitions.base_character`. `new` writes both. Everything else is optional.

| Key | Required? | What it does |
|---|---|---|
| `offsets` | **Required** | Where the file data starts. Written by the tools, leave it alone |
| `definitions.base_character` | **Required** | Where the moves, animations and physics start |
| `name` | Optional | Name in the menus. Default: the folder name |
| `num_costumes` | Optional | Costume count. Default: 8, so set it if you have fewer. The Blender import keeps it in sync |
| `results` | Optional | Name on the results screen |
| `definitions.variant_type` | Optional | Set `NA` for a normal character. Needed for it to be an opponent in Remix 1P. Default `SPECIAL`: not in 1P |
| `singleplayer` | Optional | The three Remix 1P stages. Only used with `variant_type: NA`. Default: Dream Land |
| `attributes` | Optional | Jump height, gravity, speeds and so on. Default: the base fighter's |
| `files` | Optional | Extra binary files, such as a projectile's hitbox and graphics |
| `sounds` | Optional | Sound names, see [Sounds](sounds.md) |
| `data_screen` | Optional | Bio, works and specials, see [Bio](bio.md) |
| `shield_pose` | Optional | Written by the tools when you edit the shield pose |

## Full list

The complete reference is `extra_characters_guide.md` in the +Extra repo.
