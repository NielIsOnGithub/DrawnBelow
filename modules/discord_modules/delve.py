from dataclasses import dataclass

from modules.game_modules.delve import Delve


@dataclass(frozen=True)
class DelveDataDictKey:
    user_id: int

@dataclass
class DelveDataDictValue:
    thread_id: int
    delve: Delve

type DelveDataDict = dict[DelveDataDictKey, DelveDataDictValue]