---
description: "What +Extra is: a build system on top of Smash Remix that adds your characters, stages, items and songs to a ROM."
---

# Getting started

**+Extra** is a build system on top of [Smash Remix](https://github.com/JSsixtyfour/smashremix).
Put a character or stage in a folder, run the build, get a ROM.

**What the build does**

- **Adds your content:** characters, stages, items, songs and effects found in their folders go into the ROM, with menu entries, icons and IDs handled for you.
- **Targets emulators or console:** the default build is for emulators; the console build compresses vanilla, Remix and extra files to fit in 64 MiB.
- **Builds fast:** results are cached, so repeat builds only redo what changed, and you can build just one character or stage.
- **Is configurable:** a handful of build options cover emulator or console, compression, image size and removing optional content.
