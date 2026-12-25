"""Write the FreakFactory "Side Quests" chapter for FTB Quests (Monifactory's quest book).
Tasks use each mod's own advancements, so progress tracks exactly what the mods already record.
Rewards are XP levels only, so side content never hands out GregTech materials.

Usage: python3 make_side_quests.py <config/ftbquests/quests dir>
"""
import hashlib, sys
from pathlib import Path

QDIR = Path(sys.argv[1])
GROUP_ID = "5F2E1D0C4B3A2918"

def qid(*parts):
    return hashlib.sha1("|".join(("ffside",) + parts).encode()).hexdigest()[:16].upper()

def snbt_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

# (branch key, title, icon, row y, start description, [(advancement id, title, icon, xp, description)])
BRANCHES = [
    ("tf", "&2The Twilight Forest", "twilightforest:twilight_portal_miniature_structure", -6.0,
     ["A magical forest dimension with a chain of bosses. Each one lifts a curse that blocks the next area.",
      "",
      "&6Getting there:&r dig a 2x2 pool of water, ring it with flowers or saplings, and throw a &bdiamond&r in."],
     [("twilightforest:root", "Enter the Twilight Forest", "twilightforest:twilight_portal_miniature_structure", 5,
       "Build the portal and step through."),
      ("twilightforest:progress_naga", "The Naga", "twilightforest:naga_trophy", 10,
       "Find the Naga in its stone courtyard. Its scale clears the barrier around the Lich's tower."),
      ("twilightforest:progress_lich", "The Lich", "twilightforest:lich_trophy", 10,
       "Climb the Lich Tower. A scepter from the Lich clears the swamp's mosquitoes and the Dark Forest's blindness."),
      ("twilightforest:progress_labyrinth", "Minoshroom & Meef Stroganoff", "twilightforest:meef_stroganoff", 10,
       "Deep in the swamp labyrinth. The stroganoff lets you survive the Fire Swamp's heat."),
      ("twilightforest:progress_hydra", "The Hydra", "twilightforest:hydra_trophy", 15,
       "The three-headed fire beast in the Fire Swamp."),
      ("twilightforest:progress_knights", "Knight Phantoms", "twilightforest:knight_phantom_trophy", 15,
       "Settle the phantoms in the Dark Forest's knight tomb."),
      ("twilightforest:progress_ur_ghast", "The Ur-Ghast", "twilightforest:ur_ghast_trophy", 15,
       "Top of the Dark Tower, after the carminite devices obey you."),
      ("twilightforest:progress_yeti", "The Alpha Yeti", "twilightforest:alpha_yeti_trophy", 15,
       "In the snowy caves. Its fur protects you from the Glacier's cold."),
      ("twilightforest:progress_glacier", "The Snow Queen", "twilightforest:snow_queen_trophy", 20,
       "At the top of the Aurora Palace.")]),
    ("aether", "&bThe Aether", "aether:aether_portal_frame", -4.0,
     ["A sky dimension of floating islands with three dungeons: bronze, silver and gold.",
      "",
      "&6Getting there:&r build a nether-portal-shaped frame out of &eglowstone&r and pour a &bwater bucket&r inside."],
     [("aether:enter_aether", "Enter the Aether", "minecraft:glowstone", 5, "Build the glowstone portal and step through."),
      ("aether:craft_altar", "Aether Altar", "aether:altar", 5, "The Altar enchants and repairs Aether gear."),
      ("aether:bronze_dungeon", "The Slider", "aether:bronze_dungeon_key", 15, "Defeat the bronze dungeon's boss."),
      ("aether:silver_dungeon", "The Valkyrie Queen", "aether:silver_dungeon_key", 20, "Defeat the silver dungeon's boss."),
      ("aether:gold_dungeon", "The Sun Spirit", "aether:gold_dungeon_key", 25, "Defeat the gold dungeon's boss.")]),
    ("blueskies", "&9Blue Skies", "blue_skies:zeal_lighter", -2.0,
     ["Two whole dimensions, the &bEverbright&r and the &6Everdawn&r, each with its own gear and two bosses.",
      "",
      "&6Getting there:&r find &eThe Gatekeeper's house&r in the overworld. It has a portal built in.",
      "Buy a &eZeal Lighter&r from the Gatekeeper to light it, and grab the &eBlue Journal&r: it's the mod's guide."],
     [("blue_skies:everbright/enter", "Into the Everbright", "blue_skies:everbright_portal", 5, "Light the portal and enter the Everbright."),
      ("blue_skies:everbright/kill_summoner", "The Summoner", "blue_skies:ethereal_arc", 15, "Boss of the Everbright's blinding dungeon."),
      ("blue_skies:everbright/kill_starlit_crusher", "The Starlit Crusher", "blue_skies:nature_arc", 15, "Boss of the nature dungeon."),
      ("blue_skies:everdawn/enter", "Into the Everdawn", "blue_skies:everdawn_portal", 5, "Find an Everdawn portal and enter it."),
      ("blue_skies:everdawn/kill_alchemist", "The Alchemist", "blue_skies:dusk_arc", 20, "Boss of the Everdawn's blinding dungeon."),
      ("blue_skies:everdawn/kill_arachnarch", "The Arachnarch", "blue_skies:poison_arc", 20, "Boss of the poison dungeon.")]),
    ("alexscaves", "&dAlex's Caves", "alexscaves:cave_map", 0.0,
     ["Huge, rare cave biomes deep underground, each with its own creatures and gear: magnetic caves, dinosaurs,",
      "a toxic wasteland, an ocean trench, a haunted hollow and a candy cave.",
      "",
      "&6Getting there:&r find a &eCave Tablet&r in an underground cabin, translate it at a &eSpelunkery Table&r,",
      "then craft a &eCave Biome Map&r to point you to that biome."],
     [("alexscaves:alexscaves/cave_tablet", "Cave Tablet", "alexscaves:cave_tablet", 5, "Loot one from an underground cabin."),
      ("alexscaves:alexscaves/cave_map", "Cave Biome Map", "alexscaves:cave_map", 5, "Craft a map to a cave biome."),
      ("alexscaves:alexscaves/discover_magnetic_caves", "Magnetic Caves", "alexscaves:scarlet_neodymium_ingot", 10, "Enter the Magnetic Caves."),
      ("alexscaves:alexscaves/discover_primordial_caves", "Primordial Caves", "alexscaves:dinosaur_chop", 10, "Dinosaurs live here."),
      ("alexscaves:alexscaves/discover_toxic_caves", "Toxic Caves", "alexscaves:radrock", 10, "Bring protection: it's radioactive."),
      ("alexscaves:alexscaves/discover_abyssal_chasm", "Abyssal Chasm", "alexscaves:abyssmarine", 10, "A deep-sea trench under the ocean."),
      ("alexscaves:alexscaves/discover_forlorn_hollows", "Forlorn Hollows", "alexscaves:guanostone", 10, "Dark, and something is watching."),
      ("alexscaves:alexscaves/discover_candy_cavity", "Candy Cavity", "alexscaves:candy_cane", 10, "Everything here is made of sweets."),
      ("alexscaves:alexscaves/defeat_luxtructosaurus", "The Luxtructosaurus", "alexscaves:tectonic_shard", 25, "The primordial caves' giant boss.")]),
    ("cataclysm", "&cL_Ender's Cataclysm", "cataclysm:the_incinerator", 2.0,
     ["Late-game bosses in big dungeons. Bring your best gear and don't fight near your factory.",
      "",
      "&6Where they are:&r Burning Arena (Nether), Soul Forge, Ruined Citadel (End), Ancient Factory, Sunken City (ocean),",
      "Cursed Pyramid (desert), Acropolis and Frosted Prison."],
     [("cataclysm:kill_ignis", "Ignis", "cataclysm:bulwark_of_the_flame", 20, "Burning Arena, in the Nether."),
      ("cataclysm:kill_monstrosity", "Netherite Monstrosity", "cataclysm:infernal_forge", 20, "The Soul Forge."),
      ("cataclysm:kill_harbinger", "The Harbinger", "cataclysm:witherite_ingot", 20, "Wake it in the Ancient Factory."),
      ("cataclysm:kill_remnant", "Ancient Remnant", "cataclysm:remnant_skull", 20, "Dig up the suspicious sand in the Cursed Pyramid to wake it."),
      ("cataclysm:kill_leviathan", "The Leviathan", "cataclysm:tidal_claws", 25, "Sunken City, under the ocean."),
      ("cataclysm:kill_maledictus", "Maledictus", "cataclysm:cursed_tombstone", 25, "The Frosted Prison."),
      ("cataclysm:kill_scylla", "Scylla", "cataclysm:essence_of_the_storm", 25, "The storm empress, at the Acropolis."),
      ("cataclysm:kill_ender_guardian", "The Ender Guardian", "cataclysm:gauntlet_of_guard", 25, "Ruined Citadel, in the End.")]),
    ("voidscape", "&5Voidscape", "voidscape:voidic_crystal", 4.0,
     ["A creepy void dimension with its own gear tiers. Watch your sanity.",
      "",
      "&6Getting there:&r the Void can pull you in on its own. Later you can open a portal from",
      "&eVoidic Crystal Blocks&r and a &eCharred Bone&r."],
     [("voidscape:root", "Sucked into the Void", "voidscape:voidic_crystal", 5, "Get pulled into the Void."),
      ("voidscape:armor", "Voidic Protection", "voidscape:voidic_crystal_chest", 10, "Voidic armor protects you from the Void's effects."),
      ("voidscape:portal", "Dark Arts", "voidscape:voidic_crystal_block", 10, "Build your own portal to the Void."),
      ("voidscape:psychosis", "The Corrupted Pawn", "voidscape:tendril", 25, "Survive the psychosis and defeat the Corrupted Pawn.")]),
]

