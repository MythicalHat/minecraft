// Monifactory x Freak Craft: players can't get the Resistance effect from any source
// (potions, beacons, armor/item effects, boss loot, enchanted golden apples).
// Mobs and bosses keep theirs. To allow Resistance again, delete this file and
// server_scripts/merge_fixes/no_resistance_backstop.js.
const NoResistanceResult = Java.loadClass("net.minecraftforge.eventbus.api.Event$Result")
const NoResistanceEffects = Java.loadClass("net.minecraft.world.effect.MobEffects")

ForgeEvents.onEvent("net.minecraftforge.event.entity.living.MobEffectEvent$Applicable", event => {
    const inst = event.getEffectInstance()
    if (inst == null || inst.getEffect() != NoResistanceEffects.DAMAGE_RESISTANCE) return
    if (event.getEntity().isPlayer()) event.setResult(NoResistanceResult.DENY)
})
