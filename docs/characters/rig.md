---
description: "Joints and hurtboxes of a Smash 64 character: edit joint attributes and hurtbox shapes in Blender."
---

# Joints and hurtboxes

## Hurtboxes

The boxes that opponents hit. Turn on the **Hurtboxes** collection in the outliner.

![Hurtboxes (left) and the ECB (right)](animation/hurtboxes_ecb.png)

- Select a bone and open **Bone > N64 Hurtboxes** to add, remove or edit its boxes.
- Move and scale a box in the viewport. A box can't rotate against its joint.
- A box's placement (low, mid, high) decides the hit reaction.
- Up to 11 boxes.

## ECB

The diamond the fighter uses for floors, walls and ceilings. Turn on the **ECB** collection and
move its three vertices, or edit **Top / Center / Bottom / Width** in **Object > N64 Game Data**.

- Bottom is where the fighter stands.
- Top hits ceilings.
- The sides, at the center height, hit walls.

## Joints

Select a bone and open **Bone > N64 Joint** to see what the game uses it for: item hands,
foot IK, effects, expressions and so on. Special joints are colored in the viewport.

| Setting | Meaning |
|---|---|
| Created With the Fighter | Off: the joint exists only while an animation turns it on (a hidden part) |
| Animation Lock | The game freezes this joint in animations that don't animate it |
| Translate Scale | Scales how far the joint's animation moves it |

**Add Joint** and **Remove Joint** are in the same panel. Removing a joint also removes
everything under it: its meshes, vertex groups and hurtboxes.

Limits: 33 joints, 27 hidden parts.

## Joint flags

**Bone > N64 Joint Flags** works on fighter, item and stage joints.

| Flag | Effect |
|---|---|
| Billboard | Faces the camera. The only one fighters read |
| Billboard, Spinning | Faces the camera, still turns and scales |
| Camera Yaw Only | Follows the camera's left-right turn (untested) |
| Camera Pitch Only | Follows the camera's tilt (untested) |

- Model a billboard flat, as seen from the side view: Blender +Z is screen right, -Y is screen up.
- On a fighter, a billboard is drawn at its parent's joint. Move the parent to place it.
- Blender doesn't turn billboards toward the camera.

## Electric skeleton

The skeleton shown when the fighter is shocked. Pick **Skeleton** under Detail in the N64 Fighter panel.
**Add** makes one from a copy of the body, **Add piece** puts a piece on the selected joint.
