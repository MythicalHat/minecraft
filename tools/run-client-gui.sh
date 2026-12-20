#!/bin/bash
# Launch the merged client with real rendering (Mesa llvmpipe) on virtual display :99. Extra args go to `launch`.
unset _JAVA_OPTIONS
export DISPLAY=:99
cd /opt/hmc || exit 1
sleep 100000 | /opt/temurin25/jdk-25.0.5.1+2/bin/java -jar hmc.jar launch --target version-file 1.20.1-forge-47.4.28 \
  --no-backup -res 1280x720 --jvm "-Xms2G -Xmx5G -XX:+UseG1GC" "$@"
