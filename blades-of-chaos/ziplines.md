---
sidebar_position: 9
sidebar_label: Ziplines
---

import Shots from '@site/src/components/Shots';

# Ziplines

Throw a blade to a far block and slide down its chain. Buy **Zipline** in the [skill tree](skill-tree.md).

1. Stand on the ground, or hang from a wall or ceiling with [Blade Climb](climbing.md).
2. Hold **right click** to aim at a block that is lower than you. It can be up to **150 blocks** away.
3. Hold **Sneak**.
4. **Left click**.

<Shots
  images={[
    ['zipline', 'Slide down the chain'],
    ['zipline-enemy', 'You can also aim at an enemy'],
  ]}
/>

:::warning
Aim first, then sneak. If you sneak first and then right click, you [unbind the blades](ownership.md#unbind-the-blades).
:::

## On the chain

| Input | What it does |
|---|---|
| Hold W | Pull your legs up and go faster |
| S | Brake |
| Jump | Jump off with your speed. You take no fall damage for a moment |
| Aim + hold left click | Jump off and [grapple](throwing.md#grapple-to-a-block) |
| Left click | Drop attack |
| Aim, then Sneak, then left click | Throw a second zipline and go on along that one |

Only a jump lets go. Sneak does nothing on the chain.

You can also throw a zipline while you swing.

<Shots
  images={[
    ['b2-tuck', 'Pull your legs up to go faster'],
    ['b2-zipzip', 'From one zipline to the next'],
    ['b2-cfight', 'Attack on a chain'],
    ['b2-szip', 'Throw a zipline while you swing'],
  ]}
/>

## Enemies

Aim at an enemy, and the chain holds it. It can not move for up to 4 seconds, and you slide into it. Bosses still move, and the chain follows them.

## Upgrades

| Upgrade | What it does |
|---|---|
| Uphill Zipline | The chain can also go up, even straight up. Hold W to climb. Press W two times for a big pull. S slides back |
| Red Hot Zipline | Use middle click in place of left click. The chain gets red hot, and an enemy on its end burns |
| Zipline Slam | You hit the enemy at the end for 12 damage, and all enemies within 3 blocks for 6.4. A red hot chain adds an explosion |
| Standing Zipline | [Leave the chain up](#leave-a-chain-up) |

On a chain that goes up, one hand holds the chain. You can attack, aim and throw with the other hand.

<Shots
  images={[
    ['zipline-uphill', 'Climb up a chain'],
    ['zipline-hot', 'A red hot chain'],
    ['b2-up', 'Climb straight up'],
    ['b2-hot', 'Slide down a red hot chain'],
    ['b2-zslam', 'Zipline Slam'],
    ['zipline-slam', 'Land with an explosion'],
  ]}
/>

## Leave a chain up

Buy **Standing Zipline**. Then hold **Sneak** and **jump** off your zipline. The chain stays, and everyone can use it.

<Shots
  images={[
    ['b2-stand', 'Slide down'],
    ['b2-stand2', 'Jump off, and the chain stays'],
  ]}
/>

One blade stays in the block at the end. Until it comes back, you have only one blade:

- You can use light attacks, throw and pull.
- You can not climb or use moves with two blades.

The blade comes back when one of these happens:

- You right click it.
- 5 minutes are over.
- Someone breaks the block at the end.
- You throw a new zipline.
- You die, leave the game, change the dimension or go very far away.

If players are on the chain at that moment, they fall without damage.

<Shots
  images={[
    ['zipline-standing', 'Take hold of a chain that stays up'],
  ]}
/>

## Use the chain of a friend

Jump up to the chain of a friend, or fall on it, to take hold of it. Hold Sneak if you do not want to.

- **With the blades in your hand:** you can slide down, and climb up with Uphill Zipline. You can also throw your own zipline from there.
- **Without the blades:** you can only slide down, and only on a chain that a player left up.

If your friend lets go, you fall too, without damage.

You can also [pull a friend up](throwing.md#harm-and-gentle) to you with Gentle mode while you climb a chain. A friend with the blades takes hold of your chain.
