This is a deceptively simple exercise that tests the student's understanding of the formal definition of MDPs. Some students may need a hint or an example to get started.

1.  The key here is to get the max and summation in the right place. For $R(s,a)$ we have

    $$U(s) = \max_a [R(s,a) + \gamma \sum_{s'} T(s,a,s')U(s')]$$

    and for $R(s,a,s')$ we have

    $$U(s) = \max_a \sum_{s'} T(s,a,s')[R(s,a,s') + \gamma U(s')]\ .$$

2.  There are a variety of solutions here. One is to create a "pre-state" $pre(s,a,s')$ for every $s$, $a$, $s'$, such that executing $a$ in $s$ leads not to $s'$ but to $pre(s,a,s')$. In this state is encoded the fact that the agent came from $s$ and did $a$ to get here. From the pre-state, there is just one action $b$ that always leads to $s'$. Let the new MDP have transition $T'$, reward $R'$, and discount $\gamma'$. Then

    $$\begin{array}{lll} T'(s,a,pre(s,a,s')) = T(s,a,s')\\ T'(pre(s,a,s'),b,s') = 1\\ R'(s,a) = 0\\ R'(pre(s,a,s'),b) = \gamma^{-\frac{1}{2}} R(s,a,s')\\ \gamma' = \gamma^{\frac{1}{2}} \end{array}$$

3.  In keeping with the idea of part 2, we can create states $post(s,a)$ for every $s$, $a$, such that

    $$\begin{array}{lll} T'(s,a,post(s,a)) = 1\\ T'(post(s,a),b,s') = T(s,a,s')\\ R'(s) = 0\\ R'(post(s,a)) = \gamma^{-\frac{1}{2}} R(s,a)\\ \gamma' = \gamma^{\frac{1}{2}} \end{array}$$
