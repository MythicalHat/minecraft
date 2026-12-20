My Girlfriend Laura - custom models (Blockbench)
================================================

Supported formats:
  - <name>.bbmodel            Blockbench project (textures and animations are embedded)
  - <name>.geo.json           Bedrock / GeckoLib geometry, with optional
    <name>.animation.json     animations and
    <name>.png                texture next to it
  - <name>/                   a folder holding one of the above

Players pick a model in Laura's menu or with /laura model <name>.
Clients download models from the server, so everybody sees the same Laura.

Animation names are matched by their last part: "animation.laura.walk" is used for walking.
Recognized names: idle, walk, sit, sleep, swim, sad, angry, happy, hungry, tired, gagged, carry,
carry_walk, eat, and every emote of the emote wheel (wave, hug, kiss, dance, clap, laugh, cry,
blush, facepalm, jump, bow, think, shrug, stomp, yawn, celebrate, snap, twirl, hum, stretch...).
Missing animations fall back to idle or are skipped. A model with no animation at all borrows
the default ones, and its arms and legs swing when it walks.

Bones are found by name, in English or not (head/tete/kopf, body/corps, right_arm/bras_d,
left_leg/jambe_g...). Left and right are read from where the bones are, not from their names.
They are used for the hay gag (head), the bag on her back (body) and held items (right_hand /
left_hand bones if the model has them, otherwise the arms).
See docs/MODELS.md in the project repository for the full guide.
