# Acceptance scenarios — Stage 2

Stage 2 must reproduce Stage 1 behaviour exactly, so the end-to-end scenarios
below are unchanged. Run each numbered scenario from a fresh program unless told
to continue. Inputs are entered one line at a time; do not type the commas.
Check numeric results against the labels in `../BUSINESS_RULES.md`.

## Part A — program behaviour (same as Stage 1)
| # | Input sequence | Expected result |
|---|---|---|
| 1 | `2, 0` | Both summaries show 0 orders, 0 pages, KES 0 |
| 2 | `1, 2, 3, B, N, 0` | Pages 6; printing 60; discount 0; binding 0; total 60; exactly 3 labels |
| 3 | `1, 99, 1, B, N, 0` | Printing 990; discount 0; total 990 |
| 4 | `1, 100, 1, B, N, 0` | Printing 1000; discount 100; total 900 |
| 5 | `1, 25, 4, B, Y, 0` | Pages 100; printing 1000; discount 100; binding 200; total 1100 |
| 6 | `1, 10, 2, c, y, 0` | Printing 600; discount 0; binding 100; total 700 |
| 7 | `1, 500, 100, C, Y, 0` | Pages 50000; printing 1500000; discount 150000; binding 5000; total 1355000 |
| 8 | `1, 0, 501, 1, 0, 101, 1, X, b, X, n, 0` | Each invalid field retried; one order, one page, total 10; one label |
| 9 | `9, 2, 0` | Invalid menu choice reported; no order created; zero summary |
| 10 | `1, 2, 3, B, N, 1, 25, 4, B, Y, 2, 2, 0` | Both orders processed; every summary shows 2 orders, 106 pages, KES 1160 |

Stage 2 still assumes integer text at numeric prompts; a crash on `abc` is not a
Stage 2 failure.

## Part B — function-level checks (new this stage)
Because `pricing` functions are pure, you can check them directly. Call each
function and confirm the returned value — no menu, no typing.

| # | Call | Expected return |
|---|---|---|
| B1 | `printed_pages(2, 3)` | `6` |
| B2 | `printing_subtotal(6, "B")` | `60` |
| B3 | `printing_subtotal(6, "C")` | `180` |
| B4 | `bulk_discount(990, 99)` | `0` (below threshold) |
| B5 | `bulk_discount(1000, 100)` | `100` (integer `// 10`) |
| B6 | `binding_charge(4, "Y")` | `200` (per copy) |
| B7 | `binding_charge(4, "N")` | `0` |
| B8 | `price_order(25, 4, "B", "Y")` | `(100, 1000, 100, 200, 1100)` |
| B9 | `price_order(500, 100, "C", "Y")` | `(50000, 1500000, 150000, 5000, 1355000)` |

`solution/check_pricing.py` runs B1–B9 automatically: `python check_pricing.py`
prints a single pass line and exits. A failed `assert` names the bad case.
