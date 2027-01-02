---
sidebar_position: 4
sidebar_label: Conditions & Actions
---

# Conditions, Actions, Values and Queries

## Conditions

### `pugmeowla:gauntlet_slot`

Checks the Infinity Gauntlet that the entity wears for an item in one slot or in any slot. The condition looks in the Curios hands slot, then the off hand, then the main hand. If a gauntlet item is in context, the condition checks that gauntlet.

| Setting | Type | Description |
|---|---|---|
| `item` | Ingredient / Item | The item to find. If you do not set it, any of the six stones matches. |
| `slot` | Integer | The gauntlet slot, from 0 to 5. If you do not set it, the condition checks all slots. |

### `pugmeowla:gauntlet_arm`

Checks on which arm the Infinity Gauntlet shows. In the main hand, it is the main arm. In the off hand or the Curios hands slot, it is the other arm.

| Setting | Type | Description |
|---|---|---|
| `arm` | `none` or `left` or `right` or `both` | Required. 'none', 'left', 'right' or 'both'. |
| `stone` | Item ID, for example `infinity:power_stone` | If set, the condition checks the arm that holds this stone. The stone can be loose, or in a gauntlet in a hand or in the Curios hands slot. A gauntlet has priority over a loose stone. The main hand has priority over the off hand. |

### `pugmeowla:main_arm`

Checks which arm is the main arm of the entity. Use it to give different models to right-handed and left-handed players.

| Setting | Type | Description |
|---|---|---|
| `arm` | `left` or `right` | Required. 'left' or 'right'. |

```json
{
  "type": "pugmeowla:main_arm",
  "arm": "left"
}
```

### `pugmeowla:stone_container`

Checks the pugmeowla:stone_container item that the entity holds or wears. A held container has priority.

| Setting | Type | Default | Description |
|---|---|---|---|
| `open` | Boolean |  | If set, the container must be open (true) or closed (false). |
| `unlocked` | Boolean |  | If set, the combination of the lock must be done (true) or not (false). |
| `stone` | Boolean |  | If set, a stone must be in the container (true) or not (false). |
| `stone_in_hand` | Boolean |  | If set, the entity must hold a bare stone in a hand (true) or not (false). |
| `contains` | Identifier |  | The ID of the stone that must be in the container. |
| `use` | `held` or `worn` |  | Which container the condition checks. If you do not set it, a held container has priority. |
| `min_ticks` | Integer |  | The container must have opened or closed at least this many ticks ago. |
| `max_ticks` | Integer |  | The container must have opened or closed at most this many ticks ago. |

### `pugmeowla:weapon_level`

Checks the level of the chain weapon in the hand or in the inventory of the player.

| Setting | Type | Default | Description |
|---|---|---|---|
| `min` | Integer | `1` | The lowest level. |
| `max` | Integer | `100` | The highest level. |
| `look` | Boolean | `false` | Checks the level that the weapon looks like, and not its real level. |

### `pugmeowla:infinity_circuit`

Checks if two stones in the entity's gauntlet are linked in the infinity circuit and are both active. Without 'from' and 'to', it checks for a complete circuit.

| Setting | Type | Default | Description |
|---|---|---|---|
| `from` | Identifier |  | The stone that gives its energy, by item ID. |
| `to` | Identifier |  | The stone that becomes better, by item ID. |

### `pugmeowla:immune_to_stone`

Checks if the entity is immune to an Infinity Stone. This is true with the pugmeowla:stone_immunity ability, and for entity types in the pugmeowla:immune_to/&lt;stone> tag, such as pugmeowla:immune_to/mind_stone.

| Setting | Type | Default | Description |
|---|---|---|---|
| `stone` | Identifier | Required | The stone, by item ID. |

### `pugmeowla:stones_suppressed`

Checks if the entity has an Infinity Stone that is inactive.

| Setting | Type | Default | Description |
|---|---|---|---|
| `stones` | Identifier[] |  | The stones, by item ID. Leave it out for all stones. |

