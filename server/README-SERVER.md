# Monifactory x Freak Craft: dedicated server

**Requirements:**
- **Java 17.** Get [Temurin 17](https://adoptium.net/temurin/releases/?version=17) if you don't have it.
- **At least 12 GB of RAM for the server.** View distance is 32 chunks (the vanilla maximum).
- **About 1.2 GB of disk space**, plus your world.

## Install
1. Unzip this folder where you want the server to live.
2. Run the installer:
   - **Windows:** double-click `install.bat`.
   - **Linux/macOS:** run `./install.sh`.

   It downloads Forge 1.20.1-47.4.28 and the 333 server mods from CurseForge's CDN, and checks every file against the exact version that was tested. If a download fails, just run it again. It only fetches what's missing.
3. Start the server once with `start.bat` (Windows) or `./start.sh` (Linux/macOS). It stops and creates `eula.txt`. Change it to `eula=true` to accept the [Minecraft EULA](https://aka.ms/MinecraftEULA).
4. Start it again. The first boot takes a few minutes while KubeJS and GregTech build recipes.

## Settings
- **Memory:** edit `user_jvm_args.txt`. The default is `-Xmx12G`. Add about 2G per extra player who explores far from the others. To lower RAM, reduce `view-distance` in `server.properties` (for example 16).
- **World type:** Lost Cities, which is Monifactory's default. It's set in `server.properties` (`level-type=lostcities\:lostcity`). Change it before the first start if you want a normal world.
- **Pack mode (Normal/Hard/Expert):** the default is Normal. To switch, change it before the first world is created, because changing it later affects existing progress:
  1. Stop the server.
  2. Copy everything inside `config-overrides/hardmode` (or `expert`) into `config`, replacing the existing files. This includes `packmode.json`, which is what Monifactory's scripts read.
  3. Start the server and check that the log says the expected mode.

  Players should pick the same mode with the **Pack Mode** button on their title screen, so quests and recipe views match.

## Players
Players install the **client** zip in CurseForge (Create Custom Profile → Import). The client has 25 extra client-only mods (shaders, HUD, zoom, title screen, etc.) that are intentionally not on the server.

## Updating
Replace `server-mods.tsv`, `config`, `kubejs`, `defaultconfigs` and `config-overrides` with the new versions, then run the installer again. It removes jars that are no longer listed.
