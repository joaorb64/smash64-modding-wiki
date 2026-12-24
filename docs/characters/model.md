# Edit the model

[Export your character](../blender-tools/export.md) and open the `.blend`. The model is in three collections:

| Collection | What |
|---|---|
| **Costume 0** | The normal model, one object per bone (`hi_j02`, `hi_j04`...) |
| **Low detail** | The model shown far from the camera |
| **Model parts** | Alternate pieces a move can swap in |

Switch what you see with **High / Low / Skeleton** in the N64 Fighter panel.

## Rules

- **One bone per vertex.** Parent to the armature and weight each vertex to a single bone (`joint_NN`).
- **A triangle can touch two bones, not three.** This is how knees and elbows connect.
- **Modifiers** (Mirror, Solidify...) are applied on import. The game gets what Blender shows.
- **Stay under the triangle limit** (below).

If the import finds a problem, it stops and names the object.

## How many triangles?

The original fighters, as a guide:

| Fighter | High | Low |
|---|---|---|
| Mario | 320 | 200 |
| Kirby | 256 | 182 |
| Captain Falcon | 319 | 200 |
| Donkey Kong | 318 | 200 |
| Fox | 306 | 193 |
| Link | 338 | 207 |
| Median of all 12 | 317 | 200 |

Mario's model in the screenshots above is 320 triangles.

## Materials

Select an object and open the **Material** tab. The **N64 Model** panel has what the game needs:

![N64 Model material panel](material_panel.png)

| Setting | Meaning |
|---|---|
| Texture | The image. Remove it for a flat color |
| Format | `CI4` (16 colors) is the default and the smallest |
| Wrap X / Y | `clamp`, `mirror` or `repeat` |
| Render Mode | Opaque, cut-out or translucent |
| Culling | `Back` is normal. Use `None` for double-sided |
| Lit | Off for glowing effects |

A new material with an image works as is. It becomes a 16-color texture.

## Write it back

[Write the game files](../blender-tools/import.md), then build and test.

Next: [textures and costumes](textures.md).
