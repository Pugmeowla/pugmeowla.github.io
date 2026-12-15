---
sidebar_position: 2
sidebar_label: Crafting
---

import {Recipe, Step, Down, Flow} from '@site/src/components/Recipe';

# Crafting the Gauntlet

You make the Infinity Gauntlet in the old Lucraft Core way. Find a cast, then craft the gauntlet with plates of gold-titanium alloy.

## The Infinity Gauntlet Cast

![Infinity Gauntlet Cast](/img/items/infinity_gauntlet_cast.png)

You cannot craft the cast. Find it in the chest of a village weaponsmith.

## The Hammer

The Hammer crushes ingots into dust and makes ingots into plates. It stays in the crafting grid each time you use it.

<Flow>
  <Recipe
    grid={[
      [null, 'iron_ingot', 'iron_ingot'],
      ['stick', 'stick', 'iron_ingot'],
      [null, 'iron_ingot', 'iron_ingot'],
    ]}
    result="hammer"
  />
</Flow>

## From ingots to the Gauntlet

<Flow>
  <Step>
    <Recipe grid={[['hammer', 'gold_ingot']]} result="gold_dust" />
    <Recipe grid={[['hammer', 'titanium_ingot']]} result="titanium_dust" />
  </Step>
  <Down />
  <Recipe grid={[['gold_dust', 'titanium_dust', 'titanium_dust']]} result="gold_titanium_alloy_dust" count={3} />
  <Down />
  <Recipe type="smelting" input="gold_titanium_alloy_dust" result="gold_titanium_alloy_ingot" />
  <Down />
  <Recipe grid={[['hammer', 'gold_titanium_alloy_ingot', 'gold_titanium_alloy_ingot']]} result="gold_titanium_alloy_plate" />
  <Down />
  <Recipe type="anvil" input={['infinity_gauntlet_cast', 'gold_titanium_alloy_plate', 1, 6]} result="infinity_gauntlet" cost={20} />
</Flow>

Titanium comes from Palladium. You can also smelt gold dust and titanium dust back into ingots.

If ![JEI](/img/compat/jei.png) [JEI](https://modrinth.com/mod/jei) is installed, it shows the anvil recipe and where to find the cast.
