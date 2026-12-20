#!/usr/bin/env bash
# Monifactory x Freak Craft - server installer (Linux / macOS)
# Downloads Forge 1.20.1-47.4.28 and every server mod from CurseForge's CDN,
# checking each file against the exact version that was tested.
set -euo pipefail
cd "$(dirname "$0")"
FORGE=1.20.1-47.4.28

command -v java >/dev/null || { echo "Java 17 is required (https://adoptium.net/temurin/releases/?version=17)"; exit 1; }
if command -v curl >/dev/null; then dl() { curl -fsSL --retry 3 -o "$2" "$1"; }
elif command -v wget >/dev/null; then dl() { wget -q -O "$2" "$1"; }
else echo "Need curl or wget"; exit 1; fi
if command -v sha1sum >/dev/null; then sha() { sha1sum "$1" | cut -d' ' -f1; }
else sha() { shasum -a 1 "$1" | cut -d' ' -f1; }; fi

if [ ! -f "libraries/net/minecraftforge/forge/$FORGE/unix_args.txt" ]; then
  echo "Installing Forge $FORGE..."
  dl "https://maven.minecraftforge.net/net/minecraftforge/forge/$FORGE/forge-$FORGE-installer.jar" forge-installer.jar
  java -jar forge-installer.jar --installServer . > forge-install.log 2>&1 || { echo "Forge install failed, see forge-install.log"; exit 1; }
  rm -f forge-installer.jar forge-installer.jar.log
fi

mkdir -p mods
total=$(wc -l < server-mods.tsv); n=0; fail=0
while IFS=$'\t' read -r url hash name; do
  n=$((n+1)); f="mods/$name"
  if [ -f "$f" ] && [ "$(sha "$f")" = "$hash" ]; then continue; fi
  printf '[%d/%d] %s\n' "$n" "$total" "$name"
  ok=0
  for try in 1 2 3; do
    if dl "$url" "$f.part" && [ "$(sha "$f.part")" = "$hash" ]; then mv "$f.part" "$f"; ok=1; break; fi
    rm -f "$f.part"; sleep 2
  done
  [ "$ok" = 1 ] || { echo "  FAILED: $name"; fail=$((fail+1)); }
done < server-mods.tsv

# remove jars that are not part of this pack (e.g. after an update)
for f in mods/*.jar; do cut -f3 server-mods.tsv | grep -qxF "$(basename "$f")" || { echo "Removing unlisted $(basename "$f")"; rm -f "$f"; }; done

if [ "$fail" -gt 0 ]; then echo "$fail mod(s) failed to download. Run install.sh again."; exit 1; fi
chmod +x start.sh 2>/dev/null || true
echo "Done. Accept the Minecraft EULA by setting eula=true in eula.txt (created on first start), then run ./start.sh"
