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

## Without Blender

The same data is in `config.yaml` (`collision:`, `map_objects:`, `blast_zones:`, `camera_bounds:`, `rebirth:`, `spawn_locations:`), see [config.yaml](config.md). A key in the file wins over `stage.bin`.
Each build writes a top-down render of the collision, `collision_layout.png`, to `build/extra_stages/<Name>/`, handy for a quick check.
