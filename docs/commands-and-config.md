---
sidebar_position: 6
sidebar_label: Commands & Config
---

# Commands & Config

## Commands

All commands on this page are for operators only.

### Reset the Snap cooldown

```
/infinity snap reset [targets]
```

Resets the [Snap](gauntlet/snap.md) cooldown on all Infinity Gauntlets that the targets wear or carry. If you do not give `targets`, the command resets your own gauntlets.

### Find the temples

```
/locate structure infinity:<stone>_temple
/locate structure #infinity:stone_temples
```

See [Stone Temples](gauntlet/stone-temples.md).

### Find the structures

```
/locate structure infinity:<name>
```

The names are on the page [Structures](structures.md).

## Config

These settings belong to [Pugmeowla's Core](/core/). You can change them in the NeoForge mod menu, or in `config/pugmeowla-common.toml`.

### Stones

| Setting | Default | Description |
|---|---|---|
| `power`, `space`, `reality`, `soul`, `time`, `mind` | `true` | If false, this stone gives no powers. |
| `disabledStones` | Empty | Stones of other addons that give no powers, as item IDs. |
| `worldEffects` | `true` | If true, [the world reacts to stones](stones/world.md). |
| `hum` | `true` | If true, a stone hums when another stone is near. |
| `circuit` | `ON` | The [infinity circuit](gauntlet/circuit.md): `ON`, `OFF`, or `ONLY_ALL_SIX`. |

### Abilities

| Setting | Default | Description |
|---|---|---|
| `disabledAbilities` | Empty | Abilities that do nothing. Use a type, for example `pugmeowla:snap`, or one ability of a power, for example `infinity:time_stone/stop_time`. |
| `damage` | `1.0` | Multiplies the damage. |
| `range` | `1.0` | Multiplies the range. |
| `cooldown` | `1.0` | Multiplies the cooldown. |
| `blockDamage` | `ALL` | Which blocks the abilities break: `NONE`, `SOFT` (softer than stone) or `ALL`. |
| `pvp` | `true` | If true, the abilities affect other players. |

### Snap

| Setting | Default | Description |
|---|---|---|
| `share` | `0.5` | The part of all life that goes. `0.5` is one half. |
| `players` | `true` | If true, the snap can select players. |
| `drops` | `true` | If true, snapped creatures drop their items. |
| `cooldown` | `-1` | The cooldown in seconds. With `-1`, the gauntlet decides. |

### Structures

These settings change only parts of the world that did not generate yet. Start the world again after a change.

| Setting | Default | Description |
|---|---|---|
| `generate` | `true` | Turn it off to stop all structures on this list. |
| `stone_temples`, `norse_village`, `morag_temple`, `sanctum`, `aether_chamber`, `sanctuary`, `vormir`, `crashed_kree_ship` | `true` | The structures of Infinity Stone Core. |
| `forge_of_ares` | `true` | The forge of [Blades of Chaos](/blades-of-chaos/). |
| `mjolnir_crater` | `true` | The crater of [Mjolnir](/mjolnir/). |
| `disabledStructures` | Empty | Other structures that do not generate, as structure set IDs. |
| `amount` | `ONE` | `ONE` puts each structure one time in a world. `MANY` puts them all over the world. The stone temples always generate one time. |
| `distance` | `1.0` | Multiplies the distance from the spawn point. |

### Recipes

| Setting | Default | Description |
|---|---|---|
| `sharedMaterials` | `true` | If true, a recipe that needs the titanium, steel or uru of one mod also takes it from any other mod. It works only with Infinity Stone Core. |
| `materials` | See below | The materials that the mods share, as item tags. |

By default, the mods share gold-titanium alloy, titanium, uru, steel, lead, mysterium, adamantium, kryptonite and ruby quartz.

### Visuals

These settings are for your own game only. They are in `config/pugmeowla-client.toml`.

| Setting | Default | Description |
|---|---|---|
| `glint` | `true` | If true, stones have a moving shine. |
| `particles` | `true` | If true, stones and abilities make particles. |
| `screenEffects` | `true` | If true, abilities can shake, flash or colour the screen. |

### Reality Stone

| Setting | Default | Description |
|---|---|---|
| `blacklistedBlocks` | See below | The blocks that the Reality Stone cannot save or change. Use block IDs (`modid:name`) or block tags (`#modid:name`). If you saved a block before you added it to the list, it stays saved, but you cannot place it. |

By default, the Reality Stone cannot save or change these blocks:

- `#minecraft:portals`
- `minecraft:bedrock`, `minecraft:reinforced_deepslate`, `minecraft:end_portal_frame`
- `minecraft:barrier`, `minecraft:light`, `minecraft:moving_piston`, `minecraft:spawner`
- `minecraft:command_block`, `minecraft:chain_command_block`, `minecraft:repeating_command_block`
- `minecraft:structure_block`, `minecraft:structure_void`, `minecraft:jigsaw`
- `minecraft:test_block`, `minecraft:test_instance_block`

The Reality Stone can never change unbreakable blocks. The list does not change this.

### Telekinesis and Black Hole

Telekinesis and the Black Hole each have these two lists. They are in the sections `telekinesis` and `black_hole`.

| Setting | Default | Description |
|---|---|---|
| `blacklistedEntities` | `#c:bosses`, `minecraft:warden` | The entities that the power cannot grab, pull or kill. Add `minecraft:player` to protect players. |
| `blacklistedBlocks` | `minecraft:spawner` | The blocks that the power cannot grab or destroy. Unbreakable blocks are always safe. |
