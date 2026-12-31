---
sidebar_position: 7
sidebar_label: Throw and Grapple
---

import Shots from '@site/src/components/Shots';

# Throw and Grapple

Hold right click to aim. Then left click to throw a blade on its chain. The blade flies 16 blocks. If it can hit something, it flies up to **32 blocks**. With **Long Chains**, this is 24 and 48 blocks.

The pull, the grapple and the swing are in the [skill tree](skill-tree.md). Without them, a throw only does damage.

A throw does **9.6** damage, burns the target for 3 seconds and lights creepers.

<Shots
  images={[
    ['chaos-yank', 'A blade pulls a zombie'],
  ]}
/>

## Tap or hold

The left click decides who moves:

| Target | Tap left click | Hold left click |
|---|---|---|
| Creature or player | Pulls it to you | Pulls you to it |
| Heavy creature | Staggers it | Pulls you to it |
| Block | Hits the block, [takes out ores](tools.md#ore-veins) | Pulls you to the block |
| Boat or minecart | Pulls it to you | [Tows it](#tow) |
| Button or pressure plate | Presses it | Keeps it pressed until you release |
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

## Harm and Gentle

Aim and press **F** to change the mode. A small message shows the new mode. It stays until you change it again.

- **Harm:** the blade hits the target and hurts it. This is the mode at the start.
- **Gentle:** the chain goes around the target. It takes **no damage** and no fall damage, and it does not get angry.

| Gentle | What it does |
|---|---|
| Tap left click | Pulls the creature or player to you, also up over a ledge |
| Hold left click | [Tows](#tow) it behind you |

Gentle works on animals, villagers, monsters and players. You can pull a player if one of these is true:

- They are in your team.
- PvP is on and you can hurt them.
- They sneak.

Gentle needs **Yank** from the skill tree. Creatures that are too heavy for a normal pull are also too heavy here.

<Shots
  images={[
    ['gentle-pull', 'The chain goes around the pig'],
    ['gentle-tow', 'Tow a pig'],
    ['b2-pig', 'Throw the chain at a pig'],
    ['b2-pig2', 'It lands next to you'],
  ]}
/>

## Tow

Hold left click to tow a boat or a minecart, with everyone in it. This works in both modes. In Gentle mode, you can also tow creatures. Tow also needs **Yank**.

- Use the mouse wheel for a shorter or longer chain.
- Release left click to let go.
- If a different player steers the boat or the horse, it tows **you**.

**When you sit in a boat:** aim at a block and hold left click. The chain pulls your boat to it.

<Shots
  images={[
    ['boat-pull', 'Pull a boat to you'],
    ['boat-chain', 'Pull your own boat to a wall'],
    ['b2-tow', 'Tow a boat with a passenger'],
    ['b2-boat2', 'You arrive at the wall'],
  ]}
/>

## Pull an enemy to you

Tap left click. The enemy flies to you, and can not move or attack for half a second. It also does 4 damage to all others that it hits on its way.

<Shots
  images={[
    ['b2-yank', 'The blade hits the enemy'],
    ['b2-yank2', 'The enemy flies to you'],
  ]}
/>

A weak enemy hops up when it arrives, so you can hit it in the air. An enemy that is already in the air hits the ground and takes extra damage.

<Shots
  images={[
    ['b2-slamdown', 'Pull an enemy down from the air'],
  ]}
/>

If the enemy is more than 2 blocks below you, the chain lifts it up to you.

These creatures are too heavy: Elder Guardian, Ender Dragon, Giant, Iron Golem, Ravager, Warden, Wither and bosses from other mods.

**Heavy Yank** lets you pull Iron Golems and Ravagers. It also pulls the Wither and the Ender Dragon out of the sky. They stay on the ground for 2.5 seconds.

<Shots
  images={[
    ['b2-ravager', 'Pull a Ravager'],
    ['b2-ravager2', 'It lands in front of you'],
    ['b2-wither', 'Pull the Wither'],
    ['b2-wither2', 'It comes down to you'],
  ]}
/>

**Engulfing Spear** makes the blade burst into flames. It burns all enemies within 2 blocks of the target.

<Shots
  images={[
    ['b2-spear', 'Engulfing Spear in a group of pillagers'],
  ]}
/>

## Fly to an enemy

Hold left click. You fly to the enemy, and both blades hit it when you arrive. This hit does **12** damage to all enemies within 2.5 blocks. After a longer flight, it pushes them farther. You get the full push after 8 blocks.

This works on heavy creatures too. Release the button or sneak to stop.

<Shots
  images={[
    ['b2-fly', 'The chain pulls you'],
    ['b2-fly2', 'You arrive'],
  ]}
/>

## Grapple to a block

Aim at a solid block and hold left click.

- **A wall:** you fly to it and hang from it. If the top of the wall is at most 2 blocks above the blade, you climb over it.
- **A ceiling:** you hang below it.
- **The floor:** you fly to that place and land.

The blades do not hold on very hard blocks, such as obsidian, iron blocks and anvils. They bounce off.

If the block is nearer than 9 blocks, one blade is enough. For a longer way, you throw both.

With **Chain Swing**, you keep hanging when you release the button.

**Save yourself:** when you fall fast, the blade flies 3 times as fast and pulls you immediately.

<Shots
  images={[
    ['grapple-wall', 'Both blades in a high wall'],
    ['chaos-grapple', 'Both chains pull you'],
    ['b2-grapple', 'Throw both blades up a cliff'],
    ['b2-grapple2', 'You arrive at the wall'],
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
    ['swing-chain', 'Swing through a canyon'],
    ['swing-high', 'At the top of a swing'],
    ['b2-swing', 'The next blade is already in the rock'],
    ['b2-swing2', 'Throw a blade to go on'],
  ]}
/>

The chain breaks your fall. After you let go, you take no fall damage for 5 seconds, or until you land.

## Hang from a creature

Hold left click on a creature or a player in the air, for example a Ghast, the Wither or the Ender Dragon. You hang below it, and it takes you with it. Left click hurts it with the free blade. This needs Chain Swing.

<Shots
  images={[
    ['b2-ghast2', 'Throw a blade at a Ghast'],
    ['b2-ghast', 'Hang below it'],
  ]}
/>
