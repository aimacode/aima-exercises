The evidence is $Sprinkler = true$ and $WetGrass = true$, and the nonevidence variables are $Cloudy$ and $Rain$; in the network of Figure 14.12(a), $P(c) = 0.5$, $P(s \mid c) = 0.1$, $P(s \mid \lnot c) = 0.5$, $P(r \mid c) = 0.8$, $P(r \mid \lnot c) = 0.2$, and $P(w \mid s, r) = 0.99$, $P(w \mid s, \lnot r) = 0.9$.

**a.** The states of the Markov chain are the assignments to the nonevidence variables, i.e., the four pairs $(c, r)$, $(c, \lnot r)$, $(\lnot c, r)$, $(\lnot c, \lnot r)$.

**b.** At each step Gibbs sampling chooses one of the two variables with probability $\frac{1}{2}$ and samples it from its distribution given its Markov blanket. For $Cloudy$, $P(c \mid s, r) = \alpha P(c) P(s \mid c) P(r \mid c)$, which gives $0.04/(0.04 + 0.05) = 4/9 \approx 0.4444$ when $Rain$ is true and $0.01/(0.01 + 0.2) = 1/21 \approx 0.0476$ when it is false. For $Rain$, $P(r \mid c, s, w) = \alpha P(r \mid c) P(w \mid s, r)$, which gives $0.792/(0.792 + 0.18) \approx 0.8148$ when $Cloudy$ is true and $0.198/(0.198 + 0.72) \approx 0.2157$ when it is false. A transition changes at most one variable, and the transition matrix, with the states in the order above, is

$$\textbf{Q} \approx \begin{pmatrix} 0.6296 & 0.0926 & 0.2778 & 0 \\ 0.4074 & 0.1164 & 0 & 0.4762 \\ 0.2222 & 0 & 0.3856 & 0.3922 \\ 0 & 0.0238 & 0.1078 & 0.8683 \end{pmatrix};$$

e.g., from $(c, r)$ the chain goes to $(c, \lnot r)$ with probability $\frac{1}{2}(1 - 0.8148)$, to $(\lnot c, r)$ with probability $\frac{1}{2}(1 - 0.4444)$, and stays with the remaining probability.

**c.** $\textbf{Q}^2$ gives the probabilities of the transitions in two steps: its entry $(\textbf{y}, \textbf{y}')$ is $\sum_{\textbf{y}''} q(\textbf{y} \to \textbf{y}'') q(\textbf{y}'' \to \textbf{y}')$, the probability of being in $\textbf{y}'$ two steps after $\textbf{y}$.

**d.** Since the chain is ergodic (every state can reach every other, and it can stay where it is), $\textbf{Q}^n$ converges, as $n \to \infty$, to a matrix whose rows are all equal to the stationary distribution, which for Gibbs sampling is the posterior $\textbf{P}(Cloudy, Rain \mid s, w)$; here every row tends to $\langle 0.1424, 0.0324, 0.1780, 0.6472 \rangle$.

**e.** Given $\textbf{Q}^n$ for large $n$, any of its rows is the posterior distribution of the nonevidence variables given the evidence, and the answer to a query is obtained by summing it; e.g., $P(r \mid s, w) = 0.1424 + 0.1780 \approx 0.3204$, which is the exact answer. This is not a practical way to do inference, since $\textbf{Q}$ has one row and one column for each assignment to the nonevidence variables, i.e., $2^n \times 2^n$ entries for $n$ Boolean variables: computing it, let alone its powers, costs more than exact inference by enumeration of the joint distribution. Gibbs sampling is useful precisely because it simulates the chain without ever building $\textbf{Q}$.
