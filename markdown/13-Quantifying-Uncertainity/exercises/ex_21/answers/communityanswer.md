By the product rule, for all values with $P(Y,Z) > 0$,

$$\textbf{P}(X,Y \mid Z) = \textbf{P}(X \mid Y,Z)\,\textbf{P}(Y \mid Z).$$

- If $\textbf{P}(X \mid Y,Z) = \textbf{P}(X \mid Z)$, substituting gives $\textbf{P}(X,Y \mid Z) = \textbf{P}(X \mid Z)\,\textbf{P}(Y \mid Z)$.
- Conversely, if $\textbf{P}(X,Y \mid Z) = \textbf{P}(X \mid Z)\,\textbf{P}(Y \mid Z)$, then $\textbf{P}(X \mid Y,Z)\,\textbf{P}(Y \mid Z) = \textbf{P}(X \mid Z)\,\textbf{P}(Y \mid Z)$, and dividing by $\textbf{P}(Y \mid Z) > 0$ gives $\textbf{P}(X \mid Y,Z) = \textbf{P}(X \mid Z)$.

So the first statement is equivalent to the second. The equivalence with the third follows in the same way from the other form of the product rule, $\textbf{P}(X,Y \mid Z) = \textbf{P}(Y \mid X,Z)\,\textbf{P}(X \mid Z)$, by exchanging the roles of $X$ and $Y$. (For values with $P(y,z) = 0$ the conditional $P(x \mid y,z)$ is undefined, and the statements are understood to hold wherever both sides are defined.)
