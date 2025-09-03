import pytest
from bowling_game import BowlingGame

def test_tenth_spare_then_7():
    g = BowlingGame()
    for _ in range(9):
        g.roll(0); g.roll(0)
    g.roll(5); g.roll(5); g.roll(7)
    assert g.score() == 17  # 10 + 7

def test_tenth_strike_3_4():
    g = BowlingGame()
    for _ in range(9):
        g.roll(0); g.roll(0)
    g.roll(10); g.roll(3); g.roll(4)
    assert g.score() == 17

def test_tenth_strike_strike_7():
    g = BowlingGame()
    for _ in range(9):
        g.roll(0); g.roll(0)
    g.roll(10); g.roll(10); g.roll(7)
    assert g.score() == 27

def test_perfect_game():
    g = BowlingGame()
    for _ in range(12):
        g.roll(10)
    assert g.score() == 300
