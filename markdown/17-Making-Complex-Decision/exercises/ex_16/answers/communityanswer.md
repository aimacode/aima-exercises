In a sensorless environment the agent receives no percepts (or, equivalently, a single percept that carries no information), and hence a conditional plan of depth $d$ has no branches: it is just a sequence of $d$ actions, and there are $|A|^d$ of them, against $|A|^{O(|E|^{d-1})}$ in the general case of $|E|$ possible percepts. POMDP value iteration (cf. section 17.4) computes, for each plan $p$ of depth $d$ with first action $a$ and remaining plan $p'$ of depth $d-1$, the vector

$$\alpha_p(s) = R(s) + \gamma\sum_{s'}P(s'|s,a)\alpha_{p'}(s')\ ,\qquad s\in S\ ,$$

which costs $O(|S|^2)$ time from the vector of $p'$. Without pruning, step $k$ builds $|A|^k$ vectors, and the $d$ steps take

$$\sum_{k=1}^{d}|A|^k O(|S|^2) = O\left(|A|^d|S|^2\right)$$

time, exponential in $d$ but no longer doubly exponential. Pruning the dominated plans can only reduce the number of vectors kept at each step (to at most $|A|$ times the number kept at the previous step), at the price of a linear program per vector, whose cost is polynomial in $|S|$ and in the number of vectors. Whether it pays depends on how many plans are dominated, which is a property of the problem.

This is consistent with the observation that a sensorless problem is a deterministic problem in belief space: from a known initial belief state $b$, a $d$-step lookahead enumerates the $|A|^d$ action sequences, updating the belief with $b'(s') = \sum_s P(s'|s,a)b(s)$ in $O(|S|^2)$ time per step, which gives the same $O(|A|^d|S|^2)$ bound. Value iteration does the same work once for all initial beliefs, since the $\alpha$-vectors are linear in $b$.
