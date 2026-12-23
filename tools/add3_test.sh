#!/bin/bash
# Server-console tests for the Twilight Forest / Cataclysm / Voidscape / skills / blacklist additions.
# Output lines from the console are collected into /home/claude/mem/add3-test.log
S=/home/claude/stest; C="bash /home/claude/minecraft/tools/srvctl.sh cmd $S"
OUT=/home/claude/mem/add3-test.log
mark() { echo "### $*" >> "$OUT"; $C "say TESTMARK $*"; sleep 2; }
: > "$OUT"
L0=$(wc -l < $S/console.log)

# --- arena for bosses ---
$C "forceload add 2496 2496 2544 2544"; sleep 15
$C "fill 2496 120 2496 2544 120 2544 minecraft:bedrock"; sleep 3
mark bosses
i=0
for b in twilightforest:naga twilightforest:lich twilightforest:minoshroom twilightforest:hydra twilightforest:knight_phantom twilightforest:ur_ghast twilightforest:alpha_yeti twilightforest:snow_queen \
         cataclysm:netherite_monstrosity cataclysm:ender_guardian cataclysm:the_harbinger cataclysm:ancient_remnant cataclysm:the_leviathan cataclysm:scylla cataclysm:maledictus cataclysm:ignis \
         voidscape:corrupted_pawn; do
  x=$((2500 + (i % 5) * 9)); z=$((2500 + (i / 5) * 9)); i=$((i+1))
  $C "summon $b $x 121 $z {PersistenceRequired:1b}"; sleep 1
done
sleep 60
mark boss_counts
for b in twilightforest:naga twilightforest:lich twilightforest:minoshroom twilightforest:hydra twilightforest:knight_phantom twilightforest:ur_ghast twilightforest:alpha_yeti twilightforest:snow_queen \
         cataclysm:netherite_monstrosity cataclysm:ender_guardian cataclysm:the_harbinger cataclysm:ancient_remnant cataclysm:the_leviathan cataclysm:scylla cataclysm:maledictus cataclysm:ignis \
         voidscape:corrupted_pawn; do
  $C "execute if entity @e[type=$b] run say ALIVE $b"; sleep 1
done
sleep 5
$C "kill @e[x=2490,y=100,z=2490,dx=70,dy=80,dz=70,type=!minecraft:player]"; sleep 5

# --- loot tables: enchanted golden apples must never appear ---
mark loot
$C "kill @e[type=item]"; sleep 2
for t in minecraft:chests/desert_pyramid minecraft:chests/simple_dungeon minecraft:chests/ancient_city minecraft:chests/woodland_mansion minecraft:chests/ruined_portal; do
  for n in $(seq 1 60); do $C "loot spawn 2520 125 2520 loot $t"; done
  sleep 3
done
sleep 5
$C "execute store result score #g dummy if entity @e[type=item,nbt={Item:{id:\"minecraft:enchanted_golden_apple\"}}]"
$C "scoreboard objectives add t dummy"; sleep 1
$C "execute store result score #gapple t if entity @e[type=item,nbt={Item:{id:\"minecraft:enchanted_golden_apple\"}}]"
$C "execute store result score #apple t if entity @e[type=item,nbt={Item:{id:\"minecraft:golden_apple\"}}]"
$C "execute store result score #all t if entity @e[type=item]"
sleep 2
$C "scoreboard players list #gapple"; $C "scoreboard players list #apple"; $C "scoreboard players list #all"
sleep 3
$C "kill @e[type=item]"

# --- dimensions + structures ---
mark dims
$C "execute in twilightforest:twilight_forest run forceload add 0 0 32 32"; sleep 60
$C "execute in voidscape:void run forceload add 0 0 32 32"; sleep 60
mark locate
for s in naga_courtyard lich_tower hedge_maze labyrinth hydra_lair dark_tower yeti_cave aurora_palace troll_cave final_castle; do
  $C "execute in twilightforest:twilight_forest run locate structure twilightforest:$s"; sleep 8
done
for s in soul_black_smith sunken_city ancient_factory cursed_pyramid frosted_prison acropolis; do
  $C "execute in minecraft:overworld run locate structure cataclysm:$s"; sleep 8
done
for s in burning_arena; do $C "execute in minecraft:the_nether run locate structure cataclysm:$s"; sleep 8; done
for s in ruined_citadel; do $C "execute in minecraft:the_end run locate structure cataclysm:$s"; sleep 8; done
$C "execute in twilightforest:twilight_forest run forceload remove all"; $C "execute in voidscape:void run forceload remove all"
$C "forceload remove 2496 2496 2544 2544"
mark done
sleep 3
tail -n +$((L0+1)) $S/console.log | grep -vE 'AlmostUnified|Can.t keep up' >> "$OUT"
