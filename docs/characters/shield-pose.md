# Shield pose

How the body leans while shielding, depending on where the stick points.

In the Action Editor, two actions control it:

| Action | What it is |
|---|---|
| **Shield** | The pose with the stick pushed all the way. Frame = stick angle in degrees: 0 forward, 90 up, 180 back, 270 down |
| **Shield Neutral** | One frame: the pose with the stick in the center |

The shield itself is **Shield Bubble**, a sphere on the `YRotN` joint, with the fighter's shield size.
Scale it to change the size.

Edit the poses like any animation, then [write the game files](../blender-tools/import.md). A new
`shield_pose.bin` is written and `config.yaml` points to it.
