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

![Hammer at the item joint](reference_item.png)

!!! warning "Fix the item joint before animating"
    Place and rotate the item joint so the reference items sit right in the hand. Animations are posed
    around it, so changing it later breaks every animation that holds an item.
