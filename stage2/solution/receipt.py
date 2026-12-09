"""Reference solution — receipt.py (Stage 2). Lecturer copy."""


def print_receipt(printed, subtotal, discount, binding_cost, total):
    """Print the five receipt lines using the BUSINESS_RULES labels."""
    print("Printed pages:", printed)
    print("Printing: KES", subtotal)
    print("Discount: KES", discount)
    print("Binding: KES", binding_cost)
    print("Total: KES", total)


def print_labels(copies):
    """Print one collection label per copy."""
    for i in range(1, copies + 1):
        print("Copy", i, "of", copies)


def print_summary(orders, pages, revenue):
    """Print the three read-only session summary lines."""
    print("Orders:", orders)
    print("Pages:", pages)
    print("Revenue: KES", revenue)
