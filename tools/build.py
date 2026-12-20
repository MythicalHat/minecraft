"""Build the merged Monifactory x Freak Craft CurseForge pack.
Usage: python3 -I build.py <moni_dir> <freak_dir> <out_dir>
"""
import json, os, re, shutil, sys, uuid, html
from pathlib import Path

MONI, FREAK, OUT = map(Path, sys.argv[1:4])
MODS = json.load(open(Path(__file__).parent / "mods.json"))
mo = {r["pid"]: r for r in MODS["moni"]}
fr = {r["pid"]: r for r in MODS["freak"]}

# ---------------------------------------------------------------- mod decisions
# Freak Craft mods left out (projectID -> reason)
DROP_FREAK = {
    238222: "JEI - Monifactory uses EMI + TMRV (Too Many Recipe Viewers), which already provides the JEI API; a real JEI jar duplicates the 'jei' mod and conflicts.",
    240630: "Just Enough Resources - JEI addon; also shows vanilla-style ore distribution that is wrong for GregTech ore veins.",
    532286: "Just Enough Effect Descriptions - JEI addon; untested through TMRV. Re-add if you want it.",
    318833: "Large Ore Deposits - adds its own ore generation outside GregTech's vein system, which bypasses Monifactory's ore progression.",
    244844: "ForgeEndertech - library only needed by Large Ore Deposits.",
    392039: "Pedestals - cheap quarry/crafting/smelting/mob-farm upgrades that skip GregTech machine tiers.",
    631455: "MowLib - library only needed by Pedestals.",
    417179: "Caged Mobs - passive mob-drop generator that bypasses Hostile Neural Networks progression.",
    321663: "Enhanced Mob Spawners - pick-up/upgradable spawners that bypass Hostile Neural Networks progression.",
    263420: "Xaero's Minimap - duplicates JourneyMap + FTB Chunks; Monifactory's JourneyMap integration shows GT ore veins.",
    317780: "Xaero's World Map - same reason as Xaero's Minimap.",
    243707: "Corail Tombstone - conflicts with Monifactory's Corpse mod (two grave systems fight over death drops).",
    240633: "Inventory Sorter - duplicates Inventory Tweaks Refoxed (both sort on middle-click).",
}
# Monifactory mods removed so the look comes from Freak Craft
DROP_MONI = {
    "drippy-loading-screen": "Drippy Loading Screen - only drew Monifactory's branded loading screen; Freak Craft doesn't use it, and it is version-locked to the older FancyMenu.",
    "dark-mode-everywhere": "Dark Mode Everywhere - recolors every GUI dark, which overrides Freak Craft's GUI theme/resource packs.",
}
# Shared mods where we deliberately keep Monifactory's (older) file
KEEP_MONI_VERSION = {
    "sophisticated-backpacks": "Must stay in step with Sophisticated Core and Monifactory's Sophisticated Storage (not in Freak Craft); upgrading core alone risks a crash.",
    "sophisticated-core": "Sophisticated Storage (Monifactory) is built against this core version.",
}

files, notes_versions = [], []
for r in MODS["moni"]:
    if r["slug"] in DROP_MONI:
        continue
    entry = {"projectID": r["pid"], "fileID": r["fid"], "required": r["req"]}
    if r["pid"] in fr and fr[r["pid"]]["fid"] != r["fid"]:
        f = fr[r["pid"]]
        if r["slug"] in KEEP_MONI_VERSION:
            notes_versions.append((r["name"], r["fid"], f["fid"], "Monifactory's (older)", KEEP_MONI_VERSION[r["slug"]]))
        elif f["fid"] > r["fid"]:
            entry["fileID"] = f["fid"]
            notes_versions.append((r["name"], r["fid"], f["fid"], "Freak Craft's (newer)", ""))
    files.append(entry)
for r in MODS["freak"]:
    if r["pid"] in mo or r["pid"] in DROP_FREAK:
        continue
    files.append({"projectID": r["pid"], "fileID": r["fid"], "required": r["req"]})

manifest = {
    "minecraft": {"version": "1.20.1", "modLoaders": [{"id": "forge-47.4.28", "primary": True}], "recommendedRam": 10240},
    "manifestType": "minecraftModpack", "manifestVersion": 1,
    "name": "Monifactory x Freak Craft", "version": "0.14.1-fc1.0.1",
    "author": "MythicalHat (merge of Monifactory by WithersChat & Freak Craft by Zeyeo)",
    "files": files, "overrides": "overrides", "image": "profileImage/fclogostable.png",
}

# ---------------------------------------------------------------- overrides
if OUT.exists():
    shutil.rmtree(OUT)
ov = OUT / "overrides"
shutil.copytree(MONI / "overrides", ov)                     # 1. Monifactory is the base (kubejs, quests, configs, config-overrides, .mode)
shutil.copytree(FREAK / "profileImage", OUT / "profileImage")
fo = FREAK / "overrides"
for d in ["resourcepacks", "shaderpacks", "tlm_custom_pack"]:   # 2. Freak Craft look
    shutil.copytree(fo / d, ov / d, dirs_exist_ok=True)
