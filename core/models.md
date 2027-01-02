---
sidebar_position: 8
sidebar_label: Models
---

# Models

The core adds these model types for the files in `assets/my_addon/items/`.

## Item models

### `pugmeowla:animated`

Put it around a model that moves. Without it, a slot in the inventory shows the model as a still picture. It has one setting: `model`.

### `pugmeowla:weapon_look`

The model of a [chain weapon](chain-weapons.md) with looks. It also makes the metal hot when the blades burn.

| Setting | Type | Default | Description |
|---|---|---|---|
| `model` | Item model | Required | The normal model of the weapon. |
| `display` | ID | Required | A model that a look sits in the hand like. |
| `icon` | Object |  | A bigger picture for the inventory, see below. |
| `hot_from` | Float | `0` | Where the metal starts, in pixels from the bottom left to the top right of the model. Only the part above it gets hot. |

`icon` has these settings:

| Setting | Type | Default | Description |
|---|---|---|---|
| `behind` | Item model list |  | Models that the icon shows behind the blades. |
| `blades` | ID list | Required | The model is in the icon once for each of these models, at the same place. |

## Special models

Use these with the vanilla type `minecraft:special`.

| Type | What it shows |
|---|---|
| `pugmeowla:stone` | An Infinity Stone in its colours, with a moving shine |
| `pugmeowla:gauntlet` | A gauntlet with the stones that are in it |
| `pugmeowla:orb` | A container of two halves that opens |
| `pugmeowla:glowing_core` | A bright knot of light, such as the one in the Tesseract |

### `pugmeowla:gauntlet`

| Setting | Type | Default | Description |
|---|---|---|---|
| `model_layer` | ID | Required | The Palladium model layer of the gauntlet. |
| `slot_model_layers` | ID | Required | The folder of the model layers `slot_0` to `slot_5`, with one stone in each. |
| `texture` | ID | Required | The texture of the gauntlet. |

### `pugmeowla:orb`

| Setting | Type | Default | Description |
|---|---|---|---|
| `model_layer` | ID | Required | The Palladium model layer of the container. |
| `texture` | ID | Required | The texture of the container. |

### `pugmeowla:glowing_core`

| Setting | Type | Default | Description |
|---|---|---|---|
| `center` | [x, y, z] |  | The middle of the glow, in model pixels. |
| `color` | Color | `#6666FF` | The colour of the glow. |

## Model properties

| Type | Use it in | What it gives |
|---|---|---|
| `pugmeowla:gauntlet_stone` | `minecraft:condition` | True if the `slot` (0 to 5) of the gauntlet has a stone |
| `pugmeowla:contained_stone` | `minecraft:select` | The item ID of the stone in a container, or `minecraft:air` |
| `pugmeowla:gauntlet_stone` | `tints` | The colour of the stone in the `slot` (0 to 5) of the gauntlet |
| `pugmeowla:contained_stone` | `tints` | The colour of the stone in a container |

## Render layers

These are Palladium render layer types, for `assets/my_addon/palladium/render_layers/`.

### `pugmeowla:stone_container`

Shows a container on the player. It opens and closes, and you see the stone inside.

| Setting | Type | Default | Description |
|---|---|---|---|
| `model_layer` | ID | Required | The Palladium model layer of the container. |
| `texture` | ID | Required | The texture of the container. |
| `animation` | ID |  | An animation file with `open` and `close`, for a container on the body. Without it, the container shows as an orb in front of the chest. |
| `stone_bone` | Text | `time_stone` | The part of the model that the stone is at. |
| `stone_size` | Float | `0.8` | The size of the stone. |

### `pugmeowla:weapon_preview`

Shows a chain weapon on the stand in the customization menu. It never shows on a player.

| Setting | Type | Default | Description |
|---|---|---|---|
| `weapon` | ID | Required | The weapon. |
| `level` | Integer (1 to 100) | Required | The level that the weapon looks like. |
| `model` | ID |  | A look from `models/weapon_look`. |
