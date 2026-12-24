---
description: "Reference models in Blender for posing Smash 64 animations: grabs, throws, heavy items and shooting."
---

# Reference models

The export adds helper models to a hidden **Reference** collection. They are for posing against and are **never imported back**.

| Model | Use |
|---|---|
| Ray Gun, Beam Sword, Hammer | Light items, held at the light item joint (`joint_13`) |
| Crate, Barrel | Heavy items, carried at the heavy item joint (`joint_24`) |
| Opponent | A fighter with grabbed and thrown animations, for throws |
| Pipe, Side pipe | Pipe entry and exit poses |
| Shield Graphic | The shield bubble's look |

The **Reference** section of the N64 Fighter panel has an eye button for each. If the item sits wrong in the hand,
use **Move to <bone>** to see which joint it follows.

Examples, each posed in its action:

**Holding:** the opponent hangs on the heavy item joint while Mario holds him (`GrabPull`; the opponent is on the first frame of his thrown animation).

![Holding an opponent](ref_grab.png)

**Throwing:** Mario plays `ThrowB`, spinning the opponent (`ThrownMarioBros`).

![Throwing an opponent](ref_throw.png)

The opponent's animation is **selectable**: pick it in the Grabbed Opponent action list. Which one a throw
really uses is set by the thrower's `thrown_status`, so match it to your character (`Thrown1`, `Thrown2`, `ThrownDK`, `ThrownMarioBros`...).

**Heavy item:** the crate as Mario starts to lift it (`HeavyItemPickup`).

![Starting to lift a crate](ref_heavy.png)

**Light item:** the Ray Gun while shooting (`RayGunShoot`).

![Shooting the Ray Gun](ref_gun.png)

!!! warning "Fix the item joint before animating"
    Place and rotate the item joint so the reference items sit right in the hand. Animations are posed
    around it, so if you change it later, the item will be misplaced in every animation where the character holds one.
