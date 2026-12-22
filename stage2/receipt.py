"""Output for CampusPrint (Stage 2).

These functions PRINT. They do not calculate and they do not return values.
Keeping printing separate from pricing means you can reword a receipt without
ever touching the money logic.

Use the EXACT labels from ../BUSINESS_RULES.md so instructor checks pass.
Complete TODO R1 through R3.
"""


def print_receipt(printed, subtotal, discount, binding_cost, total):
    """Print the five receipt lines (see 'Outputs and state' in BUSINESS_RULES).

    Printed pages: N
    Printing: KES N
    Discount: KES N
    Binding: KES N
    Total: KES N
    """
    # TODO R1
    print(f"Printed_pages: {printed}")
    print(f"Printing: KES {subtotal}")
    print(f"Discount: KES {discount}")
    print(f"Binding: KES {binding_cost}")
    print(f"Total: KES {total}")

def print_labels(copies):
    """Print one collection label per copy, as `Copy i of n`.

    Use a for loop over range(1, copies + 1).
    """
    # TODO R2
    for number in range(1, copies + 1):
        print(f"copy {number} of {copies}")

    


def print_summary(orders, pages, revenue):
    """Print the three read-only session summary lines.

    Orders: N
    Pages: N
    Revenue: KES N
    """
    # TODO R3
    print(f"orders: {orders}")
    print(f"pages: {pages}")
    print(f"revenue: KES {revenue}")

