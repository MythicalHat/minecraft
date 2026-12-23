// Monifactory x Freak Craft: enchanted golden apples are disabled.
// Removed from every loot table (chests, mobs, bosses, structures) and from all recipes,
// and they can't be eaten if one turns up anyway (old saves, trades, mods that hard-code loot).
// Regular golden apples are unaffected.
LootJS.modifiers(event => {
    event.addLootTableModifier(/.*/).removeLoot("minecraft:enchanted_golden_apple")
})

ServerEvents.recipes(event => {
    event.remove({ output: "minecraft:enchanted_golden_apple" })
})

ItemEvents.rightClicked("minecraft:enchanted_golden_apple", event => {
    event.player.setStatusMessage(Text.red("Enchanted golden apples are disabled in this pack."))
    event.cancel()
})
