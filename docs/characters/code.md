---
description: "Custom assembly for a Smash 64 character: give actions animations and movesets, replace action code, and use hooks."
---

# Custom code

*Optional.* A character's `main.asm` is assembly, compiled with the build. Use it to give animations and moves to actions, add new actions, or run your own code. Characters that only reuse the original actions don't need to touch it.

!!! note
    This is the advanced part. Start from a character that does something close to what you want (Ryu for specials, projectiles and extra moves) and change it.

## What the build gives you

Your `main.asm` is placed inside a scope named after the character. The build adds:

| Name | Is |
|---|---|
| `File.RYU_ANIM_IDLE` | `animations/idle.bin` |
| `MovesetFile.Jab1` | `moveset/Jab1.bin` (from other files: `Ryu.MovesetFile.Jab1`) |
| `FILES.<NAME>` | an entry from `files:` in `config.yaml` |
| `GFX.<Char>_<Name>` | a [character effect](effects/gfx.md) |

Split big files with `include "./Other.asm"`, like Ryu's `RyuSpecial.asm`.

## Give an action its animation and moveset

Each action has an animation, a moveset and flags. The original actions are edited, and new ones are added after the original ones:

```asm
// the original forward smash
Character.edit_action_parameters(RYU, Action.FSmash, File.RYU_ANIM_SMASHF, MovesetFile.FSMASH, 0x40000000)

// a new action
Character.add_new_action_params(RYU, JAB_H, -1, File.RYU_ANIM_JABH, MovesetFile.ROUNDHOUSE, 0x0)
```

Use `-1` to keep the current value. The flags are the same ones as in [Animations](animation/index.md).

## Change what an action does

An action's code (main loop, physics, collision) is replaced with `Character.edit_action`:

```asm
Character.edit_action(RYU, 0xE4, -1, RyuSpecial.NSP.main, RyuSpecial.NSP.change_direction_, RyuSpecial.NSP.physics_, -1)
```

This is how Ryu's Hadouken [spawns its projectile](effects/projectiles.md).

## Hooks

Run a routine when something happens to the character:

```asm
Character.table_patch_start(on_action_changed, Character.id.RYU, 0x4)
dw my_routine
OS.patch_end()
```

| Hook | When |
|---|---|
| `on_action_changed` | The action changes. `a0` is the character struct, `a1` the new action, `a2` the previous one |
| `on_create` | The fighter is created (not on respawn) |

Prefer these hooks to patching the game's own code, so characters don't affect each other.

## More

The character guide in the repo (`extra_characters_guide.md`) lists every hook, the other move tables and the Kirby copy code.
