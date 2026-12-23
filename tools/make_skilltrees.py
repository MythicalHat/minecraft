"""Generate the Pufferfish's Skills trees for Monifactory x Freak Craft.

Three categories, all stat-only (vanilla/Forge attributes, no Pufferfish's Attributes needed):
  combat   - melee damage, attack speed
  defense  - max health, armor, armor toughness, knockback resistance
  mobility - movement speed, swim speed, block reach
No mining, fortune, drop or crafting perks, so GregTech ore output and progression are untouched.
Experience comes from killing mobs (same formula as the official Default Skill Trees, with farm limits).

Usage: python3 make_skilltrees.py <kubejs/data dir>
"""
import json, sys
from pathlib import Path

NS = "monifreak"
root = Path(sys.argv[1]) / NS / "puffish_skills"

def attr(attribute, value, op):
    return {"type": "puffish_skills:attribute", "data": {"attribute": attribute, "value": value, "operation": op}}

def icon_item(item):
    return {"type": "item", "data": {"item": item}}

def icon_effect(effect):
    return {"type": "effect", "data": {"effect": effect}}

# Each tree: (definitions, layout). Layout is a list of branches leaving the root; each branch is a list of
# definition ids placed outward from the centre. Root definition is unlocked first.
TREES = {
    "combat": {
        "title": "Combat",
        "icon": icon_item("diamond_sword"),
        "background": "textures/gui/advancements/backgrounds/adventure.png",
        "defs": {
            "root":   ("+4% Melee Damage", icon_effect("strength"), "challenge", [attr("generic.attack_damage", 0.04, "multiply_total")]),
            "dmg":    ("+4% Melee Damage", icon_effect("strength"), "task", [attr("generic.attack_damage", 0.04, "multiply_total")]),
            "speed":  ("+4% Attack Speed", icon_effect("haste"), "task", [attr("generic.attack_speed", 0.04, "multiply_total")]),
            "big":    ("+8% Melee Damage", icon_item("netherite_sword"), "goal", [attr("generic.attack_damage", 0.08, "multiply_total")]),
        },
        "branches": [["dmg", "dmg", "dmg", "big"], ["speed", "speed", "speed"], ["dmg", "speed", "dmg", "big"]],
    },
    "defense": {
        "title": "Defense",
        "icon": icon_item("iron_chestplate"),
        "background": "textures/gui/advancements/backgrounds/stone.png",
        "defs": {
            "root":   ("+1 Heart", icon_effect("health_boost"), "challenge", [attr("generic.max_health", 2, "addition")]),
            "heart":  ("+1 Heart", icon_effect("health_boost"), "task", [attr("generic.max_health", 2, "addition")]),
            "armor":  ("+1 Armor", icon_item("iron_chestplate"), "task", [attr("generic.armor", 1, "addition")]),
            "tough":  ("+1 Armor Toughness", icon_item("diamond_chestplate"), "task", [attr("generic.armor_toughness", 1, "addition")]),
            "kb":     ("+5% Knockback Resistance", icon_item("shield"), "task", [attr("generic.knockback_resistance", 0.05, "addition")]),
            "big":    ("+2 Hearts", icon_item("golden_apple"), "goal", [attr("generic.max_health", 4, "addition")]),
        },
        "branches": [["heart", "heart", "heart", "big"], ["armor", "armor", "tough", "tough"], ["kb", "kb", "armor", "tough"]],
    },
    "mobility": {
        "title": "Mobility",
        "icon": icon_item("leather_boots"),
        "background": "textures/gui/advancements/backgrounds/husbandry.png",
        "defs": {
            "root":   ("+3% Movement Speed", icon_effect("speed"), "challenge", [attr("generic.movement_speed", 0.03, "multiply_total")]),
            "move":   ("+3% Movement Speed", icon_effect("speed"), "task", [attr("generic.movement_speed", 0.03, "multiply_total")]),
            "swim":   ("+10% Swim Speed", icon_effect("dolphins_grace"), "task", [attr("forge:swim_speed", 0.10, "multiply_total")]),
            "reach":  ("+0.5 Block Reach", icon_item("scaffolding"), "task", [attr("forge:block_reach", 0.5, "addition")]),
        },
        "branches": [["move", "move", "move", "move"], ["swim", "swim", "swim"], ["reach", "reach"]],
    },
}

EXPERIENCE = {
    "experience_per_level": {"type": "expression", "data": {"expression": "min(level ^ 1.5 + 20, 300)"}},
    "sources": [{
        "type": "puffish_skills:kill_entity",
        "data": {
            "variables": {
                "dropped_xp": {"operations": [{"type": "get_dropped_experience"}]},
                "max_health": {"operations": [{"type": "get_killed_living_entity"}, {"type": "get_max_health"}]},
            },
            "experience": "dropped_xp + max_health / 20",
            "anti_farming": {"limit_per_chunk": 15, "reset_after_seconds": 300},
        },
    }],
}

import math
config = {"version": 3, "categories": list(TREES)}
root.mkdir(parents=True, exist_ok=True)
(root / "config.json").write_text(json.dumps(config, indent=2))
total = 0
for cat, t in TREES.items():
    d = root / "categories" / cat
    d.mkdir(parents=True, exist_ok=True)
    (d / "category.json").write_text(json.dumps({
        "unlocked_by_default": True, "title": t["title"], "icon": t["icon"], "background": t["background"]}, indent=2))
    defs = {}
    for k, (title, icon, frame, rewards) in t["defs"].items():
        defs[k] = {"title": title, "icon": icon, "frame": {"type": "advancement", "data": {"frame": frame}}, "rewards": rewards}
    (d / "definitions.json").write_text(json.dumps(defs, indent=2))
    skills = {"root": {"x": 0, "y": 0, "definition": "root", "root": True}}
    conns = []
    n = len(t["branches"])
    for b, branch in enumerate(t["branches"]):
        ang = 2 * math.pi * b / n - math.pi / 2
        prev = "root"
        for i, dk in enumerate(branch, start=1):
            sid = f"b{b}_{i}"
            skills[sid] = {"x": round(math.cos(ang) * 40 * i), "y": round(math.sin(ang) * 40 * i), "definition": dk}
            conns.append([prev, sid])
            prev = sid
    (d / "skills.json").write_text(json.dumps(skills, indent=2))
    (d / "connections.json").write_text(json.dumps({"normal": {"bidirectional": conns}}, indent=2))
    (d / "experience.json").write_text(json.dumps(EXPERIENCE, indent=2))
    total += len(skills)
    print(cat, len(skills), "skills")
print("total", total)
