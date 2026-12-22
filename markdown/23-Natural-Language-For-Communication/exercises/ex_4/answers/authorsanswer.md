**a.** (iii): we can have infinitely long $\mathit{AdjString}$s, although the probability decreases exponentially with length.

**b.** (i) and (ii).

**c.** "The green green" can be generated two ways, so we add the probabilities. If the first green is an adjective, the probability is $0.6 \times 0.8 \times 0.5 \times 0.5 \times 0.5 \times 0.4 = 0.024$ (the rules $\mathit{NP} \rightarrow \mathit{Det}\ \mathit{AdjString}\ \mathit{Noun}$, $\mathit{Det} \rightarrow$ **the**, $\mathit{AdjString} \rightarrow \mathit{Adj}\ \mathit{AdjString}$, $\mathit{Adj} \rightarrow$ **green**, $\mathit{AdjString} \rightarrow \Lambda$, $\mathit{Noun} \rightarrow$ **green**). If the first green is a noun, the probability is $0.4 \times 0.8 \times 1.0 \times 0.4 \times 0.4 = 0.0512$. So the total probability is $0.0752$.

**d.** The phrase "the green green" exhibits lexical ambiguity ("green" has two meanings) and syntactic ambiguity (there are two distinct parses).

**e.** Yes. For grammars without unary cycles or empty productions, this simply requires summing over all possible parses, and there are finitely many of them (the inside algorithm does it efficiently). In general the parses of a string may be infinitely many, but the probability can still be computed, by solving a system of (polynomial) equations over the nonterminals. CFGs are considerably less powerful than Turing machines.
