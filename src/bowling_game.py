MAX_FRAMES = 10
MAX_PINS = 10

class BowlingGame:
    """Ten-pin bowling scorer.

    API:
        roll(pins: int) -> None
            Record one roll. Validates per-roll range and disallows illegal
            frame totals (frames 1..9). Disallows extra rolls after game ends.
        score() -> int
            Compute the total after all 10 frames. Raises if incomplete.
    """

    def __init__(self):
        self._rolls = []
        self._finished = False

    # ---------- Public API ----------
    def roll(self, pins: int) -> None:
        """Record a single roll (0..10)."""
        if self._finished:
            raise ValueError("Game is already complete; no more rolls allowed.")
        self._validate_single_roll(pins)
        self._rolls.append(pins)

        # Prevent illegal frame totals (>10) in frames 1..9
        if self._in_first_nine_frames():
            cur_idx = len(self._rolls) - 1
            fi = self._frame_start_index(cur_idx)
            if fi is not None:
                r1 = self._rolls[fi]
                if r1 != MAX_PINS and fi + 1 < len(self._rolls):
                    r2 = self._rolls[fi + 1]
                    if r1 + r2 > MAX_PINS:
                        self._rolls.pop()
                        raise ValueError("Illegal frame total (>10) without strike.")

        # Mark completion once 10th frame is complete
        if self._is_game_complete():
            self._finished = True

    def score(self) -> int:
        """Return the total score following standard bowling rules.

        Raises:
            ValueError: if the game is incomplete (insufficient rolls/bonuses).
        """
        score = 0
        i = 0
        for _ in range(MAX_FRAMES):
            if self._is_strike(i):
                score += 10 + self._strike_bonus(i)
                i += 1
            elif self._is_spare(i):
                score += 10 + self._spare_bonus(i)
                i += 2
            else:
                score += self._sum_two(i)
                i += 2
        return score

    # ---------- Helpers (pure) ----------
    def _is_strike(self, i: int) -> bool:
        self._require_index(i)
        return self._rolls[i] == MAX_PINS

    def _is_spare(self, i: int) -> bool:
        self._require_index(i + 1)
        return self._rolls[i] != MAX_PINS and (self._rolls[i] + self._rolls[i + 1] == MAX_PINS)

    def _strike_bonus(self, i: int) -> int:
        self._require_index(i + 2)
        return self._rolls[i + 1] + self._rolls[i + 2]

    def _spare_bonus(self, i: int) -> int:
        self._require_index(i + 2)
        return self._rolls[i + 2]

    def _sum_two(self, i: int) -> int:
        self._require_index(i + 1)
        return self._rolls[i] + self._rolls[i + 1]

    # ---------- Validation / completion logic ----------
    def _validate_single_roll(self, pins: int) -> None:
        if not isinstance(pins, int):
            raise ValueError("Pins must be an integer.")
        if pins < 0 or pins > MAX_PINS:
            raise ValueError("Pins must be between 0 and 10 inclusive.")

    def _in_first_nine_frames(self) -> bool:
        """True if we haven't completed 9 frames yet."""
        frames = 0
        i = 0
        while frames < 9 and i < len(self._rolls):
            if self._rolls[i] == MAX_PINS:
                i += 1
                frames += 1
            else:
                if i + 1 >= len(self._rolls):
                    break  # incomplete frame, still within first nine
                i += 2
                frames += 1
        return frames < 9

    def _frame_start_index(self, roll_index: int):
        """Return the start index of the frame containing roll_index (for frames 1..9)."""
        frames = 0
        i = 0
        while frames < 9 and i < len(self._rolls):
            start = i
            if self._rolls[i] == MAX_PINS:
                end = i
                i += 1
            else:
                if i + 1 >= len(self._rolls):
                    end = i  # partial frame
                    if start <= roll_index <= end:
                        return start
                    break
                end = i + 1
                i += 2
            if start <= roll_index <= end:
                return start
            frames += 1
        return None

    def _is_game_complete(self) -> bool:
        """Detect if 10 frames are fully rolled (incl. 10th bonuses)."""
        frames = 0
        i = 0
        # consume first 9 frames
        while frames < 9:
            if i >= len(self._rolls):
                return False
            if self._rolls[i] == MAX_PINS:
                i += 1
            else:
                if i + 1 >= len(self._rolls):
                    return False
                i += 2
            frames += 1
        # 10th frame
        if i >= len(self._rolls):
            return False
        if i + 1 >= len(self._rolls):
            return False
        r1 = self._rolls[i]
        r2 = self._rolls[i + 1]
        if r1 == MAX_PINS or r1 + r2 == MAX_PINS:
            return (i + 2) < len(self._rolls)  # needs 3rd roll
        return True  # open frame: exactly two

    def _require_index(self, idx: int) -> None:
        if idx >= len(self._rolls):
            raise ValueError("Insufficient rolls to compute score (game not complete).")

