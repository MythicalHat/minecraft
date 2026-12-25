// FreakFactory: keep Alex's Caves materials separate from GregTech.
// Alex's Caves tags its uranium and neodymium magnets with the same forge tags GregTech uses.
// Almost Unified merges uranium, and GregTech recipes accept anything with these tags, so without this
// fix Toxic Caves uranium would turn into GregTech uranium and magnet blocks could be ground into
// GregTech neodymium, both far ahead of their GregTech tier. These stay Alex's Caves-only items.
// (Alex's Caves sulfur dust still merges with GregTech sulfur; that's cheap and early anyway.)
const AC_TAG_REMOVALS = {
    "forge:ores/uranium": ["alexscaves:radrock_uranium_ore"],
    "forge:raw_materials/uranium": ["alexscaves:uranium"],
    "forge:nuggets/uranium": ["alexscaves:uranium_shard"],
    "forge:storage_blocks/uranium": ["alexscaves:block_of_uranium"],
    "forge:storage_blocks/neodymium": ["alexscaves:block_of_scarlet_neodymium", "alexscaves:block_of_azure_neodymium"],
}
ServerEvents.tags("item", event => {
    for (const [tag, ids] of Object.entries(AC_TAG_REMOVALS)) ids.forEach(id => event.remove(tag, id))
})
ServerEvents.tags("block", event => {
    for (const [tag, ids] of Object.entries(AC_TAG_REMOVALS)) ids.forEach(id => event.remove(tag, id))
})
