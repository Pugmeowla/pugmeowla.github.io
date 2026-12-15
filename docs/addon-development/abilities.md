---
sidebar_position: 2
sidebar_label: Abilities
---

# Abilities

All abilities on this page are Palladium ability types. Use them in a power like any other ability type. Palladium also generates this text in its documentation files, in `palladium/documentation`.

## Infinity Stones

### <code style={{color: '#0255FF'}}>infinity:black_hole</code>

While the player holds the key, a black hole grows in front of the player. It pulls in creatures and blocks near it and destroys what it pulls in. Left click while you hold the key to throw it. This starts the cooldown. If the player releases the key and does not throw, the black hole becomes smaller and disappears with no cooldown. Use a palladium:key_bind enabling handler with the 'held' behaviour and no cooldown.

| Setting | Type | Default | Description |
|---|---|---|---|
| `cooldown` | Integer (>= 0) | `1200` | The cooldown in ticks. It starts only when the player throws the black hole. |

### <code style={{color: '#0255FF'}}>infinity:telekinesis</code>

While enabled, the ability holds the creature or block that the player looks at in front of the player. A display entity shows held blocks. Scroll to move the held object nearer or farther. Left click to throw it. Use a palladium:key_bind enabling handler with the 'held' behaviour.

### <code style={{color: '#0255FF'}}>infinity:portal</code>

When enabled, the ability opens a menu. The player selects a dimension and coordinates. The ability then opens two connected portals, one near the player and one at the destination. All entities can go through them. A player with this ability closes a portal with a hit. This also closes the other portal, also in a different dimension.

### <code style={{color: '#0255FF'}}>infinity:jump_teleport</code>

Teleports the entity onto the block that it looks at, as palladium:teleport does. It runs one set of actions at the start point and one set at the destination. For example, you can show a portal at the two points.

| Setting | Type | Default | Description |
|---|---|---|---|
| `range` | Float / Value | `32` | The maximum teleport distance in blocks. |
| `before` | Action or Action[] |  | The actions that occur at the start point, immediately before the teleport. |
| `after` | Action or Action[] |  | The actions that occur at the destination, immediately after the teleport. |

```json
{
  "type": "infinity:jump_teleport",
  "range": 32.0
}
```

### <code style={{color: '#FF0130'}}>infinity:reality</code>

Players only. The ability ignores build protection. 'save' stores the block that the player looks at. If no block is in range, it stores air. 'change' changes the block that the player looks at into the saved block. While the player sneaks, it changes all blocks in a sphere. If the saved block is air, a creature that the player looks at changes into bubbles. The ability never saves or changes unbreakable blocks or blocks in the reality.blacklistedBlocks config list. The saved block stays after death.

| Setting | Type | Default | Description |
|---|---|---|---|
| `mode` | `save` or `change` |  | Required. 'save' stores the block that the player looks at. 'change' changes blocks into the saved block. |
| `range` | Float (> 0.0) | `30` | The maximum distance in blocks to the block or creature that the player looks at. |
| `sneak_radius` | Integer (> 0) | `5` | The radius of the sphere of blocks that change while the player sneaks, from 1 to 16. |

```json
{
  "type": "infinity:reality",
  "mode": "save"
}
```

### <code style={{color: '#FF0130'}}>infinity:disguise</code>

Players only. When enabled, the ability opens a menu. In the menu, the player types a Minecraft username or pushes Reset. The ability saves the name in the infinity:disguise string data attachment, which stays after death. palladium:player_skin_change and palladium:name_change can read the name. They give the player the skin, arm size, name and name tag of that player.

### <code style={{color: '#FFD300'}}>infinity:pacify</code>

When enabled, the ability pacifies all mobs in the radius. Pacified mobs stop their attacks and cannot target an entity again. With 'hostile', the ability releases these mobs and each mob attacks the nearest other creature.

| Setting | Type | Default | Description |
|---|---|---|---|
| `hostile` | Boolean | `false` | If true, the ability releases mobs near the player. Each mob attacks its nearest neighbour. |
| `radius` | Float (> 0.0) | `8` | The radius in blocks around the player. |

### <code style={{color: '#C32AD1'}}>infinity:rocket_burst</code>

