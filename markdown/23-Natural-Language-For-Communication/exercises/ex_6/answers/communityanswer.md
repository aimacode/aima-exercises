I take the alphabet $\{a, b\}$; with more letters, the rules that mention a letter are simply repeated for each of them.

**a.** Each application of the recursive rule puts one $a$ on the left and one $b$ on the right of what is still to be generated:

$$S \rightarrow a\ S\ b \mid a\ b\ .$$

This gives $a^n b^n$ for $n \ge 1$; adding $S \rightarrow \epsilon$ (or replacing $a\ b$ by $\epsilon$) includes the empty string, i.e., $n = 0$.

**b.** In the same way, the grammar

$$S \rightarrow a\ S\ a \mid b\ S\ b \mid \epsilon$$

generates the strings $w\, w^R$, whose second half is the reverse of the first: each step writes the same letter at both ends. If odd-length palindromes are wanted too (with a middle letter that belongs to neither half), it suffices to add $S \rightarrow a \mid b$.

**c.** The language $\{ww\}$ is not context-free, and the grammar has to move information across the string. The grammar generates the first copy of $w$ interleaved with uppercase "shadows" of its letters, moves the shadows to the right of all the lowercase letters, and then turns them back into letters from right to left. The last shadow, $A_E$ or $B_E$, also marks the end of the string, and a hat marks the leftmost letter of the second copy produced so far:

$$\begin{aligned}
S &\rightarrow a\ A\ S \mid b\ B\ S \mid a\ A_E \mid b\ B_E \\
X\ y &\rightarrow y\ X \qquad X \in \{A, B\},\ y \in \{a, b\} \\
A_E &\rightarrow \hat a \qquad B_E \rightarrow \hat b \\
A\ \hat y &\rightarrow \hat a\ y \qquad B\ \hat y \rightarrow \hat b\ y \qquad y \in \{a, b\} \\
\hat a &\rightarrow a \qquad \hat b \rightarrow b
\end{aligned}$$

For instance, for $w = ab$ one has

$$S \Rightarrow a A S \Rightarrow a A b B_E \Rightarrow a b A B_E \Rightarrow a b A \hat b \Rightarrow a b \hat a b \Rightarrow abab\ .$$

No rule shortens the string, so the grammar is noncontracting, which is equivalent to context-sensitive (each rule $X\, y \rightarrow y\, X$ can be split into context-sensitive rules with the usual construction). A shadow cannot cross another shadow nor a hatted letter, and it becomes a letter only next to the hatted one, so the second copy is produced in the order of the first. If a hat is removed too early, the shadows still on its left can only move to the end of the string and stay there, and the derivation produces no word. The grammar generates the strings $ww$ with $w \ne \epsilon$ (up to length 8, the exhaustive enumeration of its derivations gives the 30 strings $ww$ with $1 \le |w| \le 4$ and nothing else). If one wants it, the empty string can be added with a new start symbol $S_0 \rightarrow S \mid \epsilon$, since a context-sensitive grammar allows the empty rule for a start symbol that never occurs on a right-hand side.
