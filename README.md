# Probability & Expected Value Games Engine

An interactive decision trainer that scores the quality of probabilistic choices separately from their random outcomes.

## Overview

A good decision can lose money and a poor decision can get lucky. This program explores that distinction using three small, fully enumerable probability games.

## Games

| Game | Decision |
|---|---|
| Last roll | Keep the current die face or reroll once. |
| Dice ticket | Take certain points or accept a payoff contingent on the sum of two dice. |
| One counter missing | Take certain points or draw from a bag after observing one removed counter. |

## Method

For equally likely outcomes, expected value is the sum of the payouts divided by the number of outcomes. The program enumerates the outcomes (including repeated payouts), calculates the cash and risky alternatives, then scores the foregone EV as max(cash EV, play EV) − chosen EV. It tracks realized points separately from the number of EV-optimal choices.

## Run

```bash
python ev_games.py
python ev_games.py --seed 7 --rounds 3
```

Enter `1` to take the certain payout, `2` to play, or `q` to stop. The same seed and choices reproduce the same session.

## Reproduced example

Seed 7, three rounds, choices `1`, `2`, `1`: 24 realized points, 2/3 best-EV decisions, and 6.57 total expected points foregone. See the complete transcript in `results/example_run.txt`.

A six-sided die reroll has EV 3.5; accepting an initial face of 1 would forgo 2.5 expected points. Realized results do not change which action had the larger expectation at the time of decision.

## Limitations and next steps

The trainer assumes a risk-neutral objective and equal-probability enumerated outcomes. It does not model bankroll constraints, risk aversion or repeated wealth effects. Extensions could introduce Bayesian updating, Kelly sizing and expected utility.

## Requirements and files

Python 3.9+; no third-party dependencies are required.

- `ev_games.py` — original project implementation.
- `requirements.txt` — dependency notes.
- `results/` — outputs from the example run, including [terminal output](results/example_run.txt).

The example was rerun using the bundled source. This is a research/educational project; it is not a production system.
