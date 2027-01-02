---
sidebar_position: 6
sidebar_label: Add Your Own Look
---

# Add Your Own Look

You can add a new look to Mjolnir with your own [Palladium](https://modrinth.com/mod/threetag-palladium) addon pack. You need a model, a texture and one small file. You do not need code.

In this example, the pack is `my_pack` and the look is `gold_hammer`.

## 1. The model

Open `assets/mjolnir/models/item/mjolnir.json` from Mjolnir in Blockbench. Change it, or build your own hammer in the same place. Export it as a **Java Block/Item** model to `assets/my_pack/models/weapon_look/gold_hammer.json`.

**Only a new texture?** Then the whole model is this:

```json title="assets/my_pack/models/weapon_look/gold_hammer.json"
{
  "parent": "mjolnir:item/mjolnir",
  "textures": {
    "0": "my_pack:item/gold_hammer",
    "particle": "my_pack:item/gold_hammer"
  }
}
```

## 2. The look

```json title="data/my_pack/palladium/customization/gold_hammer.json"
{
  "type": "mjolnir:hammer_look",
  "model": "my_pack:gold_hammer"
}
```

| Setting | Default | Description |
|---|---|---|
| `model` | Required | The model in `models/weapon_look`, without `.json`. |
| `weapon` | `mjolnir:mjolnir` | The weapon that gets the look. |
| `category` | The tab of Mjolnir | Another tab in the customization menu. |
| `unlockable` | `false` | If true, a player must unlock the look first. |

## 3. The name

```json title="assets/my_pack/lang/en_us.json"
{
  "palladium.customization.my_pack.gold_hammer": "Golden Hammer"
}
```

## 4. See it in the game

Put the folder in `palladium/addonpacks` in your game folder and start the game. Open the customization menu of Palladium and click the look. It shows in your hand, in your inventory, when you throw the hammer and on the ground.

On a server, the server and all players need the pack.

## Your own hammer

To make a new weapon and not a new look, use the item type `mjolnir:hammer`. It has the same settings as a [throwable weapon](/core/throwable-weapons).
