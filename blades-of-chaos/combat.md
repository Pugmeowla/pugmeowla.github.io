---
sidebar_position: 5
sidebar_label: Combat
---

import Shots from '@site/src/components/Shots';

# Combat

The blades reach 5 blocks and can hit many enemies at the same time. Glass, leaves and plants do not stop them, because the blades [break them](tools.md#blocks-that-the-blades-break). The damage on this page is for [level 1](levels.md) blades with no enchantments and with [Might of Ares](abilities.md#might-of-ares) off.

You buy most of these moves in the [skill tree](skill-tree.md).

**Bosses** take 20% more damage from all hits of the blades: Ender Dragon, Wither, Warden, Elder Guardian and bosses from other mods.

<Shots
  images={[
    ['b2-fight2', 'The blades hit all enemies around you'],
  ]}
/>

## Light attacks

Left click for a light attack. Each click is the next attack in a combo of six. You start with the first three. Buy **Full Combos** for the others. If you wait too long, the combo starts again.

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
    ['chaos-light', 'The first cuts hit all enemies in front of you'],
    ['chaos-finisher', 'The whirl hits all around you'],
    ['b2-light', 'One of the first cuts'],
    ['b2-spin', 'The spin'],
    ['b2-whirl', 'The whirl'],
    ['b2-finisher', 'The finisher throws enemies into the air'],
  ]}
/>

## Heavy attacks

Use a short right click for a heavy attack. The blades hit the ground 4 blocks in front of you and burn enemies for 2 seconds. This is a series of three. The crush needs **Full Combos**.

| Attack | Damage | Radius of the hit |
|---|---|---|
| 1. Chop | 8.8 | 1.75 blocks |
| 2. Second chop | 8.8 | 1.75 blocks |
| 3. Crush | 14.4 | 2.75 blocks |

The crush also throws enemies into the air and leaves fire on the ground for 3 seconds. This fire never burns blocks. Each heavy attack melts snow and burns away cobwebs and vines within 4 blocks of the hit.

<Shots
  images={[
    ['b2-chop', 'Chop'],
    ['b2-crush', 'Crush, with fire on the ground'],
  ]}
/>

## Sprint attacks

| Attack | How | Damage | What it does |
|---|---|---|---|
| Rushing Chaos | Left click during a sprint | 4 × 4 | You leap at the enemy and cut 4 times. Burns for 2 seconds |
| Chaos Slam | Short right click during a sprint | 14.4 | You jump, and both blades hit the ground when you land. Hits enemies within 3 blocks of the blades, throws them into the air and burns them for 3 seconds |

Chaos Slam also works in a fall of 3 blocks or more. Each block of a longer fall adds 10% damage, up to 150% more. You take no fall damage from it.

<Shots
  images={[
    ['b2-rush', 'Rushing Chaos'],
    ['b2-slam', 'Chaos Slam'],
    ['b2-fall', 'Chaos Slam from a high fall'],
    ['b2-fall2', 'The slam hits the ground'],
  ]}
/>

## Launch attacks

| Attack | How | Damage | What it does |
|---|---|---|---|
| Rising Chaos | Sneak + left click | 7.2 | Throws enemies into the air. Light attacks keep them there. Hold left click to fly up too |
| Plume of Chaos | Short right click in place of the 6th light attack | 16 | You jump and come down with a wave of fire. A high launch, and fire on the ground for 2 seconds |

<Shots
  images={[
    ['b2-rising', 'Rising Chaos'],
    ['b2-juggle', 'Light attacks keep enemies in the air'],
    ['b2-plume', 'Plume of Chaos'],
    ['b2-plume2', 'The fire after the plume'],
  ]}
/>

## Air attacks

| Attack | How | Damage | What it does |
|---|---|---|---|
| Icarus Lift | Jump in the air | | A second jump. It also resets your fall damage |
| Olympic Fury | Left click | 4 attacks | Each hit on an enemy keeps you in the air for a moment |
| Hermes Stomp | Short right click | 12 | You dive straight down and hit all around you. No fall damage |
| Cyclone of Chaos | Sneak + left click | 5 × 2.8 | You spin, fall slowly and hit all enemies within 5 blocks |

You can not use Icarus Lift while you wear an elytra or can fly.

<Shots
  images={[
    ['b2-lift', 'Icarus Lift'],
    ['b2-fury', 'Olympic Fury'],
    ['b2-stomp2', 'Hermes Stomp'],
    ['b2-cyclone', 'Cyclone of Chaos'],
  ]}
/>

## Dodge

Double tap **A**, **D** or **S** for a quick step of about 3 blocks. It stops a block and most of your attacks. You can still get hurt during the step.

| Attack | How | Damage | What it does |
|---|---|---|---|
| Spinning Chaos | Dodge to a side, then left click | 2 × 6.4 | A spin that throws enemies within 5 blocks into the air |
| Evasive Embers | Dodge back, then left click | 9.6 | A wide burst of burning sparks, 6.5 blocks far |
| Chaotic Rampage | Hold left click after a light attack | 7 × 2.4, then 9.6 | Fast cuts at a short distance. The last hit throws the enemy into the air |

<Shots
  images={[
    ['b2-spinning', 'Spinning Chaos'],
    ['b2-embers', 'Evasive Embers'],
    ['b2-rampage', 'Chaotic Rampage'],
    ['b2-rampage2', 'The last hit of the rampage'],
  ]}
/>

## Block and parry

Hold right click to block. A block stops **60%** of the damage from the front, or 80% with **Strong Guard**. Axes can not turn off the block. You can sprint while you block.

If you start the block at most **0.3 seconds** before a hit, you parry it. This needs **Parry** from the skill tree:

- You take no damage.
- The attacker moves back, and can not move or attack for 1.5 seconds.
- You can parry the next hit immediately.

If the block parries nothing, a new block can not parry for about half a second after that. So do not click again and again.

<Shots
  images={[
    ['b2-parry', 'A parry'],
  ]}
/>

You can parry projectiles too. Arrows, tridents, fireballs and shulker bullets fly back to the shooter, 30% faster. This needs **Return Shot**. Snowballs, potions and other items that break when they hit do not come back.

<Shots
  images={[
    ['b2-return', 'Parry an arrow'],
    ['b2-return2', 'It hits the pillager who shot it'],
  ]}
/>

You can not parry explosions, attacks from behind and damage that ignores shields.

## Counter attack

Left click within **1 second** of a parry to hit back. The counter attack does 16 damage, throws the enemy far away and burns it for 3 seconds.

<Shots
  images={[
    ['b2-counter', 'Counter attack'],
  ]}
/>

## Underwater

The blades have special attacks while you swim. You have them from the start. Each attack also pushes you forward.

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
    ['b2-swim', 'Light attack underwater'],
    ['b2-drill', 'Heavy attack underwater'],
  ]}
/>
