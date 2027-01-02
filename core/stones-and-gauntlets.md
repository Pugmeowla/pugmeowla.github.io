---
sidebar_position: 7
sidebar_label: Stones and Gauntlets
---

# Stones and Gauntlets

You can make your own stones, gauntlets and gauntlet skins with a few lines of JSON. You do not need java code.

The example pack has the name `my_addon`. To test it, put the folder in `palladium/addonpacks` in your game folder.

## A stone

```json title="addon/my_addon/item/ego_stone.json"
{
  "type": "infinity:stone",
  "color": "#FF69B4"
}
```

This is a complete stone. The core makes its look, its shine and its glow from the colour. The stone gives the power with the same ID, here `my_addon:ego_stone`. For the power, read [Add Your Own Stone](/isc/addon-development/your-own-stone).

| Setting | Type | Default | Description |
|---|---|---|---|
| `color` | Color | Required | The colour of the stone. |
| `glint_color` | Color | A lighter `color` | The colour of the shine. |
| `tooltip_color` | Color | `color` | The colour of the name in the tooltip of the gauntlet. |
| `gauntlet_slot` | Integer (0 to 5) | `0` | The slot of the gauntlet for this stone. |
| `power` | ID | The ID of the stone | The power that the stone gives. |
| `held_power` | ID |  | One more power for a player who holds the stone without a gauntlet. |
| `properties` | Object |  | The normal item settings of Palladium, if you want to change them. |

## A gauntlet

```json title="addon/my_addon/item/rose_gauntlet.json"
{
  "type": "infinity:gauntlet",
  "texture": "my_addon:models/rose_gauntlet"
}
```

The texture is `assets/my_addon/textures/models/rose_gauntlet.png`. A gauntlet holds six stones and gives their powers to the player. Right click opens its menu. It works in a hand and in the Curios hands slot.

| Setting | Type | Default | Description |
|---|---|---|---|
| `texture` | ID | The Infinity Gauntlet | The texture on the arm, on the item and on the ground. |
| `glow_texture` | ID |  | The parts that shine in the dark. |
| `glows_at_night` | Boolean | `false` | If true, the glow shows only at night. |
| `model_layer` | ID | The Infinity Gauntlet | The Palladium model layer, for a gauntlet with another shape. It can be different for wide and slim arms. |
| `forging` | Object |  | The anvil recipe, see below. Without it, there is no recipe. |
| `properties` | Object |  | The normal item settings of Palladium, if you want to change them. |

```json
"forging": {
  "cast": "my_addon:glove_cast",
  "plates": "#c:plates/gold",
  "count": 6,
  "levels": 20
}
```

| Setting | Type | Default | Description |
|---|---|---|---|
| `cast` | ID | Required | The item in the left slot of the anvil. |
| `plates` | #tag | Required | The items in the right slot. |
| `count` | Integer (1 to 64) | `6` | How many plates the recipe needs. |
| `levels` | Integer (0 to 100) | `20` | The price in experience levels. |

## A gauntlet skin

A skin is an entry in the customization menu of Palladium. It changes the gauntlet on the arm, in the inventory and on the ground.

```json title="data/my_addon/palladium/customization/red_gauntlet.json"
{
  "type": "infinity:gauntlet_skin",
  "texture": "my_addon:models/red_gauntlet"
}
```

| Setting | Type | Default | Description |
|---|---|---|---|
| `texture`, `glow_texture`, `glows_at_night`, `model_layer` |  |  | The same as for a gauntlet. `texture` is required. |
| `gauntlet` | ID | All gauntlets | The gauntlet that the skin is for. |
| `category` | ID | `infinity:infinity_gauntlet` | The tab in the customization menu. |
| `unlockable` | Boolean | `false` | If true, a player must unlock the skin first. |

The name comes from your language file: `"palladium.customization.my_addon.red_gauntlet": "Red Gauntlet"`.

## A container

