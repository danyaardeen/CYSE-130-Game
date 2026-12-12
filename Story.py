import NPCS as npcs

INTRO = """
FAILAKA ISLAND  /  00:07
Your first night alone at the island radio station was supposed to be quiet.
Then a distress call interrupted the music. Four voices. One word. "East."
The ferry blows its final horn. The station has power for one last broadcast.
Will you leave, guide the missing crew home, or send out the lost warning?
"""

# Each exit is a scene key. The engine numbers choices in display order.
SCENES = {
    "hall": {
        "name": "Station hall",
        "text": "Salt water pools under the studio door. Four signs hang above it.",
        "exits": ["dock", "tower", "pier", "archive"],
    },
    "dock": {
        "name": "Ferry dock",
        "text": "The ferry rocks against the ropes. Use a ticket here to leave.",
        "exits": ["hall"], "talk": ("Salem", npcs.salem), "item": "ticket",
    },
    "tower": {
        "name": "Radio tower",
        "text": "A receiver sits beside a cracked window. A spare cell powers it.",
        "exits": ["hall", "pier"], "talk": ("Dana", npcs.dana), "item": "cell",
    },
    "pier": {
        "name": "East pier",
        "text": "Half the pier is underwater. Locate the crew by radio before signaling.",
        "exits": ["hall", "tower"], "talk": ("Yousef", npcs.yousef), "item": "lamp",
    },
    "archive": {
        "name": "Tape archive",
        "text": "A security screen protects the warning archive. Pass its phishing check to retrieve the bulletin.",
        "exits": ["hall"], "talk": ("Nour", npcs.nour), "item": "reel",
    },
}

ENDINGS = {
    "boarded": ("Last Ferry", "You reach the mainland. At dawn, four names are still on the missing list."),
    "guided": ("Four Lights", "One by one, four lights answer yours. You count four wet pairs of boots on the deck."),
    "copied": ("On the Record", "You air the missing warning. Boats turn away from the broken pier. The island opens an inquiry."),
}
