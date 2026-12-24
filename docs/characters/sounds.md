# Sounds

Put `.wav` files in the character's `sounds/` folder. The build converts them to the game's format.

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

## Sample rate

Sounds play at 16 kHz by default. For a different rate:

```yaml
sounds_special:
  "FFE7":
    sample_rate: 22050
```
