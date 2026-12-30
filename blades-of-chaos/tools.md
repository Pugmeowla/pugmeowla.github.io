---
sidebar_position: 4
sidebar_label: Mining and Smelting
---

import Shots from '@site/src/components/Shots';

# Mining and Smelting

## Ore veins

Aim at an ore and **tap** left click to throw a blade. The blade takes out the ore and the ores of the same type that touch it. All drops and experience come to you.

Efficiency makes the vein larger:

| Efficiency | Ores for each throw |
|---|---|
| None | 8 |
| I | 12 |
| II | 16 |
| III | 24 |
| IV | 40 |
| V | The full vein |

The blades mine ores like an iron pickaxe. They can take out diamonds, but not Ancient Debris. Fortune and Silk Touch work too.

[Auto Smelt](abilities.md#auto-smelt) turns the raw ore into ingots.

<Shots
  images={[
    ['ore-throw', 'Throw a blade at the ore'],
    ['ore-after', 'The full vein comes out with Efficiency V'],
  ]}
/>

## Smelt items in your hands

1. Hold the blades in your main hand.
2. Put an item that a furnace can smelt in your off hand.
3. Wait. The blades smelt the items one at a time, as fast as a furnace. They need no fuel.

You get the finished item and the experience. If the result can be smelted again, the blades continue. For example, cobblestone becomes stone and then smooth stone.

- You can not attack, throw or block while the blades smelt.
- It does not work underwater.
- The blades do not smelt tools and armor.

<Shots
  images={[
    ['smelt', 'The blades smelt the item between them'],
  ]}
/>

:::note
The second blade uses your off hand. If you put an item there that the blades can not smelt, it goes back to your inventory.
:::

## Pick up items

- **Attacks** pull the items and experience that they touch to you.
- **A thrown blade** brings items and experience within 1.5 blocks of its way.
- **Item frames and armor stands:** throw a blade at one to take an item from it. A blade takes one item from an armor stand at a time.

## Blocks that the blades break

The attacks and the thrown blades go through these blocks and break them:

- Glass, ice and packed ice
- Leaves, flowers, grass, vines and bamboo
- Crops, melons, pumpkins, sugar cane and cactus
- Cobwebs, snow and powder snow
- Decorated pots, flower pots and scaffolding
- Pointed dripstone and amethyst clusters

Be careful near your farm. The blades break crops that are not ready.

<Shots
  images={[
    ['farm-above', 'Harvest a wheat field'],
    ['farm-cactus', 'Cactus and bamboo'],
    ['cobwebs', 'Cobwebs in a mineshaft'],
    ['pots', 'Decorated pots'],
  ]}
/>

## Hit blocks with a thrown blade

| Block | What happens |
|---|---|
| Button, lever | Works the switch |
| Bell, note block | Makes a sound |
| Target, big dripleaf | Same as a hit by an arrow |
| Sculk sensor, sculk shrieker | Activates |
| Tripwire | Cuts it. The trap does not start |
| Jukebox | The disc comes out |
| Full beehive or bee nest | Drops honeycomb. The bees get angry, unless there is smoke |
| Campfire, candle | Lights it |
| TNT | Lights it |
| Nether portal frame | Lights the portal |
| Wet sponge | Dries it |

The last four rows do not work in water.

<Shots
  images={[
    ['honeycomb', 'Honeycomb from a bee nest'],
    ['portal', 'Light a Nether portal'],
  ]}
/>