`infinity:stone_container` holds one stone, such as the Orb and the Eye of Agamotto. When the container is open, the player can take the stone out and put another stone in. An open container gives the power of its stone.

| Setting | Type | Default | Description |
|---|---|---|---|
| `properties` | Object | Required | The normal item settings of Palladium, such as the components and the creative tab. |
| `use` | `held` or `worn` | `held` | How the player uses it: in a hand, or on the body. |
| `stone` | ID |  | The stone that is in a new container. |
| `combination_length` | Integer (0 to 64) | `0` | How many turns of the lock open the container for the first time. 0 is no lock. |
| `unstable` | Boolean | `false` | If true, an open container in the hand is as dangerous as the bare stone. |
| `starts_open` | Boolean | `false` | If true, a new container is open and never closes. |

The container opens with the ability [`pugmeowla:stone_container`](abilities.md#pugmeowlastone_container). The condition [`pugmeowla:stone_container`](conditions-and-values.md#pugmeowlastone_container) checks it.

## The infinity circuit

Stones in the same gauntlet can make each other better. A circuit is a list of links from one stone to the next. You can add a circuit for your own stones:

```json title="data/my_addon/infinity_circuit/my_stones.json"
{
  "links": [
    { "from": "my_addon:ego_stone", "to": "infinity:mind_stone", "power": "my_addon:big_ego" }
  ]
}
```

| Setting | Type | Default | Description |
|---|---|---|---|
| `from` | ID | Required | The stone that gives its energy. |
| `to` | ID | Required | The stone that becomes better. |
| `power` | ID |  | A power that the player gets while the two stones are in the gauntlet. |

The condition [`pugmeowla:infinity_circuit`](conditions-and-values.md#pugmeowlainfinity_circuit) checks a link, so an ability can need it.

## Immune to a stone

An entity can be immune to a stone in two ways:

- The ability [`pugmeowla:stone_immunity`](abilities.md#pugmeowlastone_immunity), for a player with a power.
- The entity tag `pugmeowla:immune_to/<stone>`, for example `data/pugmeowla/tags/entity_type/immune_to/mind_stone.json`.

## Turn stones off

An inactive stone is dull, has no shine and gives no powers. Your power can turn off one stone or all stones of an entity:

- The ability [`pugmeowla:suppress_stones`](abilities.md#pugmeowlasuppress_stones) works for as long as it is enabled.
- The action [`pugmeowla:suppress_stones`](conditions-and-values.md#pugmeowlasuppress_stones) works for a set time, for example after a hit.
- The action [`pugmeowla:restore_stones`](conditions-and-values.md#pugmeowlarestore_stones) turns them on again.

## Tags for your items

Stones, gauntlets, containers and weapons of other types can use the same rules. Put them in these item tags:

| Tag | What it is for |
|---|---|
| `pugmeowla:infinity_stones` | All Infinity Stones |
| `pugmeowla:gauntlets` | All gauntlets |
| `pugmeowla:stone_containers` | All containers with a stone |
| `pugmeowla:throwable_weapons` | Weapons that come back, such as Mjolnir |
| `pugmeowla:chain_weapons` | Weapons on chains, such as the Blades of Chaos |
| `pugmeowla:ground_items` | All items that lie on the ground as an object, and not as a small item that turns. The five tags above are in it. |

## Blocks that react

The Power Stone, the Time Stone and the Reality Stone change blocks. These data maps in `data/pugmeowla/data_maps/block/` say which block becomes which:

| File | What it does |
|---|---|
| `cracks_to.json` | Blocks that crack below a heavy landing |
| `repairs_to.json` | Cracked blocks that the Time Stone repairs |
| `variants.json` | The next variant of a block for the Reality Stone |

```json title="data/pugmeowla/data_maps/block/repairs_to.json"
{
  "values": {
    "my_addon:cracked_marble": "my_addon:marble"
  }
}
```
