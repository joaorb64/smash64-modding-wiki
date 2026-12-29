---
description: "The Smash 64 stage config.yaml: mandatory and optional keys, spawns, blast zones, camera and Remix 1P."
---

# config.yaml

`new-stage` writes a working one. Only two parts are required:

```yaml
offsets:                       # REQUIRED. Written by the tools, leave them alone
  header: ["0098", "0014"]
  stage: ["01D8", "3FFFC"]
  background: ["269D0", "3FFFC"]

spawn_locations:               # REQUIRED
  default: { p1: [0, 6], p2: [-1397, 906], p3: [1, 1545], p4: [1421, 909] }
  neutral: { p1: [0, 6], p2: [-1397, 906], p3: [1, 1545], p4: [1421, 909] }

name: "My Dream Land"
series: SMASH
hazard_type: "NONE"            # NONE | HAZARDS | MOVEMENT | BOTH
music:
  main: "..."
```

**Required:** `offsets` and `spawn_locations`. Everything else is optional.

| Key | Required? | What it does |
|---|---|---|
| `offsets` | **Required** | Where the file data starts. Written by the tools, leave it alone |
| `spawn_locations` | **Required** | `[x, y]` for P1 to P4, for `default` and `neutral` |
| `name` | Optional | Name on the stage select screen |
| `series` | Optional | Series logo constant, or the folder name if there's a `series_logo.png` |
| `hazard_type` | Optional | `NONE`, `HAZARDS`, `MOVEMENT` or `BOTH` |
| `music` | Optional | `main`, `occasional`, `rare`, `rare2` song IDs (or `-1`) |
| `blast_zones`, `camera_bounds` | Optional | `{top, bottom, left, right}`. Default: the base stage's |
| `light_angle` | Optional | `[pitch, yaw]` in degrees |
| `rebirth` | Optional | `[x, y]` of the revival platform |
| `collision`, `map_objects` | Optional | Rewrite the collision or map objects from YAML |
| `optimize_display_lists` | Optional | On by default: the build drops wasted drawing commands from `stage.bin`. Set `false` if `hazards.asm` writes into a display list |
| `mushroom_kingdom_camera` | Optional | Use Mushroom Kingdom's wider, scrolling camera |
| `files`, `sounds` | Optional | Extra files and sound effects for `hazards.asm` |

Dream Land's start points are not the match spawns: `new-stage` fills `spawn_locations` from them, so adjust them to taste.

!!! note "Remix 1P"
    Stages used by a character's `singleplayer:` setting must exist in the build. A character picks them by name, see [config.yaml for characters](../characters/config.md).
