---
sidebar_position: 1
sidebar_label: Overview
---

# Addon Development

Almost everything in Infinity Stone Core is built with [Palladium](https://modrinth.com/mod/threetag-palladium) data: each stone is a Palladium power, written in JSON. That means you can change the stones or build your own powers with an addon pack.

## The stone powers

Each stone is a power in `data/infinity/palladium/power/`:

| Power | What it is |
|---|---|
| `infinity:power_stone` | The Power Stone |
| `infinity:power_stone_held` | Power Cyclone and Burnout, while the Power Stone is held without the gauntlet |
| `infinity:space_stone` | The Space Stone |
| `infinity:reality_stone` | The Reality Stone |
| `infinity:soul_stone` | The Soul Stone |
| `infinity:time_stone` | The Time Stone |
| `infinity:mind_stone` | The Mind Stone |

## What the mod adds to Palladium

Infinity Stone Core adds new:

- [Abilities](abilities.md), like the Black Hole, Telekinesis and the Snap
- [Conditions and values](conditions-and-values.md), for checking what's inside the gauntlet and how it's being worn

Palladium's in-game documentation lists all of them too. Thanks Lucas :)


## Gauntlet slots

| Slot | Stone |
|---|---|
| 0 | Space Stone |
| 1 | Mind Stone |
| 2 | Reality Stone |
| 3 | Power Stone |
| 4 | Time Stone |
| 5 | Soul Stone |
