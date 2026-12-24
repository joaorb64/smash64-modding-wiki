---
description: "Edit Smash 64 stage collision in Blender: groups, ledges, drop-through lines and the debug render."
---

# Collision and camera

The export has **Collision** and **Stage objects** collections next to the model.

![Dream Land's collision, spawns and bounds](dreamland_blender.png)

## Collision

**Collision > Group N** is one edge mesh per collision group. Select it and edit it like a mesh of edges. In Edit Mode, the **N64 Collision** panel shows and sets each edge's type and flags.

| Colour | Edge |
|---|---|
| Green | Floor |
| Red | Ceiling |
| Blue / orange | Right / left wall |
| Dashed | Drop-through (platform) |
| Circle | Vertex, ledge rings |

- **Add Collision Edge** adds an edge.
- The group buttons move edges between groups.
- Work on the game's plane (front view, Blender `y = 0`).
- At most **6 groups**.

## Stage objects

| Object | What |
|---|---|
| Map objects | Player starts, item spawns, the rebirth platform and others |
| Spawn locations | Where fighters start a match (`default` and `neutral`) |
| Bounds | Blast zones and camera bounds: rectangles you scale or edit point by point |

## Check it: the debug render

Every build draws your stage's collision from the final files and writes the pictures to `build/extra_stages/<Name>/`. No Blender needed.

![collision_layout.png for Dream Land](collision_layout.png)

| File | Shows |
|---|---|
| `collision_layout.png` | Everything: collision groups, map objects, blast zone and camera bounds, on a 1000-unit grid |
| `collision_layout_noobjects.png` | Collision only |
| `collision_layout_objects.png` | Map objects only (starts, item spawns, rebirth, 1P positions) |
| `collision_layout_group<N>.png` | One collision group alone |

Solid slabs are solid sides, dashed spans are drop-through, rings are ledges you can grab. The red box is the blast zone, the yellow one the camera. If something is in the wrong place in game, look here first.
`stage_attributes.yaml` in the same folder dumps the same data as text, in the `config.yaml` format, so a block can be copied back into your config.

## Without Blender

The same data is in `config.yaml` (`collision:`, `map_objects:`, `blast_zones:`, `camera_bounds:`, `rebirth:`, `spawn_locations:`), see [config.yaml](config.md). A key in the file wins over `stage.bin`.