def quest(qid_, x, y, title, icon, desc, tasks, deps=(), xp=0, shape=None, size=None):
    lines = ["\t\t{"]
    if deps: lines.append("\t\t\tdependencies: [" + ", ".join(snbt_str(d) for d in deps) + "]")
    if desc:
        lines.append("\t\t\tdescription: [")
        for d in desc: lines.append("\t\t\t\t" + snbt_str(d))
        lines.append("\t\t\t]")
    lines.append(f"\t\t\ticon: {snbt_str(icon)}")
    lines.append(f"\t\t\tid: {snbt_str(qid_)}")
    if xp:
        lines.append("\t\t\trewards: [{")
        lines.append(f"\t\t\t\tid: {snbt_str(qid(qid_, 'xp'))}")
        lines.append('\t\t\t\ttype: "xp_levels"')
        lines.append(f"\t\t\t\txp_levels: {xp}")
        lines.append("\t\t\t}]")
    if shape: lines.append(f"\t\t\tshape: {snbt_str(shape)}")
    if size: lines.append(f"\t\t\tsize: {size}d")
    lines.append("\t\t\ttasks: [{")
    for k, v in tasks.items():
        lines.append(f"\t\t\t\t{k}: {v}")
    lines.append("\t\t\t}]")
    lines.append(f"\t\t\ttitle: {snbt_str(title)}")
    lines.append(f"\t\t\tx: {x}d")
    lines.append(f"\t\t\ty: {y}d")
    lines.append("\t\t}")
    return "\n".join(lines)

