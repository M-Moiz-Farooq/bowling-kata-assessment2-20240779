# Test Plan — Bowling Game

## Objective
Verify correctness of ten-pin bowling scoring (all 10 frames including 10th-frame bonuses), input validation, and stability under edge cases. Produce evidence via automated unit tests.

## Scope
- **In-scope:** single-player backend API (`roll(pins:int)`, `score():int`), strikes/spares/open frames, 10th-frame bonus logic, input validation, game-complete rules.
- **Out-of-scope:** GUI, persistence, multiplayer orchestration.

## Risks
- Off-by-one errors in frame indexing (especially 10th).
- Misapplied bonuses for consecutive strikes.
- Illegal frame sums (>10) not blocked in frames 1–9.
- Allowing extra rolls after game complete.
- Scoring called before enough bonus rolls exist.

## Strategy
- **Unit testing** with `pytest`. Black-box scenarios implemented from the business rules.
- **Test-first debugging**: write failing test → fix → keep green. Add regression tests.
- **Equivalence & boundaries**: 0/10 pins, spare boundary (=10), 10th-frame bonus boundaries.

## Entry / Exit
- **Entry:** code importable; tests runnable.
- **Exit:** all planned tests pass; no open P1/P2 defects; docstrings written; docs generated.

## Coverage Matrix
| Area | Cases |
|---|---|
| Core scoring | Gutter (0), All ones, Single spare, Single strike, Double strike, Turkey |
| 10th frame | Spare+bonus, Strike+two, Strike+strike+N, Perfect 300 |
| Validation | Negative pins, >10 pins, frame sum >10 (non-strike), extra roll after complete, score() mid-game |
| Regression | One test per discovered bug |

## Data Sets
- Spare: `[5,5,3] + 17×0 → 16`  
- Strike: `[10,3,4] + 16×0 → 24`  
- Double: `[10,10,4,2] + 14×0 → 46`  
- Turkey + 4,2: `[10,10,10,4,2] + 12×0 → 76`  
- Perfect: `12×10 → 300`  
- 10th spare +7: `18×0 + [5,5,7] → 17`

## Tools
Python 3.10+, `pytest`, `pdoc`.

## Reporting
- `reports/defect_log.md` (steps, expected/actual, root cause, fix, linked test).
- `reports/summary_report.md` (1 page: method, findings, refactors, results, recommendations).
