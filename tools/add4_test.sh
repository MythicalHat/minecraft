#!/bin/bash
# Server-console tests for the Aether / Blue Skies / Alex's Caves / Better Combat / Emotecraft additions.
S=/home/claude/stest; C="bash /home/claude/minecraft/tools/srvctl.sh cmd $S"
OUT=/home/claude/mem/add4-test.log
L0=$(wc -l < $S/console.log)
mark() { $C "say TESTMARK $*"; sleep 2; }

mark tags
$C "kubejs list_tag minecraft:item forge:raw_materials/uranium"; sleep 3
$C "kubejs list_tag minecraft:item forge:storage_blocks/neodymium"; sleep 3
$C "kubejs list_tag minecraft:item forge:nuggets/uranium"; sleep 3

mark bosses
$C "forceload add 2496 2496 2544 2544"; sleep 15
$C "fill 2496 120 2496 2544 120 2544 minecraft:bedrock"; sleep 3
i=0
BOSSES="aether:slider aether:valkyrie_queen aether:sun_spirit blue_skies:summoner blue_skies:alchemist blue_skies:starlit_crusher blue_skies:arachnarch alexscaves:luxtructosaurus alexscaves:magnetron alexscaves:tremorzilla"
for b in $BOSSES; do
  x=$((2500 + (i % 5) * 9)); z=$((2500 + (i / 5) * 12)); i=$((i+1))
  $C "summon $b $x 121 $z {PersistenceRequired:1b}"; sleep 1
done
sleep 45
mark boss_counts
for b in $BOSSES; do $C "execute if entity @e[type=$b] run say ALIVE $b"; sleep 1; done
sleep 3
$C "kill @e[x=2490,y=100,z=2490,dx=70,dy=80,dz=70,type=!minecraft:player]"; sleep 3

mark loot
$C "kill @e[type=item]"; sleep 2
for n in $(seq 1 300); do $C "loot spawn 2520 125 2520 loot minecraft:chests/desert_pyramid"; done
sleep 8
$C "execute store result score #gapple t if entity @e[type=item,nbt={Item:{id:\"minecraft:enchanted_golden_apple\"}}]"; sleep 1
$C "scoreboard players list #gapple"; sleep 2; $C "kill @e[type=item]"
$C "forceload remove 2496 2496 2544 2544"

mark dims
for d in aether:the_aether blue_skies:everbright blue_skies:everdawn; do
  $C "execute in $d run forceload add 0 0 32 32"; sleep 60
  $C "execute in $d run say DIM_OK $d"; sleep 2
  $C "execute in $d run forceload remove all"; sleep 2
done

mark biomes
for b in magnetic_caves primordial_caves toxic_caves abyssal_chasm forlorn_hollows candy_cavity; do
  $C "locate biome alexscaves:$b"; sleep 25
done
mark structures
$C "locate structure aether:bronze_dungeon"; sleep 10
$C "execute in aether:the_aether run locate structure aether:bronze_dungeon"; sleep 15
$C "locate structure blue_skies:gatekeeper_house"; sleep 20
mark done
sleep 3
tail -n +$((L0+1)) $S/console.log | grep -vE 'AlmostUnified|Can.t keep up' > "$OUT"
