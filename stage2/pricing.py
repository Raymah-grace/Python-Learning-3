"""Pricing logic for CampusPrint (Stage 2).

PURE functions only. Every function here takes its inputs as arguments and
RETURNS a number. There is no input() and no print() in this module — that is
exactly what makes these functions easy to reuse and to test.

The rules these functions implement are in ../BUSINESS_RULES.md and do not
change between stages. Complete TODO F1 through F6.
"""

BW_RATE = 10
COLOUR_RATE = 30
BINDING_RATE = 50
BULK_THRESHOLD = 100


def printed_pages(pages, copies):
    """Return the total printed pages for an order (pages per copy × copies)."""
    # TODO F1: return pages * copies
    return pages * copies



   


def printing_subtotal(printed, mode):
    """Return the printing cost in KES for `printed` pages.

    mode is "B" (black-and-white, BW_RATE) or "C" (colour, COLOUR_RATE).
    """
    # TODO F2: choose the rate with if/else, then return printed * rate
    if mode == "B":
        rate = BW_RATE
        
    else:
        rate = COLOUR_RATE

    return printed * rate   

    


def bulk_discount(subtotal, printed):
    """Return the bulk discount in KES.

    10% of the printing subtotal once printed pages reach BULK_THRESHOLD,
    otherwise 0. Use integer arithmetic so the discount is a whole shilling:
    subtotal // 10.
    """
    # TODO F3
    if printed >= BULK_THRESHOLD:
        return subtotal // 10

    else:
        return 0    



def binding_charge(copies, binding):
    """Return the binding cost in KES.

    BINDING_RATE PER COPY when binding == "Y", otherwise 0.
    (Note: this is per copy, not a single flat fee.)
    """
    # TODO F4
    if binding == "Y":
        return copies * BINDING_RATE
    else:
        return 0



def order_total(subtotal, discount, binding_cost):
    """Return the order total: subtotal − discount + binding cost."""
    # TODO F5
    return subtotal - discount + binding_cost
    


def price_order(pages, copies, mode, binding):
    """Price a whole order by CALLING the five helper functions above.

    Return a tuple in this order:
        (printed, subtotal, discount, binding_cost, total)

    The caller can unpack it in one line:
        printed, subtotal, discount, binding_cost, total = price_order(...)
    """
    # TODO F6: call printed_pages, printing_subtotal, bulk_discount,
    # binding_charge and order_total, then return the five results as a tuple.
    printed = printed_pages(pages, copies)
    subtotal =printing_subtotal(printed, mode)
    discount=bulk_discount(subtotal, printed)
    binding_cost = binding_charge(copies, binding)
    total = order_total(subtotal, discount, binding_cost)

    return printed ,subtotal, discount, binding_cost, total

