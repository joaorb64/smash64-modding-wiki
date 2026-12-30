---
description: "Edit a Smash 64 character model in Blender: meshes, joints, materials and the limits to keep in mind."
---

# Edit the model

[Export your character](../blender-tools/export.md) and open the `.blend`. The model is in three collections:

| Collection | What |
|---|---|
| **Costume 0** | The normal model, one object per bone (`hi_j02`, `hi_j04`...) |
| **Low detail** | The model shown far from the camera |
| **Model parts** | Alternate pieces a move can swap in |
| **Electric skeleton** | The X-ray skeleton shown when the fighter is shocked |

Switch what you see with **High / Low / Skeleton** in the N64 Fighter panel.

## Rules

- **One bone per vertex.** Parent to the armature and weight each vertex to a single bone (`joint_NN`).
- **A triangle can touch two bones, not three.** This is how knees and elbows connect.
- **Modifiers** (Mirror, Solidify...) are applied on import. The game gets what Blender shows.
- **Stay under the triangle limit** (below).

If the import finds a problem, it stops and names the object.

## How many triangles?

The original fighters, as a guide:

| Fighter | High | Low | Skeleton |
|---|---|---|---|
| Mario | 320 | 200 | 197 |
| Kirby | 256 | 182 | 163 / 162 |
| Captain Falcon | 319 | 200 | 151 |
| Donkey Kong | 318 | 200 | 195 |
| Fox | 306 | 193 | 175 |
| Link | 338 | 207 | 141 |
| Median of all 12 | 319 | 200 | 171 |

Mario's model in the screenshots above is 320 triangles.

### Smash Remix fighters

Measured from Smash Remix 2.0.1. Counts include the pieces shown by default (swords, shields...).

??? note "Show the table"

    | Fighter | High | Low | Skeleton |
    |---|---|---|---|
    | Banjo & Kazooie | 358 | 223 | 256 |
    | Bowser | 368 | 213 | 268 |
    | Classic Sonic | 329 | 209 | 139 |
    | Conker | 366 | 366 | 167 |
    | Crash | 333 | 219 | 228 |
    | Dark Samus | 320 | 202 | 159 |
    | Dragon King | 360 | 360 | - |
    | Dr. Luigi | 352 | 352 | 197 |
    | Dr. Mario | 375 | 221 | 197 |
    | Ebisumaru | 314 | 314 | 151 |
    | Falco | 346 | 218 | 187 |
    | Ganondorf | 317 | 206 | 147 |
    | Giga Bowser | 400 | 400 | 268 |
    | Goemon | 316 | 203 | 173 |
    | King Dedede | 351 | 223 | 194 |
    | Lanky Kong | 329 | 217 | 159 |
    | Lucas | 318 | 206 | 167 |
    | Mad Piano | 131 | 131 | 164 |
    | Marina | 345 | 209 | 127 |
    | Marth | 354 | 215 | 161 |
    | Metal Luigi | 320 | 320 | - |
    | Mewtwo | 354 | 229 | 227 |
    | Peach | 340 | 211 | 141 |
    | Peppy | 325 | 325 | 161 |
    | Roy | 351 | 202 | 161 |
    | Sandbag | 92 | 92 | 68 |
    | Sheik | 329 | 193 | 147 |
    | Slippy | 348 | 348 | 159 |
    | Sonic | 347 | 204 | 139 |
    | Super Sonic | 355 | 355 | 139 |
    | Wario | 357 | 214 | 201 |
    | Wolf | 328 | 328 | 216 |
    | Young Link | 359 | 206 | 145 |

- J Mario, J Luigi and J Link match the originals.
- Polygon fighters: 106 to 244 triangles, same model for high and low, no skeleton.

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
