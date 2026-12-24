# Folder layout

Everything you add is a folder with a `config.yaml`. Delete the folder and it's gone from the game.

```
extra_characters/   one folder per fighter
extra_stages/       one folder per stage
extra_items/        items and assists
extra_music/        songs
extra_toggles/      menu toggles
scripts/            tools (Blender model tools, converters)
build_options.yaml  build settings
```

## A character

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

## A stage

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
