from modules.game_modules.delve import Delve

from modules.discord_modules.stringify import encounter_to_str

delve = Delve("seed")
delve.begin_encounter()

print(encounter_to_str(delve.encounter))