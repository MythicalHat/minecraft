#!/bin/sh
# Rebuild the CurseForge import zip from this repo.
cd "$(dirname "$0")" && rm -f Monifactory-x-Freak-Craft.zip && \
zip -qr -X Monifactory-x-Freak-Craft.zip manifest.json modlist.html MERGE_NOTES.md LICENSE-Monifactory.md profileImage overrides && \
echo "Built Monifactory-x-Freak-Craft.zip"
