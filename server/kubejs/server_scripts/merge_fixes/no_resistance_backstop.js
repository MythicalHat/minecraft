// Backstop for no_resistance.js: once a second, strip Resistance from any player who still has it
// (for example from a save made before this rule existed).
PlayerEvents.tick(event => {
    const p = event.player
    if (p.age % 20 != 0) return
    if (p.hasEffect("minecraft:resistance")) p.removeEffect("minecraft:resistance")
})
