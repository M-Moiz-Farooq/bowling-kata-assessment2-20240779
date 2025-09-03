import pytest
from bowling_game import BowlingGame

def roll_many(g, n, pins):
    for _ in range(n):
        g.roll(pins)

def roll_seq(g, seq):
    for p in seq:
        g.roll(p)

def test_gutter_game():
    g = BowlingGame()
    roll_many(g, 20, 0)
    assert g.score() == 0

def test_all_ones():
    g = BowlingGame()
    roll_many(g, 20, 1)
    assert g.score() == 20

def test_single_spare():
    g = BowlingGame()
    roll_seq(g, [5,5,3] + [0]*17)
    assert g.score() == 16

def test_single_strike():
    g = BowlingGame()
    roll_seq(g, [10,3,4] + [0]*16)
    assert g.score() == 24

def test_double_strike_then_4_2():
    g = BowlingGame()
    roll_seq(g, [10,10,4,2] + [0]*14)
    assert g.score() == 46

def test_turkey_then_4_2():
    g = BowlingGame()
    roll_seq(g, [10,10,10, 4,2] + [0]*12)
    assert g.score() == 76
