---
description: "Edit Smash 64 character animations in Blender: actions, flags, keys, export and import."
---

# Animations

Every animation the fighter plays is a Blender action. [Export your character](../../blender-tools/export.md),
open the `.blend`, and switch to the **Animation** workspace.

!!! warning "Place the item joint first"
    Held items follow the item joint (`joint_13` light, `joint_24` heavy). Move and rotate it **before**
    animating, using the [reference items](reference.md). If you change it later, the item will be
    misplaced in every animation where the character holds one, and you'll have to fix them all.

![Mario's Jab1 in the Animation workspace](animation_workspace.png)

## Look at one

1. Select the armature (`fighter`).
2. In the **Action Editor**, pick an action, for example `Jab1`.
3. Scrub the timeline.

The action name lists every game action that plays it, separated by `|`.
Actions a character doesn't have of its own show the base fighter's, marked with its name in brackets.

## Edit it

Pose the bones and set keys like any Blender animation. Then [write the game files](../../blender-tools/import.md).

- Only animations you changed are written. **Write All (Every Animation)** writes all of them.
- Keys are reduced automatically to the fewest that play the same motion.
- A new animation for an action the character doesn't have yet is saved as `animations/<action>.bin`
  and added to `main.asm` for you.

## The first frame

Most actions never draw frame 0, so the first pose you see in game is frame 1. This includes walking, dashing, turning and damage.

The **N64 Animation** panel tells you when an animation is one of them. Click **Add Skipped First Frame** to fix it:

- Every key moves one frame later, and the first pose is held at frame 0. The animation gets one frame longer.
- With **Frame 0 = frame 1 on export** on, edits to the first pose are copied to frame 0. Turn it off to pose frame 0 yourself.

Special moves depend on the character's code, so they aren't listed.

## Flags

The **N64 Animation** panel shows the action's flags. They say which hidden joints the animation moves
and a few modes. The checkboxes and the hex value change each other.

| Setting | Meaning |
|---|---|
| **Loop** | The animation repeats |
| **Joints added** | Hidden joints this animation moves, like XRotN, TransN, YRotN |
| **Lock Bones Not in This Animation** | Joints that aren't animated stay frozen, as in game |

**TransN** is the bone that moves the character. Turn on its flag (**bit 30, `0x40000000`**, shown as TransN in
*Joints added*) and the game moves the fighter by TransN's translation, like a dash attack going forward.
Without the flag, the body moves but the fighter stays where it is.
For a move that stays in place, like Mario's `Jab1`, you don't need it.

## Other animation files

**Load Animation .bin** opens an animation file from outside the export, for example one made for
another character. **Save Animation .bin** writes the picked action to a file.

!!! note
    After you add or remove joints, write the game files and export again before saving animations.
