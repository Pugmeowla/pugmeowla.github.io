---
sidebar_position: 4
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

### Body damage

These commands work on players with the `infinity:body_damage` ability. See [Abilities](addon-development/abilities.md#regeneration).

```
/infinity body <targets> max [part]
/infinity body <targets> clear [part]
/infinity body <targets> set <depth> [part]
```

- `max` removes all skin and flesh. The bones stay.
- `clear` removes all wounds.
- `set` sets the wound depth: 0 none, 1 skin, 2 flesh, 3 bone.
- `part` is optional: `head`, `body`, `right_arm`, `left_arm`, `right_leg` or `left_leg`. If you do not give a part, the command changes the full body.

```
/infinity body <targets> cut
```

Cuts the body in half from the head to the hips. The left half falls off.

```
/infinity body <targets> speed <factor>
```

Multiplies the regeneration speed of the targets. For example, `2` is two times faster and `0.5` is half speed. Set `1` to go back to normal speed. The value goes back to 1 when the server restarts.

## Config

You can change these settings in the NeoForge mod menu, or in `config/infinity-common.toml`.

### Stone Temples

| Setting | Default | Description |
|---|---|---|
| `enabled` | `true` | If true, the six stone temples generate. This changes only parts of the world that did not generate yet. |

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