When enabled, the ability launches Power Stone rockets from the side of the hand that holds the gauntlet or the stone. The rockets move slowly up in random directions. For the first second, a rocket has no gravity. After that, it changes to a new random direction each half second. A rocket explodes with power 5 when it hits an entity or a block, or after 7.5 seconds. The explosion does not break blocks. A rocket does not hit its shooter.

| Setting | Type | Default | Description |
|---|---|---|---|
| `rockets` | Integer / Value | `5` | The number of rockets to launch, from 1 to 64. You can use a dynamic value, for example the Power Level data attachment. |

```json
{
  "type": "infinity:rocket_burst",
  "rockets": 5
}
```

### <code style={{color: '#C32AD1'}}>infinity:power_cyclone</code>

While the ability is enabled, a tornado of dark and purple smoke grows around the entity. It adds one ring each half second, up to ten rings. The ability also launches one Power Stone rocket each second.

### <code style={{color: '#C32AD1'}}>infinity:burnout</code>

While the ability is enabled, the entity gets the infinity:burnout effect. The effect gets one level each half second. Each level removes 1 max health. When max health is at its minimum, the entity explodes with power 3. The explosion breaks blocks. Players in creative mode do not explode. When the ability stops, the effect goes away slowly and max health comes back.

### <code style={{color: '#DE7300'}}>infinity:snap</code>

The first push lifts the gauntlet arm into the snap pose. A second push within the prime time does the snap. Half of all living creatures loaded on the server, selected at random, turn to grey dust and die. A white flash blinds all players in the flash radius, and the snapper too. The snap never selects the snapper, players in creative or spectator mode, or entities in #infinity:snap_immune. The gauntlet keeps the cooldown. Thus, the cooldown stays if a player removes the gauntlet or gives it to a different player. Use a palladium:key_bind enabling handler with the 'activation' behaviour and no cooldown.

| Setting | Type | Default | Description |
|---|---|---|---|
| `cooldown` | Integer (>= 0) | `24000` | The cooldown in ticks. The gauntlet keeps it. |
| `prime_time` | Integer (> 0) | `200` | The time in ticks that the raised arm waits for the second push. |
| `flash_radius` | Float (> 0.0) | `64` | The radius of the white flash, in blocks. |

<div style={{marginTop: '5rem'}}></div>

---

## Thrown Items

### `infinity:throwable_weapon`

One button that controls items of the infinity:throwable_weapon type. Use it with the 'held' behaviour on right click. Push the button with a weapon in hand to throw the weapon in the look direction. Hold the button to guide all thrown weapons to the point below the crosshair, at the guide distance. The infinity:throwable_weapon_distance ability changes this distance. The distance stays the same between holds. Guided weapons do not stop. They fly to the point, go around the entity if it is in the path, and then turn back through the point in a small figure 8. The other weapons follow the first weapon in a line. Weapons hit mobs in their path. They go around blocks in front of them and bounce off blocks that they hit. Guiding works on weapons that fly, come back, are stuck or lie on the ground. It does not work on a weapon that flew out of range until that weapon lands. Release the button to drop the weapons. They fall head first. Tap the button with no weapon in hand to recall the weapons. Push the button while you sneak with a weapon in hand to bind or unbind the weapon.

| Setting | Type | Default | Description |
|---|---|---|---|
| `items` | Item ID, #tag or list |  | The items that this ability controls. If you do not set it, the ability controls all throwable weapons. |
| `throw` | Boolean | `true` | If true, a push throws the weapon in hand. |
| `guide` | Boolean | `true` | If true, a hold guides the thrown weapons to the crosshair. |
| `recall` | Boolean | `true` | If true, a short tap with no weapon in hand recalls the thrown weapons. |
| `drop_on_release` | Boolean | `true` | If true, guided weapons fall when you release the button. |
| `hold_ticks` | Integer | `5` | The time in ticks that you must hold the button before it counts as a hold, not a tap. |
| `min_distance` | Float | `2` | The minimum guide distance in blocks. The maximum is the max_distance of the weapon. |
| `guide_speed` | Float | `1.2` | The speed of guided weapons in blocks per tick. |

### `infinity:throwable_weapon_launch`

When enabled, each thrown weapon of the infinity:throwable_weapon type flies from its position to the crosshair, as a new throw. This applies to weapons that fly, are guided, come back, are stuck or lie on the ground. Guiding stops until the entity pushes the guide button again. Use it with a left click key bind and the MoLang condition infinity.weapon_away().

