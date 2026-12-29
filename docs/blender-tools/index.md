---
description: "The ssb64_model Blender tools: export fighters, items and stages from the ROM, edit them in Blender and write game files back."
---

# Blender tools

The `ssb64_model` tool turns game files into a `.blend` and back, so fighters, items and stages are all edited the same way: export, edit in Blender, write back.

**What it supports**

- **Fighters:** models (high, low, skeleton), costumes, expressions, model parts, joints, animations, shield and VS poses, hurtboxes and the ECB.
- **Items and projectiles:** their models, animations and collision size.
- **Stages:** the layered geometry, material and joint animations, collision lines and stage objects.
- **Close to the console:** Material Preview shows the N64's combiner, texture formats, 3-point filtering and per-vertex lighting.
- **Two ways to write back:** the command line, or the **N64** panel inside Blender, which writes straight into your project folder.
- **Repeatable:** export once and write back as often as you like. Files you didn't touch stay byte-identical.
