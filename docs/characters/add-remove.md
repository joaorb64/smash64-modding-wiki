---
description: "Add or remove joints, costumes, textures and model parts on a Smash 64 character in Blender."
---

# Add or remove parts

Everything here is in the **N64** tab of the 3D viewport (N panel). Then [write the game files](../blender-tools/import.md).

![The N64 Fighter panel](animation/n64_fighter_panel_full.png)

## Joints (bones)

Select a bone, open **Bone > N64 Joint**.

- **Add Joint:** adds a child joint under the selected bone, starting at its head. Move it in Edit Mode.
- **Put Selected Meshes Here:** select meshes first. They become the joint's body piece, copied into every costume.
- **Remove Joint:** removes the joint and everything under it (meshes, weights, hurtboxes).

Joints are numbered depth first, so later joints shift up by one. Limits: 33 joints, 27 hidden parts.
A new joint doesn't move until an animation does.

## Costumes

**Costume > Add (copy N)** copies the costume that's showing. **Remove Last** removes the newest one.
Details in [Textures and costumes](textures.md).

## Textures

- **Alternate textures > Add** adds an image (for expressions and the like). **Remove Last Added** removes one you added.
- **Reload Textures** reloads edited PNGs.
- A material with a single image gets a second one on the first **Add**.

A moveset event picks the image in game.

## Model parts

Pieces a move can swap in, like a held weapon or the [Kirby hat](kirby-hat.md).

- **Add (copy body)** under **Model parts** makes the next variant of the joint. The first one makes variant 0 (a copy of the body) plus variant 1 to edit.
- **X** removes the last variant only. The others keep their numbers.
- Variant 0 must look like the body: the game goes back to it.

Moves that picked a removed variant need fixing by hand.
