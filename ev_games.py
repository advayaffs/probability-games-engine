"""Play five EV decisions: python ev_games.py
Repeat a session: python ev_games.py --seed 7
"""

import argparse
import random
from dataclasses import dataclass
from statistics import mean


@dataclass
class Offer:
    name: str
    rules: str
    cash: int
    # Each entry is one equally likely outcome. Repeated payouts keep their weight.
    payouts: list
    reasoning: str


def reroll(rng):
    first = rng.randint(1, 6)
    return Offer("Last roll", "Keep your die or roll once more and take the new face.",
                 first, list(range(1, 7)), "The six possible faces sum to 21.")


def dice_ticket(rng):
    target = rng.randint(7, 11)
    prize = 36
    payouts = []
    for first in range(1, 7):
        for second in range(1, 7):
            payouts.append(prize if first + second >= target else 0)
    wins = payouts.count(prize)
    return Offer("Dice ticket", f"Two fair dice pay {prize} points if their sum is "
                 f"at least {target}. Otherwise they pay 0.",
                 rng.randint(1, 22), payouts,
                 f"{wins} of the 36 ordered rolls win. Each win pays {prize}.")


def bag_draw(rng):
    red = rng.randint(2, 6)
    blue = rng.randint(2, 6)
    prize = 12
    seen = rng.choice(["red"] * red + ["blue"] * blue)
    rules = (f"A bag held {red} red and {blue} blue counters. One {seen} counter "
             f"was removed. Draw one of the rest: red pays {prize}, blue pays 0.")
    if seen == "red":
        red -= 1
    else:
        blue -= 1
    return Offer("One counter missing", rules, rng.randint(2, 10),
                 [prize] * red + [0] * blue,
                 f"After the removal, {red} of the {red + blue} remaining counters are red.")


GAMES = [reroll, dice_ticket, bag_draw]


def play(offer, rng):
    print(f"\n{offer.name}\n{offer.rules}")
    print(f"1. Take {offer.cash} points for sure\n2. Play")
    while True:
        choice = input("Your choice [1/2, q to finish]: ").strip().lower()
        if choice in ("1", "2", "q"):
            break
        print("Enter 1, 2 or q.")
    if choice == "q":
        return None

    play_ev = mean(offer.payouts)
    picked_ev = offer.cash if choice == "1" else play_ev
    points = offer.cash if choice == "1" else rng.choice(offer.payouts)
    missed = max(offer.cash, play_ev) - picked_ev
    print(offer.reasoning)
    print(f"Play EV = {sum(offer.payouts)}/{len(offer.payouts)} = {play_ev:.2f}. "
          f"Cash EV = {offer.cash}.")
    print(f"You scored {points}. Expected points left on the table: {missed:.2f}.")
    return points, missed


def main():
    parser = argparse.ArgumentParser(description="Choose the higher expected payout.")
    parser.add_argument("--seed", type=int, help="replay the same session with the same choices")
    parser.add_argument("--rounds", type=int, default=5)
    args = parser.parse_args()
    if args.rounds < 1:
        parser.error("--rounds must be at least 1")
    rng = random.Random(args.seed)
    deck = []
    score = optimal = played = 0
    missed = 0.0
    for turn in range(1, args.rounds + 1):
        if not deck:
            deck = GAMES.copy()
            rng.shuffle(deck)
        make_offer = deck.pop()
        print(f"\nRound {turn}/{args.rounds}")
        result = play(make_offer(rng), rng)
        if result is None:
            break
        points, gap = result
        played += 1
        score += points
        optimal += int(gap == 0)
        missed += gap
    print(f"\nScore: {score} points | Best-EV choices: {optimal}/{played} "
          f"| Total EV missed: {missed:.2f}")


if __name__ == "__main__":
    main()
