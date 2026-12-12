from inventory import add_item


def salem(state):
    print('Salem folds a ticket. "Last ferry. I can hold it until you board."')
    add_item(state, "ticket")


def dana(state):
    print('Dana holds up a cell. "The receiver went dark mid-call. Try this."')
    add_item(state, "cell")


def yousef(state):
    print('Yousef points into the fog. "Once you hear them, give them a light."')
    add_item(state, "lamp")


def nour(state):
    print('Nour whispers, "The bulletin was cut short. Copy it before it loops."')
    add_item(state, "reel")
