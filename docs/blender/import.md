# Write it back

Edit the model, then turn it into game files again.

## Write Game Files

In the N64 tab, find **N64 Game Files** and click **Write Game Files**.

![N64 Game Files panel](game_files_panel.png)

When it finishes, the panel lists the files to copy into your character folder
(`main.bin`, `character.bin`, animations...). **Open Folder** shows them.

!!! note
    On first use, click **Install Tools** (it installs what Blender needs, once).

## From the command line

```
python3 scripts/ssb64_model/ssb64_model.py import OUT_MARIO extra_characters/OUT_MARIO
```

The last argument is the character folder to write into.

## Test it

Run a [single-character build](../getting-started/testing.md) and check the model in game.
