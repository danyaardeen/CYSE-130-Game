from Story import SCENES, ENDINGS
from inventory import ITEMS


class GameState:
    def __init__(self):
        self.current_scene = "hall"
        self.inventory = []
        self.flags = {"powered": False, "contact": False, "found": False,
                      "boarded": False, "guided": False, "copied": False}

    def to_dict(self):
        return {"current_scene": self.current_scene,
                "inventory": self.inventory.copy(), "flags": self.flags.copy()}


def restore(data):
    state = GameState()
    if not isinstance(data, dict):
        return None
    place = data.get("current_scene")
    bag = data.get("inventory")
    flags = data.get("flags")
    if not isinstance(place, str) or place not in SCENES:
        return None
    if not isinstance(bag, list) or len(bag) > len(ITEMS):
        return None
    for key in bag:
        if not isinstance(key, str) or key not in ITEMS or bag.count(key) != 1:
            return None
    if not isinstance(flags, dict) or flags.keys() != state.flags.keys():
        return None
    if any(type(value) is not bool for value in flags.values()):
        return None
    # Saves are only made before a final choice.
    if any(flags[key] for key in ENDINGS):
        return None
    if flags["contact"] and not flags["powered"]:
        return None
    if flags["powered"] and "cell" in bag:
        return None
    state.current_scene = place
    state.inventory = bag.copy()
    state.flags = flags.copy()
    return state
