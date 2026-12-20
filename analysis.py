"""Two classic results behind the trainer, computed rather than quoted.

Run: python analysis.py      (a few seconds)

1. Optimal stopping: with k rerolls of a fair die, keep a face only if it beats
   the value of rolling again with k - 1 rerolls left.
2. Kelly betting: maximising expected wealth and maximising long-run growth are
   different goals, and betting too much loses money even with an edge.
"""
import math
import random
from fractions import Fraction
from statistics import median


def reroll_values(max_rerolls, sides=6):
    """V[k] = expected final face with k rerolls left, playing optimally."""
    values = [Fraction(sides + 1, 2)]               # no rerolls: take the roll
    for _ in range(max_rerolls):
        keep_or_roll = [max(Fraction(face), values[-1]) for face in range(1, sides + 1)]
        values.append(sum(keep_or_roll) / sides)
    return values


def keep_threshold(values, rerolls_left, sides=6):
    """Smallest face worth keeping when this many rerolls remain."""
    if rerolls_left == 0:
        return 1
    return min(face for face in range(1, sides + 1) if face >= values[rerolls_left - 1])


def growth_rate(fraction, p=0.55, odds=1.0):
    """Expected log growth per bet when staking `fraction` of wealth."""
    return p * math.log(1 + odds * fraction) + (1 - p) * math.log(1 - fraction)


def kelly_fraction(p=0.55, odds=1.0):
    return p - (1 - p) / odds


def simulate_wealth(fraction, bets=100, paths=20000, p=0.55, seed=0):
    rng = random.Random(seed)
    finals = []
    for _ in range(paths):
        wealth = 1.0
        for _ in range(bets):
            stake = fraction * wealth
            wealth += stake if rng.random() < p else -stake
        finals.append(wealth)
    return finals


def main():
    values = reroll_values(5)
    print("Reroll a fair die: value of the game with k rerolls left")
    print(f"{'Rerolls':>7} {'Value':>12} {'Decimal':>8} {'Keep a first roll of at least':>31}")
    for k, v in enumerate(values):
        print(f"{k:7} {str(v):>12} {float(v):8.4f} {keep_threshold(values, k):31}")

    p = 0.55
    kelly = kelly_fraction(p)
    print(f"\nKelly betting: win {p:.0%} of even-money bets, 100 bets, 20,000 paths, start with 1")
    print(f"{'Stake':>6} {'Growth/bet':>11} {'Expected wealth':>16} {'Median wealth':>14} {'Ends below 1':>13}")
    for f in (0.0, 0.05, kelly, 0.2, 0.3, 0.5):
        finals = simulate_wealth(f, p=p)
        below = sum(w < 1 for w in finals) / len(finals)
        label = f"{f:.0%}" + (" *" if f == kelly else "")
        expected = (1 + f * (2 * p - 1)) ** 100     # exact: each bet adds f * edge on average
        print(f"{label:>6} {growth_rate(f, p):11.5f} {expected:16.3f} "
              f"{median(finals):14.3f} {below:13.1%}")
    print("* Kelly stake = p - (1 - p) / odds")


if __name__ == "__main__":
    main()
