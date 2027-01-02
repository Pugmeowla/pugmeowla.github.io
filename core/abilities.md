---
sidebar_position: 3
sidebar_label: Abilities
---

# Abilities

All abilities on this page are Palladium ability types from [Pugmeowla's Core](index.md). Use them in a power like any other ability type. Palladium also generates this text in its documentation files, in `palladium/documentation`.

The old names with `infinity:` still work.

## Power Stone

### <code style={{color: '#C32AD1'}}>pugmeowla:rocket_burst</code>

**Rocket Burst.** When enabled, the ability launches Power Stone rockets from the side of the hand that holds the gauntlet or the stone. The rockets move slowly up in random directions. For the first second, a rocket has no gravity. After that, it changes to a new random direction each half second. A rocket explodes when it hits an entity or a block, or after 7.5 seconds. The explosion does not break blocks. A rocket does not hit its shooter.

| Setting | Type | Default | Description |
|---|---|---|---|
| `rockets` | Integer / Value | `5` | The number of rockets to launch, from 1 to 64. You can use a dynamic value, for example the Power Level data attachment. |
| `explosion` | Float | `5.0` | The power of the rocket explosions. |
| `rocket_speed` | Float | `0.25` | The speed of the rockets, in blocks for each tick. |
| `rocket_color` | Color | `#FF00FF` | The colour in the trail of the rockets. |

```json
{
  "type": "pugmeowla:rocket_burst",
  "rockets": 5
}
```

### <code style={{color: '#C32AD1'}}>pugmeowla:power_cyclone</code>

**Power Cyclone.** While the ability is enabled, a tornado of dark and coloured smoke grows around the entity. It adds one ring each half second, up to ten rings. The ability also launches Power Stone rockets.

| Setting | Type | Default | Description |
|---|---|---|---|
| `interval` | Integer or Time String ("40s", "2m", etc.) | `20` | The time between two rockets in ticks. |
| `color` | Color | `#FF00FF` | The colour in the smoke. |
| `explosion` | Float | `5.0` | The power of the rocket explosions. |
| `rocket_speed` | Float | `0.25` | The speed of the rockets, in blocks for each tick. |
| `rocket_color` | Color | `#FF00FF` | The colour in the trail of the rockets. |

### <code style={{color: '#C32AD1'}}>pugmeowla:burnout</code>

**Burnout.** While the ability is enabled, the entity gets the pugmeowla:burnout effect. The effect gets one level each half second. Each level removes 1 max health. When max health is at its minimum, the entity explodes. The explosion breaks blocks. Players in creative mode do not explode. When the ability stops, the effect goes away slowly and max health comes back.

| Setting | Type | Default | Description |
|---|---|---|---|
| `breaks_blocks` | Condition or Condition[] |  | If set, the explosion only breaks blocks while this condition is true. |
| `speed` | Float | `1.0` | How fast the effect grows. With 2, it grows two times as fast. |
| `explosion` | Float | `3.0` | The power of the explosion. |

## Space Stone

### <code style={{color: '#0255FF'}}>pugmeowla:telekinesis</code>

**Telekinesis.** While enabled, the ability holds the creature or block that the player looks at in front of the player. A display entity shows held blocks. Scroll to move the held object nearer or farther. Left click to throw it. Use a palladium:key_bind enabling handler with the 'held' behaviour.

| Setting | Type | Default | Description |
|---|---|---|---|
| `grab_range` | Float (> 0.0) |  | How far away the ability can grab something, in blocks. If you do not set it, it is the block reach of the player. |
| `max_distance` | Float | `24.0` | How far the player can move the held object away, in blocks. |
| `throw_strength` | Float | `3.0` | The speed of a throw, in blocks for each tick. |

### <code style={{color: '#0255FF'}}>pugmeowla:black_hole</code>

**Black Hole.** While the player holds the key, a black hole grows in front of the player. It pulls in creatures and blocks near it and destroys what it pulls in. Left click while you hold the key to throw it. This starts the cooldown. If the player releases the key and does not throw, the black hole becomes smaller and disappears with no cooldown. Use a palladium:key_bind enabling handler with the 'held' behaviour and no cooldown.

| Setting | Type | Default | Description |
|---|---|---|---|
| `cooldown` | Integer (>= 0) | `1200` | The cooldown in ticks. It starts only when the player throws the black hole. |
| `size` | Float | `1.2` | The largest width of the black hole in blocks. A larger black hole also grows faster. |
| `pull` | Float | `0.1` | How hard the black hole pulls creatures in. |
| `damage` | Float (>= 0.0) |  | The damage to creatures in the middle of the black hole. If you do not set it, the black hole kills them. |

### <code style={{color: '#0255FF'}}>pugmeowla:portal</code>

**Portal Menu.** When enabled, the ability opens a menu. The player selects a dimension and coordinates. The ability then opens two connected portals, one near the player and one at the destination. All entities can go through them. A player with this ability closes a portal with a hit. This also closes the other portal, also in a different dimension.

| Setting | Type | Default | Description |
|---|---|---|---|
| `size` | Float | `3.0` | The width of the portals in blocks. |
| `opening_time` | Integer or Time String ("40s", "2m", etc.) | `60` | How long the portals take to open in ticks. |
| `dimensions` | Dimension ID[] |  | The dimensions that the portals can lead to. Leave it out for all dimensions. |

### <code style={{color: '#0255FF'}}>pugmeowla:jump_teleport</code>

**Jump Teleport.** Teleports the entity onto the block that it looks at, as palladium:teleport does. It runs one set of actions at the start point and one set at the destination. For example, you can show a portal at the two points.

| Setting | Type | Default | Description |
|---|---|---|---|
| `range` | Float / Value | `32.0` | The maximum teleport distance in blocks. |
| `before` | Action or Action[] |  | The actions that occur at the start point, immediately before the teleport. |
| `after` | Action or Action[] |  | The actions that occur at the destination, immediately after the teleport. |

```json
{
  "type": "pugmeowla:jump_teleport",
  "range": 32.0
}
```

## Reality Stone

### <code style={{color: '#FF0130'}}>pugmeowla:reality</code>

**Save and Change Blocks.** Players only. The ability ignores build protection. 'save' stores the block that the player looks at. If no block is in range, it stores air. 'change' changes the block that the player looks at into the saved block. While the player sneaks, it changes all blocks in a sphere. If the saved block is air, a creature that the player looks at changes into bubbles. The ability never saves or changes unbreakable blocks or blocks in the reality.blacklistedBlocks config list. The saved block stays after death.

| Setting | Type | Default | Description |
|---|---|---|---|
| `mode` | `save` or `change` | Required | 'save' stores the block that the player looks at. 'change' changes blocks into the saved block. |
| `range` | Float (> 0.0) | `30.0` | The maximum distance in blocks to the block or creature that the player looks at. |
| `sneak_radius` | Integer (> 0) | `5` | The radius of the sphere of blocks that change while the player sneaks, from 1 to 16. |

```json
{
  "type": "pugmeowla:reality",
  "mode": "save"
}
```

### <code style={{color: '#FF0130'}}>pugmeowla:turn_back</code>

**Turn Back.** While this ability is active, blocks that the entity changes with the Reality Stone turn back into what they were after some time.

| Setting | Type | Default | Description |
|---|---|---|---|
| `time` | Integer (> 0) | `1200` | The time until a block turns back, in ticks. |

```json
{
  "type": "pugmeowla:turn_back",
  "time": 600
}
```

### <code style={{color: '#FF0130'}}>pugmeowla:disguise</code>

**Disguise Menu.** Players only. When enabled, the ability opens a menu. In the menu, the player types a Minecraft username or pushes Reset. The ability saves the name in the pugmeowla:disguise string data attachment, which stays after death. palladium:player_skin_change and palladium:name_change can read the name. They give the player the skin, arm size, name and name tag of that player.

## Soul Stone

### <code style={{color: '#E0601A'}}>pugmeowla:snap</code>

**Snap.** The first push lifts the gauntlet arm into the snap pose. A second push within the prime time does the snap. Half of all living creatures loaded on the server, selected at random, turn to grey dust and die. A white flash blinds all players in the flash radius, and the snapper too. The snap never selects the snapper, players in creative or spectator mode, or entities in #pugmeowla:snap_immune. The gauntlet keeps the cooldown. Thus, the cooldown stays if a player removes the gauntlet or gives it to a different player. Use a palladium:key_bind enabling handler with the 'activation' behaviour and no cooldown.

| Setting | Type | Default | Description |
|---|---|---|---|
| `cooldown` | Integer (>= 0) | `24000` | The cooldown in ticks. The gauntlet keeps it. |
| `prime_time` | Integer (> 0) | `200` | The time in ticks that the raised arm waits for the second push. |
| `flash_radius` | Float (> 0.0) | `64.0` | The radius of the white flash, in blocks. |
| `share` | Float |  | The share of all living creatures that goes, from 0 to 1. Without it, the config file decides. |

### <code style={{color: '#E0601A'}}>pugmeowla:soul_drain</code>

**Soul Drain.** When this ability activates, it drains the soul of the mob that the entity looks at. The mob stands still and loses its color, and the entity gains a soul. While the entity sneaks, it gives a soul back instead. It also works on green plants, which wither. Bosses and players are safe.

| Setting | Type | Default | Description |
|---|---|---|---|
| `range` | Float | `32.0` | How far away the target can be, in blocks. |
| `max_souls` | Integer (> 0) | `100` | How many souls the entity can keep. |
| `souls_from_kills` | Boolean | `true` | Whether the entity also gains a soul for each creature that it kills. |

```json
{
  "type": "pugmeowla:soul_drain",
  "range": 32.0
}
```

## Time Stone

### <code style={{color: '#1FA32A'}}>pugmeowla:second_chance</code>

**Second Chance.** Saves the entity from death, with the effects of a totem of undying. It works again when the cooldown is over. Damage that ignores a totem, such as the void, still kills.

| Setting | Type | Default | Description |
|---|---|---|---|
| `cooldown` | Integer (>= 0) | `12000` | The time until it works again, in ticks. |
| `health` | Float (> 0.0) | `1.0` | The health that the entity has after it was saved. |
| `item` | Item / ItemStack |  | The item that the screen of the player shows. Without it, this is a totem of undying. |

```json
{
  "type": "pugmeowla:second_chance",
  "item": {
    "id": "minecraft:clock"
  }
}
```

## Mind Stone

### <code style={{color: '#C9980A'}}>pugmeowla:pacify</code>

**Pacify or Enrage Mobs.** When enabled, the ability pacifies all mobs in the radius. Pacified mobs stop their attacks and cannot target an entity again. With 'hostile', the ability releases these mobs and each mob attacks the nearest other creature.

| Setting | Type | Default | Description |
|---|---|---|---|
| `hostile` | Boolean | `false` | If true, the ability releases mobs near the player. Each mob attacks its nearest neighbour. |
| `radius` | Float (> 0.0) | `8.0` | The radius in blocks around the player. |

## All Stones

### `pugmeowla:stone_reaction`

**Stone Reaction.** Makes the world around the entity react to a stone, such as redstone lamps that light up or crops that grow.

| Setting | Type | Default | Description |
|---|---|---|---|
| `reaction` | `lights_lamps` or `charges_creepers` or `powers_beacons` or `heavy_landing` or `free_pearls` or `calms_endermen` or `aimed_chorus` or `block_variants` or `blooming_steps` or `soul_walking` or `bright_soul_fire` or `quiet_shriekers` or `ages_crops` or `ages_copper` or `ages_animals` or `repairs_bricks` or `better_prices` or `slows_illagers` or `leads_pets` | Required | What the world does. |
| `radius` | Float (> 0.0) |  | How far it reaches, in blocks. Without it, each reaction has its own. |

```json
{
  "type": "pugmeowla:stone_reaction",
  "reaction": "ages_crops",
  "radius": 6.0
}
```

### `pugmeowla:stone_container`

**Stone Container.** Uses the pugmeowla:stone_container item that the entity holds or wears.

| Setting | Type | Default | Description |
|---|---|---|---|
| `action` | `toggle` or `turn_left` or `turn_right` or `take` or `insert` | Required | 'toggle' opens or closes it, 'turn_left' and 'turn_right' turn a half of the lock, 'take' takes the stone out and 'insert' puts the stone from a hand in. |
| `use` | `held` or `worn` |  | Which container the ability uses. If you do not set it, a held container has priority. |

### `pugmeowla:stone_immunity`

**Stone Immunity.** Protects the entity from what other entities do to it with an Infinity Stone. Mind: pacify, enrage and disguise. Space: telekinesis and black holes. Soul: Soul Drain and the snap. Power: beams, rockets and Burnout. Reality and Time: abilities of addons that check for it. The own abilities of the entity still work.

| Setting | Type | Default | Description |
|---|---|---|---|
| `stones` | Identifier[] | `[]` | The stones, by item ID. Leave it out for all stones. |

```json
{
  "type": "pugmeowla:stone_immunity",
  "stones": [
    "infinity:space_stone",
    "infinity:soul_stone"
  ]
}
```

### `pugmeowla:suppress_stones`

**Suppress Stones.** While enabled, the Infinity Stones of all entities in the radius are inactive. This also includes stones on the ground and in item frames. An inactive stone is dull and gives no powers. It becomes active again a moment after the ability stops or the stone leaves the radius.

| Setting | Type | Default | Description |
|---|---|---|---|
| `stones` | Identifier[] | `[]` | The stones, by item ID. Leave it out for all stones. |
| `radius` | Float (> 0.0) | `16.0` | The radius in blocks around the entity. |
| `affects_self` | Boolean | `false` | If true, the stones of the entity itself also become inactive. |

## Mjölnir and Thrown Weapons

### `pugmeowla:throwable_weapon`

**Throwable Weapon.** One button that controls items of the pugmeowla:throwable_weapon type. Use it with the 'held' behaviour on right click. Push the button with a weapon in hand to throw the weapon in the look direction. Hold the button to guide all thrown weapons to the point below the crosshair, at the guide distance. The pugmeowla:throwable_weapon_distance ability changes this distance. The distance stays the same between holds. Guided weapons do not stop. They fly to the point, go around the entity if it is in the path, and then turn back through the point in a small figure 8. The other weapons follow the first weapon in a line. Weapons hit mobs in their path. They go around blocks in front of them and bounce off blocks that they hit. Guiding works on weapons that fly, come back, are stuck or lie on the ground. It does not work on a weapon that flew out of range until that weapon lands. Release the button to drop the weapons. They fall head first. Tap the button with no weapon in hand to recall the weapons. Push the button while you sneak with a weapon in hand to bind or unbind the weapon.

| Setting | Type | Default | Description |
|---|---|---|---|
| `items` | Item ID, #tag or list |  | The items that this ability controls. If you do not set it, the ability controls all throwable weapons. |
| `throw` | Boolean | `true` | If true, a push throws the weapon in hand. |
| `guide` | Boolean | `true` | If true, a hold guides the thrown weapons to the crosshair. |
| `recall` | Boolean | `true` | If true, a short tap with no weapon in hand recalls the thrown weapons. |
| `drop_on_release` | Boolean | `true` | If true, guided weapons fall when you release the button. |
| `hold_ticks` | Integer | `5` | The time in ticks that you must hold the button before it counts as a hold, not a tap. |
| `min_distance` | Float | `2.0` | The minimum guide distance in blocks. The maximum is the max_distance of the weapon. |
| `guide_speed` | Float | `1.2` | The speed of guided weapons in blocks per tick. |

### `pugmeowla:throwable_weapon_launch`

**Throwable Weapon Launch.** When enabled, each thrown weapon of the pugmeowla:throwable_weapon type flies from its position to the crosshair, as a new throw. This applies to weapons that fly, are guided, come back, are stuck or lie on the ground. Guiding stops until the entity pushes the guide button again. Use it with a left click key bind and the MoLang condition pugmeowla.weapon_away().

| Setting | Type | Default | Description |
|---|---|---|---|
| `items` | Item ID, #tag or list |  | The items to launch. If you do not set it, the ability launches all thrown weapons. |

### `pugmeowla:throwable_weapon_distance`

**Throwable Weapon Guide Distance.** Changes the distance between the entity and its guided throwable weapons. See pugmeowla:throwable_weapon. Use it with a mouse scroll key bind and the MoLang condition pugmeowla.weapon_guided(). Then the scroll wheel changes the distance only while the entity guides weapons.

| Setting | Type | Default | Description |
|---|---|---|---|
| `amount` | Float | `2.0` | The number of blocks that the ability adds to the guide distance each time it activates. A negative value moves the weapons nearer. |
| `repeat_ticks` | Integer | `0` | While the ability stays enabled, for example while you hold a key, it adds the amount again after this number of ticks. Set 0 to add the amount one time for each push. |

### `pugmeowla:recall_thrown_weapon`

**Recall Thrown Weapons.** When enabled, the ability calls back the thrown weapons of the entity. A thrown weapon is an item of the pugmeowla:throwable_weapon type. Weapons that fly, are stuck in a block or lie on the ground fly back to the hand that threw them. Weapons in unloaded chunks or in other dimensions come back immediately.

| Setting | Type | Default | Description |
|---|---|---|---|
| `items` | Item ID, #tag or list |  | The items to recall. Use an item ID, a tag (#namespace:tag) or a list. If you do not set it, the ability recalls all thrown weapons. |

### `pugmeowla:protect_blocks`

**Protect Blocks.** When enabled, the pugmeowla:throwable_weapon items that the entity throws do not break blocks. They still hit and push creatures. A weapon that would fly through glass or leaves hits them instead.

## Blades of Chaos and Chain Weapons

### `pugmeowla:blade_climb`

**Blade Climb.** When enabled, a player with a chain weapon in the hand can climb walls. Walk into a wall to hold on to it. The movement keys go up, down and to the sides, jump leaps off, and sneak lets go. Without a key, the player stays where they are.

### `pugmeowla:zipline`

**Zipline.** The player throws both chains at the block or creature in sight and slides along them. The player must hold a chain weapon with the zipline.

| Setting | Type | Default | Description |
|---|---|---|---|
| `hot` | Boolean | `false` | If true, the chains burn. This needs the hot zipline of the weapon. |

### `pugmeowla:blade_light`

**Blade Light.** When enabled, the blades of a chain weapon in the hands or on the back get red hot in dark places and light up the blocks around the player. The Darkness effect does not work on the player, but heats the blades as well.

| Setting | Type | Default | Description |
|---|---|---|---|
| `light` | Integer | `14` | The light level of the blades, from 1 to 15. |
| `dark` | Integer | `5` | The blades get hot when the light around the player is at this level or lower. |

### `pugmeowla:shoulder_carry`

**Shoulder Carry.** When enabled, the blades of a chain weapon on the back cross, and each shoulder has a handle above it. Without it, one handle is at a shoulder and the other one at the hip. The animations to draw the blades and to put them away change as well.

### `pugmeowla:no_block_marks`

**No Block Marks.** When enabled, the chain weapon of the player leaves no cuts and burns on the blocks that it hits.

## Combat

### `pugmeowla:parry`

**Parry.** Opens a short window when it is enabled. An attack from the front in this window does no damage and staggers the attacker. Arrows and other projectiles fly back to the shooter.

| Setting | Type | Default | Description |
|---|---|---|---|
| `window` | Integer (> 0) | `6` | The length of the window, in ticks. |
| `stagger` | Integer (>= 0) | `30` | The time that the attacker cannot move or attack, in ticks. |
| `push` | Float (>= 0.0) | `0.3` | How far the attacker is pushed back. |
| `projectiles` | Boolean | `true` | If true, projectiles go back to the shooter. |
| `sound` | Identifier | `minecraft:item.shield.block` | The sound of a successful parry. |

### `pugmeowla:dodge`

**Dodge.** Jumps quickly in the direction that the entity walks in, or back if it stands still. Nothing can hurt the entity for a short time.

| Setting | Type | Default | Description |
|---|---|---|---|
| `speed` | Float (> 0.0) | `0.9` | The speed of the jump. |
| `height` | Float (>= 0.0) | `0.2` | How high the jump goes. |
| `safe_time` | Integer (>= 0) | `8` | The time without damage, in ticks. |
| `in_air` | Boolean | `false` | If true, it also works in the air. |

### `pugmeowla:yank`

**Yank.** Pulls the creature or item that the entity looks at to the entity. Creatures in the tag #pugmeowla:too_heavy do not move.

| Setting | Type | Default | Description |
|---|---|---|---|
| `range` | Float (> 0.0) | `24.0` | The maximum distance, in blocks. |
| `strength` | Float (> 0.0) | `1.0` | How hard the pull is. With 1, the target lands in front of the entity. |
| `stagger` | Integer (>= 0) | `10` | The time that the target cannot move or attack when it arrives, in ticks. |
| `damage` | Float (>= 0.0) | `0.0` | The damage of the pull. |

### `pugmeowla:lifesteal`

**Lifesteal.** Heals the entity when it hurts a creature.

| Setting | Type | Default | Description |
|---|---|---|---|
| `share` | Float (>= 0.0) | `0.2` | The share of the damage that comes back as health. 0.2 is 20%. |
| `melee_only` | Boolean | `true` | If false, projectiles and other indirect attacks heal too. |

### `pugmeowla:damage_bonus`

**Damage Bonus.** Multiplies the damage that the entity does to selected creatures.

| Setting | Type | Default | Description |
|---|---|---|---|
| `multiplier` | Float (>= 0.0) | `1.5` | The damage is multiplied by this number. |
| `targets` | Entity Type ID(s) / Tag |  | The creatures. Without it, the bonus counts for all creatures. #pugmeowla:bosses has all bosses. |
| `melee_only` | Boolean | `false` | If true, only direct hits get the bonus. |

### `pugmeowla:shockwave`

**Shockwave.** When enabled, the ability fires rings of energy from the hand. For some ticks, everything in front of the entity gets damage and flies away, up to 4 blocks from the entity.

| Setting | Type | Default | Description |
|---|---|---|---|
| `damage` | Float | `5.0` | The damage of the shockwave. |
| `duration` | Integer | `7` | The number of ticks that the shockwave goes on. |
| `speed` | Float | `3.0` | How hard it pushes, in blocks for each tick. |
| `color` | Integer / Value | `#FFFFFF` | The colour of the rings, for example the value pugmeowla:gauntlet_stone_color. |

```json
{
  "type": "pugmeowla:shockwave",
  "color": 16777215
}
```

### `pugmeowla:ground_slam`

**Ground Slam.** When enabled, the entity leaps up and then falls down fast. In the air, it falls immediately. A ring runs out from the landing place. It hurts everything that it reaches and throws it up and away. The entity gets no fall damage.

| Setting | Type | Default | Description |
|---|---|---|---|
| `damage` | Float | `10.0` | The damage in the middle. It becomes half at the edge. A fall from high up makes it up to two times stronger. |
| `radius` | Float | `7.0` | How far the ring goes, in blocks. |
| `knockback` | Float | `1.0` | How hard the ring throws things away. |
| `leap` | Float | `0.9` | The speed of the leap, in blocks for each tick. |
| `color` | Integer / Value | `#FFFFFF` | The colour of the ring, for example the value pugmeowla:gauntlet_stone_color. |

```json
{
  "type": "pugmeowla:ground_slam",
  "color": 16777215
}
```

## Tools and Items

### `pugmeowla:auto_smelt`

**Auto Smelt.** Cooks the meat of creatures that the player kills, and smelts the ores that the player breaks.

| Setting | Type | Default | Description |
|---|---|---|---|
| `items` | Item ID(s) / Tag |  | The items that the player must hold. Without it, all items work. |

### `pugmeowla:vein_mining`

**Vein Mining.** When the player breaks an ore, all ores of the same kind next to it break too. Sneak to break only one block.

| Setting | Type | Default | Description |
|---|---|---|---|
| `limit` | Integer (> 0) | `64` | The maximum number of blocks. |
| `blocks` | Block ID(s) / Tag |  | The blocks that it works on. Without it, these are all ores. |

### `pugmeowla:keep_items`

**Keep Items.** The player keeps the items in the inventory after death. This includes items in Curios slots.

| Setting | Type | Default | Description |
|---|---|---|---|
| `items` | Item ID(s) / Tag |  | The items that stay. Without it, all items stay. |

## Body and Senses

### `pugmeowla:fire_immunity`

**Fire Immunity.** When enabled, fire, lava and all other damage of the tag minecraft:is_fire do not hurt the entity, and it does not go on burning.

### `pugmeowla:freeze_immunity`

**Freeze Immunity.** When enabled, the entity does not freeze in powder snow. It takes no freeze damage, does not shake and gets no frost on the screen.

### `pugmeowla:feeding`

**Feeding.** When enabled, the player gets food and saturation again and again.

| Setting | Type | Default | Description |
|---|---|---|---|
| `interval` | Integer | `100` | Ticks between two meals. |
| `food` | Integer | `1` | Food points of each meal. One drumstick is 2 points. |
| `saturation` | Float | `1.0` | Saturation of each meal. It never gets higher than the food. |

### `pugmeowla:calm_piglins`

**Calm Piglins.** Piglins do not attack the entity, as if it wears gold.

### `pugmeowla:experience_bar_color`

**Experience Bar Color.** Changes the color of the experience bar and the level number.

| Setting | Type | Default | Description |
|---|---|---|---|
| `color` | Color | Required | The color, as a hex code. |

```json
{
  "type": "pugmeowla:experience_bar_color",
  "color": "#c81414"
}
```