shutil.copytree(fo / "fancymenu_data", ov / "fancymenu_data",
                ignore=shutil.ignore_patterns("last_world.fmdata", "buddy_save.json"))
(ov / "local").mkdir(exist_ok=True)
for f in ["ftbultimine-client.snbt", "ftblibrary-client.snbt"]:
    shutil.copy2(fo / "local" / f, ov / "local" / f)
shutil.copytree(fo / "defaultconfigs" / "ftbultimine", ov / "defaultconfigs" / "ftbultimine")

# options.txt: Freak Craft's (resource pack order, graphics, keybinds), with fixes
opt = (fo / "options.txt").read_text(encoding="utf-8")
opt = opt.replace("key_justzoom.keybinds.keybind.open_options:key.keyboard.b",
                  "key_justzoom.keybinds.keybind.open_options:key.keyboard.unknown")  # B = Sophisticated Backpacks open
(ov / "options.txt").write_text(opt, encoding="utf-8")

# config: Freak-only configs, skipping dropped mods and gameplay configs of mods Monifactory owns
SKIP_FREAK_CFG = re.compile(r"^(xaero|inventorysorter|tombstone|jei$|jeresources|jeed|pedestals|cagedmobs|spawnermod|forgeendertech|adlods"
                            r"|buildinggadgets2-common|sophisticatedbackpacks-common|ironfurnaces\.toml|zeta-common|curios-common"
                            r"|modernfix-common|ferritecore-mixin|embeddium-fingerprint|.*\.bak$)")
mc, fc = ov / "config", fo / "config"
moni_cfg = set(os.listdir(MONI / "overrides" / "config"))
skipped_cfg = []
for name in sorted(os.listdir(fc)):
    if name in moni_cfg or name == "fancymenu":
        continue
    if SKIP_FREAK_CFG.match(name):
        skipped_cfg.append(name); continue
    s = fc / name
    (shutil.copytree if s.is_dir() else shutil.copy2)(s, mc / name)

# shared configs, client/visual side -> Freak Craft; gameplay/compat side stays Monifactory
for name in ["embeddium-options.json", "ironfurnaces-client.toml"]:
    shutil.copy2(fc / name, mc / name)
for name in ["hide-blocks.json", "hide-entities.json"]:
    shutil.copy2(fc / "jade" / name, mc / "jade" / name)
fml = (fc / "fml.toml").read_text().replace("versionCheck = true", "versionCheck = false")
(mc / "fml.toml").write_text(fml)  # Freak's early loading window size, Moni's no version check
# kept as Monifactory: immediatelyfast.json, modernfix-mixins.properties, quark-common.toml,
# sophisticatedcore-common.toml, jade/jade.json, jade/plugins.json, ftbquests/

# Carry On: stop picking up tech blocks (GT multiblocks/AE2 networks dupe or break when moved)
co = mc / "carryon-common.toml"
t = co.read_text()
extra = ["gtceu:*", "monilabs:*", "gtmutils:*", "ae2:*", "ae2wtlib:*", "expatternprovider:*", "megacells:*", "advanced_ae:*",
         "merequester:*", "enderio:*", "thermal:*", "functionalstorage:*", "sophisticatedstorage:*", "laserio:*", "pipez:*",
         "packagedauto:*", "packagedexcrafting:*", "packagedexexcrafting:*", "extendedcrafting:*", "ad_astra:*",
         "hostilenetworks:*", "projectred_core:*", "projectred_transmission:*", "projectred_illumination:*", "projectred_integration:*",
         "cb_multipart:*", "lootr:*", "systeams:*", "trashcans:*", "enderchests:*", "endertanks:*", "framedblocks:*", "chiselsandbits:*",
         "wirelesschargers:*", "watercollector:*", "telepastries:*", "trofers:*", "waystones:*"]
t = re.sub(r'(forbiddenTiles = \[)', lambda m: m.group(1) + ", ".join(f'"{x}"' for x in extra) + ", ", t, count=1)
co.write_text(t)

# ---------------------------------------------------------------- FancyMenu
fm = mc / "fancymenu"           # currently Monifactory's
ffm = fc / "fancymenu"
# remove Monifactory title screen + Drippy loading overlay layouts
for f in ["moni-main.txt", "moni-startup.txt"]:
    (fm / "customization" / f).unlink()
# Freak Craft title layout, assets, themes, slideshow, audio, options
shutil.copy2(ffm / "customization" / "title_freakscreen_layout.txt", fm / "customization" / "title_freakscreen_layout.txt")
for d in ["assets", "ui_themes", "slideshows"]:
    shutil.copytree(ffm / d, fm / d, dirs_exist_ok=True)
for f in ["audio_element_controller_metas.json", "options.txt"]:
    shutil.copy2(ffm / f, fm / f)
(fm / "customizablemenus.txt").write_text(
    "type = customizablemenus\n\nnet.minecraft.client.gui.screens.worldselection.SelectWorldScreen {\n}\n\n"
    "net.minecraft.client.gui.screens.TitleScreen {\n}\n\n")
