---
sidebar_position: 3
sidebar_label: Conditions & Values
---

# Conditions, Values and Queries

## Conditions

### `infinity:gauntlet_slot`

Checks the Infinity Gauntlet that the entity wears for an item in one slot or in any slot. The condition looks in the Curios hands slot, then the off hand, then the main hand. If a gauntlet item is in context, the condition checks that gauntlet.

| Setting | Type | Description |
|---|---|---|
| `item` | Ingredient / Item | The item to find. If you do not set it, any of the six stones matches. |
| `slot` | Integer | The gauntlet slot, from 0 to 5. If you do not set it, the condition checks all slots. |

### `infinity:gauntlet_arm`

Checks on which arm the Infinity Gauntlet shows. In the main hand, it is the main arm. In the off hand or the Curios hands slot, it is the other arm.

| Setting | Type | Description |
|---|---|---|
| `arm` | `none` or `left` or `right` or `both` | Required. 'none', 'left', 'right' or 'both'. |
| `stone` | `power` or `space` or `reality` or `soul` or `time` or `mind` | If set, the condition checks the arm that holds this stone. The stone can be loose, or in a gauntlet in a hand or in the Curios hands slot. A gauntlet has priority over a loose stone. The main hand has priority over the off hand. |

### `infinity:main_arm`

Checks which arm is the main arm of the entity. Use it to give different models to right-handed and left-handed players.

| Setting | Type | Description |
|---|---|---|
| `arm` | `left` or `right` | Required. 'left' or 'right'. |

```json
{
  "type": "infinity:main_arm",
  "arm": "left"
}
```

## Values

### `infinity:gauntlet_stone_color`

Gives the colour of the stone in one slot of the Infinity Gauntlet. It uses the gauntlet in context, or the gauntlet that the entity wears.

| Setting | Type | Description |
|---|---|---|
| `slot` | Integer | Required. The gauntlet slot, from 0 to 5. |
| `glint` | Boolean | If true, gives the glint colour, not the stone colour. |
| `modify` | MoLang | MoLang function to modify the value. |

## Icons

### `infinity:snap`

Shows one icon while the worn Infinity Gauntlet can snap. Shows a different icon while the snap recharges.

| Setting | Type | Description |
|---|---|---|
| `ready` | Icon definition | Required. The icon that shows when the gauntlet can snap. |
| `cooldown` | Icon definition | Required. The icon that shows while the snap recharges. |

### `infinity:reality_saved_block`

Shows the saved Reality block of the player. Shows bubbles if the saved block is air. Shows the Reality Stone if no block is saved.

## MoLang Queries

MoLang queries for throwable weapons (items of the infinity:throwable_weapon type) and worn projectile sets (items of the infinity:worn_projectiles type).

