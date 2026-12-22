**a.** Yes, this will find a plan whenever the normal SATplan finds a plan no longer than $T_{max}$.

**b.** This will not cause SATPlan to return an incorrect solution, but it might lead to plans that, for example, achieve and unachieve the goal several times.

**c.** There is no simple and clear way to induce WalkSAT to find short solutions, because it has no notion of the length of a plan&mdash;the fact that the problem is a planning problem is part of the encoding, not part of WalkSAT. But if we are willing to do some rather brutal surgery on WalkSAT, we can achieve shorter solutions by identifying the variables that represent actions and (1) tending to randomly initialize the action variables (particularly the later ones) to false, and (2) preferring to randomly flip an earlier action variable rather than a later one.
