# CampusPrint — Stage 2: functions and modules

This stage continues the same print-shop assistant. Stage 1 proved you can make
the program behave correctly with selection and iteration. Stage 2 keeps **every
behaviour identical** but rebuilds the program out of **functions** living in
separate **modules**, so the logic can be named, reused and tested.

The business rules do not change between stages. Read `../BUSINESS_RULES.md`
once more — the pricing, validation and output rules it describes are what your
functions must honour.

## How to run

From inside this `stage2` folder:

```
python main.py
```

Use `python3` or `py` if `python` is not found. There are no packages to install.

`main.py` imports three modules you will complete:

| Module | Responsibility | Rule of thumb |
|---|---|---|
| `pricing.py` | calculate money | **returns** numbers, never `input`/`print` |
| `prompts.py` | read valid input | asks until valid, then **returns** a clean value |
| `receipt.py` | show output | **prints** lines, never calculates |

`main.py` itself only connects these modules and holds the session totals.

## What to submit

Submit the four completed files (`pricing.py`, `prompts.py`, `receipt.py`,
`main.py`), your completed `ACCEPTANCE.md` evidence, and a short `reflection.md`
(about 150 words — questions are in `TASKS.md`). Never submit real customer
information; all examples are fictional orders.

The `solution/` folder is the lecturer's reference and includes
`check_pricing.py`, which verifies the pricing functions against the acceptance
numbers without any keyboard input — a demonstration of why pure functions are
easy to test.