| Setting | Type | Default | Description |
|---|---|---|---|
| `items` | Item ID, #tag or list |  | The items to launch. If you do not set it, the ability launches all thrown weapons. |

### `infinity:throwable_weapon_distance`

Changes the distance between the entity and its guided throwable weapons. See infinity:throwable_weapon. Use it with a mouse scroll key bind and the MoLang condition infinity.weapon_guided(). Then the scroll wheel changes the distance only while the entity guides weapons.

| Setting | Type | Default | Description |
|---|---|---|---|
| `amount` | Float | `2` | The number of blocks that the ability adds to the guide distance each time it activates. A negative value moves the weapons nearer. |
| `repeat_ticks` | Integer | `0` | While the ability stays enabled, for example while you hold a key, it adds the amount again after this number of ticks. Set 0 to add the amount one time for each push. |

### `infinity:recall_thrown_weapon`

When enabled, the ability calls back the thrown weapons of the entity. A thrown weapon is an item of the infinity:throwable_weapon type. Weapons that fly, are stuck in a block or lie on the ground fly back to the hand that threw them. Weapons in unloaded chunks or in other dimensions come back immediately.

| Setting | Type | Default | Description |
|---|---|---|---|
| `items` | Item ID, #tag or list |  | The items to recall. Use an item ID, a tag (#namespace:tag) or a list. If you do not set it, the ability recalls all thrown weapons. |

## Thrown From the Body

### `infinity:worn_projectiles`

Fires one piece of the worn projectile set (an item of the infinity:worn_projectiles type) in the look direction. If that arm is down, the ability lifts it first (raise_ticks in the worn settings). Then the piece leaves the hand and flies as a thrown weapon, with the throwable settings of the piece item. The piece comes back and moves up to the highest free position on its arm. The ability fires the lowest piece on an arm first and changes arm each time. If no piece is on the arms, a push calls all pieces back. The worn item stays in its slot.

| Setting | Type | Default | Description |
|---|---|---|---|
| `recall` | Boolean | `true` | If true, a push calls all pieces back when all pieces are away. |
| `hold_ticks` | Integer | `6` | With a held key bind, the time in ticks that you must hold the key before the ability guides the pieces. Then all pieces leave the arms one at a time and follow each other to the crosshair, as guided thrown weapons. Use the infinity:throwable_weapon_distance ability on the scroll wheel to move them nearer or farther. Release the key to send the pieces back to the arms. Set 0 to disable guiding. |
| `fire_interval` | Integer | `3` | The time in ticks between two pieces that leave the arms during a hold. |
| `guide_speed` | Float | `1.2` | The speed of the guided pieces in blocks per tick. |
| `min_distance` | Float | `3` | The minimum distance in blocks between the guided pieces and the entity. |

### `infinity:worn_presence`

Controls if the worn projectile set is on the arms of the entity. While the ability is enabled and the pieces are not there, the pieces fly in from far away and move onto the arms. When the ability stops, the pieces fly away and disappear. The pieces also come back in this way after the player logs in or respawns. Give the ability a conditional enabling, for example on while a toggle is on.

### `infinity:worn_punch`

While enabled, each piece of the worn projectile set (an item of the infinity:worn_projectiles type) on the punching arm makes punches with an empty hand stronger. The pieces leave the arm, hit the target, add part of the knockback and go back onto the arm. If all pieces of that arm are on the arm, the punch also makes a shockwave. The shockwave damages and pushes back all entities around the target.

| Setting | Type | Default | Description |
|---|---|---|---|
| `damage_per_piece` | Float | `0.6` | The added punch damage for each piece on the punching arm. |
| `knockback_per_piece` | Float | `0.2` | The added knockback for each piece on the punching arm. |
| `piece_share` | Float | `0.5` | The part of the added knockback that comes from the pieces, not from the punch, from 0 to 1. |
| `shock_radius` | Float | `3` | The radius of the shockwave around the target. Set 0 to disable the shockwave. |
| `shock_damage` | Float | `4` | The damage that the shockwave does to all other entities around the target. |
| `extra_reach` | Float | `5` | The added attack reach. The pieces of that arm make hits with an empty hand past the normal reach. They extend from the fist to the target with equal spaces between them. The last piece hits the target, then all pieces move back. A long hit does nothing if no piece is on that arm or if the hand holds an item. |

