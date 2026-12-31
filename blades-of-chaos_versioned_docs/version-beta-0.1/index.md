---
sidebar_position: 1
sidebar_label: Getting Started
---

import Shots from '@site/src/components/Shots';

# Blades of Chaos

![Blades of Chaos](/img/gow/blades_of_chaos.png)

Blades of Chaos is an addon for [Infinity Stone Core](/isc/). It adds the two chained blades from God of War. One item gives you a blade in each hand, on chains around your arms. This wiki is for the version **beta 0.1**.

<Shots
  images={[
    ['front', 'A blade in each hand, with the chains around your arms'],
  ]}
/>

## Requirements

| Needs | Version |
|---|---|
| Minecraft with NeoForge | 26.1.2 |
| [Palladium](https://modrinth.com/mod/threetag-palladium) | 5.0.0 or newer |
| [Infinity Stone Core](/isc/) | 0.1 or newer |

## Installation

1. Install Palladium and Infinity Stone Core.
2. Start the game one time, then close it.
3. Put `blades_of_chaos-beta-1.zip` in the folder `palladium/addonpacks` of your Minecraft folder. Do not unzip it.
4. Start the game again.

On a server, the addon must be on the server and on each player's game.

## How to get the blades

The blades have no recipe, and you can not find them in the world. Take them from the **ISC Addons** tab in creative mode, or use this command:

```
/give @s gow:blades_of_chaos
```

The blades [bind to you](ownership.md) as soon as they are in your inventory.

## Controls

These are the default keys.

| Input | What it does |
|---|---|
| Left click | [Light attack](combat.md#light-attacks) |
| Short right click | [Heavy attack](combat.md#heavy-attacks) |
| Left click during a sprint | [Pounce](combat.md#sprint-attacks) |
| Short right click during a sprint | [Slam](combat.md#sprint-attacks) |
| Hold right click | [Block](combat.md#block-and-parry) and aim |
| Left click just after a parry | [Counter attack](combat.md#counter-attack) |
| Hold right click, then left click | [Throw a blade](throwing.md) and pull the target to you |
| Hold right click, then hold left click | [Throw a blade](throwing.md) and pull yourself to the target |

<Shots
  images={[
    ['light-finisher', 'Light attacks'],
    ['heavy-crush', 'Heavy attacks'],
    ['pull-enemy', 'Pull an enemy to you'],
    ['swing-chain', 'Swing through a canyon'],
  ]}
/>

## More about the blades

- [Combat](combat.md): attacks, blocks and parries
- [Throw and Grapple](throwing.md): pull enemies, fly to them and swing from blocks
- [Mining and Smelting](tools.md): take out ore veins and cook items
- [Abilities](abilities.md): the four abilities in the power screen
- [Ownership](ownership.md): why you can not lose the blades
- [Stats and Enchantments](stats.md): all numbers in one place
