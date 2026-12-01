The variables are $WA$, $NT$, $SA$, $Q$, $NSW$, $V$ and $T$, with domains $\{red, green, blue\}$, and the partial assignment fixes $D_{WA} = \{green\}$ and $D_V = \{red\}$. AC-3 starts with all the arcs in the queue, and each revision of an arc $(X_i, X_j)$ removes from $D_i$ the values that have no different value in $D_j$. One possible order of the revisions that remove something is the following:

1. $(SA, WA)$ removes $green$ and $(SA, V)$ removes $red$, so that $D_{SA} = \{blue\}$;
2. $(NT, WA)$ removes $green$, and then $(NT, SA)$ removes $blue$, so that $D_{NT} = \{red\}$;
3. $(NSW, V)$ removes $red$, and then $(NSW, SA)$ removes $blue$, so that $D_{NSW} = \{green\}$;
4. $(Q, SA)$, $(Q, NT)$ and $(Q, NSW)$ remove $blue$, $red$ and $green$, so that $D_Q = \{\,\}$.

Since a domain is empty, AC-3 returns failure, and therefore the partial assignment $WA = green$, $V = red$ cannot be extended to a solution. The order of the revisions changes which domain is emptied first, though not the outcome: e.g., if $Q$ is reduced to $\{blue\}$ (from $NT = red$ and $NSW = green$) before $SA$ is revised against it, it is $D_{SA}$ that is emptied, since $SA$ is adjacent to all of $WA = green$, $NT = red$, $Q = blue$, $NSW = green$ and $V = red$. (The `AC3` of aima-python keeps the arcs in a set, so the domain that it empties may change from one run to another.)
