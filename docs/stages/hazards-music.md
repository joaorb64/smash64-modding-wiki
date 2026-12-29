---
description: "Add hazards with hazards.asm and songs to a Smash 64 stage."
---

# Hazards and music

## Hazards

Put code in `hazards.asm` in the stage folder and set `hazard_type`. It's compiled into `scope <FOLDER>_HAZARDS` and its `setup:` function runs when the stage loads. Without the file the stage has no hazards.

- Files in `files:` become `FILES.<NAME>` constants, and `sounds:` become `FGM.<NAME>`.
- Hazards move or hide collision by animating or toggling a layer 1 joint.
- `extra_stages/BattleHarbor` is a small example.

### Tint the fighters

A hazard can give each fighter its own tint, for lighting effects like a passing shadow. Every frame:

1. Set `CharEnvColor.fighter_tint` to 1.
2. Write an RGBA color with alpha `FF` to the fighter's `fog_color` (player struct `0x0A8C`).

Don't set `is_use_fogcolor`: models with custom display lists (Kazooie's wings) would lose them.

## Music

The stage's `music:` names songs by ID. A song can live in the stage folder, so the folder is complete on its own:

```
MyDreamLand/music/my_song.mid
MyDreamLand/music/my_song.yaml
```

`my_song.yaml` holds the name and game shown in the sound test:

```yaml
game_name: "My Game"
name: "My Song"
```

Use it in the stage as `music: { main: "MYGAME_MY_SONG" }`. See [Sounds](../characters/sounds.md) for how MIDI is converted.
