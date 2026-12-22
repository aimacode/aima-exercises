This exercise tests the students' understanding of models and implication.

**a.** (A) translates to "For every natural number there is some other natural number that is smaller than or equal to it." (B) translates to "There is a particular natural number that is smaller than or equal to any natural number."

**b.** Yes, (A) is true under this interpretation. You can always pick the number itself for the "some other" number.

**c.** Yes, (B) is true under this interpretation. You can pick 0 for the "particular natural number."

**d.** No, (A) does not logically entail (B).

**e.** Yes, (B) logically entails (A).

**f.** To prove that (B) entails (A), we start with a knowledge base containing (B) and the negation of (A), which we will call (-A):

$$\begin{array}{lll} \textbf{(-A) } \lnot F_1 \ge y 			\\ \textbf{(B) } x \ge F_2 \end{array}$$

This time the resolution goes through, with the substitution $\{x/F_1,\; y/F_2\}$, thereby yielding $False$, and proving that (B) entails (A).

**g.** We want to try to prove via resolution that (A) entails (B). To do this, we set our knowledge base to consist of (A) and the negation of (B), which we will call (-B), and try to derive a contradiction. First we have to convert (A) and (-B) to canonical form. For (-B), this involves moving the $\lnot$ in past the two quantifiers. For both sentences, it involves introducing a Skolem function:

$$\begin{array}{lll} \textbf{(A) } x \ge F_1(x) 			\\ \textbf{(-B) } \lnot F_2(y) \ge y \end{array}$$

Now we can try to resolve these two together, but the occurs check rules out the unification. It looks like the substitution should be $\{x/F_2(y),\; y/F_1(x)\}$, but that is equivalent to $\{x/F_2(y),\; y/F_1(F_2(y))\}$, which fails because $y$ is bound to an expression containing $y$. So the resolution fails, there are no other resolution steps to try, and therefore (B) does not follow from (A).
