/**
 * Monifactory x Freak Craft merge fix.
 *
 * OtakoMod's Tomie spawns TWO new Tomies every time one dies (TomieinfinitedeathProcedure),
 * with no limit. Mob farms, turrets, lava, the void or a big fight make the count grow
 * exponentially and freeze the server (found while stress-testing: one /kill removed 1437 Tomies).
 *
 * This keeps her "she always comes back" gimmick for normal fights, but refuses new Tomies
 * once there are already TOMIE_CAP_MAX of them within TOMIE_CAP_RADIUS blocks.
 */
const TOMIE_CAP_MAX = 6
const TOMIE_CAP_RADIUS = 48
const TomieCapAABB = Java.loadClass("net.minecraft.world.phys.AABB")

EntityEvents.spawned("otakomod_anime_characters:tomie", event => {
    const e = event.entity
    const r = TOMIE_CAP_RADIUS
    const box = new TomieCapAABB(e.x - r, e.y - r, e.z - r, e.x + r, e.y + r, e.z + r)
    const near = e.level.getEntitiesOfClass(e.getClass(), box).size()
    if (near >= TOMIE_CAP_MAX) event.cancel()
})
