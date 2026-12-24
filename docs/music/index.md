---
description: "Add songs to Smash 64 as MIDI files in extra_music, with names in the sound test."
---

# Music

Songs are MIDI files. The build converts them to the game's format, so there is no tool to run.

## Add a song

Make a game folder in `extra_music/`, with a `config.yaml` that names the game, and a `.mid` plus `.yaml` for each song:

```
extra_music/
  sonic3/
    config.yaml          game_name: "Sonic the Hedgehog 3 & Knuckles"
    angel_island.mid
    angel_island.yaml
```

`angel_island.yaml`:

```yaml
name: "Angel Island Zone"        # mandatory: shown in the sound test
random_tournament_profile: "OS.TRUE"   # optional
random_netplay_profile: "OS.TRUE"      # optional
can_toggle: "OS.TRUE"                  # optional
has_title: "OS.TRUE"                   # optional
```

The song is then in the sound test and in the music toggles.

## How the MIDI is read

- Instruments come from the MIDI's program changes. Set the right instrument per track in your editor.
- The song loops automatically.

## Songs for one stage

A stage can carry its own song in its `music/` folder. See [Hazards and music](../stages/hazards-music.md).

## Character victory themes

A character's `victory_theme.mid` is converted the same way.
