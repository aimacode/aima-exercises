By Bayes' rule,

$$\textbf{P}(H \mid e_1,e_2) = \frac{\textbf{P}(e_1,e_2 \mid H)\,\textbf{P}(H)}{P(e_1,e_2)} = \alpha\,\textbf{P}(e_1,e_2 \mid H)\,\textbf{P}(H),$$

where $P(e_1,e_2) = 1/\alpha$ can also be obtained by normalization, as $\sum_h P(e_1,e_2 \mid h)P(h)$.

**a.**
1. Not sufficient: without conditional independence, $\textbf{P}(E_1 \mid H)$ and $\textbf{P}(E_2 \mid H)$ do not determine $\textbf{P}(E_1,E_2 \mid H)$.
2. Sufficient: it contains exactly the three terms of Bayes' rule (and $\textbf{P}(E_1,E_2)$ is even redundant, since normalization gives it).
3. Not sufficient, for the same reason as 1.

**b.** Now $\textbf{P}(E_1,E_2 \mid H) = \textbf{P}(E_1 \mid H,E_2)\,\textbf{P}(E_2 \mid H) = \textbf{P}(E_1 \mid H)\,\textbf{P}(E_2 \mid H)$, so all three sets are sufficient: set 1 gives the numerator from the two conditionals and the denominator directly, set 2 is sufficient as before, and set 3 gives the numerator, while the denominator is obtained by normalization over the values of $H$.
