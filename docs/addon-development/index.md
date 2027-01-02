---
sidebar_position: 1
sidebar_label: Overview
---

# Addon Development

Infinity Stone Core is an addon for [Pugmeowla's Core](/core/). It is only [Palladium](https://modrinth.com/mod/threetag-palladium) data, such as JSON files, models and textures. All the Java code is in the core. Your addon can use the core too, and you do not have to write code.

- To make your own hero or weapon, start with [Make an Addon](/core/make-an-addon). Your addon then needs the core, and not Infinity Stone Core.
- To add a stone to the gauntlet, read [Add Your Own Stone](your-own-stone.md). That addon needs both.

## The stone powers

Each stone is a power in `data/infinity/palladium/power/`:

| Power | Description |
|---|---|
| `infinity:power_stone` | The Power Stone |
| `infinity:power_stone_held` | Power Cyclone and Burnout, while you hold the Power Stone without the gauntlet |
| `infinity:space_stone` | The Space Stone |
| `infinity:reality_stone` | The Reality Stone |
| `infinity:soul_stone` | The Soul Stone |
| `infinity:time_stone` | The Time Stone |
| `infinity:mind_stone` | The Mind Stone |
| `infinity:orb` | The lock of the Orb |
| `infinity:eye_of_agamotto` | The Eye of Agamotto |
| `infinity:cosmi_rod` | The Cosmi-Rod |

## What comes from the core

- [Abilities](/core/abilities), for example the Black Hole, Telekinesis and the Snap
- [Conditions, values and queries](/core/conditions-and-values), for example to check what is in the gauntlet
- [Stones and gauntlets](/core/stones-and-gauntlets): the item types of the stones, the gauntlet and the containers
- [Structures](/core/structures): how each building gets its one place in the world

## Gauntlet slots

The gauntlet has six slots. Each slot can take each stone item that says so in its file.

| Slot | Stone |
|---|---|
| 0 | Space Stone |
| 1 | Mind Stone |
| 2 | Reality Stone |
| 3 | Power Stone |
| 4 | Time Stone |
| 5 | Soul Stone |
