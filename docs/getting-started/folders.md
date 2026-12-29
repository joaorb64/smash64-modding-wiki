---
description: "Folder layout of Smash 64 +Extra: where characters, stages, items and songs live, and the files inside each."
---

# Folder layout

Everything you add is a folder with a `config.yaml`. Delete the folder and it's gone from the game.

```
extra_characters/   one folder per fighter
extra_stages/       one folder per stage
extra_items/        items
extra_music/        songs
extra_toggles/      menu toggles
scripts/            tools (Blender model tools, converters)
build_profiles/     build settings (emulator, console)
```

## Characters

```
Ryu/
  config.yaml      name, base character, files
  main.bin         attributes, model
  character.bin    model, textures
  animations/      one .bin per animation
  moveset/         one .bin per move
  main.asm         custom code
  portrait_base.png
```

## Stages

```
MyStage/
  config.yaml
  header.bin       stage settings
  stage.bin        collision
  background.bin   model
  icon.bmp
```

Folders starting with `_` (like `_ExampleItem`) are templates and are not built.

Full reference: the guides in the repo root (`extra_characters_guide.md`, `extra_stages_guide.md`, `extra_items_guide.md`).
