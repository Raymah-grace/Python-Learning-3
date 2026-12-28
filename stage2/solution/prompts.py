"""Reference solution — prompts.py (Stage 2). Lecturer copy."""


def read_int_in_range(prompt, low, high):
    """Ask until the reply is a whole number in [low, high]; return it."""
    while True:
        value = int(input(prompt))
        if low <= value <= high:
            return value


def read_choice(prompt, valid):
    """Ask until the normalised reply is a single letter in `valid`; return it."""
    while True:
        choice = input(prompt).strip().upper()
        if len(choice) == 1 and choice in valid:
            return choice


def read_menu_choice():
    """Print the menu and return the raw choice string."""
    print("\n1. New order\n2. Session summary\n0. Exit")
    return input("Choice: ").strip()
