The simple reflex agent of the two-square world is "$Suck$ if the current square is dirty, otherwise move to the other square". With the performance measure of the book (one point for each clean square after each time step, over 1000 steps, no cost for moving), there are 8 initial configurations: the dirt of $A$ and of $B$ (4 combinations) times the 2 starting locations.

| $A$ | $B$ | Start | Actions until both clean | Score |
|---|---|---|---|---|
| Clean | Clean | $A$ | none | 2000 |
| Clean | Clean | $B$ | none | 2000 |
| Clean | Dirty | $A$ | $Right$, $Suck$ | 1999 |
| Clean | Dirty | $B$ | $Suck$ | 2000 |
| Dirty | Clean | $A$ | $Suck$ | 2000 |
| Dirty | Clean | $B$ | $Left$, $Suck$ | 1999 |
| Dirty | Dirty | $A$ | $Suck$, $Right$, $Suck$ | 1998 |
| Dirty | Dirty | $B$ | $Suck$, $Left$, $Suck$ | 1998 |

The agent loses one point for each step after which a square is still dirty. Since a dirty starting square is cleaned in the first step, only the other square can cost points: one for the step spent moving there, plus one if the first step had to be spent sucking. After both squares are clean the agent keeps moving back and forth, which here costs no points (it would with a penalty on movements, cf. Exercise 2.13). The overall average score is

$$\frac{4\cdot 2000 + 2\cdot 1999 + 2\cdot 1998}{8} = \frac{15994}{8} = 1999.25.$$
