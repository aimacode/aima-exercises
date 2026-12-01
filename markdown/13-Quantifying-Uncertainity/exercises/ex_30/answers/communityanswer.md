With the same situation as in the chapter (breezes in $[1,2]$ and $[2,1]$, no pits in the visited squares) and pit probability $0.01$, the frontier configurations consistent with the breezes have a pit in $[2,2]$, or in both $[1,3]$ and $[3,1]$. Their prior probabilities are $0.01 \cdot 0.99^2$ for a single pit in $[2,2]$, $0.01^2 \cdot 0.99$ for each of the three pairs, and $0.01^3$ for three pits, and therefore

$$P(p_{1,3} \mid known, b) = \alpha\,(0.01^2 \cdot 0.99 + 0.01^2 \cdot 0.99 + 0.01^3) \approx 0.0197,$$

$$P(p_{2,2} \mid known, b) = \alpha\,(0.01 \cdot 0.99^2 + 2 \cdot 0.01^2 \cdot 0.99 + 0.01^3) \approx 0.9902,$$

with $\alpha = 1/(0.01 \cdot 0.99^2 + 3 \cdot 0.01^2 \cdot 0.99 + 0.01^3)$, and $P(p_{3,1} \mid known, b) = P(p_{1,3} \mid known, b)$.

With rare pits, the explanation of the two breezes by a single pit in $[2,2]$ is much more likely than the one with two pits, so the probabilistic agent is almost sure that $[2,2]$ has a pit and that $[1,3]$ and $[3,1]$ are safe (with probability about 0.98). The logical agent cannot prove any of the three squares safe, so it must either stop (and climb out) or guess; the probabilistic agent goes on exploring with a small risk. Hence, the rarer the pits, the larger the advantage of the probabilistic agent, which uses the prior to choose among the explanations that logic leaves open.
