---
sidebar_position: 3
sidebar_label: Conditions & Values
---

# Conditions & Values

## Conditions

### `infinity:gauntlet_slot`

Checks the Infinity Gauntlet the entity wears (Curios hands, then offhand, then main hand), or the gauntlet item in context, for an item in one slot or any slot.

| Setting | Type | Description |
|---|---|---|
| `item` | Ingredient | The item to look for. Leave it out to match any of the six stones. |
| `slot` | Integer | Gauntlet slot from 0 to 5. Leave it out to check every slot. |

```json
{
  "type": "infinity:gauntlet_slot",
  "item": "infinity:power_stone"
}
```

### `infinity:gauntlet_arm`

Checks which arm the Infinity Gauntlet is drawn on: the main arm when it's in the main hand, and the other arm when it's in the offhand or the Curios hands slot.

| Setting | Type | Description |
|---|---|---|
| `arm` | `none`, `left`, `right` or `both` | The arm to check for. |
| `stone` | `power`, `space`, `reality`, `soul`, `time` or `mind` | Optional. Checks the arm holding this stone instead, either loose or inside a gauntlet. A gauntlet wins over a loose stone, and the main hand over the offhand. |

This is how the Power Blast picks which arm to fire from:

```json
{
  "type": "infinity:gauntlet_arm",
  "arm": "right",
  "stone": "power"
}
```

### `infinity:main_arm`

Checks which arm the entity uses as its main arm, so right-handed and left-handed players can use different models.

| Setting | Type | Description |
|---|---|---|
| `arm` | `left` or `right` | The arm to check for. |

## Values

### `infinity:gauntlet_stone_color`

Returns the colour of the stone in one slot of the Infinity Gauntlet in context, or of the one the entity wears.

| Setting | Type | Description |
|---|---|---|
| `slot` | Integer | Gauntlet slot from 0 to 5. |
| `glint` | Boolean | Optional. Returns the glint colour instead of the stone colour. |

## Icons

### `infinity:snap`

Shows one icon while the worn Infinity Gauntlet can snap, and another while it's recovering.

| Setting | Type | Description |
|---|---|---|
| `ready` | Icon | Icon shown when the gauntlet can snap. |
| `cooldown` | Icon | Icon shown while the gauntlet is on its snap cooldown. |

### `infinity:reality_saved_block`

Shows the player's saved Reality Stone block, bubbles for saved air, or the Reality Stone when nothing is saved.
