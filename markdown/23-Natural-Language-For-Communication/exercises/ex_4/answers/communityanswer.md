**a.** (iii): the rule $AdjString \rightarrow Adj\ AdjString$ can be applied any number of times before $AdjString \rightarrow \Lambda$, so an $NP$ of the form $Det\ Adj^k\ Noun$ has $k+2$ words for every $k \ge 0$, with probability $0.6 \cdot P(Det) \cdot 0.5^{k+1}\, 0.5^k\, P(Noun) > 0$.

**b.** (i) and (ii) can be generated, (iii) cannot. Phrase (i) is $Det\ Adj\ Adj\ Noun$, with probability $0.6 \cdot 0.2 \cdot (0.5 \cdot 0.5)^2 \cdot 0.5 \cdot 0.6 = 0.00225$; phrase (ii) is the same structure with "green" used twice as an $Adj$ and once as a $Noun$, with probability $0.6 \cdot 0.2 \cdot (0.5 \cdot 0.5)^2 \cdot 0.5 \cdot 0.4 = 0.0015$ (the compound reading needs exactly two words after the determiner). Phrase (iii) would need either "village" inside the $AdjString$, and it is not an $Adj$, or a compound of three nouns, which the grammar does not have.

**c.** "the green green" has two parse trees. As $Det\ AdjString\ Noun$, with the first "green" an adjective, its probability is

$$0.6 \cdot 0.8 \cdot (0.5 \cdot 0.5 \cdot 0.5) \cdot 0.4 = 0.024\ ,$$

where $0.5 \cdot 0.5 \cdot 0.5$ is the $AdjString$ of one adjective (the recursive rule, the word, and the empty rule that stops it); as $Det\ NounNounCompound$, with both words nouns, it is $0.4 \cdot 0.8 \cdot 1.0 \cdot 0.4 \cdot 0.4 = 0.0512$. Summing the two, the phrase has probability $0.024 + 0.0512 = 0.0752$.

**d.** The ambiguity is lexical ("green" is an adjective or a noun) and, as a consequence, structural (adjective–noun against noun–noun compound); the two trees also have different meanings (a lawn that is green in color, against a compound in which the first noun qualifies the second, as "village" does in "village green"), and the phrase is therefore semantically ambiguous as well.

**e.** Yes: the inside algorithm (the probabilistic version of CYK, after the conversion to Chomsky Normal Form of exercise 23.10, or a chart parser that sums instead of maximizing) computes the probability that the start symbol generates a given finite sequence in time polynomial in its length, summing over all its parse trees. Empty rules such as $AdjString \rightarrow \Lambda$ only require to know in advance which symbols can generate the empty string, and with which probability.
