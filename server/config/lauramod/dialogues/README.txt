My Girlfriend Laura - custom dialogues
=======================================

Put a file named <language>.json in this folder (for example fr_fr.json, en_us.json, ja_jp.json).
It is merged with the built-in dialogues of that language, or replaces them if the config option
dialogue.customDialoguesReplace is true, or if the file contains "mode": "replace".

A file for a language the mod does not ship adds that language: players using it get your lines.

The _builtin folder holds read-only copies of the shipped files (rewritten at every start).
Copy one here to start from it. Reload with /laura reload.

Format:
{
  "lines":   { "<event key>": ["line 1", "line 2"] },
  "intents": { "<intent id>": { "triggers": ["words players type"], "responses": ["her answers"] } },
  "items":   { "<item id or #tag>": ["keywords used in fetch orders"] },
  "spelling": { "what players type": "what it means" }
}

Placeholders: {player} {laura} {days} everywhere, plus the ones of each line ({item} {count} {place}
{activity} {minutes} {other}...): the shipped file of your language in _builtin shows which line uses which.
Triggers ignore case, accents and punctuation. End a word with * to match its beginning (sorr* = sorry, sorrry).
"spelling" rewrites chat shortcuts and frequent mistakes before triggers are searched
("jtm": "je t'aime", "tu est": "tu es", "ur": "you're"). An empty value drops a filler word
("trop": "", "so": ""). A message matches a trigger as typed or after these rewrites.
