My Girlfriend Laura - custom translations
==========================================

Put a <language>.json file here (for example fr_fr.json, ja_jp.json, eo_uy.json) with the keys you want
to add or change, in the usual Minecraft language file format:

  {
    "item.lauramod.laura_heart": "My custom name",
    "lauramod.menu.tab.home": "Home"
  }

en_us.json is loaded first, then the file of the language selected in the game options.
This works for the mod's own keys and for any other key of the game or of other mods.
The full list of the mod's keys is in the mod jar: assets/lauramod/lang/en_us.json.

Laura's spoken lines are not here: they live in config/lauramod/dialogues (see the README there).
Changes are applied when resources are reloaded (F3 + T) or when you change language.
