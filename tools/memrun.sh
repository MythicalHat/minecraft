#!/bin/bash
# Memory scenario on a client already in the test base. Writes "live heap after full GC" checkpoints.
#   memrun.sh <label>
L="$1"; S=/home/claude/stest; C="bash /home/claude/minecraft/tools/srvctl.sh cmd $S"
JCMD=$(ls -d /opt/temurin/jdk-17*/)bin/jcmd
OUT=/home/claude/mem/$L-checkpoints.txt
live() {  # full GC then used heap
  PID=$(pgrep -f 'launchTarget forgeclient' | head -1)
  $JCMD $PID GC.run >/dev/null 2>&1; sleep 5
  U=$($JCMD $PID GC.heap_info | grep -m1 -oE 'used [0-9]+K' | grep -oE '[0-9]+')
  echo "$1 live_heap_after_gc_mb=$((U/1024))" | tee -a $OUT
}
: > $OUT
echo base > /tmp/memphase; live base
echo explore > /tmp/memphase
for p in "6000 120 6000" "-6000 120 6000" "-6000 120 -6000" "6000 120 -6000" "12000 120 0" "0 120 12000"; do
  $C "tp PanicPack $p"; sleep 100
done
live after_explore
$C "tp PanicPack 2060 151 2015 90 15"; echo back_base > /tmp/memphase; sleep 120
live back_at_base
echo done > /tmp/memphase
