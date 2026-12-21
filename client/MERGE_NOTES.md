# Monifactory x Freak Craft: merge notes

**Sources**
- **Monifactory Beta 0.14.1:** CurseForge file 10180387.
- **Freak Craft! 1.0.1:** CurseForge file 9384340.

**Base:** Minecraft 1.20.1, Forge 47.4.28. Both packs already used this Forge version.

**Result:** 401 mods. 220 come from Monifactory and 181 are only in Freak Craft. 38 mods were in both packs; each appears once.

Install it in CurseForge with **Create Custom Profile → Import** and pick `Monifactory-x-Freak-Craft-0.14.1-fc1.0.1.zip`. Give the game **10–12 GB of RAM**.

## What comes from where

| Area | Source |
|---|---|
| KubeJS scripts and assets, FTB Quests (chapters, theme), GregTech/MoniLabs/AE2/Thermal/EnderIO configs, `config-overrides` (Normal/Hard/Expert), `.mode`, `packmode.json`, `defaultconfigs` (Lost Cities, FTB, etc.) | **Monifactory**, unchanged (verified identical). One script was added in its own folder, `kubejs/server_scripts/merge_fixes/` (see Tomie below) |
| Title screen (FancyMenu layout, slideshow, music, button textures, UI themes, FancyMenu options) | **Freak Craft** |
| Loading screen | **Freak Craft**: Forge early window at 1024×768 plus Freak's resource packs. Monifactory's Drippy loading overlay was removed |
| Resource packs, the enabled resource-pack order, graphics settings, keybinds (`options.txt`) | **Freak Craft** |
| Shaders (Solas active, plus Complementary, Photon, Sildur's, Bliss settings) and `oculus.properties` | **Freak Craft** |
| HUD and client configs: Hud Texts, Jade hide-lists, Embeddium options, Iron Furnaces animations, FTB Library/Ultimine client, Forge client, CIT, ETF/EMF | **Freak Craft** |
| Configs for Freak Craft's content mods | **Freak Craft** |
| Touhou Little Maid custom model packs (`tlm_custom_pack`) | **Freak Craft** |

### Config conflicts and how each was resolved
Both packs shipped these files. Gameplay and compatibility settings come from Monifactory; visual and client settings come from Freak Craft.

- `fml.toml`: Freak Craft's loading-window size, but with `versionCheck = false` as in Monifactory.
- `embeddium-options.json`, `ironfurnaces-client.toml`: **Freak Craft** (visual only).
- `immediatelyfast.json`: **Monifactory**. Monifactory turns HUD batching off for compatibility.
- `modernfix-mixins.properties`: **Monifactory** (compatibility overrides).
- `quark-common.toml`: **Monifactory**. Freak Craft enables experimental/oddities modules and piston-moves-tile-entities, which can dupe GT blocks.
- `sophisticatedcore-common.toml`: **Monifactory**. Freak Craft's version enables the Infinity and Omega stack upgrades, which would skip storage progression.
- `jade/jade.json`, `jade/plugins.json`: **Monifactory** (keeps the MoniLabs/GT Jade info). Freak Craft's `hide-blocks.json`/`hide-entities.json` were added.
- `ftbquests/`, `defaultconfigs/ftbessentials-server.snbt`, `defaultconfigs/ftbquests`: **Monifactory**. Freak Craft's quest chapters are not included.
- **Freak Craft configs not copied** (gameplay configs for mods Monifactory controls, or configs for mods that were left out): `buildinggadgets2-common`, `sophisticatedbackpacks-common`, `ironfurnaces.toml`, `zeta-common`, `curios-common`, `modernfix-common`, `ferritecore-mixin`, plus all configs for JEI, JER, JEED, Xaero, Tombstone, Inventory Sorter, Pedestals, Caged Mobs, Enhanced Mob Spawners and Large Ore Deposits.
- **Personal data from Freak Craft not copied:** `local/ftbquests/saved`, `fancymenu_data/last_world.fmdata`, `fancymenu_data/buddy_save.json`, `local/kubejs`. Freak Craft's KubeJS folder held only example stubs, so it was skipped.

### FancyMenu: how the two setups were combined
Monifactory uses FancyMenu for more than its title screen. It also runs the **Pack Mode Switcher** (Normal/Hard/Expert), the restart prompts and the credits screen. These need MoniLabs' custom FancyMenu actions.

- **Removed:** `moni-main.txt` (the Monifactory title screen) and `moni-startup.txt` (the Drippy loading overlay).
- **Added:** Freak Craft's `title_freakscreen_layout.txt` and its assets, converted to FancyMenu 3.8.1's layout format. The slideshow background, buttons, images and music are kept. The falling-leaves overlay was dropped, because overlays only exist in FancyMenu 3.9.
- **Kept from Monifactory:** `custom_gui_screens.txt`, `pack_mode_switcher_layout.txt`, `restart-game_layout_*.txt`, `pack_credit_screen_layout.txt`, `moni-other.txt`, `moni-main-bases.txt`, plus their assets and locals.
- **New:** a **"Pack Mode"** button in the bottom-left of Freak Craft's title screen. It opens Monifactory's Pack Mode Switcher, which the old title screen used to provide.
- The pack-mode, restart and credits screens still look like Monifactory. They're functional screens, not the main menu.

## Mod versions where both packs had the same mod
The rule was to keep the newer file (CurseForge file IDs only increase, so a higher ID means a newer upload).

| Mod | Monifactory file | Freak Craft file | Used |
|---|---|---|---|
| Collective | 9280926 | 9374378 | Freak Craft's (newer) |
| FancyMenu | 7256735 (3.8.1) | 9002946 (3.9.14) | **Monifactory's (older)**. 3.9.14 requires WATERMeDIA 3.x, but Monifactory's WaterFrames needs WATERMeDIA 2.1.37, so the game refused to start. 3.8.1 is also the version MoniLabs' pack-mode switcher was built for |
| Sophisticated Backpacks | 7591542 | 9373688 | **Monifactory's (older)**. Exception, see below |
| Sophisticated Core | 7591502 | 9373650 | **Monifactory's (older)**. Exception, see below |
| 34 others | same file | same file | n/a |

Sophisticated Backpacks and Core stay on Monifactory's files because Sophisticated Storage (only in Monifactory) is built against that Core version. Upgrading Core without Storage is a known cause of crashes.

## Mods left out

### From Freak Craft
| Mod | Why |
|---|---|
| Just Enough Items (JEI) | Monifactory uses EMI + TMRV, which already provides the JEI API. A real JEI jar duplicates the `jei` mod and conflicts. |
| Just Enough Resources (JER) | JEI addon. It also shows vanilla-style ore distribution, which is wrong for GregTech ore veins. |
| Just Enough Effect Descriptions (JEED) | JEI addon that hasn't been tested through TMRV. Re-add it if you want it. |
| Large Ore Deposits | Adds its own ore generation outside GregTech's vein system, which bypasses Monifactory's ore progression. |
| ForgeEndertech | Library needed only by Large Ore Deposits. |
| Pedestals | Cheap quarry, crafting, smelting and mob-farm upgrades that skip GregTech machine tiers. |
| MowLib | Library needed only by Pedestals. |
| Caged Mobs | Passive mob-drop generator that bypasses Hostile Neural Networks. |
| Enhanced Mob Spawners | Spawners you can pick up and upgrade, which bypasses Hostile Neural Networks. |
| Xaero's Minimap / World Map | Duplicates JourneyMap + FTB Chunks. Monifactory's JourneyMap integration shows GT ore veins. |
| Corail Tombstone | Conflicts with Monifactory's Corpse mod: two grave systems fight over death drops. |
| Inventory Sorter | Duplicates Inventory Tweaks Refoxed. Both sort on middle-click. |
| Mutant Iceologer | Every player who joins a server gets kicked: the mod sends empty player data at login (`Cannot invoke CompoundTag... because "nbt" is null`). Found in the real client/server join test. |
| New Cars [Immersive Vehicles] | An add-on for Immersive Vehicles, which neither pack includes, so it never did anything. Its CurseForge download also returns 404, which stops Prism from importing the pack. |

### From Monifactory (so the look comes from Freak Craft)
| Mod | Why |
|---|---|
| Drippy Loading Screen | Only drew Monifactory's branded loading screen. Freak Craft uses the plain Forge loading screen with its resource packs. |
| Dark Mode Everywhere | Recolors every GUI dark, which overrides Freak Craft's GUI theme and resource packs. |

## Changed for compatibility
- **Carry On:** added Monifactory's tech mods to the block blacklist so they can't be picked up. Moving GT multiblocks, AE2 networks and storage blocks with Carry On can duplicate or break them. Blacklisted: `gtceu`, `monilabs`, `ae2`, `expatternprovider`, `megacells`, `advanced_ae`, `enderio`, `thermal`, `functionalstorage`, `sophisticatedstorage`, `laserio`, `pipez`, `packagedauto`/`packagedex*`, `extendedcrafting`, `ad_astra`, `hostilenetworks`, Project Red, CB Multipart, `lootr`, `framedblocks`, `waystones` and others.
- **Keybinds:** unbound Just Zoom's "open options" key, which was on **B** and clashed with opening a Sophisticated Backpack.

## Gameplay stress test (Dec 20, 2026)
These tests ran on the dedicated server, with Forge 47.4.28 and a Lost Cities world.
- **Every modded creature (1,268 types):** each was summoned in batches of 60 near spawn and left to run.
  - With the Tomie fix below, every batch stayed at **20 TPS** with no errors.
- **Tomie (OtakoMod), fixed:** every time a Tomie dies, the mod spawns **two** new ones, with no limit. Mob farms, GregTech turrets, lava or a big fight make that grow exponentially. During testing, one `/kill` removed 1,437 Tomies and the server fell to 5 TPS.
  - She spawns naturally in dark forests and badlands, so players will meet her.
  - `kubejs/server_scripts/merge_fixes/tomie_cap.js` refuses new Tomies once 6 are within 48 blocks. Her "she always comes back" gimmick still works in normal fights.
  - Verified: 8 rounds of killing stayed at 6 or fewer, where 256 would have spawned otherwise. Tomies over the cap that were already saved in a world are removed when their chunk loads.
  - To change the limit, edit `TOMIE_CAP_MAX` in that file.
- **Known, not fixed: `witheria:vertical_laser_shooter`.** Summoning this entity by hand with `/summon` gives it infinite speed and crashes the server.
  - Nothing in Witheria spawns it during play (no boss attack, item or spawn egg), so only an admin running that exact command can trigger it.
  - Don't `/summon` it.
- **`/reload`:** all 159 KubeJS server scripts reload with 0 errors. About 74,000 recipes rebuild in roughly 30 seconds.
- **World generation:** fresh chunks generated with no errors: 169 in the Overworld, 81 in the Nether and 81 in the End.
- **Freak Craft structures in the Lost Cities world:** `/locate` finds 76 of 88. The other 12 are End-only (two Explorify structures) or rare/biome-specific (vampire castle, Melkor's Keep, the Touhou maid buildings, Human Companions houses, Just Monika).
- **Machines:** GregTech, AE2, Thermal, Sophisticated Storage and MoniLabs machines placed fine (still 20 TPS) and were still there after a save, stop and restart.
- **Client:** loaded all 368 mod IDs plus every KubeJS startup and client script with 0 errors, and loaded Freak Craft's resource packs, including the inventory picture and sound packs, in Freak Craft's order.
  - It couldn't draw a frame here: HeadlessMC's no-graphics mode can't run Embeddium, so the title screen and joining a server are untested.

## Real client + server join test (Dec 20, 2026)
The actual client was run against the dedicated server: a real Microsoft account, Mesa software OpenGL 4.5 on a virtual display, both on one machine.
- **What works:**
  - **Title screen:** Freak Craft's title screen, with the **Pack Mode** button opening Monifactory's Normal/Hard/Expert switcher.
  - **Joining:** joining via "Goon Together" (Multiplayer), then MCA's first-join character screens.
  - **In game:** the Lost Cities world, Freak Craft's HUD, JourneyMap, and the **Freak Craft inventory picture** with EMI and the Femboy Mod cosmetics panel.
  - **Gameplay:** GregTech and AE2 blocks, modded mobs fighting and creepers exploding. The server stayed at 20 TPS with no server errors.
- **Fixed after the test found it:**
  1. **Title screen buttons missing.** FancyMenu 3.9 writes `advanced_posx/posy/width/height = -2147483648` to mean "not set", and 3.8.1 reads that as a position 2 billion pixels off-screen. All 18 of those lines were removed from `title_freakscreen_layout.txt`.
  2. **"Mismatched mod channel list".** Chisels & Bits, Hud Texts and Project Red Illumination have to be on **both** sides, so they're now in the server pack. Chisels & Bits, Project Red Illumination and Spawncap Control Utility are now **required** in the client manifest, so no launcher installs them disabled.
  3. **"Missing tag femboymod:ears / femboymod:bugs".** This is a Femboy Mod bug that breaks joining *any* server, Freak Craft alone included: it syncs its set bonuses, cosmetic stats and drip damage to clients during login, before the client has tags. `kubejs/data/femboymod/femboymod/` overrides the 7 affected files with explicit item and mob lists instead of tags; the effect is identical. If Femboy Mod is updated, re-run `tools/fix_femboy_registries.py`.
  4. **Mutant Iceologer removed** (see "Mods left out").
- **Test-only settings, not shipped:** shaders off, Connectivity `disconnectTimeout` raised to 600 and render distance 8. These were only needed because client and server shared one slow 7 GB machine.
- **Not testable here:** sound (no audio device). At 1280×720 the Freak Craft logo is cropped at the top, because Freak Craft's layout was designed for 1440p; it fits at 1080p and above.

## Automation and race-condition tests (Dec 20, 2026)
These ran on the dedicated server using `tools/racelab.py` and `tools/racelab2.py`. Every test counted items exactly, with no players online.
- **Chunk loading races:**
  - **Setup:** three 7-hopper lines carried 320 items each across a chunk border into a vanilla chest, a Sophisticated Storage chest and a Functional Storage drawer. At the same time, four GregTech LV electric furnaces on creative power smelted 32 items each, on both sides of the border, with auto-output into chests.
  - **Stress:** the border chunk was unloaded and reloaded **50 times** while all of this ran.
  - **Result:** every line delivered exactly 320 and every furnace exactly 32. The server stayed at 20 TPS.
- **Hard crash mid-work (`kill -9` one second after a background save):** the world came back from the previous completed save, so recent progress was rolled back. **No items were duplicated or lost.** This is normal Minecraft behavior; stop the server with `stop`, and FTB Backups is included.
- **Breaking a furnace mid-recipe:** it dropped exactly its contents plus the machine. The one item being smelted is consumed when the recipe starts, which is normal for GregTech.
- **Pistons:** they can't move GregTech machines, the AE2 controller, Sophisticated/Functional Storage, vanilla chests or GregTech super chests, so storage can't be duplicated by pushing it.
- **Place/break spam:** 300 machine and storage blocks were placed and removed in 8.5 s. No leftover block data, and the server stayed at 20 TPS.
- **TNT next to full chests, a GregTech machine and a Sophisticated chest:** exactly 1,728 diamonds and 1,728 emeralds dropped, plus every block.

### Real-client GUI tests (Dec 20, 2026)
A real signed-in client ran on the server in survival, with clicks and keys sent through xdotool. Every item was counted after each test (`tools/racegui.py`).
- **Vanilla chest, 1,728 iron ingots:** shift-clicked out, back and out again as fast as the client accepts input. **1,728/1,728.**
- **Shift-click spam while a hopper drains the same chest:** counted with the hopper locked, **1,728/1,728**.
- **Chest destroyed with its screen open:** half shift-clicked out, a stack held on the cursor, the chest destroyed, then the stale screen spam-clicked. Inventory plus drops: **1,728/1,728**.
- **Sophisticated Storage chest:** three rounds of shift-click spam, then destroyed with a stack on the cursor and the stale screen clicked. **320/320**.
- **GregTech LV electric furnace screen:** items shift-clicked in, smelted, input and output slots spam-clicked, then the machine destroyed with its screen open. **128/128** (cobblestone + stone).
- **Notes:**
  - A Sophisticated Storage chest replaced by `/setblock` (or broken without its own pick-up behavior) drops its contents on the ground, unlike a vanilla chest. That's expected, not a duplication.
  - After a server-side `/clear` while items are being picked up, the client can briefly show **ghost items** that the server says aren't there. They disappear on the next inventory sync (opening any screen), so they can't be used.

## Kept, with notes
These are mild shortcuts or balance changes that I judged acceptable. Remove any you don't want.
- **FTB Ultimine:** vein mining (key: `` ` ``).
- **Squat Grow:** crouching speeds up crops and saplings, including rubber trees.
- **Iron Chests, Farmer's Delight, Touhou Little Maid (maids can farm), MCA Reborn, Mob Catcher / Mob Lassos.**
- **Freak Craft's structure mods** (Explorify, Structory, Dungeon Crawl, Sky Villages, Spooky Structures): their loot chests can contain vanilla diamonds and netherite.
- **Boss mods** (Souls-like Bosses, Exoframe, Mokel's Kinora, LegendRelics): they drop strong weapons but don't affect tech progression.

## Known risks and incompatibilities
1. **FancyMenu:** resolved by staying on 3.8.1 (see versions above). If the title screen looks wrong or the Pack Mode button does nothing, send `latest.log`.
2. **Shaders are on by default** (Solas) and **Distant Horizons** is installed. Combined with GregTech, expect heavy GPU and CPU load. If FPS is poor, toggle shaders off (K by default; see keybinds below) or turn Distant Horizons off in its settings.
3. **Keybind clashes from Freak Craft's `options.txt`:** **G** (Curios, Wildfire Gender, Femboy/Laura emotes, Building Gadgets menu), **K** (shader toggle, Laura menu, LegendRelicLib), **C**, **H** and **J** (LegendRelicLib vs JourneyMap). Fix them in Controls (the Controlling mod has a conflict filter).
4. **Default world type is Lost Cities** (from Monifactory). Freak Craft's structures and mobs still spawn outside the cities.
5. **Mob density.** Freak Craft adds a lot of mobs. Its Spawn Balance and Spawncap Control configs are kept.

## Server pack and test results (Dec 20, 2026)
The pack comes as two zips:
- **`...-client.zip`:** import this into CurseForge (manifest + overrides), as before.
- **`...-server.zip`:** a dedicated server. It downloads Forge and the 333 server mods from CurseForge's CDN and checks each file's SHA-1 against the exact jar that was tested. See `README-SERVER.md` inside.

**What was tested:** the server was booted on Forge 47.4.28 / Java 17 (Temurin), and a Lost Cities world was generated.
- **Server boot:** reaches `Done` in about 110 s on a 2-core machine.
- **KubeJS:** 46/46 startup and 158/158 server scripts loaded with **0 errors**, the same as stock Monifactory.
- **Errors compared to stock Monifactory:** nothing new comes from Monifactory's content. The new log lines all come from Freak Craft mods' own data that refers to mods not in the pack (Touhou Little Maid Spell loot tables, Valentine's Pepsi advancements, Spawn Balance Utility mob lists, a few tags). Freak Craft has the same lines on its own, and they're harmless.
- **Two crashes found and fixed:** **Rainbows!** and **Enhanced Celestials 2: Shader Support** crash a dedicated server, so they're client-only now.
- **Fresh install:** `install.sh` was run in an empty folder and the result booted with `start.sh`.
- **Client dependency check:** all 356 client jars were checked the way Forge checks them at startup, including optional dependencies that are present. Nothing is missing or the wrong version. (This check reproduced the FancyMenu/WATERMeDIA crash before the fix.)
- **Not tested here:** `install.bat`/`install.ps1` (Windows) and actually launching the client (no display available).

**Client-only mods** (in the client pack, left out of the server):
- AmbientSounds 6 (by CreativeMD)
- BadOptimizations (by thosea)
- Chisels & Bits - For Forge (by AlgorithmX2, OrionOnline, ChiselsAndBits)
- Cinematic Zoom (by KubePixel)
- Clapping Cat Meme (by wagenboi)
- Distant Horizons: A Level of Detail mod (by James_Seibel)
- Embeddium (by FiniteReality)
- Enchantment Descriptions (by DarkhaxDev)
- Enhanced Celestials 2: Shader Support (by Corgi_Taco)
- ExtraAE2RecipeTransfers (by esoterica)
- FancyMenu (by Keksuccino)
- Forge CIT (by tfarecnim)
- GregTech Molecule Drawings (by RubenVerg)
- Hud Texts (by AntrolGamingOfficial)
- Just Zoom (by Keksuccino)
- Legendary Tooltips [Neo/Forge] (by Grend_G)
- Oculus (by Asek3)
- Pop-up Emotes (by Catomon)
- Project Red - Illumination (by MrTJP, covers1624)
- Rainbows! (by Verph)
- Sound Physics Remastered (by henkelmax)
- WATERMeDIA: Multimedia API (by SrRapero720)
- Zume (by Nolij)
- [EMF] Entity Model Features [Fabric & Forge] (by Traben)
- [ETF] Entity Texture Features - [Fabric & Forge] (by Traben)

Chisels & Bits, Project Red Illumination and GregTech Molecule Drawings are optional in Monifactory itself. CurseForge installs them disabled, and Monifactory's official server pack leaves them out too.

**Server memory:** use at least **10 GB** (`user_jvm_args.txt`). On 7 GB the server ran out of memory during loading.

## Client memory (Dec 21, 2026)
Goal: hold the client at **5–7 GB of total RAM** in mid/late-game play.

**What changed in the pack**
| Change | Why |
|---|---|
| New resource pack **Moni x Freak Low-Memory Textures** at the top of the list | Several Freak Craft mods and packs ship 2048–4096 px block, item, painting and bed textures, and one has an 11,776 px animation strip. Minecraft packs these into its texture atlases, so the block atlas and the bed atlas were each 16384×8192. The pack holds downscaled copies of 167 such textures: blocks/items 256 px (animations 256 px per frame), paintings and beds 512 px, vanilla GUI screens 1024 px. The **Freak inventory picture (1024 px) is not changed**. Mod GUIs and mob skins are untouched. |
| Distant Horizons: worker threads 12 → **4**, LOD radius 256 → **128** chunks | Freak Craft's settings were very heavy. |
| Vanilla render / simulation distance 16/12 → **12/8** | Distant Horizons draws the far terrain. Fewer real chunks are kept in memory. You can raise these in Video Settings. |
| `recommendedRam` 10240 → **5120** | Monifactory's 10 GB was far more than the client needs (Freak Craft used 6969). |

Already in the pack and kept: ModernFix (dynamic resources on), FerriteCore, AllTheLeaks, Leaky, GPU Memory Leak Fix, Embeddium, Entity Culling, ImmediatelyFast.

**Texture atlases (from the client log)**
| Atlas | Before | After |
|---|---|---|
| Blocks/items | 16384×8192 (+4 mipmaps) | 8192×4096 |
| Beds | 16384×8192 (+4 mipmaps) | 4096×2048 |
| Paintings | 8192×8192 | 8192×4096 |

That is about **1.3 GB less texture memory**. On a dedicated GPU this is mostly VRAM. On integrated graphics (laptops) it comes out of system RAM. The log shows exactly the same texture warnings before and after (3 missing CTM sprites and 52 frame-index warnings, all from existing mods). No new ones.

**Measured (real client on the test server with a mid/late-game base)**
The base had 4,608 GregTech machines, 40 multiblock controllers, AE2 drives and cables, 1,152 full chests and 150 mobs. The run then explored six far-away points (Lost Cities).
| Run | Heap limit | Live heap after GC (base / after exploring / back at base) | Highest heap seen | Out of memory |
|---|---|---|---|---|
| Old settings | 6 GB | 3,678 / 3,626 / 3,829 MB | 4,844 MB | no |
| New settings | 6 GB | 3,482 / 3,492 / 3,588 MB | 5,274 MB* | no |
| New settings + JVM args below | **5 GB** | 3,053 / 3,302 / 3,299 MB | 4,535 MB | no |

\* "Highest heap seen" includes garbage that the collector hasn't cleared yet. With more room, G1 just waits longer before collecting.

With a 5 GB heap, the whole Java process (heap, metaspace, code and GC structures) measured **6.3–6.5 GB**. Graphics-driver memory comes on top of that (typically a few hundred MB on a dedicated GPU). The test machine used software rendering with shaders off, so shader cost and real-GPU driver memory weren't measured. For reference, the dedicated server held the same base in 1.8 GB of live heap.

**Recommended memory settings**
- Multiplayer (joining your server): **5 GB** (5120 MB). Lands at about 6–7 GB total.
- Hosting singleplayer/LAN: **6–7 GB**, because the built-in server runs in the same process (estimate: about +1–1.5 GB; not measured).
- Prism: Instance → Edit → Settings → Java → tick **Memory** and set Minimum and Maximum both to 5120 MB. Setting them equal keeps the heap a fixed size, so usage stays steady.
- CurseForge: the pack's profile picks up 5120 MB. Under the profile's **Profile Options**, untick "Use system memory settings" to change it.
- Recommended JVM arguments (Prism: Java arguments; CurseForge: Settings → Minecraft → Additional Arguments). Tested on Java 17:
  ```
  -XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200 -XX:+UnlockExperimentalVMOptions -XX:G1NewSizePercent=20 -XX:G1ReservePercent=20 -XX:G1HeapRegionSize=16M -XX:+UseStringDeduplication
  ```
- On join, Distant Horizons prints a chat warning suggesting ZGC/Shenandoah. It's safe to ignore. Those collectors use **more** RAM, so G1 is the right choice for this goal.

**If memory still climbs**
Lower Distant Horizons' quality (Distant Horizons options → Quality preset). Turn shaders off or lower the shadow distance, which matters most on integrated graphics. Remove the anime/pony bed packs if you don't use them.

## First launch checklist
1. Allocate **5 GB** (5120 MB; 6–7 GB if you host singleplayer/LAN). See "Client memory" above. The first boot can take **5–10 minutes** while KubeJS and GregTech build recipes. A frozen-looking loading screen is normal.
2. On the title screen, click **Pack Mode** (bottom-left) if you want Hard or Expert. The game restarts after you switch. Normal is the default.
3. Create a world and open the quest book. You should see **Monifactory's chapters**.
4. Run `/kubejs errors` (or check `logs/kubejs/server.log` and `startup.log`). There should be no errors from Monifactory's scripts.
5. Open EMI (the item list on the right of your inventory) and check that GT recipes show up.
6. If anything breaks, send `logs/latest.log` and any `crash-reports/*.txt`. These lines in particular are useful:
   - `Mod ID: 'jei'` / duplicate mods
   - `Missing or unsupported mandatory dependencies`
   - `Mixin apply failed`
   - `NoSuchMethodError` (version mismatch)
   - `fancymenu` / `monilabs`
   - `sophisticated`
   - KubeJS script errors
