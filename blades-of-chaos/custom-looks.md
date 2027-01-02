---
sidebar_position: 13
sidebar_label: Add Your Own Look
---

# Add Your Own Look

You can add a new look to the blades with your own [Palladium](https://modrinth.com/mod/palladium) addon pack. You need a model, a texture and one small file. You do not need Java, and you do not change the files of Blades of Chaos.

The mod makes the rest from your model:

- the icon in the inventory, with both blades and the chains
- the blades in both hands, on the chains and on the back
- the red hot metal when the blades burn
- the tile in the customization menu

## The files

In this example, the pack is `my_pack` and the look is `frost_blades`. Use only small letters, numbers and `_`.

```
my_pack/
├── pack.mcmeta
├── META-INF/neoforge.mods.toml                      (only to make a jar)
├── assets/my_pack/
│   ├── models/weapon_look/frost_blades.json         the model
│   ├── textures/item/frost_blades.png               the texture
│   └── lang/en_us.json                              the name (optional)
└── data/my_pack/palladium/customization/
    └── frost_blades.json                            adds the look to the menu
```

To test the pack, put the folder into `palladium/addonpacks` in your game folder.

## 1. The model

1. Open `assets/gow/models/item/blade_of_chaos.json` from Blades of Chaos in Blockbench. It shows you the size and the place of a blade.
2. Change it, or build your own blade in the same place. The handle is at the bottom left, and the blade points to the top right.
3. Export it as a **Java Block/Item** model to `models/weapon_look/frost_blades.json`.
4. Check that the textures in the file have your pack name:

```json
"textures": {
  "blade": "my_pack:item/frost_blades",
  "particle": "#blade"
}
```

The **Display** tab is optional. Without it, your blade sits in the hand like the normal one.

**Only a new texture?** Then the whole model is this:

```json title="assets/my_pack/models/weapon_look/frost_blades.json"
{
  "parent": "gow:item/blade_of_chaos",
  "textures": {
    "blade": "my_pack:item/frost_blades",
    "glow": "my_pack:item/frost_blades_glow"
  }
}
```

`glow` is the part that always shines. Leave that line out to keep the normal glow.

## 2. The look

```json title="data/my_pack/palladium/customization/frost_blades.json"
{
  "type": "gow:blades_look",
  "model": "my_pack:frost_blades"
}
```

| Field | What it does |
|---|---|
| `weapon` | The weapon that gets the look. Optional. Without it, this is the Blades of Chaos. |
| `model` | The model in `models/weapon_look`, without `.json`. |
| `level` | The level that the blades need for this look. Optional. Without it, the look is always open. |
| `category` | Another tab in the customization menu. Optional. |

## 3. The name

Without a language file, the menu shows the file name: `frost_blades` is "Frost Blades". For another name:

```json title="assets/my_pack/lang/en_us.json"
{
  "palladium.customization.my_pack.frost_blades": "Blades of Winter"
}
```

## 4. See it in the game

Start the game again and open your world. Then open the customization menu of Palladium and go to the tab **Blades of Chaos**. After that, you can change the model and the texture and push **F3 + T** to load them again. A change in the `data` folder needs a new start of the world.

On a server, the server and all players need the pack.

## Good to know

- Only the part above the handle gets red hot. A part of your model with `light_emission` never does, because it shines by itself.
- Keep textures in `textures/item`. The hot metal does not work for textures in other folders.
- If a player does not have the model, they see the normal blades.

## For your own weapon

This works for each [`pugmeowla:chain_weapon`](/core/chain-weapons). The item model of the weapon needs the type `pugmeowla:weapon_look` around its normal model:

```json title="assets/my_pack/items/my_weapon.json"
{
  "model": {
    "type": "pugmeowla:weapon_look",
    "display": "my_pack:item/my_weapon",
    "hot_from": 18,
    "model": { "type": "minecraft:model", "model": "my_pack:item/my_weapon" }
  }
}
```

`display` is the model that says how a look sits in the hand. `hot_from` is where the metal starts: the X and the Y of that place in Blockbench, added together.
