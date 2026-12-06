Each of $A$, $B$ and $C$ counts its letters with the argument, which grows by one each time a letter is added:

$$\begin{aligned}
A(1) &\rightarrow a \qquad\qquad A(\text{SUCCESSOR}(n)) \rightarrow a\ A(n) \\
B(1) &\rightarrow b \qquad\qquad B(\text{SUCCESSOR}(n)) \rightarrow b\ B(n) \\
C(1) &\rightarrow c \qquad\qquad C(\text{SUCCESSOR}(n)) \rightarrow c\ C(n)
\end{aligned}$$

By induction on $n$, $A(n)$ generates exactly the string $a^n$ (the only rule for $A(1)$ gives $a$, and the only rule for $A(n+1)$ prepends one $a$ to $a^n$), and in the same way $B(n)$ generates $b^n$ and $C(n)$ generates $c^n$. The rule $S(n) \rightarrow A(n)\ B(n)\ C(n)$ forces the same $n$ in the three parts; hence, $S$ generates the strings $a^n b^n c^n$ with $n \ge 1$ and no other string, e.g., "aabbcc" through $n = \text{SUCCESSOR}(1)$, while "aabbbc" is not generated, since it would need $B(3)$ together with $A(2)$. The empty string ($n = 0$) can be added with a value 0 and the rules $A(0) \rightarrow \epsilon$, and so on, if one wants it in the language.
