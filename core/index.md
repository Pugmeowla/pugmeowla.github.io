---
sidebar_position: 1
sidebar_label: Getting Started
---

# Pugmeowla's Core

Pugmeowla's Core is the very cool core mod with all the Java code for my other addons. It does jack crap without any addons using it, which is very cool.

## Install it

| Needs | Version |
|---|---|
| Minecraft with NeoForge | 26.1.2 |
| [Palladium](https://modrinth.com/mod/threetag-palladium) | 5.1.0 or newer |

1. Put Palladium and Pugmeowla's Core in your `mods` folder.
2. Put each addon that you want in the same folder.
3. On a server, do the same on the server and on each player's game.

## Basic Info

The core has many parts, for example the chains, the thrown weapons and the Snap. When a world starts, the core looks at the items and the powers of your addons. It starts only the parts that they use. All other parts stay off. I hope I optimised it well enough so it doesnt go kapow.

## Make your own addon

You only need JSON files. Start here:

- [Make an Addon](make-an-addon.md): the first steps
- [Abilities](abilities.md): all ability types for your powers
- [Conditions, values and queries](conditions-and-values.md)
- [Throwable Weapons](throwable-weapons.md): a hammer, a shield or an axe that comes back
- [Chain Weapons](chain-weapons.md): blades on chains, with combos, grapples and upgrades
- [Stones and Gauntlets](stones-and-gauntlets.md): items for stones, a gauntlet and containers
- [Models](models.md): item models and render layers
- [Structures](structures.md): one building in each world, maps and hidden loot

## Settings of the game

The settings are in the NeoForge mod menu and in `config/pugmeowla-common.toml`. The page [Commands & Config](/isc/commands-and-config#config) explains them.
