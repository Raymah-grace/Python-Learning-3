# Stage 2 lab — functions and modules

## Your tools today
Everything from Stage 1, plus: `def`, `return`, function **parameters** and
**arguments**, docstrings, returning several values as a **tuple** and
**unpacking** them (`a, b = f()`), `import`, calling a function from another
module (`pricing.price_order(...)`), the `in` test on a string
(`choice in "BC"`), the `while True:` + `return` pattern, and the
`if __name__ == "__main__":` guard. The scaffold demonstrates each one.

Do **not** introduce lists, dictionaries, classes or exception handling yet.
Numeric prompts still assume integer text (recovering from `abc` is a later
stage, exactly as in Stage 1).

## The big idea
In Stage 1 all the logic sat in one long `while` block. A function lets you give
a piece of that logic a **name**, feed it **arguments**, and get back a
**result** — so you can call it again instead of copying it. A module is just a
`.py` file full of related functions you `import`. Your job this stage is to
move Stage 1's working logic into the right module, written **once**.

## Before coding — 10 minutes
1. In Stage 1 you wrote almost the same validation loop twice (pages, copies).
   What single function could serve both? What arguments would it need?
2. `pricing.printing_subtotal(printed, mode)` returns a number but never prints.
   Why must a pricing function avoid `print` and `input`?
3. Which values belong to one order (reset each time) and which belong to the
   session (survive across orders)? Which function should own each?
4. Trace `price_order(25, 4, "B", "Y")` by hand. What tuple comes back?

## Implementation — approximately 80 minutes
Complete one module at a time, in this order. Each TODO id is marked in the file.

### `pricing.py` — pure calculation (returns numbers)
| TODO | Task | Evidence |
|---|---|---|
| F1 | `printed_pages(pages, copies)` returns pages × copies | `printed_pages(2, 3)` → 6 |
| F2 | `printing_subtotal(printed, mode)` picks the rate with if/else | B·6 → 60; C·6 → 180 |
| F3 | `bulk_discount(subtotal, printed)` — 10% via `// 10` at ≥ 100 pages | 99 pages → 0; 100 pages → subtotal // 10 |
| F4 | `binding_charge(copies, binding)` — KES 50 **per copy** when `Y` | 4 copies Y → 200; N → 0 |
| F5 | `order_total(subtotal, discount, binding_cost)` | 1000 − 100 + 200 → 1100 |
| F6 | `price_order(...)` **calls** F1–F5 and returns their five results as a tuple | one call returns `(100, 1000, 100, 200, 1100)` |

### `prompts.py` — validated input (returns a clean value)
| TODO | Task | Evidence |
|---|---|---|
| P1 | `read_int_in_range(prompt, low, high)` loops until in range, then returns | rejects 0 then accepts 1; **reused** for pages and copies |
| P2 | `read_choice(prompt, valid)` normalises with `.strip().upper()`, returns a letter in `valid` | rejects `X` then accepts lowercase `b`; reused for mode and binding |
| P3 | `read_menu_choice()` prints the menu and returns the raw choice | returns `"1"`, `"2"`, `"0"` or anything else |

### `receipt.py` — output (prints, never calculates)
| TODO | Task | Evidence |
|---|---|---|
| R1 | `print_receipt(...)` prints the five labelled lines from BUSINESS_RULES.md | five numeric lines, exact labels |
| R2 | `print_labels(copies)` — `Copy i of n` with a for loop | exactly three labels for three copies |
| R3 | `print_summary(orders, pages, revenue)` prints the three summary lines | read-only; changes no totals |

### `main.py` — orchestration (connects the modules)
| TODO | Task | Evidence |
|---|---|---|
| M1–M4 | `run_order()` reads fields via `prompts`, prices via `pricing.price_order`, shows output via `receipt` | one order produces receipt + labels |
| M5 | `run_order()` **returns** `(printed, total)` and touches no session totals | totals stay in `main()` |
| M6 | `main()` adds the returned values to the three accumulators **exactly once** | two orders counted once each |

Keep input validation inside `prompts`, calculation inside `pricing`, and
accumulator updates inside `main()`. Ask the lecturer for a hint before using a
concept that has not been taught.

## Review — 20 minutes
Run every scenario in `ACCEPTANCE.md` and record actual results and pass/fail —
the behaviour must match Stage 1 exactly. For any failure, include the corrected
reasoning and rerun evidence.

## Submission — 10 minutes
Submit the four files, the scenario evidence and a reflection of about 150 words:
- Why does `read_int_in_range` belong in `prompts` and not in `pricing`?
- Where did Stage 1 repeat code, and which function removed the repetition?
- What does `run_order()` **return**, and why does it not change the session
  totals itself?
- A classmate puts the accumulator updates inside `run_order()`. What goes wrong?

Keep a copy of your completed folder named `checkpoint_02` before the next lesson.

## Optional challenge, only after core completion
Write your own `check_pricing.py` that calls `pricing.price_order` for the
acceptance rows and `assert`s each returned tuple — no keyboard input. Then add
an order **preview** and a `Y/N` confirmation function in `prompts`; a declined
order must change no session totals. Document the extra prompt, since automated
instructor inputs target the core workflow.
