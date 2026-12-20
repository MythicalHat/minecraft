#!/bin/sh
# Rebuild the client (CurseForge import) and server zips from this repo.
cd "$(dirname "$0")" && V=0.14.1-fc1.0.1 && rm -f *.zip && \
(cd client && zip -qr -X ../Monifactory-x-Freak-Craft-$V-client.zip manifest.json modlist.html MERGE_NOTES.md LICENSE-Monifactory.md profileImage overrides) && \
(cd server && zip -qr -X ../Monifactory-x-Freak-Craft-$V-server.zip .) && ls -la *.zip