### `pugmeowla:on_chain`

Checks if the player rides a zipline or swings on the chains.

### `pugmeowla:has_parried`

Checks if the entity parried an attack a short time ago. It works with the parry ability and with the Blades of Chaos.

| Setting | Type | Default | Description |
|---|---|---|---|
| `ticks` | Integer (> 0) | `20` | The maximum time since the parry, in ticks. |

### `pugmeowla:flame_full`

Checks if the flame bar of the chain weapon is full.

## Actions

Use these wherever Palladium takes an action.

### `pugmeowla:suppress_stones`

Makes the Infinity Stones of the entity inactive. An inactive stone is dull and gives no powers. This includes the stones in a gauntlet, in a stone container and on the ground.

| Setting | Type | Default | Description |
|---|---|---|---|
| `stones` | Identifier[] |  | The stones, by item ID. Leave it out for all stones. |
| `duration` | Integer or Time String ("40s", "2m", etc.) | `0` | How long the stones stay inactive in ticks. With 0, they stay inactive until the pugmeowla:restore_stones action. |

### `pugmeowla:restore_stones`

Makes inactive Infinity Stones of the entity active again. They flicker two times and then flash.

| Setting | Type | Default | Description |
|---|---|---|---|
| `stones` | Identifier[] |  | The stones, by item ID. Leave it out for all stones. |

### `pugmeowla:stagger`

Stops a creature for a short time. It cannot move or attack.

| Setting | Type | Default | Description |
|---|---|---|---|
| `ticks` | Integer (> 0) | `30` | The time, in ticks. |

### `pugmeowla:fire_wave`

Sends a wave of fire along the ground, in the direction that the player looks in.

| Setting | Type | Default | Description |
|---|---|---|---|
| `reach` | Float (> 0.0) | `8.0` | How far the wave goes, in blocks. |
| `damage` | Float (>= 0.0) | `6.0` | The damage of the wave. |
| `burn_time` | Float (>= 0.0) | `4.0` | How long the targets burn, in seconds. |

### `pugmeowla:explosion`

Makes an explosion at the position of the context. It does not hurt the entity that made it.

| Setting | Type | Default | Description |
|---|---|---|---|
| `radius` | Float (> 0.0) | `3.0` | The radius of the explosion. TNT has 4. |
| `damage` | Float (>= 0.0) | `1.0` | Multiplies the damage of the explosion. |
| `knockback` | Float (>= 0.0) | `1.0` | Multiplies the knockback. |
| `breaks_blocks` | Boolean | `false` | If true, it breaks blocks. |
| `fire` | Boolean | `false` | If true, it starts fires. |

## Values

### `pugmeowla:gauntlet_stone_color`

Gives the colour of the stone in one slot of the Infinity Gauntlet. It uses the gauntlet in context, or the gauntlet that the entity wears.

