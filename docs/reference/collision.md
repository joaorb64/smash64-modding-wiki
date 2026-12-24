---
description: "Smash 64 stage collision rules: lines, groups, vertex flags, welding and the open-edge freeze."
---

# Collision rules

What the game expects from a stage's collision. The [Blender panel](../stages/collision.md) writes this for you. Read it when something behaves oddly.

## Lines and groups

Collision is made of **lines** (floor, ceiling, right wall, left wall) grouped into **collision groups**. A group can be switched on and off by a hazard, or move with a joint of layer 1. The group number starts at 1.

## Vertex flags

Each vertex has flags. The flags of the **first vertex of the segment** a fighter stands on are the ones used, so one floor can be solid on one part and drop-through on the next.

| Flag | Meaning |
|---|---|
| ledge | Fighters can grab the ledge here |
| drop-through | Fighters can fall through from above |
| material | Sound and effect of the surface. 0 is normal |

## Join the lines

The game links two lines only when they share the **same vertex**, not just the same position. A line end that nothing else shares is open. If a fighter walks off an open end, the game freezes (the "collision id = -1" freeze).

So:

- Weld vertices where lines meet.
- End every reachable edge with a wall or a ledge line.
- Two points at the same spot but with different flags are not welded. A solid line and a drop-through line that meet at a corner are not linked there.

The [collision debug render](../stages/collision.md) marks open ends and duplicate vertices.

## Map objects

Points placed in the stage, not lines:

| Object | Used for |
|---|---|
| P1 to P4 start | Where fighters spawn |
| Item spawn | Where items can appear |
| Rebirth platform | Where fighters respawn |
| 1P player, 1P enemy 1 to 4 | Start points in 1P stages |
| Demo P1 to P8 | Intro positions |

Spawn points (`spawn_locations`) in the config come from these.

## Check a stage from a file

```bash
python3 scripts/stage_collision.py extra_stages/MyDreamLand/stage.bin
```

It lists vertices, lines, groups and map objects, and reports open ends and duplicate vertices.
