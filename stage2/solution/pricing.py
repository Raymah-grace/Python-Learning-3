"""Reference solution — pricing.py (Stage 2). Lecturer copy."""

BW_RATE = 10
COLOUR_RATE = 30
BINDING_RATE = 50
BULK_THRESHOLD = 100


def printed_pages(pages, copies):
    """Return the total printed pages for an order."""
    return pages * copies


def printing_subtotal(printed, mode):
    """Return the printing cost in KES for `printed` pages in the given mode."""
    if mode == "B":
        rate = BW_RATE
    else:
        rate = COLOUR_RATE
    return printed * rate


def bulk_discount(subtotal, printed):
    """Return the bulk discount: 10% (integer // 10) at or above the threshold."""
    if printed >= BULK_THRESHOLD:
        return subtotal // 10
    return 0


def binding_charge(copies, binding):
    """Return the binding cost: BINDING_RATE per copy when selected."""
    if binding == "Y":
        return BINDING_RATE * copies
    return 0


def order_total(subtotal, discount, binding_cost):
    """Return the order total."""
    return subtotal - discount + binding_cost


def price_order(pages, copies, mode, binding):
    """Price a whole order and return the five numbers as a tuple."""
    printed = printed_pages(pages, copies)
    subtotal = printing_subtotal(printed, mode)
    discount = bulk_discount(subtotal, printed)
    binding_cost = binding_charge(copies, binding)
    total = order_total(subtotal, discount, binding_cost)
    return printed, subtotal, discount, binding_cost, total
