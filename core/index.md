---
sidebar_position: 1
sidebar_label: Getting Started
---

# Pugmeowla's Core

Pugmeowla's Core is the mod with all the Java code. On its own, it does nothing. Other addons use it, and you can use it for your own addon.

These addons need it:

- [Infinity Stone Core](/isc/): the six Infinity Stones and the gauntlet
- [Mjolnir](/mjolnir/): the hammer of Thor
- [Blades of Chaos](/blades-of-chaos/): the two chained blades

Each addon works without the other two.

## Install it

| Needs | Version |
|---|---|
| Minecraft with NeoForge | 26.1.2 |
| [Palladium](https://modrinth.com/mod/threetag-palladium) | 5.1.0 or newer |

1. Put Palladium and Pugmeowla's Core in your `mods` folder.
2. Put each addon that you want in the same folder.
3. On a server, do the same on the server and on each player's game.

## It sleeps until an addon needs it

The core has many parts, for example the chains, the thrown weapons and the Snap. When a world starts, the core looks at the items and the powers of your addons. It starts only the parts that they use. All other parts stay off.

This is the time that the core needs for one player in each game tick. A game tick is 50 milliseconds, which is 50,000 microseconds.

| Addons | Running event listeners | Time for each player |
|---|---|---|
| None | 7 | Too small to measure |
| Mjolnir | 19 | 0.19 microseconds |
| Infinity Stone Core | 32 | 0.19 microseconds |
| Blades of Chaos | 71 | 1.3 microseconds |
| All three | 103 | 2.3 microseconds |

These numbers are from a test server, with players that use no ability. Your computer can give other numbers.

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
