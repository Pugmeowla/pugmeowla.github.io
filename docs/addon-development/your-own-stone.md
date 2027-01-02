---
sidebar_position: 2
sidebar_label: Add Your Own Stone
---

# Add Your Own Stone

A new Infinity Stone needs two small files in your addon pack, and no code. This example adds an Ego Stone with the namespace `my_addon`.

## 1. The stone

```json title="addon/my_addon/item/ego_stone.json"
{
  "type": "infinity:stone",
  "color": "#FF69B4",
  "gauntlet_slot": 4
}
```

- `color` is the colour of the stone. It is also the colour of the Cosmi-Rod when the stone is in it.
- `gauntlet_slot` is the slot, from 0 to 5. See [Gauntlet slots](index.md#gauntlet-slots).

You do not need a model or a texture. All other settings are on the page [Stones and Gauntlets](/core/stones-and-gauntlets#a-stone).

## 2. The power

This is a normal Palladium power with the same name as the stone. You can use all abilities of Palladium and all [abilities of the core](/core/abilities).

`data/my_addon/palladium/power/ego_stone.json`

```json
{
  "name": "Ego Stone",
  "icon": "my_addon:ego_stone",
  "abilities": {
    "speed": {
      "type": "palladium:dummy",
      "properties": {
        "title": "Speed",
        "icon": "minecraft:sugar"
      }
    }
  }
}
```

The stone then works in the gauntlet, the Orb, the Eye of Agamotto and the Cosmi-Rod.

## Your own gauntlet

A gauntlet, a gauntlet skin, a container and a circuit are as short as a stone. See [Stones and Gauntlets](/core/stones-and-gauntlets).

## Structures that generate once

The core has a structure placement with one structure in each world. Use it in your `structure_set`:

```json
{
  "structures": [
    {
      "structure": "my_addon:my_temple",
      "weight": 1
    }
  ],
  "placement": {
    "type": "pugmeowla:once",
    "salt": 12345,
    "biomes": "#my_addon:has_structure/my_temple",
    "min_distance": 90,
    "biome_radius": 9,
    "biome_y": 64
  }
}
```

`min_distance` is the smallest distance from the spawn, in chunks.
