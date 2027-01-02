---
sidebar_position: 1
sidebar_label: Getting Started
---

import Shots from '@site/src/components/Shots';

# Mjolnir

Mjolnir is an addon for Palladium that uses [Pugmeowla's Core](/core/). It adds the hammer of Thor. Throw it, call it back, steer it through the air and let it pull you through the sky.

<Shots dir="mjolnir" images={[['ride', 'Fast flight'], ['smash', 'At full speed it breaks the ground']]} />

## Requirements

| Needs | Version |
|---|---|
| Minecraft with NeoForge | 26.1.2 |
| [Palladium](https://modrinth.com/mod/threetag-palladium) | 5.1.0 or newer |
| [Pugmeowla's Core](/core/) | The newest version |

Put all of them in your `mods` folder with the addon. On a server, the addon must be on the server and on each player's game. You do not need [Infinity Stone Core](/isc/).

## Find the hammer

Mjolnir lies in a crater near the world spawn. Each world has one crater. To find it with a command, use:

```
/locate structure mjolnir:mjolnir_crater
```

<Shots dir="mjolnir" images={[['crater', 'The crater'], ['ground', 'Pick it up']]} />

The first player who picks it up is [worthy](ownership.md).

## Controls

| Do this | What happens |
|---|---|
| Right-click with the hammer | [Throw](throwing.md#throw) it |
| Right-click again, with an empty hand | [Recall](throwing.md#recall) it |
| Hold right-click | [Track](throwing.md#track): it follows your crosshair |
| Scroll while you track | Move it closer or further away |
| Left-click while you track | [Launch](throwing.md#launch) it |
| Double-tap jump with the hammer in your hand | [Fly](flight.md) |
| Sprint while you fly | [Fast flight](flight.md#fast-flight) |
| Sneak and right-click | [Bind or unbind](ownership.md#bind-and-unbind) it |
| Click **Protect Blocks** in the power screen | The hammer does [not break blocks](throwing.md#protect-blocks) |

## The item

- 10 attack damage in your hand, and 10 when you throw it.
- It does not break.
- Fire and lava do not hurt it.

## Advancements

| Advancement | What to do |
|---|---|
| **What a Landing** | Find the crater where Mjölnir fell |
| **Whosoever Holds This Hammer** | Lift Mjölnir |
| **Bring the Thunder** | Kill a mob with a thrown Mjölnir |
| **It Always Comes Back** | Call Mjölnir back to your hand |
| **Hammer Time** | Send a thrown Mjölnir to the place that you look at |
