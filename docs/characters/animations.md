# Animations

Every animation the fighter plays is a Blender action. [Export your character](../blender-tools/export.md),
open the `.blend`, and switch to the **Animation** workspace.

![Mario's Jab1 in the Animation workspace](animation_workspace.png)

## Look at one

1. Select the armature (`fighter`).
2. In the **Action Editor**, pick an action, for example `Jab1`.
3. Scrub the timeline.

The action name lists every game action that plays it, separated by `|`.
Actions a character doesn't have of its own show the base fighter's, marked with its name in brackets.

## Edit it

Pose the bones and set keys like any Blender animation. Then [write the game files](../blender-tools/import.md).

- Only animations you changed are written. **Write All (Every Animation)** writes all of them.
- Keys are reduced automatically to the fewest that play the same motion.
- A new animation for an action the character doesn't have yet is saved as `animations/<action>.bin`
  and added to `main.asm` for you.

## Flags

The **N64 Animation** panel shows the action's flags. They say which hidden joints the animation moves
and a few modes. The checkboxes and the hex value change each other.

| Setting | Meaning |
|---|---|
| **Loop** | The animation repeats |
| **Joints added** | Hidden joints this animation moves, like XRotN, TransN, YRotN |
| **Lock Bones Not in This Animation** | Joints that aren't animated stay frozen, as in game |

**TransN** is the root motion: a dash attack moving forward is TransN moving in Blender too.
For a move that stays in place, like Mario's `Jab1`, it isn't needed.

## Other animation files

**Load Animation .bin** opens an animation file from outside the export, for example one made for
another character. **Save Animation .bin** writes the picked action to a file.

!!! note
    After you add or remove joints, write the game files and export again before saving animations.
