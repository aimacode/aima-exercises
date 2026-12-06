The game is zero-sum and symmetric. With rows for the first player's choice, columns for the second's, and payoffs to the first player (+1 win, −1 loss, 0 tie):

| | R | P | S | F | W |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **R** | 0 | −1 | +1 | −1 | +1 |
| **P** | +1 | 0 | −1 | −1 | +1 |
| **S** | −1 | +1 | 0 | −1 | +1 |
| **F** | +1 | +1 | +1 | 0 | −1 |
| **W** | −1 | −1 | −1 | +1 | 0 |

Since the game is symmetric, its value is 0, and a mixed strategy is an equilibrium strategy if it guarantees an expected payoff of at least 0 against every pure strategy of the opponent. By symmetry among rock, paper and scissors, try $p$ for each of them and $f$, $w$ for fire and water, with $3p+f+w=1$. The expected payoff of each pure reply against this mix is
- R (and likewise P and S) earns $p(0-1+1) - f + w = w - f$;
- F beats R, P and S and loses to W, so F earns $3p - w$;
- W loses to R, P and S and beats F, so W earns $f - 3p$.

The mix is an equilibrium if none of these is positive: $w \le f$, $3p \le w$, $f \le 3p$, which together force $f = w = 3p$. With $3p+f+w=1$ this gives

$$p = \tfrac19, \qquad f = w = \tfrac13,$$

i.e., play rock, paper and scissors with probability $1/9$ each, and fire and water with probability $1/3$ each. Every pure strategy then earns exactly 0 against it, so the value of the game is 0. Solving the linear program of the game confirms that this is the unique equilibrium strategy.

Intuitively, fire is the strongest single move (it beats three of the five), but water exists only to beat fire; the equilibrium therefore plays fire and its only counter, water, as often as the whole rock–paper–scissors block together.