# custom_gui_screens.txt + user_variables.db + menu_identifiers.db stay Monifactory's (pack mode switcher, restart screens, credits)

# add a "Pack Mode" button to Freak's title screen that opens Monifactory's pack mode switcher
def uid():
    return f"{uuid.uuid4()}-1797724000000"
blk, act, wreq, ereq, inst = uid(), uid(), uid(), uid(), uid()
button = f"""
element {{
  button_element_executable_block_identifier = {blk}
  [executable_action_instance:{act}][action_type:opengui] = pack_mode_switcher
  [executable_block:{blk}][type:generic] = [executables:{act};]
  backgroundnormal = [source:local]/config/fancymenu/assets/buttontexture1normalunhovered.png
  backgroundhovered = [source:local]/config/fancymenu/assets/buttontexture1normal.png
  underline_label_on_hover = false
  transparent_background = false
  restartbackgroundanimations = true
  nine_slice_custom_background = false
  label = Pack Mode
  navigatable = true
  widget_active_state_requirement_container_identifier = {wreq}
  [loading_requirement_container_meta:{wreq}] = [groups:][instances:]
  is_template = false
  template_apply_width = false
  template_apply_height = false
  template_apply_posx = false
  template_apply_posy = false
  template_apply_opacity = false
  template_apply_visibility = false
  template_apply_label = false
  template_share_with = buttons
  nine_slice_slider_handle = false
  element_type = custom_button
  instance_identifier = {inst}
  custom_element_layer_name = Monifactory Pack Mode
  appearance_delay = no_delay
  disappearance_delay = no_delay
  fade_in_v2 = no_fading
  fade_out = no_fading
  auto_sizing = false
  auto_sizing_base_screen_width = 2562
  auto_sizing_base_screen_height = 1440
  auto_sizing_base_gui_scale = 3.0
  sticky_anchor = false
  anchor_point = bottom-left
  x = 5
  y = -25
  width = 108
  height = 20
  stay_on_screen = true
  element_loading_requirement_container_identifier = {ereq}
  [loading_requirement_container_meta:{ereq}] = [groups:][instances:]
  enable_parallax = false
  invert_parallax = false
  animated_offset_x = 0
  animated_offset_y = 0
  load_once_per_session = false
  layer_hidden_in_editor = false
  advanced_rotation_mode = false
  advanced_vertical_tilt_mode = false
  advanced_horizontal_tilt_mode = false
  should_be_affected_by_decoration_overlays = true
  in_editor_color = #FFC800FF
  advanced_posx = -2147483648
  advanced_posy = -2147483648
  advanced_width = -2147483648
  advanced_height = -2147483648
  stretch_x = false
  stretch_y = false
  appearance_delay_seconds = 1.0
  disappearance_delay_seconds = 1.0
  fade_in_speed = 1.0
  fade_out_speed = 1.0
  base_opacity = 1.0
  parallax_intensity_x = 0.5
  parallax_intensity_y = 0.5
  rotation_degrees = 0.0
  advanced_rotation_degrees = 0.0
  vertical_tilt_degrees = 0.0
  advanced_vertical_tilt_degrees = 0.0
  horizontal_tilt_degrees = 0.0
  advanced_horizontal_tilt_degrees = 0.0
  label_scale = 1.0
  label_shadow = true
  nine_slice_border_x = 5
  nine_slice_border_y = 5
  nine_slice_slider_handle_border_x = 5
  nine_slice_slider_handle_border_y = 5
}}
"""
lay = fm / "customization" / "title_freakscreen_layout.txt"
txt = lay.read_text(encoding="utf-8")
i = txt.index("\nelement {")          # insert before the first element block
lay.write_text(txt[:i] + "\n" + button.rstrip("\n") + txt[i:], encoding="utf-8")

# ---------------------------------------------------------------- manifest + modlist
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
names = {r["pid"]: r for r in MODS["moni"] + MODS["freak"]}
items = sorted((names[f["projectID"]] for f in files), key=lambda r: re.sub(r"[^a-z0-9]", "", r["name"].lower()))
(OUT / "modlist.html").write_text("<ul>\n" + "".join(
    f'<li><a href="https://www.curseforge.com/minecraft/{r["cat"]}/{r["slug"]}">{r["name"]}</a></li>\n' for r in items) + "</ul>\n",
    encoding="utf-8")
shutil.copy2(MONI / "LICENSE.md", OUT / "LICENSE-Monifactory.md")

json.dump({"drop_freak": {names[k]["name"]: v for k, v in DROP_FREAK.items()},
           "drop_moni": {[r["name"] for r in MODS["moni"] if r["slug"] == k][0]: v for k, v in DROP_MONI.items()},
           "versions": notes_versions, "skipped_cfg": skipped_cfg, "count": len(files),
           "from_moni": sum(1 for f in files if f["projectID"] in mo), "from_freak_only": sum(1 for f in files if f["projectID"] not in mo)},
          open(Path(__file__).parent / "summary.json", "w"), indent=1)
print("files:", len(files))
