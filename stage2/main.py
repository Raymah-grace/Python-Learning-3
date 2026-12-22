"""CampusPrint, Stage 2: orchestration.

Stage 1 was one long block. Stage 2 keeps the SAME behaviour but builds the
program from functions living in three modules:

    pricing  - pure calculation (returns numbers)
    prompts  - validated keyboard input (returns clean values)
    receipt  - printing (no calculation)

main.py's only jobs are to connect those modules and to hold the session
totals. Run it from inside the stage2 folder:  python main.py

Complete TODO M1 through M6.
"""

import pricing
import prompts
import receipt


def run_order():
    """Collect one order, price it, and show its receipt and labels.

    Return the tuple (printed_pages, total) so main() can update the session
    accumulators. Do NOT change the session totals inside this function.
    """
    # TODO M1: read pages (1..500) and copies (1..100) with
    #          prompts.read_int_in_range(...)
    # TODO M2: read mode with prompts.read_choice(prompt, "BC") and
    #          binding with prompts.read_choice(prompt, "YN")
    # TODO M3: call pricing.price_order(pages, copies, mode, binding) and
    #          unpack its five returned value   s
    # TODO M4: call receipt.print_receipt(...) then receipt.print_labels(copies)
    # TODO M5: return (printed, total)
     

    pages = prompts.read_int_in_range("Enter pages: ", 1, 500)
    copies = prompts.read_int_in_range("Enter copies: ",1, 100)

    mode =prompts.read_choice("choose printing mode(B/C): ","BC")
    binding =prompts.read_choice("do you want binding(Y/N) ","YN")


    printed, subtotal, discount, binding_cost,total = pricing.price_order(pages, copies, mode, binding)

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
            # TODO M6: call run_order(); unpack its (printed, total) result and
            # add to the THREE accumulators exactly once. Keep the totals here,
            # not inside run_order().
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
