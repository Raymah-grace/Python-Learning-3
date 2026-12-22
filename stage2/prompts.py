"""Keyboard-input helpers for CampusPrint (Stage 2).

These functions DO use input(): each one keeps asking until the answer is valid,
then RETURNS a clean value. The validation while-loops you wrote twice in
Stage 1 move here — written ONCE and reused for every field.

Stage 2 still assumes numeric prompts receive integer text (see
../BUSINESS_RULES.md). Complete TODO P1 through P3.
"""


def read_int_in_range(prompt, low, high):
    """Ask with `prompt` until the reply is a whole number in [low, high].

    Return that integer. This single function is reused for BOTH pages
    (1..500) and copies (1..100): one definition, two calls.

    Hint — the `while True:` + `return` pattern is clean here:
        while True:
            try:

                value = int(input(prompt))
                if low <= value <= high:
                    return value
                else   
  
    """
    # TODO P1
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value

            else:
                 print("enter a number within the allowed range.") 

        except ValueError:
            print("invalid input. Enter a whole number") 
                          


           


def read_choice(prompt, valid):
    """Ask with `prompt` until the normalised reply is a single letter in `valid`.

    Normalise the input with .strip().upper(). `valid` is a string of allowed
    letters, e.g. "BC" for mode or "YN" for binding. Return the chosen letter.
    """
    # TODO P2

    while True:
        choice = input(prompt).strip().upper()

        if len(choice) == 1 and choice in valid:
            return choice
        else:
            print("invalid input. try again") 

    


def read_menu_choice():
    """Print the menu and return the user's raw choice string."""
    # TODO P3: print the three menu lines, then return input("Choice: ").strip()
    print("1.New order")
    print("2.Session summary")
    print("0.Exit")
    return input("choice: ").strip()