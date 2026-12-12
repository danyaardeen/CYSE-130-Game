from Story import SCENES, INTRO, ENDINGS
from State import GameState, restore
from save_load import save_game, load_game
from security import ask_choice
import challenges
from inventory import ITEMS, show_inventory, use_item

HELP = """
Choose a number to travel or act. Talk to people for supplies.
Use items where they belong. Failed puzzles can be retried.
At each scene use I for inventory, S to save, H for help, Q for title.
Saving replaces the previous slot. Returning to the title does not save.
A final choice needs confirmation. Load an earlier save to try another route.
"""


def menu(state):
    scene = SCENES[state.current_scene]
    print("\n--- " + scene["name"].upper() + " ---")
    print(scene["text"])
    options = []
    for target in scene["exits"]:
        options.append(("Go to " + SCENES[target]["name"], target))
    if "talk" in scene:
        name, _ = scene["talk"]
        options.append(("Talk to " + name, "talk"))
        item = scene["item"]
        if item in state.inventory:
            options.append(("Use " + ITEMS[item][0], "use"))
    if state.current_scene == "tower" and state.flags["powered"]:
        if state.flags["contact"]:
            print("Radio contact confirmed. Take the signal lamp to the east pier.")
        else:
            options.append(("Unlock the radio terminal", "radio"))
    if state.current_scene == "archive":
        if state.flags["found"]:
            print("Tape located. Use a blank reel to copy and broadcast it.")
        else:
            options.append(("Verify archive access", "tapes"))
    actions = {"i": "bag", "s": "save", "h": "help", "q": "quit"}
    for number, (label, action) in enumerate(options, 1):
        print(f"{number}  {label}")
        actions[str(number)] = action
    print("[I] Inventory   [S] Save   [H] Help   [Q] Title")
    return actions[ask_choice("> ", set(actions))]


def activate(state, key):
    final_choices = {"ticket": "Board the last ferry", "lamp": "Guide the crew home",
                     "reel": "Broadcast the lost warning"}
    if key == "lamp" and not state.flags["contact"]:
        print("Unlock the tower radio terminal first.")
        return
    if key == "reel" and not state.flags["found"]:
        print("Pass the archive security check first.")
        return
    if key in final_choices:
        print(final_choices[key] + "? This ends your story.")
        if ask_choice("Confirm [y/n] > ", {"y", "n"}) == "n":
            return
    use_item(state, key)


def play(state):
    while True:
        action = menu(state)
        scene = SCENES[state.current_scene]
        if action in SCENES:
            state.current_scene = action
        elif action == "talk":
            scene["talk"][1](state)
        elif action == "use":
            activate(state, scene["item"])
        elif action == "radio":
            state.flags["contact"] = challenges.challenge_one()
            if state.flags["contact"]:
                print('The radio connects. "We are under the east pier!"')
            else:
                print("Dana resets the temporary lock. You may try another session.")
        elif action == "tapes":
            print("The archive requires a phishing awareness check before releasing the bulletin.")
            state.flags["found"] = challenges.challenge_two()
            if state.flags["found"]:
                print("Archive unlocked. You locate the interrupted warning.")
            else:
                print("Archive access remains blocked. Review the choices and retry.")
        elif action == "bag":
            show_inventory(state)
        elif action == "help":
            print(HELP)
        elif action == "save":
            try:
                save_game(state.to_dict())
            except OSError:
                print("Save failed. Check folder permissions. You can keep playing.")
        elif action == "quit":
            return
        for flag, (title, text) in ENDINGS.items():
            if state.flags[flag]:
                print("\nENDING | " + title)
                print(text)
                if flag == "copied" and state.flags["contact"]:
                    print("You include the crew's position. A rescue boat answers.")
                if flag == "boarded" and state.flags["contact"]:
                    print("You pass the coordinates to Salem. He radios for help.")
                return


def run():
    while True:
        print("\nLAST SIGNAL  /  FAILAKA FM\n1  New game\n2  Load game\n3  Instructions\n4  Quit")
        choice = ask_choice("> ", {"1", "2", "3", "4"})
        if choice == "4":
            return
        if choice == "3":
            print(HELP)
            continue
        state = None
        if choice == "2":
            data = load_game()
            if data is not None:
                state = restore(data)
                if state is None:
                    print("Invalid game data. Starting fresh.")
        if state is None:
            state = GameState()
            print(INTRO)
            print(HELP)
        play(state)
