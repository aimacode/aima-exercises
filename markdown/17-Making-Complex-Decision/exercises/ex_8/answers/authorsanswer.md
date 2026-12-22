1.  To find the proof, it may help first to draw a picture of two arbitrary functions $f$ and $g$ and mark the maxima; then it is easy to find a point where the difference between the functions is bigger than the difference between the maxima. Assume, w.l.o.g., that $\max_a f(a) \geq \max_a g(a)$, and let $f$ have its maximum value at $a^*$. Then we have

    $$\begin{aligned} |\max_a f(a) - \max_a g(a)| &= \max_a f(a) - \max_a g(a) \qquad \mbox{(by assumption)} \\ &= f(a^*) - \max_a g(a) \\ &\leq f(a^*) - g(a^*) \\ &\leq \max_a |f(a) - g(a)| \qquad \mbox{(by definition of max)} \end{aligned}$$

2.  From the definition of the $B$ operator (Equation (17.10)) we have

    $$\begin{aligned} |(B\,U_i - B\,U'_i)(s)| &= | \max_{a\in A(s)} \sum\limits_{s'} P(s'\mid s,a) [R(s,a,s') + \gamma U_i(s')] \\ & {} - \max_{a\in A(s)} \sum\limits_{s'} P(s'\mid s,a) [R(s,a,s') + \gamma U'_i(s')]|\\ &\leq \max_{a\in A(s)}|\sum\limits_{s'} P(s'\mid s,a) [R(s,a,s') + \gamma U_i(s')] - \sum\limits_{s'} P(s'\mid s,a) [R(s,a,s') + \gamma U'_i(s')] | \\ &= \gamma |\sum\limits_{s'} P(s'\mid s,a^*(s)) (U_i(s') - U'_i(s')) | \end{aligned}$$

    where $a^*(s)$ is the action that attains the maximum in the third line, and the rewards cancel. Inserting this into the expression for the max norm, we have

    $$\begin{aligned} ||B\,U_i - B\,U'_i|| &= \max_s |(B\,U_i - B\,U'_i)(s)| \\ &\leq \gamma \max_s |\sum\limits_{s'} P(s'\mid s,a^*(s)) (U_i(s') - U'_i(s')) | \\ &\leq \gamma \max_s |U_i(s) - U'_i(s)| = \gamma ||U_i - U'_i|| \end{aligned}$$
