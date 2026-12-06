**1.** Let $\alpha$ be the best action given the current evidence $e$, and let $E_j$ be a variable with values $e_{jk}$. By the definition of the chapter,

$$VPI_e(E_j) = \sum_k P(e_{jk}|e)\, EU(\alpha_{e_{jk}}|e, e_{jk}) - EU(\alpha|e)\ ,$$

where $\alpha_{e_{jk}}$ is the best action given $e$ and $e_{jk}$. Since $\alpha_{e_{jk}}$ maximizes the expected utility given $e, e_{jk}$, one has $EU(\alpha_{e_{jk}}|e, e_{jk}) \geq EU(\alpha|e, e_{jk})$ for each $k$; on the other hand, by the law of total probability, $\sum_k P(e_{jk}|e)\,EU(\alpha|e, e_{jk}) = EU(\alpha|e)$, and therefore

$$VPI_e(E_j) \geq \sum_k P(e_{jk}|e)\,EU(\alpha|e, e_{jk}) - EU(\alpha|e) = 0\ ,$$

with equality when the same action is optimal for each outcome of the observation. (This holds for the expectation over the outcomes, since a particular observation may well lower the expected utility of the best action.)

For the order independence, the value of observing $E_j$ and then $E_k$ is

$$VPI_e(E_j) + \sum_{e_j} P(e_j|e)\,VPI_{e, e_j}(E_k) = \sum_{e_j, e_k} P(e_j, e_k|e)\,MEU(e, e_j, e_k) - MEU(e)\ ,$$

since the terms $\sum_{e_j} P(e_j|e)\,MEU(e, e_j)$ cancel, and the right-hand side, which is $VPI_e(E_j, E_k)$, does not change when $j$ and $k$ are swapped. (In the book the identity is written as $VPI_e(E_j, E_k) = VPI_e(E_j) + VPI_{e,e_j}(E_k)$, where the second term must be read as averaged over the outcomes of $E_j$.)

**2.** The proof above assumes that the utility depends only on the outcome of the actions, and hence that information can only help by changing a decision; this need not hold for people, whose well-being also depends on what they know and expect. Parents who do not want to know the sex of their baby usually value the surprise at the birth (or simply the months of not knowing), which disappears with the information, while the knowledge would change no decision that matters to them. In their model, therefore, the information has a cost and no benefit. Similar cases are the outcome of a match that one prefers not to know before watching the recording, and the risk of an untreatable genetic disease, where the knowledge may bring anxiety and no useful action. Information may also be refused for its practical consequences, e.g., an obligation to declare a condition to an insurer.

**3.** No. Let $X$ and $Y$ be independent Boolean variables, each true with probability 0.5, and let there be two actions, $a$ and $b$, with $U(a) = 1$ and $U(b) = 0$ when $X \oplus Y$ is true and the opposite when it is false. Since $X\oplus Y$ is true with probability 0.5 whatever is known about only one of the two variables, one has $MEU(\{\}) = MEU(X) = MEU(Y) = 0.5$, while knowing both gives utility 1. Thus, with $f$ the value of information,

$$f(\{X\}) - f(\{\}) = 0 < 0.5 = f(\{X, Y\}) - f(\{Y\})\ ,$$

and the condition fails for $A = \{\} \subseteq B = \{Y\}$ and $x = X$: an observation may have no value by itself and a positive value together with another one (complementary observations), and therefore the value of information is not submodular in general.
