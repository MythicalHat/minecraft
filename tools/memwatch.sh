#!/bin/bash
# Sample the Minecraft client's memory every N seconds into a CSV.
#   memwatch.sh <out.csv> [interval]
# Columns: time, heap_used_MB, heap_committed_MB, process_RSS_MB, phase (from /tmp/memphase)
OUT="$1"; INT="${2:-10}"
JCMD=$(ls -d /opt/temurin/jdk-17*/)bin/jcmd
echo "time,heap_used_mb,heap_committed_mb,rss_mb,phase" > "$OUT"
while true; do
  PID=$(pgrep -f 'launchTarget forgeclient' | head -1)
  if [ -n "$PID" ]; then
    H=$($JCMD "$PID" GC.heap_info 2>/dev/null | grep -m1 -oE 'total [0-9]+K, used [0-9]+K')
    T=$(echo "$H" | grep -oE 'total [0-9]+' | grep -oE '[0-9]+'); U=$(echo "$H" | grep -oE 'used [0-9]+' | grep -oE '[0-9]+')
    R=$(awk '/VmRSS/{print $2}' /proc/$PID/status 2>/dev/null)
    [ -n "$U" ] && echo "$(date +%T),$((U/1024)),$((T/1024)),$((R/1024)),$(cat /tmp/memphase 2>/dev/null)" >> "$OUT"
  fi
  sleep "$INT"
done
