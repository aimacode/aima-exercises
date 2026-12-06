Label the entries as

| | $x, y$ | $x, \lnot y$ | $\lnot x, y$ | $\lnot x, \lnot y$ |
|---|---|---|---|---|
| $z$ | $a$ | $c$ | $e$ | $g$ |
| $\lnot z$ | $b$ | $d$ | $f$ | $h$ |

i.e., $a = P(x, y, z)$, $b = P(x, y, \lnot z)$, $c = P(x, \lnot y, z)$, $d = P(x, \lnot y, \lnot z)$, $e = P(\lnot x, y, z)$, $f = P(\lnot x, y, \lnot z)$, $g = P(\lnot x, \lnot y, z)$, $h = P(\lnot x, \lnot y, \lnot z)$. Conditional independence of $X$ and $Y$ given $Z$ is $P(X, Y \mid Z) = P(X \mid Z) P(Y \mid Z)$ for all values, which, multiplying by $P(z)^{2}$, gives for $Z = \mathit{true}$ the four equations

$$
a(a + c + e + g) = (a + c)(a + e), \quad c(a + c + e + g) = (a + c)(c + g),
$$

$$
e(a + c + e + g) = (e + g)(a + e), \quad g(a + c + e + g) = (e + g)(c + g),
$$

and four similar ones with $b, d, f, h$ for $Z = \mathit{false}$, eight equations in all. Expanding the first, $a(a + c + e + g) - (a + c)(a + e) = ag - ce$, and each of the other three equations of the same value of $Z$ reduces, in the same way, to $ag - ce = 0$ or to $ce - ag = 0$. Hence the eight equations are equivalent to the two nonredundant ones

$$
a g = c e, \qquad b h = d f,
$$

which say that the $2 \times 2$ table of $X$ and $Y$ has rank one for each value of $Z$. The two are independent of each other (one involves only the entries with $z$ and the other only those with $\lnot z$), and neither follows from the sum-to-one constraint; so there are 2 nonredundant equations. (If $P(z) = 0$ the equations for that value hold trivially, since all four entries are zero.)
