// Monifactory x Freak Craft: Twilight Forest tweaks for GregTech progression.
// The Ore Magnet would pull GregTech ores out of the ground (a mining shortcut), so it ignores every ore
// and its recipe is removed. The Uncrafting Table is disabled in config/twilightforest-common.toml.
ServerEvents.tags("block", event => {
    event.add("twilightforest:ore_magnet/ignored_ores", "#forge:ores")
})

ServerEvents.recipes(event => {
    event.remove({ output: "twilightforest:ore_magnet" })
})
