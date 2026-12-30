"""Find arbitrage (surebet) opportunities in decimal odds and split the stake.

Usage: python surebet.py 100 2.10 2.05
"""
import sys


def margin(odds):
    """Sum of implied probabilities. Below 1 means an arbitrage exists."""
    if len(odds) < 2 or not all(1 < o < float("inf") for o in odds):
        raise ValueError("need at least two finite decimal odds above 1")
    return sum(1 / o for o in odds)


def split(total, odds):
    """Stakes that give the same payout whichever outcome wins."""
    if not 0 < total < float("inf"):
        raise ValueError("total stake must be a positive number")
    m = margin(odds)
    return [total / (o * m) for o in odds]


def main(argv):
    try:
        total, *odds = [float(a) for a in argv]
        stakes = split(total, odds)
    except ValueError as exc:
        print(f"Error: {exc}\n{__doc__}", file=sys.stderr)
        return 2
    profit = total / margin(odds) - total
    print("Arbitrage found" if profit > 0 else "No arbitrage")
    for o, s in zip(odds, stakes):
        print(f"  odds {o:g}: stake {s:.2f}")
    print(f"Result whichever outcome wins: {profit:+.2f} ({profit / total:+.2%})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
