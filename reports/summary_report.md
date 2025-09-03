# Summary Report — Assessment 2 (Bowling Game)

**Student:** <Your Name / ID>  
**Repository:** <link>  

## Method
Designed a focused pytest suite from business rules; used red→green→refactor to identify and fix defects; added docstrings and generated API docs with `pdoc`.

## Findings
- 10th frame not scored; bonus access unsafe.
- Open frames counted only first roll.
- Missing validation allowed impossible states (negative pins, >10 pins, 8+5 in a non-strike frame, scoring mid-game).
All issues fixed and locked by tests.

## Refactoring
- Helpers: `_is_strike`, `_is_spare`, `_strike_bonus`, `_spare_bonus`, `_sum_two`.
- Validation/completion extracted; constants `MAX_FRAMES`, `MAX_PINS`.
- Main loop is simple, readable, and safe.

## Results
- All tests pass: core scoring, tenth-frame variants, and validation.
- Perfect game = 300; all spares = 150; mixed scenarios match expected.
- Docs generated in `docs/` (pdoc output).

## Recommendations
- Add property-based tests (Hypothesis) to fuzz roll sequences.
- Add coverage + CI workflow (`pytest -q`) on push.
- Next: multiplayer wrapper & GUI once backend is proven.
