---
description: "Import an edited Blender model back into Smash 64 game files with ssb64_model, from the command line or Blender."
---

# Write it back

Edit the model, then turn it into game files again.

## Import

```
python3 scripts/ssb64_model/ssb64_model.py import OUT_MARIO
```

The files are written back into `extra_characters/MyMario`, the folder you exported from.

## Or from Blender: Write Game Files

In the N64 tab, open **N64 Game Files** and click **Write Game Files**.

![N64 Game Files panel](game_files_panel.png)

It saves the `.blend` and writes the files straight into the folder the model was exported from, then lists what changed.
Untick **Write into...** to write to a separate folder instead and copy the files yourself.

!!! note
    On first use, click **Install Tools** (it installs what Blender needs, once).

## Test it

Run a [single-character build](../getting-started/testing.md) and check the model in game.
