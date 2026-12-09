"""Evidence that the pricing functions match the ACCEPTANCE numbers.

Because the pricing functions are PURE (no input, no print), we can check them
with plain asserts — no typing at the keyboard, no menu. This is the main
payoff of pulling calculation out into its own module.

Run from inside solution/:  python check_pricing.py
A single pass line and exit code 0 means every check passed; a failed assert
names the case that broke.
"""

import pricing

# (pages, copies, mode, binding) -> (printed, subtotal, discount, binding_cost, total)
CASES = [
    ((2, 3, "B", "N"), (6, 60, 0, 0, 60)),                           # ACCEPTANCE #2
    ((99, 1, "B", "N"), (99, 990, 0, 0, 990)),                       # #3
    ((100, 1, "B", "N"), (100, 1000, 100, 0, 900)),                  # #4
    ((25, 4, "B", "Y"), (100, 1000, 100, 200, 1100)),                # #5
    ((10, 2, "C", "Y"), (20, 600, 0, 100, 700)),                     # #6
    ((500, 100, "C", "Y"), (50000, 1500000, 150000, 5000, 1355000)), # #7
]


def main():
    for args, expected in CASES:
        got = pricing.price_order(*args)
        assert got == expected, f"price_order{args} = {got}, expected {expected}"

    # A few single-function checks (ACCEPTANCE Part B)
    assert pricing.printed_pages(2, 3) == 6
    assert pricing.printing_subtotal(6, "C") == 180
    assert pricing.bulk_discount(1000, 100) == 100
    assert pricing.bulk_discount(990, 99) == 0
    assert pricing.binding_charge(4, "Y") == 200
    assert pricing.binding_charge(4, "N") == 0

    print(f"All {len(CASES)} order checks and 6 function checks passed.")


if __name__ == "__main__":
    main()
