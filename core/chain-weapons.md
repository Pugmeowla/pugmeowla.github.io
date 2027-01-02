---
sidebar_position: 6
sidebar_label: Chain Weapons
---

# Chain Weapons

The item type `pugmeowla:chain_weapon` is one item that gives the player a blade in each hand, on chains around the arms. [Blades of Chaos](/blades-of-chaos/) uses it.

All numbers, moves and sounds are in the JSON file of the item. You can leave out each part that you do not want.

:::tip
The file `addon/gow/item/blades_of_chaos.json` of Blades of Chaos uses nearly all of these settings. Open it as an example.
:::

## The item

```json title="addon/my_addon/item/frost_hooks.json"
{
  "type": "pugmeowla:chain_weapon",
  "properties": {
    "components": {
      "minecraft:max_stack_size": 1
    },
    "tab": "pugmeowla:addons"
  },
  "chain": { "wraps": 2 },
  "blade_throw": { "range": 16, "damage": 1.2 },
  "attacks": {
    "light": [
      { "move": "slash", "damage": 0.6, "hit_ticks": [6], "next_ticks": 10, "end_ticks": 16, "arc": 170 }
    ],
    "heavy": [
      { "move": "chop", "damage": 1.1, "hit_ticks": [11], "next_ticks": 17, "end_ticks": 24, "range": 4 }
    ],
    "rush": { "move": "pounce", "damage": 0.5, "hit_ticks": [9, 11, 15, 17], "next_ticks": 21, "end_ticks": 26, "arc": 150, "dash": 0.6, "leap": 0.4 },
    "slam": { "move": "slam", "damage": 1.8, "hit_ticks": [7], "next_ticks": 15, "end_ticks": 21, "range": 3, "dash": 0.5, "leap": 0.6 }
  }
}
```

