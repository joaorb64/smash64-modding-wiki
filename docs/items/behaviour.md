---
description: "Write the behaviour of a Smash 64 item in assembly, starting from the Banana Peel example."
---

# Behaviour

An item's code is `BananaPeel.asm`, compiled into `scope Item { scope BananaPeel { ... } }`. It and the template are complete, commented examples, and Remix's own items in `src/items/` show more involved things.

## What the item must define

```
constant SPAWN_ITEM(spawn_)       // creates the item
constant PICKUP_ITEM_INIT(hold_)  // when a fighter picks it up
constant DROP_ITEM(drop_)
constant THROW_ITEM(throw_)
constant PLAYER_COLLISION(0)
item_info_array:                  // ITDesc: id, file, attributes offset, state table
```

## States

An item is a table of **states**, each with its own procs: update, map collision, hit, shield, hop, setoff, reflect, damage. Switch states with `itMainSetStatus`. A proc returns `v0 = TRUE` to destroy the item, so return 0 otherwise.

Per-item memory is `0x350` to `0x35F` of the item's struct.

## Example: Banana Peel

Banana Peel is a throwing item. Its code sets what happens on a thrown hit: an airborne fighter takes the weak hit, but one who was **grounded** when it connected takes the same damage with no knockback and slips, falling onto their back. It's the same states and procs as above, just with different hit reactions.

## Generated for you

Before your code, the build adds:

- `FILES.<NAME>.ptr`: the file's address in RAM, filled at the start of every battle.
- `FGM.<NAME>`: your sounds, played with `jal 0x800269C0` and `a0` = the sound id.
- `NAME.*`: the item's name images.

## Tips

- Never `li` in a branch delay slot (it's two instructions). Use `lui` for float bits.
- Parts: an item that summons interchangeable things can have one sub-folder per part, each with its own `config.yaml` and code. Adding or removing a part is adding or removing its folder.
- Engine routine names and addresses come from the [ssb-decomp-re](https://github.com/VetriTheRetri/ssb-decomp-re) project.