| Query | Returns | Description |
|---|---|---|
| `infinity.weapon_arm_pitch()` | Number | The x rotation in degrees that points the throwing arm at the weapon while it flies, is guided or comes back. -90 is straight forward. The value is between -165 and -35. |
| `infinity.weapon_arm_yaw()` | Number | The y rotation in degrees that turns the throwing arm to the side, toward the weapon. The value is between -55 and 55. |
| `infinity.weapon_away()` | Boolean | True when a thrown weapon that obeys the entity is in the world. |
| `infinity.weapon_bound_held()` | Boolean | True when the entity holds a throwable weapon that obeys it. This is a weapon bound to the entity, or a weapon that needs no binding. |
| `infinity.weapon_catch_ticks()` | Number | The ticks since the entity last caught a weapon that came back. 1000 if it did not catch one. |
| `infinity.weapon_charge_ticks()` | Number | The number of ticks that the throwable weapon has charged. 0 when it does not charge. |
| `infinity.weapon_charged()` | Boolean | True when the throwable weapon has enough charge to throw on release. |
| `infinity.weapon_charging()` | Boolean | True while the entity holds right click with a throwable weapon. |
| `infinity.weapon_flying()` | Boolean | True when a thrown weapon of the entity flies away or comes back. |
| `infinity.weapon_guided()` | Boolean | True when the entity guides a thrown weapon to the crosshair. |
| `infinity.weapon_held()` | Boolean | True when the entity holds a throwable weapon in a hand. |
| `infinity.weapon_in_inventory()` | Boolean | True when a throwable weapon is in the inventory of the entity. This includes the hands. |
| `infinity.weapon_left_arm()` | Boolean | True when the last throwable weapon action (charge or throw) used the left arm. |
| `infinity.weapon_left_hand()` | Boolean | True when the throwable weapon is in the hand on the left side of the entity. This includes left-handed players and the off hand. |
| `infinity.weapon_left_held()` | Boolean | True when the entity holds a throwable weapon in the hand on its left side. If the two hands hold one, only the main hand counts. |
| `infinity.weapon_outbound()` | Boolean | True when a thrown weapon of the entity flies away. |
| `infinity.weapon_raised()` | Boolean | True when the throwing arm must be up: during the charge, during the flight or just after the throw. |
| `infinity.weapon_returning()` | Boolean | True when a thrown weapon of the entity comes back. A weapon that turns around the entity because the entity has no space to catch it does not count. |
| `infinity.weapon_right_arm()` | Boolean | True when the last throwable weapon action (charge or throw) used the right arm. |
| `infinity.weapon_right_held()` | Boolean | True when the entity holds a throwable weapon in the hand on its right side. If the two hands hold one, only the main hand counts. |
| `infinity.weapon_stuck()` | Boolean | True when a thrown weapon of the entity is stuck in a block or lies on the ground. |
| `infinity.weapon_throw_ticks()` | Number | The ticks since the entity last threw a weapon. 1000 if it did not throw one. |
| `infinity.weapon_thrown()` | Boolean | True when the entity has a thrown weapon in the world. The weapon can fly, be stuck or lie on the ground. |
| `infinity.worn_aim_both()` | Boolean | True when the two arms have pieces away. The two arms must point at them. |
| `infinity.worn_aim_left()` | Boolean | True when only the left arm has pieces away. The left arm must point at them. |
| `infinity.worn_aim_none()` | Boolean | True when no arm has pieces of the worn projectile set away. |
| `infinity.worn_aim_right()` | Boolean | True when only the right arm has pieces away. The right arm must point at them. |
| `infinity.worn_away()` | Boolean | True when a piece of the worn projectile set is away from the arms. |
| `infinity.worn_cast_left()` | Boolean | True when the last piece that left came from the left arm. |
| `infinity.worn_cast_right()` | Boolean | True when the last piece that left came from the right arm. |
| `infinity.worn_cast_ticks()` | Number | The ticks since a piece of the worn projectile set last left an arm. 1000 if no piece left. |
| `infinity.worn_hand_free()` | Boolean | True when the main hand of the entity is empty. |
| `infinity.worn_home()` | Number | The number of pieces of the worn projectile set on the arms of the entity. |
| `infinity.worn_left_pitch()` | Number | The x rotation in degrees that points the left arm at its nearest piece that is away. While a piece leaves that arm, the arm points in the look direction. -90 is straight forward. |
| `infinity.worn_left_yaw()` | Number | The y rotation in degrees that turns the left arm toward its nearest piece that is away. While a piece leaves that arm, the arm turns in the look direction. |
| `infinity.worn_right_pitch()` | Number | The x rotation in degrees that points the right arm at its nearest piece that is away. While a piece leaves that arm, the arm points in the look direction. -90 is straight forward. |
| `infinity.worn_right_yaw()` | Number | The y rotation in degrees that turns the right arm toward its nearest piece that is away. While a piece leaves that arm, the arm turns in the look direction. |
| `infinity.worn_scale(arm, piece)` | Number | For worn projectile sets. 1 while the piece is on its arm or moves along it. 0 when the piece is away or is on the other arm. The arm (0 right, 1 left) and the piece index select the piece. Use it for the x_scale, y_scale and z_scale of the bone. |
| `infinity.worn_y(arm, piece)` | Number | For worn projectile sets (items of the infinity:worn_projectiles type). The y offset in pixels for the bone of one piece. It takes two numbers: the arm (0 right, 1 left) and the piece index. Add it to the y of the bone in render layer overrides. Each piece keeps its position on the arm. The lowest piece fires first. A piece that comes back moves up to the highest free position. |
