---
sidebar_position: 5
sidebar_label: Throwable Weapons
---

# Throwable Weapons

The item type `pugmeowla:throwable_weapon` is a weapon that the player throws and calls back. [Mjolnir](/mjolnir/) uses it.

## The item

```json title="addon/my_addon/item/example_definately_not_stormbreaker_axe.json"
{
  "type": "pugmeowla:throwable_weapon",
  "properties": {
    "components": {
      "minecraft:max_stack_size": 1
    },
    "tab": "pugmeowla:addons"
  },
  "throwable": {
    "charge": false,
    "speed": 2.0,
    "max_distance": 48,
    "damage": 9,
    "on_block_hit": "stick"
  },
  "owner_power": "my_addon:axe_owner"
}
```

| Setting | Type | Default | Description |
|---|---|---|---|
| `properties` | Object | Required | The normal item settings of Palladium, such as the components and the creative tab. |
| `throwable` | Object |  | How the weapon flies and hits. See below. |
| `owner_power` | ID |  | A power for the player that the weapon is bound to. The player keeps it when the weapon is not in the hand. |

## Binding

With an `owner_power`, the weapon obeys one player. The first player who picks it up becomes the owner. The player sneaks and right clicks to bind it or to unbind it. The owner gets the power, also while the weapon is away. When the player unbinds the last weapon, the power goes away.

Put the [throw, guide and recall abilities](abilities.md#thrown-items) in that power.

## Flight and damage

All these settings go in `throwable`.

| Setting | Type | Default | Description |
|---|---|---|---|
| `charge` | Boolean | `true` | If true, the player holds right click to charge the throw. If false, a click throws immediately. |
| `speed` | Float (0.05 to 20) | `2` | The maximum flight speed in blocks per tick. |
| `max_distance` | Float (1 to 512) | `32` | How far the weapon flies, in blocks. |
| `max_flight_ticks` | Integer (1 to 72000) | `60` | The longest flight, in ticks. |
| `return_speed` | Float (0.05 to 20) | `1.6` | The speed on the way back, in blocks per tick. |
| `catch_distance` | Float (0.1 to 16) | `1.5` | How near the weapon must be for the catch, in blocks. |
| `min_charge_ticks` | Integer (0 to 72000) | `5` | The shortest charge that counts as a throw, in ticks. |
| `damage` | Float (0 to 10000) | `8` | The damage of a hit. |
| `knockback` | Float (0 to 100) | `0.6` | The strength of the push. 0.4 is a normal hit. |
| `on_entity_hit` | `return`, `stick`, `drop` or `continue` | `return` | What the weapon does after it hits a creature. |
| `on_block_hit` | `return`, `stick`, `drop` or `continue` | `return` | What the weapon does after it hits a block. |
| `on_max_distance` | `return`, `stick`, `drop` or `continue` | `return` | What the weapon does at the end of its range. |
| `hit_on_return` | Boolean | `true` | If true, the weapon also hits creatures on the way back. |
| `gravity` | Float (0 to 10) | `0` | How fast the weapon falls during the flight. 0 is a straight flight. |
| `spin` | Float | `0` | How fast the model turns, in degrees per tick. |
| `use_animation` | Text | `none` | The vanilla pose of the arm during the charge, for example `trident` or `bow`. |

What can happen after a hit:

- `return`: the weapon comes back.
- `stick`: it stays there until the player calls it.
- `drop`: it falls to the ground.
- `continue`: it flies on.

## Sounds and more

These settings go in `throwable` too.

| Setting | Type | Default | Description |
|---|---|---|---|
| `throw_sound` | ID | `minecraft:item.trident.throw` | The sound of a throw. |
| `hit_sound` | ID | `minecraft:item.trident.hit` | The sound of a hit. |
| `return_sound` | ID | `minecraft:item.trident.return` | The sound when the weapon starts to come back. |
| `catch_sound` | ID |  | The sound of the catch. |
| `drop_as_thrown` | Boolean | `true` | If true, a dropped item becomes a weapon in the world, so you can recall it. |
| `tip_length` | Float (0 to 4) | `0` | How far the head of the model is from its middle, in blocks. With more than 0, the weapon flies with its head in front. |
| `trail` | Particle list |  | Particles behind the weapon. |
| `launch_speed` | Float | `-1` | The speed at the start of a throw. With 0 or less, it is 55% of `speed`. |
| `acceleration` | Float (0.001 to 20) | `0.2` | How much faster the weapon gets in each tick. |
| `smash` | Object |  | How the weapon breaks blocks. See [Break blocks](#break-blocks). |
| `unbound_speed` | Float (0.05 to 20) | `1` | The speed of a throw when the weapon does not obey the player. |
| `heavy_hit_sound` | ID |  | The sound of a hard hit on a block. |
| `light_hit_sound` | ID |  | The sound of a hit on a creature. Without it, the weapon uses `hit_sound`. |
| `flight_sound` | ID |  | A sound that repeats during the flight. |
| `spin_sound` | ID |  | A sound that repeats while the player spins the weapon in the hand. |

## Break blocks

These settings go in `smash`, inside of `throwable`. A faster weapon breaks more. Without `smash`, the weapon breaks no blocks.

```json
"smash": {
  "pass_through": ["#pugmeowla:weapon_breakable"],
  "radius": 3.0,
  "max_hardness": 3.0,
  "resist": ["#pugmeowla:weapon_resists"]
}
```

| Setting | Type | Default | Description |
|---|---|---|---|
| `pass_through` | Text list |  | Block IDs or #tags that the weapon breaks and flies through, such as glass. |
| `pass_through_speed` | Float (0 to 2) | `0.35` | The part of the full speed that it needs for that. |
| `from_speed` | Float (0 to 2) | `0.75` | The part of the full speed that it needs to break the ground. |
| `radius` | Float (0 to 8) | `2.5` | The size of the hole at full speed, in blocks. 0 breaks nothing. |
| `max_hardness` | Float (0 to 1000) | `3` | The hardest block that it breaks at full speed. Stone has 1.5. |
| `max_blocks` | Integer (0 to 512) | `48` | The most blocks for one hit. |
| `resist` | Text list |  | Block IDs or #tags that never break. The weapon bounces off. |
| `resist_entities` | Text list |  | Entity IDs or #tags that the weapon bounces off. |
| `bounce` | Float (0 to 1) | `0.4` | The part of the speed that stays after a bounce. |
| `recall` | Boolean | `false` | If true, the weapon also breaks blocks in its way when it comes back. |
| `sound` | ID |  | The sound of the broken ground. |

The core has two block tags for this. `#pugmeowla:weapon_breakable` has glass, leaves and plants. `#pugmeowla:weapon_resists` has obsidian and metal blocks.

## Animations

Use the [MoLang queries](conditions-and-values.md#molang-queries) for the arm poses. They tell you if the weapon charges, flies or comes back.
