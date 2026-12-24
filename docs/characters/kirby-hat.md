# Kirby hat

When Kirby inhales your character, he copies the power and wears a hat. The hat is a 3D model, edited like any other.

## Make one

```
python3 scripts/ssb64_model/kirby_hat.py new extra_characters/MyMario/kirby_hat
```

This creates `kirby_hat/kirby_hat.bin`, an empty hat. With it present, Kirby copies the character.

## Edit it

Export the character as usual. It also writes a second file, `OUT_MARIO/kirby_hat/model.blend`: Kirby with the hat on.

```
python3 scripts/ssb64_model/ssb64_model.py export extra_characters/MyMario OUT_MARIO
```

Here is Ryu's, with his headband:

![Kirby wearing Ryu's hat](kirby_hat.png)

- The hat is an object named `part<N>_hi_j02` (and `_lo_` for low detail) in **Model parts**.
- Kirby's body in it is only a reference. The game always uses the original body.
- To hold an item in his hand, add `part<N>_hi_j13` skinned to `joint_13`.

## Write it back

Use [Write Game Files](../blender-tools/import.md), or:

```
python3 scripts/ssb64_model/ssb64_model.py import OUT_MARIO
```

The hat goes into `kirby_hat/kirby_hat.bin` with the character's files.

## Share a hat

Variants can wear another character's hat. In config.yaml:

```yaml
kirby_hat_from: Knuckles
```

## What Kirby does with the power

His copied special moves are code, not model. This is covered later, under moves and code.