### `infinity:worn_barrier`

While enabled, all pieces of the worn projectile set (an item of the infinity:worn_projectiles type) leave the arms one at a time. They turn around the entity as a barrier. The pieces hit entities that touch them. Projectiles that fly at the entity bounce off the pieces. When the ability stops, the pieces go back to the arms. Pieces that the entity uses for a step or a landing go back into the barrier after.

| Setting | Type | Default | Description |
|---|---|---|---|
| `radius` | Float | `1.8` | The distance in blocks between the entity and the pieces. |
| `orbit_speed` | Float | `0.22` | The speed of the pieces around the entity, in radians per tick. |
| `launch_interval` | Integer | `2` | The time in ticks between two pieces that leave the arms. |
| `deflect` | Boolean | `true` | If true, projectiles that fly at the entity bounce off the barrier. |

### `infinity:worn_step`

A jump in the air off a piece of the worn projectile set (an item of the infinity:worn_projectiles type). In the air, one piece leaves the arm and moves below the feet of the entity. The entity jumps off the piece and the piece flies back to the arm. If no piece is on the arms, the jump waits while the entity falls. The jump occurs when a piece is back. Push jump again quickly after a jump from the ground: all pieces on the arms hit the ground and launch the entity high into the air. Then the pieces fly back. While the ability is unlocked, a fast fall makes the pieces hit the ground below to make the landing softer (cushion_speed in the worn settings). Creative flight is also off. Use it with the jump key bind. Do not cancel the normal jump.

| Setting | Type | Default | Description |
|---|---|---|---|
| `jump_power` | Float | `0.5` | The upward speed of the jump. A normal jump is approximately 0.42. |
| `slam_power` | Float | `1.4` | The upward speed of the launch when all pieces hit the ground. |
| `slam_window` | Integer | `7` | The time in ticks after a jump from the ground in which a second push counts as a double jump. Set 0 to disable the slam. |

### `infinity:worn_launch`

While a held infinity:worn_projectiles ability guides the pieces, this ability shoots the first piece in the line from its position to the crosshair. When the piece turns around, it goes to the end of the line.

### `infinity:worn_shift`

Each time you use the ability, the pieces of the worn projectile set move to the next layout. The layouts are: half on each arm, all on the right arm, all on the left arm. Pieces that change arm fly to the other hand. Each piece on the punching arm adds strength to the punch. Thus, a full arm gives a punch that is two times stronger.

### `infinity:worn_variant`

While the ability is enabled, pieces of the worn projectile set that leave the arms get the variant as the first string of their minecraft:custom_model_data component. The item model of the piece can then use a minecraft:select on custom_model_data to show a different look. Pieces that leave while no variant ability is enabled have no custom model data.

```json
{
  "type": "infinity:worn_variant",
  "variant": "blue"
}
```

### `infinity:worn_remove`

Removes the worn projectile set from the player. A right click with an item of the infinity:worn_projectiles type stores the item on the player. The item stays on the player after death and gives the power in the power field of the item. This ability calls the pieces back, puts the item back in the inventory and removes that power.

## Regeneration

### `infinity:body_damage`

While enabled, damage also wounds the body. The body is a model of 1x1x1 pixel voxels with skin, flesh and bone in the shape of the vanilla skeleton. The neck, shoulders and hips are joints. Skin is the texture on the outer faces of the flesh. In the head, flesh and skin cover a skull of voxels with a brain inside. Damage removes skin, then flesh, then bone, one voxel at a time. It starts at the hit and goes inward. Each layer must take erosion equal to its toughness before it goes. Thus, bone lasts longest. Parts that are not connected to the body fall off and disappear on the ground. Ranged damage, for example an explosion or an arrow, hits the side of the body that points to the source. Melee damage hits the side that points to the attacker. Fall damage hits the legs from below. When the legs are gone, it hits the lowest part that remains. If the entity crawls, it hits the front of the body. Damage that ignores invulnerability, for example /kill, removes all of the body except one brain voxel. A fall into the void does not change the body. The body controls movement. With one leg, the entity moves at 25% speed and cannot sprint. With no legs and at least one hand, the entity crawls, or swims in water. With no legs and no hands, it cannot move. A hand with no flesh cannot hold items. The model moves down so that its lowest voxel touches the ground. Vanilla health does not change, but healing is slower while the body is hurt. The player skin does not change. Death removes all wounds. Each profile matches damage types. It sets which body parts are hit, the number of voxels for each point of damage and the depth. The ability uses the first profile that matches. A profile with no damage_types matches all damage. Profile fields: damage_types (a list or tag of damage types), parts (hit, random, legs or all), part_count (for random), spot (hit, bottom or any), pixels_per_damage, max_pixels, max_depth (the deepest layer it can remove: 1 skin, 2 flesh, 3 bone), erosion_per_damage (the erosion at the center of the wound for each point of damage, less at the edge), burn (burnt skin, not flesh).

