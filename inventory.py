ITEMS = {
    "ticket": ("Ferry ticket", "Board at the dock", "dock", "boarded"),
    "cell": ("Spare cell", "Power the receiver in the tower", "tower", "powered"),
    "lamp": ("Signal lamp", "Guide the crew at the pier after radio contact", "pier", "guided"),
    "reel": ("Blank reel", "Copy the original warning in the archive", "archive", "copied"),
}


def add_item(state, key):
    name, _, _, effect = ITEMS[key]
    if key not in state.inventory and not state.flags[effect]:
        state.inventory.append(key)
        print("Received", name)


def remove_item(state, key):
    if key in state.inventory:
        state.inventory.remove(key)


def show_inventory(state):
    print("\nYOUR BAG")
    if not state.inventory:
        print("Empty. Talk to people to collect supplies.")
    for key in state.inventory:
        name, purpose, _, _ = ITEMS[key]
        print(f"  {key} - {name} | {purpose}")


def use_item(state, key):
    if key not in state.inventory:
        print("You do not have that item.")
        return False
    name, purpose, place, effect = ITEMS[key]
    if state.current_scene != place:
        print(purpose)
        return False
    if key == "lamp" and not state.flags["contact"]:
        print("Unlock the tower radio terminal first. You need the crew's position.")
        return False
    if key == "reel" and not state.flags["found"]:
        print("Pass the archive security check first.")
        return False
    remove_item(state, key)
    state.flags[effect] = True
    print("Used", name)
    return True
