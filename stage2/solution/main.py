"""Reference solution — main.py (Stage 2). Lecturer copy.

Run from inside solution/:  python main.py
"""

import pricing
import prompts
import receipt


def run_order():
    """Collect, price and display one order; return (printed, total)."""
    pages = prompts.read_int_in_range("Pages per copy: ", 1, 500)
    copies = prompts.read_int_in_range("Copies: ", 1, 100)
    mode = prompts.read_choice("Print mode B/C: ", "BC")
    binding = prompts.read_choice("Binding Y/N: ", "YN")

    printed, subtotal, discount, binding_cost, total = pricing.price_order(
        pages, copies, mode, binding
    )

    receipt.print_receipt(printed, subtotal, discount, binding_cost, total)
    receipt.print_labels(copies)
    return printed, total


def main():
    """Run the menu loop and keep the session accumulators."""
    completed_orders = 0
    session_pages = 0
    session_revenue = 0

    print("Welcome to CampusPrint")
    running = True
    while running:
        choice = prompts.read_menu_choice()

        if choice == "1":
            printed, total = run_order()
            completed_orders += 1
            session_pages += printed
            session_revenue += total
        elif choice == "2":
            receipt.print_summary(completed_orders, session_pages, session_revenue)
        elif choice == "0":
            receipt.print_summary(completed_orders, session_pages, session_revenue)
            running = False
        else:
            print("Invalid choice.")

    print("Goodbye.")


if __name__ == "__main__":
    main()
