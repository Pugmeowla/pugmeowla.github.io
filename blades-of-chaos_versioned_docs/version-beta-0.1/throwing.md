---
sidebar_position: 3
sidebar_label: Throw and Grapple
---

import Shots from '@site/src/components/Shots';

# Throw and Grapple

Hold right click to aim. Then left click to throw a blade on its chain. The chain reaches **32 blocks**.

A throw does **9.6** damage, burns the target for 3 seconds and lights creepers.

<Shots
  images={[
    ['throw', 'A blade on its way to a Piglin Brute'],
  ]}
/>

## Tap or hold

The left click decides who moves:

| Target | Tap left click | Hold left click |
|---|---|---|
| Creature or player | Pulls it to you | Pulls you to it |
| Heavy creature | Staggers it | Pulls you to it |
| Block | Hits the block, [takes out ores](tools.md#ore-veins) | Pulls you to the block |
| Item | Pulls it to you | Pulls it to you |

## Aim marks

Marks around the crosshair show what the throw does.

| Mark | Meaning |
|---|---|
| Red corners | You can pull this creature |
| Orange corners with a line below | Too heavy to pull |
| White hooks | A block |
| Yellow dots | An item |
| Grey dots | Nothing in range |

## Pull an enemy to you

Tap left click. The enemy flies to you, and can not move or attack for half a second. It also does 4 damage to all others that it hits on its way.

<Shots
  images={[
    ['pull-enemy', 'The blade hits the enemy'],
    ['pull-land', 'The enemy flies to you'],
  ]}
/>

If the enemy is more than 2 blocks below you, the chain lifts it up to you.

These creatures are too heavy: Elder Guardian, Ender Dragon, Giant, Iron Golem, Ravager, Warden, Wither and bosses from other mods.

## Fly to an enemy

Hold left click. You fly to the enemy, and both blades hit it when you arrive. This hit does **12** damage to all enemies within 2.5 blocks. After a longer flight, it pushes them farther. You get the full push after 8 blocks.

This works on heavy creatures too. Release the button or sneak to stop.

<Shots
  images={[
    ['fly-to-enemy', 'The blade hits the enemy'],
    ['fly-hit', 'You arrive'],
  ]}
/>

## Grapple to a block

Aim at a solid block and hold left click.

- **A wall:** you fly to it and hang from it. If the top of the wall is at most 2 blocks above the blade, you climb over it.
- **A ceiling:** you hang below it.
- **The floor:** you fly to that place and land.

If the block is nearer than 9 blocks, one blade is enough. For a longer way, you throw both.

You keep hanging when you release the button.

<Shots
  images={[
    ['grapple-wall', 'Both blades in a high wall'],
    ['grapple-climb', 'On the way up'],
  ]}
/>

## Swing

While you hang on the chain:

| Input | What it does |
|---|---|
| Movement keys | Swing. Push in the direction of the swing to go faster |
| Mouse wheel up | Shorter chain, minimum 1.5 blocks |
| Mouse wheel down | Longer chain, maximum 32 blocks |
| Tap left click | Throws a blade to a new place and swings on from there |
| Hold left click | Throws a blade to a new place and pulls you there |
| Jump | Leaps off the chain. A fast swing takes you far |
| Sneak | Lets go |

You do not need to aim with right click while you hang.

<Shots
  images={[
    ['swing', 'From one hold to the next'],
    ['swing-front', 'The chain holds you'],
    ['swing-first-person', 'First person: throw the free blade'],
    ['swing-high', 'At the top of a swing'],
  ]}
/>

The chain breaks your fall. After you let go, you can take fall damage again.
