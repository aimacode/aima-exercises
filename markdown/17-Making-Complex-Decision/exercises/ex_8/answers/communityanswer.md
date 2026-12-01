**a.** Both maxima are taken over the same finite set of actions. Suppose, without loss of generality, that $\max_a f(a) \ge \max_a g(a)$, and let $a^\ast$ be an action at which $f$ attains its maximum. Since $\max_a g(a) \ge g(a^\ast)$,

$$\left|\max_a f(a) - \max_a g(a)\right| = f(a^\ast) - \max_a g(a) \le f(a^\ast) - g(a^\ast) \le \left|f(a^\ast) - g(a^\ast)\right| \le \max_a\left|f(a) - g(a)\right|\ .$$

If instead $\max_a g(a) > \max_a f(a)$, the same argument with $f$ and $g$ exchanged applies, the right-hand side being symmetric in $f$ and $g$.

**b.** The Bellman operator is $(B U)(s) = R(s) + \gamma\max_a\sum_{s'}P(s'|s,a)U(s')$, so that the rewards cancel in the difference and, with $f(a) = \sum_{s'}P(s'|s,a)U_i(s')$ and $g(a) = \sum_{s'}P(s'|s,a)U'_i(s')$,

$$\left|(B U_i - B U'_i)(s)\right| = \gamma\left|\max_a\sum_{s'}P(s'|s,a)U_i(s') - \max_a\sum_{s'}P(s'|s,a)U'_i(s')\right| \le \gamma\max_a\left|\sum_{s'}P(s'|s,a)\left(U_i(s') - U'_i(s')\right)\right|\ ,$$

where the inequality is part (a). The probabilities $P(s'|s,a)$ are nonnegative and sum to 1, so that the sum inside is an average of the differences $U_i(s') - U'_i(s')$, whose absolute value cannot exceed the largest $\left|U_i(s') - U'_i(s')\right|$; hence, for every state $s$,

$$\left|(B U_i - B U'_i)(s)\right| \le \gamma\max_{s'}\left|U_i(s') - U'_i(s')\right| = \gamma\lVert U_i - U'_i\rVert\ .$$

Taking the maximum over $s$ on the left gives $\lVert BU_i - BU'_i\rVert \le \gamma\lVert U_i - U'_i\rVert$, which is the contraction property of the max norm stated in the chapter (cf. section 17.2), with factor $\gamma$ (a contraction for $\gamma < 1$).
