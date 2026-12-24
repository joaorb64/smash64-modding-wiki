# config.yaml

Every character folder has a `config.yaml`. `new` writes a working one. Here is Ryu's, shortened (only two parts are required):

```yaml
offsets:                       # REQUIRED. Written by the tools, leave them alone
  main: ["035C", "0000"]
  character: ["0004", "3FFFC"]

definitions:
  base_character: CAPTAIN      # REQUIRED: the fighter it is based on
  variant_type: NA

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
| `singleplayer` | Optional | The three 1P stages |
| `attributes` | Optional | Jump height, gravity, speeds and so on. Default: the base fighter's |
| `files` | Optional | Extra binary files, such as a projectile's hitbox and graphics |
| `sounds` | Optional | Sound names, see [Sounds](sounds.md) |
| `data_screen` | Optional | Bio, works and specials, see [Bio](bio.md) |
| `shield_pose` | Optional | Written by the tools when you edit the shield pose |

## Full list

The complete reference is `extra_characters_guide.md` in the +Extra repo.
