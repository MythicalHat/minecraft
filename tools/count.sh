#!/bin/bash
# count.sh <server_dir> <entity selector type> : prints number of matching entities (loaded)
D=$1; T=$2
N=$(wc -l < "$D/console.log")
echo "scoreboard objectives add cnt dummy" > "$D/console.in"
echo "execute store result score #n cnt if entity @e[type=$T]" > "$D/console.in"
echo "scoreboard players get #n cnt" > "$D/console.in"
sleep 3
tail -n +$N "$D/console.log" | grep -oE '#n has [0-9]+' | tail -1 | grep -oE '[0-9]+$'
