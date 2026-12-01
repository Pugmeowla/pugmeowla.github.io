---
sidebar_position: 2
sidebar_label: Abilities
---

# Abilities

## `infinity:black_hole`

While the key is held, the black hole grows in front of the player and pulls in nearby objects. Left-clicking while holding throws it and starts the cooldown. Letting go without throwing makes it shrink away with no cooldown. Use a `palladium:key_bind` enabling with the `held` behaviour.

| Setting | Type | Default | Description |
|---|---|---|---|
| `cooldown` | Integer | `1200` | Cooldown in ticks, started only when the black hole is thrown. |

## `infinity:telekinesis`

While enabled, grabs the creature or block the player looks at and holds it in front of them. Scrolling moves it closer or further, and left-clicking throws it. Use a `palladium:key_bind` enabling with the `held` behaviour.

## `infinity:portal`

When enabled, opens a menu where the player picks a dimension and coordinates, then opens a two-sided portal anyone can walk through. Players with this ability close a portal by hitting it, which also closes its other end, even in another dimension.

## `infinity:jump_teleport`

Teleports the entity onto the block it looks at, like `palladium:teleport`, but runs one set of actions at the starting point and another at the destination, for example to leave a portal at both ends.

| Setting | Type | Default | Description |
|---|---|---|---|
| `range` | Number | `32` | How many blocks the entity can teleport at most. |
| `before` | Actions | | Actions performed where the entity starts, just before it teleports. |
| `after` | Actions | | Actions performed at the destination, just after it teleports. |

## `infinity:reality`

Players only, and it ignores build protection. `save` stores the block the player looks at, or air when nothing is in range. `change` turns the looked-at block into the saved one, or every block in a sphere while sneaking. With air saved, a looked-at creature is turned into bubbles instead. The saved block is kept through death.

| Setting | Type | Default | Description |
|---|---|---|---|
| `mode` | `save` or `change` | | Whether this saves the looked-at block or changes blocks into the saved one. |
| `range` | Number | `30` | How far away, in blocks, the looked-at block or creature can be. |
| `sneak_radius` | Integer | `5` | Radius of the sphere changed while sneaking, from 1 to 16. |

## `infinity:disguise`

Players only. When enabled, opens a menu where the player types a Minecraft username or presses Reset. The name is saved in the `infinity:disguise` data attachment, which is kept through death. Use it with `palladium:player_skin_change` and `palladium:name_change` to change the player's skin and name.

## `infinity:pacify`

When enabled, pacifies every mob within the radius: it stops attacking and can never target anything again. With `hostile` set, it frees those mobs instead.

| Setting | Type | Default | Description |
|---|---|---|---|
| `hostile` | Boolean | `false` | Frees nearby mobs. |
| `radius` | Number | `8` | Radius in blocks around the player. |

## `infinity:rocket_burst`

When enabled, launches Power Stone rockets from the hand holding the gauntlet or stone, upwards in random directions. Each rocket drifts for a second, then picks a new random direction every half second, and explodes when it hits something or after a few seconds.

| Setting | Type | Default | Description |
|---|---|---|---|
| `rockets` | Integer or value | `5` | How many rockets are launched at once, from 1 to 64. Can be a dynamic value, like the Power Level. |

## `infinity:power_cyclone`

While enabled, a tornado of dark and purple smoke grows around the entity, one ring higher every half second up to ten, and a Power Stone rocket is launched every second.

## `infinity:burnout`

While enabled, keeps building the `infinity:burnout` effect, which takes 1 max health per level and gains a level every half second. Once max health bottoms out, the entity explodes. Creative players never explode. Letting go starts gradual recovery.

## `infinity:snap`

The first press raises the gauntlet arm into the snap pose, and a second press within the prime time snaps. Half of every living creature loaded on the server, picked at random, crumbles to dust and dies. Players within the flash radius, including the snapper, are blinded by a white flash. Creatures in `#infinity:snap_immune` are never snapped.

| Setting | Type | Default | Description |
|---|---|---|---|
| `cooldown` | Integer | `24000` | Cooldown in ticks, stored on the gauntlet. |
| `prime_time` | Integer | `200` | How long in ticks the raised arm waits for the second press. |
| `flash_radius` | Number | `64` | Radius in blocks of the white flash. |