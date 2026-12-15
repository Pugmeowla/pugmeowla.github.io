---
sidebar_position: 1
sidebar_label: Overview
---

# Addon Development

Almost all of Infinity Stone Core uses [Palladium](https://modrinth.com/mod/threetag-palladium) data. Each stone is a Palladium power in JSON. Thus, you can change the stones or make your own powers with an addon pack.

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

## What the mod adds to Palladium

Infinity Stone Core adds:

- [Abilities](abilities.md), for example throwable weapons, worn projectiles, body damage and regeneration, the Black Hole, Telekinesis and the Snap.
- [Conditions, values and MoLang queries](conditions-and-values.md), for example to check the contents of the gauntlet and how the player wears it.

The Palladium documentation in the game also shows all of them. Thanks Lucas :)

## Performance

The throwable weapon, worn projectile and body abilities do nothing for players and mobs that do not use them. They do not add data to these entities.

## Gauntlet slots

| Slot | Stone |
|---|---|
| 0 | Space Stone |
| 1 | Mind Stone |
| 2 | Reality Stone |
| 3 | Power Stone |
| 4 | Time Stone |
| 5 | Soul Stone |
