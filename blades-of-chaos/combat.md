---
sidebar_position: 2
sidebar_label: Combat
---

import Shots from '@site/src/components/Shots';

# Combat

They reach 5 blocks and can hit many enemies at the same time. Glass, leaves and plants do not stop them, because the blades [break them](tools.md#blocks-that-the-blades-break). The damage on this page is for a player with no enchantments

## Light attacks

Left click for a light attack. Each click is the next attack in a combo of six. If you wait too long, the combo starts again.

| Attack | Damage | Area |
|---|---|---|
| 1. Slash | 4.8 | In front |
| 2. Backhand | 4.8 | In front |
| 3. Spin | 5.6 | In front |
| 4. High and low cut | 2 × 3.2 | In front |
| 5. Whirl | 3 × 2.8 | All around you |
| 6. Finisher | 3 × 4.8 | All around you |

The finisher also throws enemies into the air and burns them for 3 seconds.

<Shots
  images={[
    ['light-slash', 'The first cuts hit all enemies in front of you'],
    ['light-whirl', 'The whirl hits all around you'],
    ['light-finisher', 'The end of the finisher'],
    ['warden', 'The attacks also hurt a Warden'],
  ]}
/>

## Heavy attacks

Use single right click for a heavy attack. The blades hit the ground 4 blocks in front of you and burn enemies for 2 seconds. This is a series of three.

| Attack | Damage | Radius of the hit |
|---|---|---|
| 1. Chop | 8.8 | 1.75 blocks |
| 2. Second chop | 8.8 | 1.75 blocks |
| 3. Crush | 14.4 | 2.75 blocks |

The crush also throws enemies into the air. Each heavy attack melts snow and burns away cobwebs and vines within 4 blocks of the hit.

<Shots
  images={[
    ['heavy-chop', 'Chop'],
    ['heavy-first-person', 'Chop in first person'],
    ['heavy-crush', 'Crush'],
    ['heavy-launch', 'The crush throws enemies into the air'],
  ]}
/>

## Sprint attacks

| Attack | How | Damage | What it does |
|---|---|---|---|
| Pounce | Left click during a sprint | 2 × 6.4 | You leap at the enemy. Burns for 2 seconds |
| Slam | Short right click during a sprint | 14.4 | You jump, and both blades hit the ground when you land. Hits enemies within 3 blocks of the blades, throws them into the air and burns them for 3 seconds |

The slam also works from a high place. You take no fall damage from it.

<Shots
  images={[
    ['pounce', 'Pounce: leap at the enemy'],
    ['slam-jump', 'Slam: jump'],
    ['slam-hit', 'Slam: both blades hit the ground'],
    ['slam-launch', 'Slam: the enemies fly'],
  ]}
/>

## Block and parry

Hold right click to block. A block stops **60%** of the damage from the front. Axes can not turn off the block. You can sprint while you block.

If you start the block at most **0.3 seconds** before a hit, you parry it:

- You take no damage.
- The attacker moves back, and can not move or attack for 1.5 seconds.
- You can parry the next hit immediately.

If the block parries nothing, a new block can not parry for about half a second after that. So do not click again and again.

You can parry projectiles too. Arrows, tridents, fireballs and shulker bullets fly back to the shooter, 30% faster. Snowballs, potions and other items that break when they hit do not come back.

<Shots
  images={[
    ['parry', 'A parry sends the arrow back to the skeleton'],
  ]}
/>

You can not parry explosions, attacks from behind and damage that ignores shields.

## Counter attack

Left click within **1 second** of a parry to hit back. The counter attack does 16 damage, throws the enemy far away and burns it for 3 seconds.

## Underwater

The blades have special attacks while you swim. Each attack also pushes you forward.

| Attack | How | Damage |
|---|---|---|
| 1. Slash | Left click | 4.8 |
| 2. Second slash | Left click | 4.8 |
| 3. Cross | Left click | 7.2 |
| 1. Scissor | Short right click | 10.4 |
| 2. Drill | Short right click | 4 × 4 |

The blades do not burn enemies in water.

<Shots
  images={[
    ['swim-attack', 'An attack underwater'],
    ['swim-drill', 'A hit on a Drowned'],
  ]}
/>
