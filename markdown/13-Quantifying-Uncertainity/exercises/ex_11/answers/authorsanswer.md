**a.** To compute the expected payback for the machine, we determine the probability for each winning outcome, multiply it by the amount that would be won in that instance, and sum all possible winning combinations. Since each symbol is equally likely, the first four cases have probability $(1/4)^3 = 1/64$.

However, in the case of computing winning probabilities for cherries, we must only consider the highest paying case, so we must subtract the probability for dominating winning cases from each subsequent case (e.g., in the case of two cherries, we subtract off the probability of getting three cherries):

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:left">cherry/cherry/?</td><td style="padding:2px 8px; text-align:left">$3/64 = (1/4)^2 - 1/64$</td></tr>
  <tr><td style="padding:2px 8px; text-align:left">cherry/?/?</td><td style="padding:2px 8px; text-align:left">$12/64 = (1/4)^1 - 3/64 - 1/64$</td></tr>
</table>

The expectation is therefore

$$20\cdot 1/64 + 15\cdot 1/64 + 5\cdot 1/64 + 3\cdot 1/64 + 2\cdot 3/64 + 1\cdot 12/64 = 61/64.$$

Thus, the expected payback percentage is 61/64 (which is less than 1 as we would expect of a slot machine that was actually generating revenue for its owner).

**b.** We can tally up the probabilities we computed in the previous section, to get

$$1/64 + 1/64 + 1/64 + 1/64 + 3/64 + 12/64 = 19/64.$$

Alternatively, we can observe that we win if either all symbols are the same (denote this event $S$), or if the first symbol is cherry (denote this event $C$). Then applying the inclusion-exclusion identity for disjunction:

$$P(S \vee C) = P(S) + P(C) - P(S\wedge C) = (1/4)^2 + 1/4 - 1/64 = 19/64.$$

**c.** Using a simple Python simulation, we find a mean of about 210, and a median of 21. This shows the distribution of number of plays is heavy tailed: most of the time you run out of money relatively quickly, but occasionally you last for thousands of plays.

```python
import random

def trial():
        funds = 10
        plays = 0
        while funds >= 1:
                funds -=1
                plays += 1
                slots = [random.choice(
                          ["bar", "bell", "lemon", "cherry"])
                         for i in range(3)]
                if slots[0] == slots[1]:
                        if slots[1] == slots[2]:
                                num_equal = 3
                        else:
                                num_equal = 2
                else:
                        num_equal = 1
                if slots[0] == "cherry":
                        funds += num_equal
                elif num_equal == 3:
                        if slots[0] == "bar":
                                funds += 20
                        elif slots[0] == "bell":
                                funds += 15
                        else:
                                funds += 5
        return plays

def test(trials):
        results = [trial() for i in range(trials)]
        mean = sum(results) / float(trials)
        median = sorted(results)[trials//2]
        print("%s trials: mean=%s, median=%s" % (trials, mean, median))

test(10000)
```