| Setting | Type | Description |
|---|---|---|
| `slot` | Integer | The gauntlet slot, from 0 to 5. If you do not set it, the value uses the stone in the [container](stones-and-gauntlets.md#a-container) or the [Cosmi-Rod](/isc/cosmi-rod) that the entity holds or wears. |
| `glint` | Boolean | If true, gives the glint colour, not the stone colour. |
| `modify` | MoLang | MoLang function to modify the value. |

## Icons

### `pugmeowla:snap`

Shows one icon while the worn Infinity Gauntlet can snap. Shows a different icon while the snap recharges.

| Setting | Type | Description |
|---|---|---|
| `ready` | Icon definition | Required. The icon that shows when the gauntlet can snap. |
| `cooldown` | Icon definition | Required. The icon that shows while the snap recharges. |

### `pugmeowla:reality_saved_block`

Shows the saved Reality block of the player. Shows bubbles if the saved block is air. Shows an item if no block is saved.

| Setting | Type | Description |
|---|---|---|
| `item` | Item ID | Required. The item that shows when no block is saved. |

## MoLang Queries

### Throwable weapons

These queries are for items of the type [`pugmeowla:throwable_weapon`](throwable-weapons.md).

| Query | Returns | Description |
|---|---|---|
| `pugmeowla.weapon_arm_pitch()` | Number | The x rotation in degrees that points the throwing arm at the weapon while it flies, is guided or comes back. -90 is straight forward. The value is between -165 and -35. |
| `pugmeowla.weapon_arm_yaw()` | Number | The y rotation in degrees that turns the throwing arm to the side, toward the weapon. The value is between -55 and 55. |
| `pugmeowla.weapon_away()` | Boolean | True when a thrown weapon that obeys the entity is in the world. |
| `pugmeowla.weapon_bound_held()` | Boolean | True when the entity holds a throwable weapon that obeys it. This is a weapon bound to the entity, or a weapon that needs no binding. |
| `pugmeowla.weapon_catch_ticks()` | Number | The ticks since the entity last caught a weapon that came back. 1000 if it did not catch one. |
| `pugmeowla.weapon_charge_ticks()` | Number | The number of ticks that the throwable weapon has charged. 0 when it does not charge. |
| `pugmeowla.weapon_charged()` | Boolean | True when the throwable weapon has enough charge to throw on release. |
| `pugmeowla.weapon_charging()` | Boolean | True while the entity holds right click with a throwable weapon. |
| `pugmeowla.weapon_flying()` | Boolean | True when a thrown weapon of the entity flies away or comes back. |
| `pugmeowla.weapon_guided()` | Boolean | True when the entity guides a thrown weapon to the crosshair. |
| `pugmeowla.weapon_held()` | Boolean | True when the entity holds a throwable weapon in a hand. |
| `pugmeowla.weapon_in_inventory()` | Boolean | True when a throwable weapon is in the inventory of the entity. This includes the hands. |
| `pugmeowla.weapon_left_arm()` | Boolean | True when the last throwable weapon action (charge or throw) used the left arm. |
| `pugmeowla.weapon_left_hand()` | Boolean | True when the throwable weapon is in the hand on the left side of the entity. This includes left-handed players and the off hand. |
| `pugmeowla.weapon_left_held()` | Boolean | True when the entity holds a throwable weapon in the hand on its left side. If the two hands hold one, only the main hand counts. |
| `pugmeowla.weapon_outbound()` | Boolean | True when a thrown weapon of the entity flies away. |
| `pugmeowla.weapon_raised()` | Boolean | True when the throwing arm must be up: during the charge, during the flight or just after the throw. |
| `pugmeowla.weapon_returning()` | Boolean | True when a thrown weapon of the entity comes back. A weapon that turns around the entity because the entity has no space to catch it does not count. |
| `pugmeowla.weapon_right_arm()` | Boolean | True when the last throwable weapon action (charge or throw) used the right arm. |
| `pugmeowla.weapon_right_held()` | Boolean | True when the entity holds a throwable weapon in the hand on its right side. If the two hands hold one, only the main hand counts. |
| `pugmeowla.weapon_stuck()` | Boolean | True when a thrown weapon of the entity is stuck in a block or lies on the ground. |
| `pugmeowla.weapon_throw_ticks()` | Number | The ticks since the entity last threw a weapon. 1000 if it did not throw one. |
| `pugmeowla.weapon_thrown()` | Boolean | True when the entity has a thrown weapon in the world. The weapon can fly, be stuck or lie on the ground. |

### Chain weapons

These queries are for items of the type [`pugmeowla:chain_weapon`](chain-weapons.md).

| Query | Returns | Description |
|---|---|---|
| `pugmeowla.chain_weapon_held()` | Boolean | True when the entity holds a chain weapon in the main hand. |
| `pugmeowla.flame_bar()` | Number | How full the bar is that hits with a chain weapon fill, in percent. During the fury, it is the part of the fury that is left. |
| `pugmeowla.flame_charge()` | Number | The charge of the whiplash of a chain weapon, in percent. After that, it is the part of the time that the blade still burns. |
