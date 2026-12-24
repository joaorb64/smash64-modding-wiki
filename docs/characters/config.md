# config.yaml

Every character folder has a `config.yaml`. `new` writes a working one. Here is Ryu's, shortened:

```yaml
offsets:                       # written by the tools, leave them alone
  main: ["035C", "0000"]
  character: ["0004", "3FFFC"]

definitions:
  base_character: CAPTAIN      # the fighter it is based on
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

| Key | What it does |
|---|---|
| `definitions.base_character` | Where the moves, animations and physics start |
| `name`, `results` | Name in the menus and on the results screen |
| `num_costumes` | Costume count, if the file does not say (the Blender import keeps it in sync) |
| `singleplayer` | The three 1P stages |
| `attributes` | Jump height, gravity, speeds and so on |
| `files` | Extra binary files, such as a projectile's hitbox and graphics |
| `sounds` | Sound names, see [Sounds](sounds.md) |
| `data_screen` | Bio, works and specials, see [Bio](bio.md) |

## Full list

The complete reference is `extra_characters_guide.md` in the +Extra repo.
