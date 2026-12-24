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

**Throwing:** the opponent plays a thrown animation (`Thrown1`) while Mario plays `ThrowF`. The opponent is anchored to the heavy item joint.

![Throwing an opponent](ref_grab.png)

**Heavy item:** the crate as Mario starts to lift it (`HeavyItemPickup`).

![Starting to lift a crate](ref_heavy.png)

**Light item:** the Ray Gun while shooting (`RayGunShoot`).

![Shooting the Ray Gun](ref_gun.png)

!!! warning "Fix the item joint before animating"
    Place and rotate the item joint so the reference items sit right in the hand. Animations are posed
    around it, so if you change it later, the item will be misplaced in every animation where the character holds one.
