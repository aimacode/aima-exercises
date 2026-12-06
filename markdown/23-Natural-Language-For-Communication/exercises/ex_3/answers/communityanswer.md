**a.** Only (i) has a nonzero probability. In (i) the rule $VP \rightarrow Verb\ \textbf{the}\ Noun$ gives "shoots the duck", and three applications of $VP \rightarrow VP\ Adverb$ add the three adverbs "well", so that

$$P(\text{(i)}) = (0.5 \cdot 0.5 \cdot 0.6)\,(0.2 \cdot 0.5)^3 = 0.15 \cdot 0.001 = 1.5 \times 10^{-4}\ .$$

Phrase (ii) cannot be generated, since "seems" is only a $Copula$, which must be followed by an $Adjective$, and "the" is not one; phrase (iii) cannot be generated either, since "unwell" is only an $Adjective$, and after "shoots the" the grammar requires a $Noun$.

**b.** The last "well" must be an $Adverb$ attached by $VP \rightarrow VP\ Adverb$ (no other rule ends a $VP$ of three words with "well" without the word "the"), and the remaining "is well" is a $VP$ in two ways: as $Copula\ Adjective$, with probability $0.2 \cdot 0.8 \cdot 0.5 = 0.08$, or as $VP\ Adverb$ over $VP \rightarrow Verb$, with probability $0.2 \cdot (0.1 \cdot 0.5) \cdot 0.5 = 0.005$. Hence

$$P(\text{is well well}) = 0.2 \cdot (0.08 + 0.005) \cdot 0.5 = 0.0085\ ,$$

the sum of the probabilities of its two parse trees, $0.008$ and $0.0005$.

**c.** The phrase has a lexical ambiguity ("is" is a $Verb$ or a $Copula$, the first "well" an $Adjective$ or an $Adverb$). This produces a structural ambiguity as well, since the two readings have different trees (in one the first "well" is the complement of the copula, in the other it modifies the verb, as the second one does in both), and the two trees also have different meanings, "is in good health" against "is (exists) in a good manner". Hence, the phrase is semantically ambiguous too, although the second reading is hardly English.

**d.** Yes. Let $L_X(n)$ be the probability that the nonterminal $X$ generates a string of exactly $n$ words. For a rule $X \rightarrow Y_1 \ldots Y_k$ the probability of a total length $n$ is the convolution of the $L_{Y_i}$, and a word contributes length 1, so that

$$L_X(n) = \sum_{X \rightarrow Y_1 \ldots Y_k} P(X \rightarrow Y_1 \ldots Y_k) \sum_{n_1 + \cdots + n_k = n} \prod_{i=1}^k L_{Y_i}(n_i)$$

can be computed by dynamic programming for $n = 1, 2, \ldots, 10$ in the order of increasing $n$, as the inside algorithm does with the spans of a fixed sentence (here the words do not matter). Empty rules and cycles of unit rules make $L_X(n)$ depend on itself, and one then has to solve a small system of equations at each $n$ (linear for the unit cycles), but the answer remains computable. For the grammar above, $L_{VP}(1) = 0.1$, $L_{VP}(2) = 0.2 + 0.2 \cdot 0.1 = 0.22$, $L_{VP}(3) = 0.5 + 0.2 \cdot 0.22 = 0.544$ and $L_{VP}(n) = 0.2\, L_{VP}(n-1)$ for $n \ge 4$; hence, a $VP$ of 10 words has probability $0.544 \cdot 0.2^7 \approx 6.96 \times 10^{-6}$.
