Every sentence the algorithm can add has the form $Ancestor(Mother^k(x),x)$ with $k \geq 1$: the first axiom is the case $k=1$, and the transitivity rule applied to $Ancestor(Mother^a(Mother^b(x)),Mother^b(x))$ and $Ancestor(Mother^b(x),x)$ gives $k = a+b$. After iteration $j$ the KB contains all $k \leq 2^j$, and each iteration adds new sentences, so the algorithm stops only if the query unifies with one of them.

**a.**
1. Answer at once: the query unifies with the first axiom, $\{y/John\}$.
2. Answer after one iteration, which adds $Ancestor(Mother(Mother(x)),x)$: $\{y/John\}$.
3. Answer after one iteration: $Ancestor(Mother(Mother(x)),x)$ with $\{x/Mother(y)\}$ matches, so the query holds for every $y$ (the answer substitution leaves $y$ unbound).
4. Never terminates. The query needs $Mother^k(Mother(Mother(John))) = Mother(John)$, i.e., $k+2 = 1$, which is impossible, so no sentence ever unifies with it, while every iteration keeps adding new sentences.

**b.** No. The KB does not entail $\lnot Ancestor(John,John)$: the model in which $Ancestor$ is true of every pair of objects satisfies both axioms. Since resolution is sound, it cannot prove a sentence that is not entailed.

**c.** Still no. The model in which the domain is the natural numbers, $Mother(n) = n+1$ and $Ancestor$ is true of every pair satisfies both axioms and $\lnot(Mother(x) = x)$, and in it $Ancestor(John,John)$ is true. To prove the sentence one would need an axiom such as irreflexivity of $Ancestor$ (or that it is a strict order).
