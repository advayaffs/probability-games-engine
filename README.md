# Probability and expected value: a decision trainer and two classic results

**Question.** A good decision can lose and a bad one can win. How do you score the decision rather than the luck, and when is maximising expected value the wrong goal?

**Answer.** The trainer scores each choice by the expected value it gave up, whatever the dice did. The analysis then shows where expected value misleads. With a 55% edge on even-money bets, staking 30% of your wealth each time raises expected wealth to 19 times the start over 100 bets, yet 69% of players end up losing money. The Kelly stake of 10% grows wealth fastest over time.

## 1. The trainer

Each round offers a sure number of points or a gamble. You choose, and the program shows the expected value of each option and how much you gave up.

| Game | Decision |
|---|---|
| Last roll | Keep your die face, or roll once more and take the new face. |
| Dice ticket | Take sure points, or get 36 points if two dice sum to at least a target. |
| One counter missing | Take sure points, or draw from a bag after one counter of a known colour was removed. |

Example (seed 7, choices 1, 2, 1): 24 points scored, 2 of 3 best choices, 6.57 expected points given up. In the third round, taking 2 sure points instead of an 8.57-point draw was the mistake, whatever the draw would have shown.

## 2. When should you stop rerolling?

You roll a fair die and may reroll up to k times, keeping the last roll. Each value is found by working backwards: keep a face only if it beats the value of rolling again.

| Rerolls left | Game value | Keep a first roll of at least |
|---:|---:|---:|
| 0 | 7/2 = 3.50 | any |
| 1 | 17/4 = 4.25 | 4 |
| 2 | 14/3 = 4.67 | 5 |
| 3 | 89/18 = 4.94 | 5 |
| 5 | 1709/324 = 5.27 | 6 |

With one reroll left, rolling again is worth 3.5, so you keep 4, 5 and 6. The game is then worth (4 + 5 + 6 + 3 x 3.5) / 6 = 17/4. This is the simplest case of optimal stopping, the same idea behind when to exercise an American option.

## 3. How much should you bet?

You win 55% of even-money bets and stake a fixed share of your wealth on each of 100 bets. Expected wealth is exact; the rest comes from 20,000 simulated paths.

| Stake | Growth per bet | Expected wealth | Median wealth | Ends below start |
|---:|---:|---:|---:|---:|
| 5% | 0.0037 | 1.65 | 1.46 | 24% |
| **10% (Kelly)** | **0.0050** | 2.71 | **1.65** | 31% |
| 20% | -0.0001 | 7.25 | 0.99 | 54% |
| 30% | -0.0162 | 19.22 | 0.20 | 69% |
| 50% | -0.0889 | 131.50 | 0.00 | 96% |

Expected wealth keeps rising with the stake because a few lucky paths become enormous. The typical player does worst at high stakes, since a loss of 50% needs a gain of 100% to recover. The Kelly stake, p - (1 - p) = 10%, maximises the growth rate. Twice Kelly grows at about zero, and anything beyond that shrinks your wealth despite the edge.

## Run

```bash
python ev_games.py                  # play five rounds
python ev_games.py --seed 7 --rounds 3
python analysis.py                  # both tables, under a second
pip install pytest && pytest -q
```

The tests check the reroll values against the hand calculation, check that the Kelly stake maximises growth, and check that every offer's outcomes and explanation agree.

Python 3.9+, standard library only.

## Limitations

The trainer assumes you care only about expected points. Real decisions also depend on risk, bankroll and repeated play, which is what the Kelly section begins to address.
