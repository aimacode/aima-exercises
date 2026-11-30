The edges are $A_1A_2$, $A_2A_3$, $A_3A_4$, $A_iH$ ($i = 1,\ldots,4$), $HT$, $TF_1$, $TF_2$. In conflict-directed backjumping each variable $X$ keeps a conflict set $\textit{conf}(X)$: the earlier variables whose values ruled out some value of $X$. When $X$ has no value left, the search jumps back to the most recent variable $Y$ in $\textit{conf}(X)$, and sets $\textit{conf}(Y) \leftarrow \textit{conf}(Y) \cup \textit{conf}(X) \setminus \{Y\}$.

The order is $A_1, H, A_4, F_1, A_2, F_2, A_3, T$ and the values are tried in the order $R, G, B$.

1. $A_1 = R$.
2. $H$: $R$ conflicts with $A_1$; $H = G$. $\textit{conf}(H) = \{A_1\}$.
3. $A_4$: neighbors $A_3$ (unassigned) and $H = G$; $A_4 = R$. $\textit{conf}(A_4) = \{\}$.
4. $F_1$: its only neighbor $T$ is unassigned; $F_1 = R$.
5. $A_2$: $R$ conflicts with $A_1$, $G$ with $H$; $A_2 = B$. $\textit{conf}(A_2) = \{A_1, H\}$.
6. $F_2 = R$.
7. $A_3$: neighbors $A_2 = B$, $A_4 = R$, $H = G$: $R$ conflicts with $A_4$, $G$ with $H$, $B$ with $A_2$. No value left; $\textit{conf}(A_3) = \{A_4, H, A_2\}$.
   **Backjump** to the most recent variable of $\textit{conf}(A_3)$, which is $A_2$ (skipping $F_2$, which has nothing to do with the failure). $\textit{conf}(A_2) \leftarrow \{A_1, H\} \cup \{A_4, H, A_2\} \setminus \{A_2\} = \{A_1, H, A_4\}$.
8. $A_2$ has no values left ($R$ and $G$ were ruled out, $B$ has just failed). **Backjump** to the most recent variable of $\textit{conf}(A_2) = \{A_1, H, A_4\}$, which is $A_4$ (skipping $F_1$). $\textit{conf}(A_4) \leftarrow \{\} \cup \{A_1, H, A_4\} \setminus \{A_4\} = \{A_1, H\}$.
9. $A_4$: next value $G$ conflicts with $H$; $A_4 = B$.
10. $F_1 = R$ (assigned again, since everything after $A_4$ was undone).
11. $A_2$: $R$ conflicts with $A_1$, $G$ with $H$; $A_2 = B$.
12. $F_2 = R$.
13. $A_3$: neighbors $A_2 = B$, $A_4 = B$, $H = G$; $A_3 = R$.
14. $T$: neighbors $H = G$, $F_1 = R$, $F_2 = R$; $A_3$ is not a neighbor, so $T = B$.

Solution: $A_1 = R$, $A_2 = B$, $A_3 = R$, $A_4 = B$, $H = G$, $T = B$, $F_1 = R$, $F_2 = R$. Every edge joins different colors ($A_1A_2$: $R/B$, $A_2A_3$: $B/R$, $A_3A_4$: $R/B$, $A_iH$: $R$ or $B$ against $G$, $HT$: $G/B$, $TF_i$: $B/R$).

The point of the exercise is in steps 7 and 8: chronological backtracking would have gone back to $F_2$ and then $F_1$, trying all their values uselessly, since they play no part in the conflict, while conflict-directed backjumping goes straight to $A_4$, the real culprit (with $A_4 = R$ and $H = G$, $A_2$ and $A_3$ would both have to be $B$).
