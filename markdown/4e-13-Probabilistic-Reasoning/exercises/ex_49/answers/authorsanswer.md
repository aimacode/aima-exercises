**a.** No. $D_1$ is independent of its nondescendants (including $S_4$) given its parents (empty set), i.e., $D_1$ is absolutely independent of $S_4$.

**b.** $P(s_1\land \lnot s_2\,|\, D_1) = P(s_1\,|\, D_1)P(\lnot s_2\,|\, D_1) = P(s_1\,|\, D_1)\sum_{d_2}P(d_2)P(\lnot s_2\,|\, D_1,d_2)$.

**c.** Yes: the simplest explanation is that the net is a polytree and the CPT sizes are independent of $k$.

**d.** The Markov blanket of a disease variable includes its parents, children, children's other parents; for a disease variable, the non-evidence variables in the Markov blanket are just the two neighboring disease variables.

**e.** Yes. Precomputation requires space for 200 numbers and saves tens of millions of computations.

**f.** No. The Markov blanket of every disease now includes all other diseases, and a table of $2^{50}$ numbers is impossible to compute or store.

**g.** No. While $D_1$ is absolutely independent of $S_3$, it is not independent given $S_1$ and $S_2$. The reason is that the value of $S_3$ affects the probability of $D_2$; $D_2$ in turn can "explain away" $S_2$, thereby changing the probability of $D_1$. The same argument applies, by extension, to all symptoms. Thus, the neural network would need to be completely connected, leading to the need to train $O(k)$ $k$-ary functions.