| Setting | Type | Default | Description |
|---|---|---|---|
| `properties` | Object | Required | The normal item settings of Palladium, such as the components and the creative tab. |
| `chain` | Object |  | How the chains look. See [The chain](#the-chain). |
| `blade_throw` | Object |  | How a thrown blade works. See [Throw a blade](#throw-a-blade). |
| `attacks` | Object |  | The combos. See [Attacks](#attacks). Without it, the weapon hits like a normal sword. |
| `carried_power` | ID |  | A power for each player who carries the weapon, in the hand or on the back. Put the skill tree here. |
| `breaks` | Text list |  | Block IDs or #tags that the blades break, such as glass and plants. |
| `indestructible` | Boolean | `false` | If true, nothing destroys the item when it lies on the ground. |
| `keep_on_death` | Boolean | `false` | If true, the player keeps the weapon after death. |
| `binds` | Boolean | `false` | If true, the weapon is bound to one player. |
| `parry` | Object |  | A block at the right time stops the attacker. See [Parry](#parry). |
| `tools` | Object |  | Mining and smelting. See [Mining](#mining). |
| `sear` | Object |  | The scene when the chains go around the arms. See [Binding scene](#binding-scene). |
| `unbind_advancement` | ID |  | The advancement that a player needs to unbind the weapon. |
| `xp_bar_color` | Color |  | The colour of the experience bar while the player holds the weapon. |
| `upgrades` | Object |  | Which ability unlocks which move. See [Upgrades](#upgrades). |
| `levels` | Object |  | `max` is the highest level (2 to 100, default 5). `damage` is the attack damage that each level adds (default 1). |
| `command` | Text |  | Two or more words for a command of this weapon, such as `GoW blades`. It gets the parts `level` and `upgrades`. |
| `hard` | Text list |  | Block IDs or #tags that a thrown blade comes off. |
| `sounds` | Object |  | Your own sounds for some moments. See [Sounds](#sounds). |
| `flame` | Object |  | The moves on the flame key. See [Fire](#fire). |
| `boss_damage` | Float (1 to 100) | `1` | Times the damage to creatures of the tag `#pugmeowla:bosses`. |
| `piglin_level` | Integer (1 to 100) |  | From this level, piglins do not attack a player who has the weapon anywhere in the inventory. |

## The chain

These settings go in `chain`.

| Setting | Type | Default | Description |
|---|---|---|---|
| `texture` | ID | `minecraft:textures/block/iron_chain.png` | A texture laid out like the vanilla chain block. |
| `scale` | Float (0.05 to 4) | `1` | Size of the links, where 1 is exactly the size of a chain block. |
| `wraps` | Integer (0 to 8) | `2` | Turns around each forearm, 0 for none. |
| `attach` | [x, y, z] | `[0, 8.5, 3.2]` | Where the chain meets the weapon, in model pixels from the middle of the arm at the shoulder: outward, down, back. |
| `blade` | Object |  | The shape of your model, see below. |

`blade` has the shape of your item model. With it, a flying blade points the right way.

| Setting | Type | Default | Description |
|---|---|---|---|
| `length` | Float (0.1 to 8) | `1.32` | From the end of the handle to the tip, in blocks. |
| `angle` | Float (-180 to 180) | `45` | Degrees of that line above the lower side of the model. A normal item sprite has 45. |
| `solid` | Boolean | `false` | Whether the model is thick. A flat one turns its side a little to the player in the air. |

## Throw a blade

These settings go in `blade_throw`.

| Setting | Type | Default | Description |
|---|---|---|---|
| `range` | Float (2 to 64) | `16` | A throw into the air ends here. |
| `landing_range` | Float (2 to 64) |  | A throw goes on to here when there is something to hit. Without this field, it is the same as the range. |
| `damage` | Float (0 to 100) | `1.2` | Part of the attack damage of the player, where 1 is all of it. |
| `knockback` | Float (0 to 10) | `0.3` | Strength of the push, where 0.4 is a normal hit. |
| `fire_seconds` | Float (0 to 60) | `0` | How long the target burns. |
| `windup_ticks` | Integer (2 to 40) | `6` | Ticks before the blade leaves the hand. |
| `speed` | Float (0.5 to 32) | `5` | Blocks per tick on the way out. |
| `hold_ticks` | Integer (2 to 100) | `7` | Ticks that the blade stays in what it hit. |
| `yank` | Object |  | How the blade pulls a target to the player. |
| `reel` | Object |  | How the blade pulls the player to a creature, while the player holds the attack button. |
| `grapple` | Object |  | How the blades pull the player to a block, while the player holds the attack button. |
| `trail` | Particle list |  | Particles along the flying blade. |
| `hit_particles` | Particle list |  | Particles where the blade hits. |
| `throw_sound` | ID |  | The sound of the throw. |
| `hit_sound` | ID |  | The sound of a hit. |
| `pull_sound` | ID |  | The sound of the pull. |
| `catch_sound` | ID |  | The sound of the catch. |

### Yank

`yank` pulls the target to the player.

| Setting | Type | Default | Description |
|---|---|---|---|
| `speed` | Float (0.1 to 4) | `1.2` | Blocks per tick. |
| `distance` | Float (0 to 16) | `2` | Where the target stops, in blocks from the player. |
| `stagger_ticks` | Integer (0 to 200) | `10` | How long the target can not move or attack after that. Targets that are too heavy to pull only stagger. |
| `crowd_damage` | Float (0 to 100) | `0.5` | Part of the attack damage for others that the target flies into. |
| `lift` | Float (0 to 4) | `0.7` | Upward speed that a target from below still has when the blade lets go. |
| `grounded_ticks` | Integer (1 to 1200) | `50` | How long a heavy target from the sky, such as the wither, stays down after the pull. |
| `pop` | Float (0 to 4) | `0` | Upward speed of a weak creature when it arrives, so that the next hit finds it in the air. |
| `slam_damage` | Float (0 to 100) | `0` | Part of the attack damage for a creature in the air that the chain pulls into the ground. Zero is a normal pull. |

Creatures of the tag `#pugmeowla:too_heavy_to_pull` only stagger.

### Reel

`reel` pulls the player to a creature and ends in a hit with both blades.

| Setting | Type | Default | Description |
|---|---|---|---|
| `speed` | Float (0.1 to 4) | `1.2` | Blocks per tick. |
| `damage` | Float (0 to 100) | `1.5` | Part of the attack damage of the player for that hit. |
| `radius` | Float (0 to 16) | `2.5` | How far that hit reaches around the target. |
| `knockback` | Float (0 to 10) | `0.8` | Strength of the push of that hit. |
| `full_push_distance` | Float (0.1 to 64) | `8` | Blocks that the player must fly for the full push. A shorter flight pushes less. |
| `spark_damage` | Float (0 to 100) | `0` | Part of the attack damage for creatures behind the target. |
| `spark_range` | Float (0 to 16) | `0` | How far the sparks fly behind the target, in blocks. |

### Grapple

`grapple` pulls the player to a block. After that, the player can swing.

| Setting | Type | Default | Description |
|---|---|---|---|
| `speed` | Float (0.1 to 4) | `1.2` | How hard the yank is. The flight takes less time with more of it. |
| `two_blade_distance` | Float (0 to 64) | `9` | From this far away, the player needs both blades, in blocks. One blade is enough for less. |
| `spread` | Float (0 to 8) | `2` | How far apart the two blades land, in blocks. |
| `hang_length` | Float (0.5 to 64) | `1.5` | Length of the chain after the pull. |
| `min_length` | Float (0.5 to 64) | `1.5` | Shortest chain that the mouse wheel can set. |
| `max_length` | Float (0.5 to 64) | `16` | Longest chain that the mouse wheel can set. |
| `swing_length` | Float (0.5 to 64) | `6` | Shortest chain after a throw from one hold to the next, so that there is room to swing. |
| `jump` | Float (0 to 4) | `0.9` | Upward speed of a jump off the chain. |
| `climb_height` | Integer (0 to 8) | `2` | How many blocks above the first blade the top of a wall may be, for the player to climb over it. |

## Attacks

These settings go in `attacks`. An attack is an object with the settings of the next part.

| Setting | Type | Default | Description |
|---|---|---|---|
| `light` | Attack list | Required | Left clicks: each click is the next attack of this list, and after a pause the first one again. |
| `heavy` | Attack list | Required | The same for short right clicks. |
| `rush` | Attack | Required | Left click during a sprint. |
| `slam` | Attack | Required | Right click during a sprint: a jump, and both blades hit the ground at the landing. |
| `trail_colors` | Color list |  | Colors of the fire behind the blades, from the hottest to the coldest. An empty list shows no fire. |
| `hit_particles` | Particle list |  | Particles on everything that a blade hits. |
| `counter` | Attack |  | Left click just after a parry. Without it, that is the first light attack. |
| `swim_light` | Attack list |  | Left clicks of a player that swims. An empty list uses the normal ones. |
| `swim_heavy` | Attack list |  | The same for short right clicks. |
| `air_light` | Attack list |  | Left clicks in the air. An empty list uses the normal ones. |
| `special` | Object |  | The attacks that have their own click, such as plume and rising. Without one of them, that click is a normal attack. |

`special` has the attacks with their own click:

| Name | Click |
|---|---|
| `plume` | Right click in place of the last light attack |
| `rising` | Left click while the player sneaks |
| `stomp` | Right click in the air |
| `cyclone` | Left click in the air while the player sneaks |
| `lift` | A second jump |
| `dodge` | A double tap of a movement key |
| `evade_spin` | Left click after a dodge to the side |
| `evade_burst` | Left click after a dodge back |
| `rampage` | The attack button stays down after a light attack |
| `whiplash` | The flame key, again and again |
| `scorched_sweep` | Left click during the whiplash |
| `scorched_earth` | Right click during the whiplash |
| `lance` | The flame key while the player sneaks |
| `grand_lance` | The flame key stays down during the lance |
| `furious` | Left click and the flame key with a full bar |

### One attack

| Setting | Type | Default | Description |
|---|---|---|---|
| `move` | Text | Required | How the blades go. See [Moves](#moves). |
| `damage` | Float (0 to 100) | `1` | Part of the attack damage of the player for each hit, where 1 is all of it. With 0, the attack hits nothing. |
| `fire_seconds` | Float (0 to 60) | `0` | How long the target burns. |
| `hit_ticks` | Integer (2 to 100) list | Required | Ticks from the click to each hit. For the slam, ticks before the player comes down. |
| `next_ticks` | Integer (3 to 200) | Required | Ticks from the click to the earliest start of the next attack. |
| `end_ticks` | Integer (4 to 200) | Required | Ticks from the click to the end. |
| `range` | Float (0 to 16) | `5` | How far the blades reach, in blocks. |
| `arc` | Float (0 to 360) | `0` | How wide a sweep is, in degrees. Without an arc, the blades hit the ground in front of the player. |
| `radius` | Float (0 to 16) | `2` | How far a hit on the ground reaches around the blades, in blocks. |
| `dash` | Float (0 to 4) | `0` | Forward speed of the player until the last hit, in blocks per tick. After a leap, until the first one. |
| `leap` | Float (0 to 4) | `0` | Upward speed of the player. |
| `swing_sound` | ID |  | The sound of the swing. |
| `hit_sound` | ID |  | The sound of a hit. |

### Weight of a hit

These settings go in the attack too.

| Setting | Type | Default | Description |
|---|---|---|---|
| `knockback` | Float (0 to 10) | `0.2` | Strength of the push of the last hit, where 0.4 is a normal hit. |
| `launch` | Float (0 to 4) | `0` | Upward speed of what the last hit hits. |
| `stagger_ticks` | Integer (0 to 200) | `0` | How long the target can not move or attack. |
| `hit_stop` | Integer (0 to 20) | `0` | Ticks that the player and the target stand still at the last hit. Earlier hits stop for one tick at most. |
| `shockwave` | Float (0 to 8) | `0` | How far around a hit on the ground the blocks hop, in blocks. This is only a picture. |

### More for some attacks

These settings also go in the attack.

| Setting | Type | Default | Description |
|---|---|---|---|
| `patch_seconds` | Float (0 to 60) | `0` | How long fire stays on the ground after the last hit. It does not burn blocks. |
| `ring` | Float (0 to 16) | `0` | How far a wave of flames goes from the last hit, in blocks. This is only a picture. |
| `fall_damage` | Float (0 to 2) | `0` | Part of the damage that each block of a high fall adds, for the slam. |
| `hold_leap` | Float (0 to 4) | `0` | Upward speed of the player after the last hit, while the button is still down. |
| `cancel_ticks` | Integer (0 to 200) | `0` | Ticks from the click to the earliest block that breaks this attack off, or 0 for never. |
| `hover` | Float (0 to 4) | `0` | Upward speed of a player in the air after each hit on a creature. |
| `glide` | Float (0 to 4) | `0` | The fastest fall of the player until the last hit, in blocks per tick, or 0 for a normal fall. |
| `height` | Float (0 to 8) | `1` | How far above and below its plane a sweep still hits, in blocks. |
| `last_damage` | Float (0 to 100) | `0` | The damage of the last hit, or 0 when it is the same as the others. |
| `sparks` | Float (0 to 16) | `0` | How far burning sparks fly from the last hit, in blocks. This is only a picture. |
| `swing_lead` | Integer (0 to 100) | `2` | Ticks from the swing sound to its hit. A slam plays it at its start when this is not less than the ticks before the fall. |
| `last_swing_sound` | ID |  | The swing sound of the last hit, when it is another one. |
| `last_swing_lead` | Integer (0 to 100) |  | The ticks from that sound to the last hit. |
| `flames` | Object |  | The fire that the last hit sets off, see below. |

`flames` has these settings. The fire never breaks blocks.

| Setting | Type | Default | Description |
|---|---|---|---|
| `explosion` | Float (0 to 16) | `0` | Size of the explosion at the last hit, in blocks. This is only a picture, because the hit itself does the damage. |
| `wave` | Float (0 to 32) | `0` | How far a wall of fire runs over the ground after it, in blocks. |
| `echoes` | Integer (0 to 16) | `0` | How many smaller explosions follow. |
| `damage` | Float (0 to 100) | `1` | Part of the attack damage for the wall of fire and for each smaller explosion. |
| `charged` | Boolean | `true` | Whether the wall of fire and the smaller explosions need a blade that burns. |

### Moves

A move is the animation of an attack.

| Move | What the blades do |
|---|---|
| `slash` | One blade whirls over the head and cuts from right to left. |
| `backhand` | Both blades cut back from left to right. |
| `spin` | A full spin, and both blades cut from right to left, one above the other. |
| `high_low` | A high cut and then a low one, from left to right. |
| `whirl` | Several turns with both blades out. |
| `finisher` | A circle over the head, both blades open to the sides, and a cross at the end. |
| `chop` | Over the shoulder and into the ground, from the left to the right. |
| `counter_chop` | The same from the right to the left. |
| `crush` | Both blades far back, over the head and straight down. |
| `pounce` | Two cuts down from a leap, then two cuts up and apart. |
| `slam` | Both blades down at the end of a jump. |
| `plume` | One turn with both blades out, then over the head and straight down. |
| `rising` | One wide swing from behind the player up to the sky. |
| `stomp` | Both blades point down, and go into the ground below the player. |
| `cyclone` | Many fast turns with one blade on each side. |
| `lift` | Both blades whip down below the feet. |
| `dodge` | The blades stay in the hands, and the arms go out for balance. |
| `leap_spin` | Up from the ground, and one and a half wide turns on the way down. |
| `burst` | Both blades cross in front of the chest, and strike apart. |
| `rampage` | Seven close cuts, one arm after the other, and both blades up and apart at the end. |
| `whiplash` | One blade turns in a circle beside the player. |
| `scorched_sweep` | One blade far out, from the right to the left. |
| `scorched_earth` | One blade over the shoulder and into the ground. |
| `lance` | Both blades up, and into the ground in front of the feet. |
| `grand_lance` | Both blades turn over the head, and then the same. |
| `furious` | Both blades cross high in front of the face, and strike apart. |
| `swim_slash` | For swimmers: one arm cuts from the hip to the front, like a stroke. |
| `swim_backslash` | For swimmers: the same with the other arm. |
| `swim_cross` | For swimmers: both blades from the sides, and across in front. |
| `swim_scissor` | For swimmers: both arms open wide, and close in front. |
| `swim_drill` | For swimmers: the whole body rolls, and the blades circle ahead. |

## Parry

These settings go in `parry`.

| Setting | Type | Default | Description |
|---|---|---|---|
| `window_ticks` | Integer (1 to 40) | `6` | How long before a hit the block may start. |
| `cooldown_ticks` | Integer (0 to 200) | `10` | After a block that parried nothing, ticks until the next one can parry. |
| `stagger_ticks` | Integer (0 to 200) | `30` | How long the attacker can not move or attack. |
| `counter_ticks` | Integer (0 to 100) | `20` | How long after a parry a left click is the counter attack. |
| `push` | Float (0 to 4) | `0.3` | How fast the attacker goes back, in blocks per tick. |
| `return_speed` | Float (0.1 to 5) | `1.3` | How much faster a projectile flies back. |
| `sound` | ID |  | The sound of a parry. |
| `pitch` | Float (0.5 to 2) | `1` | The pitch of that sound. |
| `particles` | Particle list |  | Particles at the place of the parry. |

To block, the item also needs the vanilla component `minecraft:blocks_attacks`.

## Fire

These settings go in `flame`. The flame key is the vanilla key for Pick Block, which is the middle mouse button.

| Setting | Type | Default | Description |
|---|---|---|---|
| `whirls` | Integer (1 to 100) | `4` | Turns of the whiplash until the blade burns. |
| `lit_seconds` | Float (0 to 600) | `6` | How long the blade burns after that. |
| `lit_burn` | Float (0 to 60) | `3` | How long a target burns after a hit with a burning blade, in seconds. |
| `surge` | Object |  | A tap of the key while the player aims: one blade. See the fire settings below. |
| `explosion` | Object |  | A longer press: both blades. The same settings. |
| `bar` | Object |  | A bar that hits fill, see below. Without it, there is no bar. |

`surge` and `explosion` have these settings:

| Setting | Type | Default | Description |
|---|---|---|---|
| `damage` | Float (0 to 100) | `1` | Part of the attack damage for everyone near it. |
| `radius` | Float (0.5 to 16) | `2.5` | How far it reaches, in blocks. It never breaks blocks. |
| `knockback` | Float (0 to 10) | `0.4` | Strength of the push. |
| `launch` | Float (0 to 4) | `0` | Upward speed of what it hits. |
| `fire_seconds` | Float (0 to 60) | `4` | How long they burn. |

`bar` has these settings. Damage to the player empties the bar.

| Setting | Type | Default | Description |
|---|---|---|---|
| `hits` | Integer (1 to 1000) | `15` | How many hits fill it. |
| `burn_seconds` | Float (0 to 60) | `4` | How long a target burns after each hit with a full bar. |
| `fury_seconds` | Float (0 to 600) | `8` | How long every hit explodes, after the player used the full bar. |
| `fury_damage` | Float (0 to 100) | `0.35` | Part of the attack damage of such an explosion. |
| `fury_radius` | Float (0.5 to 16) | `2.5` | How far it reaches, in blocks. |

## Mining

These settings go in `tools`.

| Setting | Type | Default | Description |
|---|---|---|---|
| `sweep` | Float (0 to 8) | `0` | How far from its way a thrown blade takes items and experience along, or 0. |
| `vein` | Integer list |  | The most blocks of an ore vein that one throw takes out: without Efficiency, with Efficiency I, and so on. -1 is the whole vein. |
| `too_hard` | #tag | `minecraft:incorrect_for_iron_tool` | Ores that need a better tool than this weapon. |
| `clears` | Text list |  | A heavy attack clears these blocks in a wide circle. They must be on the list of breakable blocks as well. |
| `clear_radius` | Float (0 to 12) | `4` | The size of that circle. |
| `cook_speed` | Float (0 to 100) | `0` | How fast the blades smelt the items in the off hand, one by one. 1 is as fast as a furnace, and 0 does not smelt. |

## Binding scene

These settings go in `sear`. The chains fly to the player, go around the arms and burn.

| Setting | Type | Default | Description |
|---|---|---|---|
| `fly_ticks` | Integer (4 to 200) | `26` | Ticks from the vault to the hands. |
| `burn_ticks` | Integer (20 to 400) | `60` | Ticks that the chains stay hot on the arms. |
| `bind_ticks` | Integer (20 to 400) | `44` | Ticks of the glow after a click that binds the weapon again. |
| `damage` | Float (0 to 100) | `1` | Damage of each burn. It never kills. |
| `hot_texture` | ID |  | The glow of the chains, with the same layout as the texture of the chain. |
| `fly_sound` | ID | `minecraft:item.trident.throw` | The sound of the flight. |
| `wrap_sound` | ID | `minecraft:block.chain.place` | The sound when the chains go around the arms. |
| `burn_sound` | ID | `minecraft:block.lava.extinguish` | The sound of the hot chains. |
| `natural_pitch` | Boolean | `false` | Whether the three sounds play as they are. Without it, they are lower or higher, as the sounds of the game need it. |

## Upgrades

`upgrades` connects a move to an ability of the `carried_power`. The player can use the move only while that ability is unlocked. Give the ability a price in your power, and you have a skill tree.

```json
"carried_power": "my_addon:frost_hooks",
"upgrades": {
  "parry": "learn_parry",
  "damage": { "ability": "sharp_edge", "amount": 1.3 }
}
```

A move that you do not list is free. A boost works only if you list it.

| Move | What it unlocks |
|---|---|
| `yank` | A blade pulls creatures to the player. Items always come along. |
| `grapple` | The player flies to creatures and blocks. |
| `swing` | The player hangs on the blades and swings. Without it, the chain lets go at the end of the flight. |
| `rush` | Left click during a sprint. |
| `slam` | Right click during a sprint. |
| `full_combos` | The second half of the light and of the heavy attacks. |
| `parry` | A block at the right time stops the attacker. |
| `counter` | Left click just after a parry. |
| `return_shot` | A parry sends projectiles back. |
| `vein` | A blade takes the whole vein out. |
| `plume` | A fire attack at the end of a light series. It also needs the full combos. |
| `rising` | A swing that throws creatures into the air. |
| `lift` | A second jump in the air. |
| `air_light` | Left clicks in the air. |
| `stomp` | Right click in the air. |
| `cyclone` | Left click in the air while the player sneaks. |
| `dodge` | A quick step after a double tap to the side or back. |
| `evade_spin` | Left click after a step to the side. |
| `evade_burst` | Left click after a step back. |
| `rampage` | A flurry while the attack button stays down. |
| `whiplash` | The flame key: a whirl that sets a blade on fire. |
| `scorched_sweep` | Left click during that whirl. |
| `scorched_earth` | Right click during that whirl. |
| `blazing_surge` | A tap of the flame key while the player aims. |
| `blazing_explosion` | A longer press of the flame key while the player aims. |
| `lance` | The flame key while the player sneaks. |
| `furious` | Left click and the flame key, with a full bar. |
| `zipline` | Left click while the player aims and sneaks: a chain to a far block, to slide down on. |
| `zip_hot` | The flame key in place of that left click: a red hot chain, which burns a creature on its end. |
| `zip_stay` | A jump off the zipline while the player sneaks: the chain stays there with its blade. |

| Boost | Normal amount | What the amount means |
|---|---|---|
| `long_chains` | `1.5` | Times the reach of a throw. |
| `heavy_yank` | `1` | A blade also pulls the creatures of the tag pugmeowla:heavy_yank. |
| `damage` | `1.2` | Times the damage of every hit. |
| `ground_reach` | `2` | Blocks that a hit on the ground reaches farther. |
| `guard` | `0.5` | The part of the damage behind a block that still gets through. |
| `fire_parry` | `4` | Seconds that a parried attacker burns. |
| `cook_speed` | `2` | Times the speed of the smelting in the off hand. |
| `long_burn` | `2` | Times the time that a target burns. |
| `deep_ore` | `1` | A blade also takes out ores that need a diamond pickaxe. |
| `lifesteal` | `0.15` | The part of the damage of a hit that heals the player. |
| `burst` | `2` | Blocks that the fire of a thrown blade reaches around a creature that it hits. |
| `vaporize_frost` | `1.5` | Times the damage for frozen creatures and for the ones of the tag pugmeowla:vaporized. |
| `zip_up` | `0.42` | Ziplines that go up. The player pulls themselves along with this speed, in blocks per tick. |
| `zip_slam` | `3` | A player who slides into the creature at the end of the chain hits it, and everyone within this many blocks. |
| `immolation` | `1` | Hits fill a bar, and with a full bar each hit burns. |

## Levels

With `levels`, the weapon can go up in level. The recipe type `pugmeowla:weapon_level_smithing` adds one level in a smithing table. All other data of the weapon stays.

```json title="data/my_addon/recipe/frost_hooks_level.json"
{
  "type": "pugmeowla:weapon_level_smithing",
  "template": "my_addon:frost_shard",
  "base": "my_addon:frost_hooks",
  "addition": "minecraft:netherite_ingot"
}
```

The condition [`pugmeowla:weapon_level`](conditions-and-values.md#pugmeowlaweapon_level) checks the level.

## Looks

A weapon can have more than one look, and each addon can add one. See [Add Your Own Look](/blades-of-chaos/custom-looks).

## Sounds

`sounds` changes the sounds that belong to no attack. Without your own sound, the weapon uses a vanilla sound.

```json
"sounds": { "draw": "my_addon:hooks.draw" }
```

| Name | When it plays |
|---|---|
| `draw` | The blades come off the back. Without its own sound, this is the one of a catch. |
| `stow` | The blades go on the back. The same. |
| `fire_wave` | A wave of flames runs over the ground. |
| `burst` | Fire around a creature that a thrown blade hits. |
| `pull_slam` | A creature that the chain pulls out of the air hits the ground. |
| `ping` | A blade comes off a hard block. |
| `crackle` | Again and again while an item cooks between the blades. |
| `cooked` | The item is done. |
| `ignite` | A blade lights a block. |
| `lit` | A blade burns after enough turns of the whiplash. |
| `surge` | Fire runs down the chain to a blade in its target. |
| `explode` | A big explosion of fire. |
| `explode_small` | A small one. |
| `bar_full` | The bar for hits is full. |
| `fury` | The player uses the full bar. |
