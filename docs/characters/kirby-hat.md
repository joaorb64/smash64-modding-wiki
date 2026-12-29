---
description: "Give your Smash 64 character a Kirby copy-ability hat: edit the hat model and set what Kirby gets."
---

# Kirby hat

*Optional.* When Kirby inhales your character, he copies the power and wears a hat. The hat is a 3D model, edited like any other.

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

Here is Mario's cap on Kirby, as in the original game:

![Kirby wearing Mario's cap in Blender](kirby_hat.png)

- The hat is an object named `part<N>_hi_j02` (and `_lo_` for low detail) in **Model parts**.
- Kirby's body in it is only a reference. The game always uses the original body.
- To hold an item in his hand, add `part<N>_hi_j13` skinned to `joint_13`.

A hat whose colors are the same in every costume keeps them on the extra Kirby costumes Remix adds.

## Write it back

Use [Write Game Files](../blender-tools/import.md), or:

```
python3 scripts/ssb64_model/ssb64_model.py import OUT_MARIO
```

The hat goes into `kirby_hat/kirby_hat.bin` with the character's files.

To preview how the game will draw it:

```
python3 scripts/ssb64_model/kirby_hat.py preview extra_characters/MyMario/kirby_hat/kirby_hat.bin hat.png
```

![Preview of the hat](kirby_hat_game.png)

## Variants can copy the hat

If several characters use the same hat (variants of one fighter), give each its own copy of `kirby_hat.bin`.
The build stores identical files only once, so the ROM doesn't grow.
Each folder stays self-contained: delete any of them and the others still work.

## What Kirby does with the power

His copied special moves are code, not model. This is covered later, under moves and code.
