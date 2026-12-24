---
description: "Edit how a Smash 64 character leans while shielding, with the shield pose in Blender."
---

# Shield pose

How the body leans while shielding, depending on where the stick points.

![Mario leaning inside the shield bubble](shield_blender.png)

In the Action Editor, two actions control it:

| Action | What it is |
|---|---|
| **Shield** | The pose with the stick pushed all the way. Frame = stick angle in degrees: 0 forward, 90 up, 180 back, 270 down |
| **Shield Neutral** | One frame: the pose with the stick in the center |

The shield itself is **Shield Bubble**, the red sphere above, on the `YRotN` joint, with the fighter's shield size.
Turn on the **Shield** collection to see it. Scale it to change the size.

Edit the poses like any animation, then [write the game files](../../blender-tools/import.md). A new
`shield_pose.bin` is written and `config.yaml` points to it.
