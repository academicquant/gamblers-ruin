# Gambler's ruin in Python: win probability and expected duration, checked three ways

You start with k units and bet one unit at a time with probability p of winning each bet, and you stop as soon as you either reach N or go broke. I think you're quite likely to get this in a quant interview, and when you do the follow-up is nearly always "and how long does it last on average?", so I've put both answers here next to tests you can run yourself.

`win_probability(k, N, p)` gives you the chance of reaching N before you hit zero. In a fair game that's simply k/N, and when the game isn't fair it's (1 − r^k)/(1 − r^N) where r is (1 − p)/p. `expected_duration(k, N, p)` gives the expected number of bets before the game ends, and for a fair game it comes out as k(N − k). That means starting at 10 with a target of 20 takes 100 bets on average, and that even starting at 1 with a target of 100 takes 99 of them.

The thing I find most useful to show people is how hard a small edge bites over a long game. Red on a single-zero roulette wheel wins 18 times in 37, which doesn't look much different from a half when you first see it. However, if you try to turn 10 units into 20 a unit at a time you'll only manage it about 37% of the time, and if you try to turn 50 into 100 the chance goes down to about 6%.

`exact_table(N, p)` solves the two recurrences directly with Python's fractions so that nothing is rounded anywhere, and `simulate` plays the game out for you if you'd rather watch it happen.

```python
from ruin import win_probability, expected_duration

win_probability(10, 20, 0.5)       # 0.5
expected_duration(10, 20, 0.5)     # 100
win_probability(50, 100, 18 / 37)  # 0.0628
```

## Tests

`python3 -m unittest test_ruin` runs 5 checks and you'll only need the standard library for them. I didn't want to trust the closed forms on their own, so the tests compare them with the exact fraction answer at every starting point for a few values of p and then with 20,000 games simulated on a fixed seed. If you change a formula and get a sign wrong you'll find out straight away.

## More practice

There are more probability interview questions with worked answers (gambler's ruin included) here: https://academicquant.co.uk/quant-questions-probability?utm_source=github&utm_medium=post&utm_campaign=github-gamblers-ruin

MIT licence.
