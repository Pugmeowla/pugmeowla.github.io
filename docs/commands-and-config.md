---
sidebar_position: 4
sidebar_label: Commands & Config
---

# Commands & Config

## Commands

### Reset the Snap cooldown

```
/infinity snap reset [targets]
```

Resets the [Snap](gauntlet/snap.md) cooldown on every Infinity Gauntlet the targets are wearing or carrying. Leave out `targets` to reset your own. Only operators can use it.

### Finding temples

```
/locate structure infinity:<stone>_temple
/locate structure #infinity:stone_temples
```

See [Stone Temples](gauntlet/stone-temples.md).

## Config

You can change these in-game in the NeoForge Mod Menu, or in `config/infinity-common.toml`.

### Stone Temples

| Setting | Default | What it does |
|---|---|---|
| `enabled` | `true` | Whether the six stone temples generate. It only affects parts of the world that haven't been generated yet. |

### Reality Stone

| Setting | Default | What it does |
|---|---|---|
| `blacklistedBlocks` | See below | Blocks the Reality Stone can't save or change, as block IDs (`modid:name`) or block tags (`#modid:name`). A block saved before it was listed stays saved, but can't be placed. |

By default, these can't be saved or changed:

- `#minecraft:portals`
- `minecraft:bedrock`, `minecraft:reinforced_deepslate`, `minecraft:end_portal_frame`
- `minecraft:barrier`, `minecraft:light`, `minecraft:moving_piston`, `minecraft:spawner`
- `minecraft:command_block`, `minecraft:chain_command_block`, `minecraft:repeating_command_block`
- `minecraft:structure_block`, `minecraft:structure_void`, `minecraft:jigsaw`
- `minecraft:test_block`, `minecraft:test_instance_block`

Unbreakable blocks can never be changed, whatever the list says.
