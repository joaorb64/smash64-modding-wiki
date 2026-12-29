---
description: "Edit a Smash 64 stage model in Blender: the four layers, joints and materials."
---

# Edit the stage

The export shows the stage as **four layers**. Each is a collection of meshes (`L0_j03` is layer 0, joint 3) with one armature for all of them.

| Layer | Drawn | Use |
|---|---|---|
| 0 | First, no depth test | Background (Dream Land's big tree) |
| 1 | With the fighters, depth tested | The stage itself (platforms, ground) |
| 2 | Over everything, no depth test | Foreground |
| 3 | Last, no depth test | Foreground |

Layers 0, 2 and 3 are painted in joint order: later joints cover earlier ones. Layer 1 is depth tested, and its joints carry the collision groups.

![All four layers of Dream Land](dreamland_layers.png)

## The N64 Stage panel

In the **N64** tab, **N64 Stage** lists each layer's joints as a tree in drawing order. Click a joint to see its meshes, animation and collision group.

- **+** on a layer adds a joint.
- **Up / Down** reorder a joint, **Parent** moves it under another, **Remove** deletes it (move its meshes off first).
- **Put Selected Meshes Here** puts meshes on a joint.
- **Remove Layer** removes layer 2 or 3 completely.

Joints are numbered depth first, and the panel renumbers after every edit.

!!! warning "Collision groups"
    Layer 1's joints `1..N` carry collision groups `1..N`. Hazards move or hide a group through its joint, so leave those joints where they are.

## Cameras and preview

The `.blend` has two cameras. The stage's background picture shows behind the model in the match camera.

| Camera | Shows |
|---|---|
| `Game Camera` | The match camera, framing the camera bounds |
| `Stage Select preview` | The 3D preview on the stage select screen |

The export writes `previews/stage_front.png` and `previews/stage_icon.png` (the stage select view, zoomed out a little).
To change the icon view, adjust its camera, save, and run:

```
python3 scripts/ssb64_model/ssb64_model.py preview OUT_DREAMLAND
```

Render with **F12** to see the layers stacked the way the game draws them. The viewport depth tests them together.

## Animation

Animated joints are bones in the **Stage** armature (60 fps). Pose and key them like any Blender animation, then set **Length** and **Loop** in **Bone > N64 Joint Animation**.

Materials can animate too: water flowing, texture scrolling, image flip-books. Each animated value is a property of the material that you key.

## Limits

- `stage.bin` can't be larger than 0x3FFFC bytes (about 256 KB).
- Textures are written inline with the model, so a big texture eats into that budget.
