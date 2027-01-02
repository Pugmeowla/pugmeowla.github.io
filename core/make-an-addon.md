---
sidebar_position: 2
sidebar_label: Make an Addon
---

# Make an Addon

An addon for the core is a normal [Palladium](https://modrinth.com/mod/threetag-palladium) addon pack. You do not write Java.

## 1. Need the core

Add the core to `META-INF/neoforge.mods.toml` of your addon. Then the game tells players when it is missing.

```toml title="META-INF/neoforge.mods.toml"
[[dependencies.my_addon]]
modId="palladium"
type="required"
versionRange="[5.1.0,)"
ordering="AFTER"
side="BOTH"

[[dependencies.my_addon]]
modId="pugmeowla"
type="required"
versionRange="[0.1,)"
ordering="AFTER"
side="BOTH"
```

Your addon does not have to need Infinity Stone Core.

## 2. Use an ability

Put an [ability](abilities.md) of the core in your power, like each other ability type. This one gives telekinesis while the player holds a key:

```json title="data/my_addon/palladium/power/mover.json"
{
  "name": "Mover",
  "icon": "minecraft:ender_pearl",
  "abilities": {
    "telekinesis": {
      "type": "pugmeowla:telekinesis",
      "state": {
        "enabling": {
          "type": "palladium:key_bind",
          "behaviour": "held"
        }
      }
    }
  }
}
```

## 3. Make an item

Item files go in `addon/my_addon/item/`. The core adds these item types:

| Type | What it is |
|---|---|
| [`pugmeowla:throwable_weapon`](throwable-weapons.md) | A weapon that you throw and call back |
| [`pugmeowla:chain_weapon`](chain-weapons.md) | Two blades on chains |
| [`infinity:stone`](stones-and-gauntlets.md#a-stone) | A stone with a power |
| [`infinity:gauntlet`](stones-and-gauntlets.md#a-gauntlet) | A gauntlet for six stones |
| [`pugmeowla:stone_container`](stones-and-gauntlets.md#a-container) | A container for one stone |

To show your item in the creative tab **Pugmeowla's Addons**, set `"tab": "pugmeowla:addons"` in `properties`.

## 4. Test it

1. Put the folder of your addon in `palladium/addonpacks` of your game folder.
2. Start the game.
3. After a change in the `addon` or `data` folder, start the game again.
4. After a change in the `assets` folder, push **F3 + T**.

Palladium also writes its own documentation with all abilities. It is in `palladium/documentation` of your game folder.

## Old names

Before, the core was a part of Infinity Stone Core. The old names, such as `infinity:throwable_weapon`, still work. Use `pugmeowla:` for new addons.
