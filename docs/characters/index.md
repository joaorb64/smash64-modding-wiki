---
description: "Make a new Smash 64 character: model, textures, animations, moves, sounds, menus and Kirby hat, all in one folder."
---

# Characters

New fighters are built on a vanilla one (Mario, Fox, Kirby...) and keep working in game the moment you build them. You then change what you need.

**What the system does**

- **Model:** export the fighter to Blender, edit the mesh, skeleton and materials, write it back. High, low and electric-skeleton models, up to 33 joints.
- **Looks:** costumes as palette swaps or new images, facial expressions, swappable model parts, a Kirby copy-ability hat.
- **Animation:** every animation is a Blender action, including root motion, the shield pose and the VS screen poses. Hurtboxes, the ECB and item joints are edited in Blender too.
- **Game data:** `config.yaml` for stats and 1P settings, moveset files, sounds (looping too), a bio and data screen.
- **Generated for you:** nameplates, stock icons, the menu and HUD images and the bio text are made at build time unless you supply your own.

Anything you don't change plays the base fighter's version, so a character is playable from the start.
