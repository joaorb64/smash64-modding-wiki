---
description: "Add sounds and voices to a Smash 64 character with .wav files and ids in config.yaml."
---

# Sounds

*Optional.* Put `.wav` files in the character's `sounds/` folder. The build converts them to the game's format.

```
Ryu/
  sounds/
    PUNCH_S.wav
    HADOUKEN.wav
```

## Give each sound an id

In `config.yaml`, map an id to a file name (without the extension):

```yaml
sounds:
  "FFF0": PUNCH_S
  "FFF9": HADOUKEN
```

Then use that id in a moveset sound event, in the [Moveset Editor](https://github.com/joaorb64/ssb64-moveset-file-editor).
The build swaps it for the real sound id.

## Voices

Some sounds are picked by the game itself. Set them under `attributes`:

```yaml
attributes:
  damaged_fgm: "FFE1"
  death_fgm: "FFE8"
  star_ko_fgm: "FFE2"
```

## Sound settings

Change how a sound is made with `sounds_special`, by the same id:

```yaml
sounds_special:
  "FFE7":
    sample_rate: 22050
    loop: true
```

| Key | Default | Meaning |
|---|---|---|
| `sample_rate` | 16000 | Playback rate in Hz |
| `fgm_type` | `VOICE` | Kind of sound (voice, effect...) |
| `reverb` | 0 | Reverb amount |
| `loop` | false | Repeat the whole sound until it is stopped |
| `length` | auto | How long the game plays it, in frames |

## Looping sounds

With `loop: true` the sound repeats forever, so something has to stop it: play it with moveset command `0x3C`
(it stops when the action changes) or stop it yourself with command `0x40`.

## Shared sounds

If two characters (or stages) use the same sound with the same settings, the build stores it once.
