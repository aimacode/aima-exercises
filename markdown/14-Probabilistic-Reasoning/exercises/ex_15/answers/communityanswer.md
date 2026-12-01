In network (ii), $N$ is the parent of $M_1$ and $M_2$, and $F_1$, $F_2$ are the other parents of $M_1$ and $M_2$, respectively. The enumeration algorithm computes

$$\textbf{P}(N \mid m_1 = 2, m_2 = 2) = \alpha\, \textbf{P}(N) \sum_{f_1} P(f_1) P(m_1 = 2 \mid N, f_1) \sum_{f_2} P(f_2) P(m_2 = 2 \mid N, f_2).$$

An out-of-focus telescope always measures 0 when $N \le 3$, so only the terms with $\lnot f_1$ and $\lnot f_2$ survive, and each sum is $(1-f) P(M = 2 \mid N, \lnot F)$. With the CPT of Exercise 14.14 (an error of one star in each direction with probability $e$), $P(M = 2 \mid N, \lnot F)$ is $e$, $1 - 2e$ and $e$ for $N = 1, 2, 3$; hence, with prior $\langle p_1, p_2, p_3 \rangle$ over $N$,

$$\textbf{P}(N \mid m_1 = 2, m_2 = 2) = \alpha \langle p_1 e^2, p_2 (1-2e)^2, p_3 e^2 \rangle,$$

since the factor $(1-f)^2$ is common to the three values and cancels in the normalization. With a uniform prior this is $\langle e^2, (1-2e)^2, e^2 \rangle / (2e^2 + (1-2e)^2)$, and $N = 2$ is the most likely value. If instead $e$ is the total probability of an error, split equally between the two directions, the entries become $(e/2)^2$, $(1-e)^2$, $(e/2)^2$; e.g., with $e = 0.1$ and a uniform prior, $\textbf{P}(N \mid m_1 = 2, m_2 = 2) \approx \langle 0.0031, 0.9939, 0.0031 \rangle$.
