import random
from fractions import Fraction

import pytest

from analysis import growth_rate, kelly_fraction, keep_threshold, reroll_values, simulate_wealth
from ev_games import bag_draw, dice_ticket, reroll


def test_reroll_values_match_hand_calculation():
    v = reroll_values(2)
    assert v[0] == Fraction(7, 2)
    assert v[1] == Fraction(17, 4)        # keep 4, 5, 6; reroll 1, 2, 3
    assert v[2] == Fraction(14, 3)        # keep 5, 6 against 17/4
    assert [keep_threshold(v, k) for k in range(3)] == [1, 4, 5]


def test_kelly_stake_maximises_growth():
    p = 0.55
    grid = [i / 1000 for i in range(0, 900)]
    best = max(grid, key=lambda f: growth_rate(f, p))
    assert best == pytest.approx(kelly_fraction(p), abs=1e-3)
    assert growth_rate(2 * kelly_fraction(p), p) < 0.0002   # twice Kelly grows about zero


def test_simulated_wealth_is_reproducible_and_never_negative():
    a = simulate_wealth(0.3, bets=50, paths=200, seed=4)
    assert a == simulate_wealth(0.3, bets=50, paths=200, seed=4)
    assert min(a) > 0


@pytest.mark.parametrize("seed", range(20))
def test_offers_enumerate_equally_likely_outcomes(seed):
    rng = random.Random(seed)
    assert sum(reroll(rng).payouts) / 6 == 3.5
    ticket = dice_ticket(rng)
    target = int(ticket.rules.split("at least ")[1].split(".")[0])
    wins = sum(a + b >= target for a in range(1, 7) for b in range(1, 7))
    assert sum(ticket.payouts) == 36 * wins and len(ticket.payouts) == 36
    bag = bag_draw(rng)
    red_left = bag.payouts.count(12)
    assert f"{red_left} of the {len(bag.payouts)} remaining counters are red" in bag.reasoning
