# Defect Log

## BG-001 — Tenth frame not scored
- **Steps:** Roll games relying on 10th-frame bonuses; totals off.
- **Expected:** 10 frames scored with correct 10th bonuses.
- **Actual:** Original implementation iterated only 9 frames.
- **Root cause:** Loop bounded incorrectly; bonus indexing unsafe.
- **Fix:** Full 10-frame loop with guarded bonus indexing and completion detection.
- **Tests:** `test_tenth_spare_then_7`, `test_tenth_strike_3_4`, `test_tenth_strike_strike_7`, `test_perfect_game`.

## BG-002 — Open frame adds only first roll
- **Steps:** Open frames show too-low totals.
- **Expected:** Sum of both rolls for open frame.
- **Actual:** Only first roll added.
- **Fix:** `_sum_two()` used for open-frame branch; index validation.
- **Tests:** `test_all_ones`, core mixed scenarios.

## BG-003 — Illegal inputs not rejected
- **Steps:** Roll -1 pins, 11 pins, or 8 then 5 in same (non-strike) frame.
- **Expected:** Validation errors.
- **Actual:** No validation previously.
- **Fix:** Range check; per-frame total guard (frames 1..9); disallow extra rolls post-complete; raise if scoring mid-game.
- **Tests:** `test_negative_pins_rejected`, `test_more_than_ten_pins_rejected`, `test_frame_sum_over_ten_without_strike_rejected`, `test_no_extra_rolls_after_game_complete`, `test_scoring_requires_complete_game`.
