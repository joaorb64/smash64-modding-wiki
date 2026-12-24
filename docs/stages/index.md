---
description: "Make a new Smash 64 stage from a vanilla one: model, collision, config, hazards and music."
---

# Stages

New stages start as a copy of a vanilla stage, so they work in game as soon as you build them.

**What the system does**

- **Model:** edit the stage's four drawing layers in Blender: meshes, materials and textures, joint animations and material animations (water, scrolling textures).
- **Collision:** edit floors, walls, ceilings, drop-through platforms and ledges as edges, and the spawn points, item spawns and rebirth platform as objects.
- **Camera and blast zones:** set them from rectangles in Blender or from `config.yaml`.
- **Behaviour:** hazards in assembly (`hazards.asm`), with your own files and sounds.
- **Extras:** stage music in the stage's own folder, a series logo, and a generated select-screen icon.

A stage without `hazards.asm` is a plain stage: layout and collision, nothing moving by itself.
