#!/usr/bin/env bash
# Start the server. Memory settings are in user_jvm_args.txt.
cd "$(dirname "$0")"
[ -f libraries/net/minecraftforge/forge/1.20.1-47.4.28/unix_args.txt ] || { echo "Run ./install.sh first"; exit 1; }
exec java @user_jvm_args.txt @libraries/net/minecraftforge/forge/1.20.1-47.4.28/unix_args.txt nogui "$@"
