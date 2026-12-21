#!/bin/bash
# Control a test server through a FIFO on stdin.
#   srvctl.sh start <dir>      start server, wait for Done
#   srvctl.sh cmd <dir> "<command>"   send a console command
#   srvctl.sh stop <dir>
D="$2"
case "$1" in
  start)
    cd "$D" || exit 1
    [ -p console.in ] || mkfifo console.in
    unset _JAVA_OPTIONS; export PATH=$(ls -d /opt/temurin/jdk-17*/)bin:$PATH
    (sleep 1999999 > console.in &)            # keeps the fifo open for writing
    nohup java @user_jvm_args.txt @libraries/net/minecraftforge/forge/1.20.1-47.4.28/unix_args.txt nogui < console.in > console.log 2>&1 &
    for i in $(seq 1 90); do
      grep -qE 'Done \([0-9.]+s\)!' console.log && { echo "server up after $((i*5))s"; exit 0; }
      ls crash-reports/*.txt >/dev/null 2>&1 && { echo CRASHED; exit 1; }
      sleep 5
    done; echo "timeout"; exit 1 ;;
  cmd)
    timeout 10 sh -c 'echo "$1" > "$2"' _ "$3" "$D/console.in" ;;
  stop)
    pgrep -f 'unix_args.txt' >/dev/null || { echo "not running"; pkill -f 'sleep 1999999'; exit 0; }
    timeout 10 sh -c "echo stop > '$D/console.in'"
    for i in $(seq 1 60); do pgrep -f 'unix_args.txt' >/dev/null || { echo stopped; pkill -f 'sleep 1999999'; exit 0; }; sleep 2; done
    pkill -f unix_args.txt; pkill -f 'sleep 1999999'; echo killed ;;
esac