quests = []
START = qid("start")
quests.append(quest(START, -4.0, -1.0, "&dSide Quests: Start Here", "minecraft:compass", [
    "Taking a break from GregTech? Everything in this chapter is optional adventure content.",
    "None of it skips GregTech progression; rewards are XP only.",
    "",
    "Each row is one mod. The first quest in a row tells you how to get started.",
    "Pick whichever looks fun and go explore, alone or with friends.",
    "",
    "&7Rules in this pack: the Resistance effect is disabled for players, and enchanted golden apples are disabled.",
], {"id": snbt_str(qid(START, "t")), "type": '"checkmark"'}, shape="hexagon", size=1.5))
SK = qid("skills")
quests.append(quest(SK, -4.0, 2.0, "&eLevel Up: Skill Trees", "minecraft:experience_bottle", [
    "Killing mobs gives skill XP. Press &eY&r to open your skill trees and spend points.",
    "",
    "&cCombat&r: melee damage and attack speed.  &9Defense&r: hearts, armor, toughness.  &aMobility&r: speed, swimming, reach.",
    "",
    "The trees have no mining or crafting perks, so they never speed up GregTech.",
], {"id": snbt_str(qid(SK, "t")), "type": '"checkmark"'}, deps=[START], xp=5))

for key, title, icon, y, intro, steps in BRANCHES:
    head = qid(key, "head")
    quests.append(quest(head, -1.0, y, title, icon, intro, {"id": snbt_str(qid(head, "t")), "type": '"checkmark"'},
                        deps=[START], shape="rsquare"))
    prev = head
    for i, (adv, t, ic, xp, d) in enumerate(steps):
        q = qid(key, adv)
        quests.append(quest(q, 0.5 + i * 1.5, y, t, ic, [d],
                            {"advancement": snbt_str(adv), "criterion": '""', "id": snbt_str(qid(q, "t")), "type": '"advancement"'},
                            deps=[prev], xp=xp))
        prev = q

chapter = "\n".join([
    "{",
    "\tdefault_hide_dependency_lines: false",
    '\tdefault_quest_shape: ""',
    "\tdisable_toast: false",
    '\tfilename: "side_quests"',
    f"\tgroup: {snbt_str(GROUP_ID)}",
    '\ticon: "minecraft:compass"',
    f"\tid: {snbt_str(qid('chapter'))}",
    "\torder_index: 0",
    "\tquest_links: [ ]",
    "\tquests: [",
    "\n".join(quests),
    "\t]",
    '\ttitle: "&dSide Quests"',
    "}",
    ""])
(QDIR / "chapters" / "side_quests.snbt").write_text(chapter, encoding="utf-8")

groups = (QDIR / "chapter_groups.snbt").read_text(encoding="utf-8")
if GROUP_ID not in groups:
    groups = groups.replace('{ id: "0D5BFFD0A5E49312", title: "&9Guides \\\\& Help&9" }',
                            '{ id: "0D5BFFD0A5E49312", title: "&9Guides \\\\& Help&9" }\n\t\t{ id: "' + GROUP_ID + '", title: "&dSide Quests&d" }')
    (QDIR / "chapter_groups.snbt").write_text(groups, encoding="utf-8")
print(len(quests), "quests written")
