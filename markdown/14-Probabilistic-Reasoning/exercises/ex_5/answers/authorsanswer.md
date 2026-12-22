**a.** Yes. From the numerical semantics, we have

$$\begin{aligned} P(B,E) &= \sum_{a,j,m} P(B,E,a,j,m) = \sum_{a,j,m} P(B)P(E)P(a|B,E)P(j|a)P(m|a) \\ &= P(B)P(E) \sum_{a,j,m} P(a|B,E)P(j|a)P(m|a) \\ &= P(B)P(E) \sum_{a} P(a|B,E) \left( \sum_{j} P(j|a)\right) \left( \sum_{m} P(m|a)\right) \\ &= P(B)P(E) \end{aligned}$$

using the sum-to-1 constraint for the conditional distributions. Topologically, $E$ is independent of its non-descendants (i.e., $B$) given its parents (i.e., the empty set), so $B$ and $E$ are absolutely independent.

**b.** We check whether $P(B,E|a) = P(B|a) P(E|a)$. First computing $P(B,E|a)$

$$\begin{aligned} 		P(B,E|a) &= \alpha P(a|B,E) P(B,E) \\ 		 &= \alpha \left\{\begin{array}{l} 		 				.95 \times 0.001 \times 0.002 				\qquad \mbox{if $B=b$ and $E=e$} \\ 		 				.94 \times 0.001 \times 0.998 				\qquad \mbox{if $B=b$ and $E=\neg e$} \\ 		 				.29 \times 0.999 \times 0.002 				\qquad \mbox{if $B=\neg b$ and $E=e$} \\ 		 				.001 \times 0.999 \times 0.998 				\qquad \mbox{if $B=\neg b$ and $E=\neg e$} 		 			\end{array} \right. \\ 		 &= \alpha \left\{\begin{array}{l} 		 				0.0008 				\qquad \mbox{if $B=b$ and $E=e$} \\ 		 				0.3728 				\qquad \mbox{if $B=b$ and $E=\neg e$} \\ 		 				0.2303 				\qquad \mbox{if $B=\neg b$ and $E=e$} \\ 		 				0.3962 				\qquad \mbox{if $B=\neg b$ and $E=\neg e$} 		 			\end{array} \right. \end{aligned}$$

where $\alpha$ is a normalization constant. Checking whether $P(b,e|a) = P(b|a) P(e|a)$ we find

$$P(b,e|a) = 0.0008 \neq 0.0863 = 0.3736 \times 0.2310 = P(b|a) P(e|a)$$

showing that $B$ and $E$ are not conditionally independent given $A$.
