An HMM generates a sentence left to right: choose $N_0$ from the prior, emit a word from $\textbf{P}(W_t \mid N_t)$, move to $N_{t+1}$ with $\textbf{P}(N_{t+1} \mid N_t)$, emit, and so on. A PCFG can do the same with right-linear rules, using one nonterminal per state value, which stands for "the rest of the sentence, generated starting from this state".

To generate finite sentences the HMM needs a way to stop; I assume a special value $STOP$ of the state, with transition probabilities $P(STOP \mid X)$, which emits nothing and ends the sentence (so that $\sum_Y P(Y \mid X) + P(STOP \mid X) = 1$). The PCFG has start symbol $S$, a nonterminal $X$ for each state value, and the rules

$$\begin{aligned}
S &\rightarrow X & &[P(N_0 = X)] \\
X &\rightarrow w\ Y & &[P(W = w \mid X)\,P(Y \mid X)] \\
X &\rightarrow w & &[P(W = w \mid X)\,P(STOP \mid X)]
\end{aligned}$$

for all state values $X, Y$ and words $w$. The rules for each left-hand side have probabilities summing to 1: for $S$ because the prior is a distribution, and for $X$ because $\sum_w P(w \mid X)\big(\sum_Y P(Y\mid X) + P(STOP\mid X)\big) = 1$.

A derivation has the form $S \Rightarrow X_0 \Rightarrow w_0\,X_1 \Rightarrow w_0 w_1 X_2 \Rightarrow \cdots \Rightarrow w_0 \ldots w_T$, so there is a one-to-one correspondence between parse trees of a sentence and state sequences $X_0, \ldots, X_T$ that generate it, and the probability of the tree is

$$P(X_0)\prod_{t=0}^{T-1} P(w_t \mid X_t)\,P(X_{t+1}\mid X_t)\cdot P(w_T \mid X_T)\,P(STOP \mid X_T) = P(X_{0:T}, w_{0:T}, \text{stop after } T)\ ,$$

the HMM probability of that state sequence and sentence. Summing over trees, the PCFG gives every sentence the same probability as the HMM, and the most probable parse is the Viterbi state sequence. (If the HMM has no stop state and is used for sentences of a given length $T$, the same construction works with nonterminals indexed by the number of words still to generate, $X_k \rightarrow w\ Y_{k-1}$ and $X_0 \rightarrow w$, a finite grammar for each $T$.)

The rules can also be put in Chomsky normal form by separating emission and transition: $X \rightarrow W_X\ Y$ with probability $P(Y \mid X)$, $X \rightarrow W_X$ with probability $P(STOP \mid X)$ (a unit rule, which can be folded into the next level), and $W_X \rightarrow w$ with probability $P(w \mid X)$.

**Example.** States $A, B$ and words $x, y$, with prior $P(A) = \pi_A$, $P(B) = \pi_B$, transitions $P(A\mid A) = a_{AA}$, $P(B\mid A) = a_{AB}$, $P(STOP\mid A) = a_{AS}$ (and similarly for $B$), and emissions $P(x\mid A) = e_{Ax}$, $P(y\mid A) = e_{Ay}$, and so on. The grammar is

$$\begin{aligned}
S &\rightarrow A\ [\pi_A] \mid B\ [\pi_B] \\
A &\rightarrow x\,A\ [e_{Ax}a_{AA}] \mid x\,B\ [e_{Ax}a_{AB}] \mid y\,A\ [e_{Ay}a_{AA}] \mid y\,B\ [e_{Ay}a_{AB}] \mid x\ [e_{Ax}a_{AS}] \mid y\ [e_{Ay}a_{AS}] \\
B &\rightarrow x\,A\ [e_{Bx}a_{BA}] \mid x\,B\ [e_{Bx}a_{BB}] \mid y\,A\ [e_{By}a_{BA}] \mid y\,B\ [e_{By}a_{BB}] \mid x\ [e_{Bx}a_{BS}] \mid y\ [e_{By}a_{BS}]
\end{aligned}$$

and, e.g., the sentence $x\,y$ has the two parses $S \Rightarrow A \Rightarrow x\,B \Rightarrow x\,y$ and $S \Rightarrow A \Rightarrow x\,A \Rightarrow x\,y$ (and two more starting from $B$), matching the four state sequences of the HMM.

So an HMM grammar is a probabilistic regular (right-linear) grammar, a special case of a PCFG; the converse does not hold, since PCFGs can generate nested structures, such as $a^n b^n$, that no finite-state model can.
