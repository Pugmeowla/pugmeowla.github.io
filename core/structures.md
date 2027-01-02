---
sidebar_position: 9
sidebar_label: Structures
---

# Structures

The core adds these types for the world files of your addon, in `data/my_addon/worldgen/`.

## One building in each world

The placement `pugmeowla:once` puts a structure at one place in each world. The seed of the world picks the direction. `/locate` and maps can find the place.

```json title="data/my_addon/worldgen/structure_set/tower.json"
{
  "structures": [
    { "structure": "my_addon:tower", "weight": 1 }
  ],
  "placement": {
    "type": "pugmeowla:once",
    "salt": 482913,
    "biomes": "#minecraft:is_forest",
    "min_distance": 40
  }
}
```

| Setting | Type | Default | Description |
|---|---|---|---|
| `salt` | Integer | Required | A number of your own, so that two structures do not get the same place. |
| `biomes` | ID, #tag or list | Required | The biomes that the place must be in. |
| `min_distance` | Integer (0 to 10000) | `20` | The shortest distance from the middle of the world, in chunks. |
| `biome_radius` | Integer (0 to 16) | `1` | How many chunks around the place must also be in these biomes. |
| `biome_y` | Integer | `64` | The height at which the core checks the biome. |
| `near` | Object |  | Puts the place next to a structure of another set, see below. |

`near` has these settings:

| Setting | Type | Default | Description |
|---|---|---|---|
| `structure_set` | ID | Required | The other structure set, for example `minecraft:villages`. |
| `offset` | Integer (1 to 16) | `5` | How many chunks away from the start of the other structure. |

## A large building

The structure type `pugmeowla:landmark` places one template or a grid of templates. Vormir uses it. The file also needs the normal settings of a structure, such as `biomes` and `step`.

| Setting | Type | Default | Description |
|---|---|---|---|
| `template` | ID | Required | The template of the building. With a `grid`, the folder of its parts. |
| `grid` | Object |  | For a building that is larger than one template, see below. |
| `anchor` | `surface`, `ocean_floor` or `fixed` | `surface` | What the height starts from: the ground, the ground below the water, or the height 0. |
| `y` | Integer | `0` | Blocks to add to that height. |
| `max_top` | Integer |  | The top of the building is never above this height. |
| `rotate` | Boolean | `true` | If true, the building gets a random rotation. |
| `guardian` | Object |  | A villager that stands there and sells maps, see below. |
| `sacrifice` | Object |  | What a player gets for a pet that falls from the cliff, see below. |

`grid` has these settings. The templates have the names `folder/x_z`. A part that is missing stays empty.

| Setting | Type | Default | Description |
|---|---|---|---|
| `columns` | Integer (1 to 17) | Required | The number of parts from west to east. |
| `rows` | Integer (1 to 17) | Required | The number of parts from north to south. |
| `size` | Integer (1 to 16) | `16` | The size of one part, in blocks. |

`guardian` has these settings:

| Setting | Type | Default | Description |
|---|---|---|---|
| `offset` | [x, y, z] | Required | The place in the building. |
| `name` | Text | Required | The name of the villager. |
| `maps` | Map list |  | The maps that the villager sells. |

Each map in `maps` has these settings:

| Setting | Type | Default | Description |
|---|---|---|---|
| `structure` | ID | Required | The structure that the map shows. |
| `cost` | Item stack | Required | The price. |
| `name` | Text | Required | The name of the map. |
| `icon` | ID | Required | The mark on the map, for example `minecraft:target_x`. |

`sacrifice` has these settings:

| Setting | Type | Default | Description |
|---|---|---|---|
| `item` | Item stack | Required | The item that the player gets. |
| `min_fall` | Float (3 to 1000) | `20` | How far the pet must fall, in blocks. |
| `message` | Text |  | A message for the player. |

## A building underground

The structure type `pugmeowla:open_jigsaw` is the same as `minecraft:jigsaw`, but it spawns only where it has room. The whole structure must be in its biomes, not only the middle.

| Setting | Type | Default | Description |
|---|---|---|---|
| `max_buried` | Float (0 to 1) | `0.35` | The part of its space that may be solid ground, from 0 to 1. |
| `floor` | Integer (0 to 256) | `0` | How many blocks above its lowest block that space starts. |

## Hidden loot

The structure processor `pugmeowla:hidden_container` sometimes puts a container with loot in a piece.

| Setting | Type | Default | Description |
|---|---|---|---|
| `pos` | [x, y, z] | Required | The place in the piece. It may be outside of the piece, such as below its floor. |
| `block` | Block state | Required | The container, for example a chest. |
| `loot_table` | ID | Required | The loot in the container. |
| `chance` | Float (0 to 1) | `1` | The chance that the container is there. |

## Maps in loot

The loot function `pugmeowla:structure_map` makes a map to a structure. It is like `minecraft:exploration_map`, but the structure can be in another dimension. Use it on the item `minecraft:map`.

| Setting | Type | Default | Description |
|---|---|---|---|
| `destination` | #tag | Required | The structures that the map can show. |
| `dimension` | ID | Required | The dimension of the structure. |
| `decoration` | ID | Required | The mark on the map, for example `minecraft:red_x`. |
| `zoom` | Integer | `2` | The zoom of the map. |
| `search_radius` | Integer | `50` | How far the game looks for the structure, in chunks. |
