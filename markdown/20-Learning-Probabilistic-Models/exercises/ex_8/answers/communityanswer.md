The density of ${\rm beta}[a,b]$, for $a, b > 0$, is $\alpha\theta^{a-1}(1-\theta)^{b-1}$ on $[0,1]$; let $B(a,b) = \int_0^1\theta^{a-1}(1-\theta)^{b-1}d\theta$, so that $\alpha = 1/B(a,b)$.

**a.** The claim is that $B(a,b) = \Gamma(a)\Gamma(b)/\Gamma(a+b)$. For real arguments the recurrence $\Gamma(x+1)=x\Gamma(x)$ and $\Gamma(1)=1$ do not determine $\Gamma$ by themselves (cf. the Bohr–Mollerup theorem, which also requires log-convexity), and the proof uses the integral $\Gamma(x) = \int_0^\infty t^{x-1}e^{-t}dt$, which satisfies both (integrate by parts for the recurrence). Then

$$\Gamma(a)\Gamma(b) = \int_0^\infty\int_0^\infty s^{a-1}t^{b-1}e^{-(s+t)}ds\ dt\ ,$$

and the change of variables $s = u\theta$, $t = u(1-\theta)$, with $u\in(0,\infty)$, $\theta\in(0,1)$ and Jacobian $\left|\partial(s,t)/\partial(u,\theta)\right| = u$, gives

$$\Gamma(a)\Gamma(b) = \int_0^\infty u^{a+b-1}e^{-u}du\int_0^1\theta^{a-1}(1-\theta)^{b-1}d\theta = \Gamma(a+b)B(a,b)\ ,$$

hence $\alpha = \Gamma(a+b)/(\Gamma(a)\Gamma(b))$. For integer $a$ and $b$ the same result follows from the two definitions of the exercise: integration by parts gives $B(a,b+1) = \frac{b}{a}B(a+1,b)$, and since $\theta + (1-\theta) = 1$ one has $B(a,b) = B(a+1,b) + B(a,b+1)$; together these give $B(a+1,b) = \frac{a}{a+b}B(a,b)$, and by induction from $B(1,1) = 1$ one gets $B(a,b) = (a-1)!(b-1)!/(a+b-1)!$, which is $\Gamma(a)\Gamma(b)/\Gamma(a+b)$.

**b.** By part (a), applied to ${\rm beta}[a+1,b]$, and by the recurrence of $\Gamma$,

$$E[\theta] = \frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}\int_0^1\theta^{a}(1-\theta)^{b-1}d\theta = \frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}\cdot\frac{\Gamma(a+1)\Gamma(b)}{\Gamma(a+b+1)} = \frac{\Gamma(a+b)}{\Gamma(a)}\cdot\frac{a\Gamma(a)}{(a+b)\Gamma(a+b)} = \frac{a}{a+b}\ .$$

**c.** For $\theta\in(0,1)$ the derivative of the log density is $\frac{a-1}{\theta} - \frac{b-1}{1-\theta}$, which vanishes at $\theta = (a-1)/(a+b-2)$; the cases are as follows.

- $a > 1$ and $b > 1$: the density is 0 at both ends and has the single mode $\theta = (a-1)/(a+b-2)$ in $(0,1)$ (the log density is strictly concave).
- $a = b = 1$: the uniform distribution, every $\theta\in[0,1]$ is a mode.
- $a \le 1 < b$ or $a < 1 = b$: the density is decreasing, and the mode is $\theta = 0$ (where the density is infinite if $a<1$).
- $b \le 1 < a$ or $b < 1 = a$: symmetrically, the mode is $\theta = 1$.
- $a < 1$ and $b < 1$: the density is U-shaped, unbounded at both ends, with modes at 0 and 1 (and a minimum at $(1-a)/(2-a-b)$).

**d.** For a small $\epsilon$, ${\rm beta}[\epsilon,\epsilon]$ is symmetric with mean $1/2$, but it is the last case of part (c): the density $\theta^{\epsilon-1}(1-\theta)^{\epsilon-1}$ behaves as $1/\theta$ near 0 and $1/(1-\theta)$ near 1, and almost all of its mass is within a tiny distance of the two ends (the normalization constant $\Gamma(2\epsilon)/\Gamma(\epsilon)^2$ is about $\epsilon/2$, and hence the density is small everywhere except very close to 0 and 1). It expresses the belief that $\theta$ is almost certainly 0 or 1 (e.g., that a coin always lands heads or always lands tails), with no preference between the two. After observing $h$ heads and $t$ tails the posterior is ${\rm beta}[h+\epsilon, t+\epsilon]$: a single head gives ${\rm beta}[1+\epsilon,\epsilon]$, which puts almost all the mass near 1 (its mean is $(1+\epsilon)/(1+2\epsilon)\approx 1$). Hence, one observation is enough to decide between the two hypotheses. Once both outcomes have been observed, the posterior mean $(h+\epsilon)/(h+t+2\epsilon)$ is practically the maximum-likelihood estimate $h/(h+t)$. In the limit $\epsilon\rightarrow 0$ the prior is improper (the Haldane prior), and the posterior is proper as soon as both a head and a tail have been seen.
