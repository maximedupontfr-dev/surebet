# surebet

Small Python command-line tool that checks whether a set of decimal odds contains an arbitrage, and splits the stake so the payout is the same whichever outcome wins. No dependencies.

```
python surebet.py 100 2.10 2.05
```

The first number is the total stake, the others are the odds for each possible outcome.

It does not fetch odds or place bets, and it ignores bookmaker limits, fees and odds that move between bets.

MIT license.