| Setting | Type | Default | Description |
|---|---|---|---|
| `profiles` | String |  | The damage profiles. The ability checks them in order. |
| `flesh_texture` | String |  | Required. A 64x64 texture in the player skin layout. It shows where the skin is gone. |
| `burnt_texture` | String |  | Required. A 64x64 texture in the player skin layout. It shows where the skin is burnt. |
| `bone_texture` | String | `minecraft:textures/entity/skeleton/skeleton.png` | A texture in the skeleton mob layout. It shows where the flesh is gone. |
| `health_weights` | String |  | The effect of each body part (head, body, right_arm, left_arm, right_leg, left_leg) on the health regeneration speed. |
| `health_slowdown` | Float | `0.75` | The maximum decrease of the healing speed, from 0 to 1. |
| `skin_toughness` | Integer | `2` | The erosion that a skin voxel takes before it goes, up to 31. |
| `flesh_toughness` | Integer | `4` | The erosion that a flesh voxel takes before it goes, up to 31. |
| `bone_toughness` | Integer | `12` | The erosion that a bone voxel takes before it goes, up to 31. |

```json
{
  "type": "infinity:body_damage",
  "flesh_texture": "infinity:textures/body/flesh.png",
  "burnt_texture": "infinity:textures/body/burnt.png"
}
```

### `infinity:body_regeneration`

While enabled, the body grows back one voxel at a time. Bone, flesh and skin grow at the same time, each at its own speed. Growth starts at the largest part of flesh that remains. If no flesh remains, growth starts at the head. A new voxel grows only next to a voxel that is already there, so no part floats. Growth goes along the body, so limbs grow from one end to the other. Bone grows first. Flesh grows when no bone is missing within 3 voxels. Skin grows when no flesh is missing within 2 voxels. In the head, the brain grows out until it touches the skull. Then the skull grows around it. The speeds are in voxels per second for the full body, so one hurt hand gets all of the speed. If more than one of these abilities is enabled, their speeds add together. The command /infinity body &lt;players> speed &lt;factor> multiplies the speeds.

| Setting | Type | Default | Description |
|---|---|---|---|
| `bone_speed` | Float | `6` | The number of bone voxels that grow back each second. |
| `flesh_speed` | Float | `20` | The number of flesh voxels that grow back each second. |
| `skin_speed` | Float | `50` | The number of skin voxels that grow back each second. |
| `max_depth` | Integer | `3` | The deepest wound that the ability can repair: 1 skin, 2 flesh, 3 bone. |

### `infinity:undying`

While enabled, the entity cannot die. Damage cannot decrease health below min_health. If something kills the entity in a different way, the death is cancelled. A fall into the void is the only exception. Body Damage still uses the full damage of each hit. With requires_body, this ability works only while at least one voxel of the body remains. Thus, a hit that removes all of the body can kill the entity.

| Setting | Type | Default | Description |
|---|---|---|---|
| `min_health` | Float | `1` | The minimum health, in half hearts. It cannot be more than max health. |
| `requires_body` | Boolean | `false` | If true, the ability works only while some of the body remains. Body Damage tracks the body. |

```json
{
  "type": "infinity:undying",
  "requires_body": true
}
```

### `infinity:longevity`

While enabled, some harmful effects end faster and the entity slowly gets health back.

| Setting | Type | Default | Description |
|---|---|---|---|
| `effects` | String | `minecraft:poison, minecraft:wither` | The effects that end faster. The default is poison and wither. |
| `decay` | Integer | `2` | The number of extra ticks that these effects lose each tick. For example, 2 makes them end three times as fast. |
| `heal` | Float | `1` | The health that the entity gets back each time. Set 0 to disable healing. |
| `heal_interval` | Integer | `80` | The time in ticks between two heals. |
