The partial assignment fixes $D_{WA} = \{red\}$ and $D_V = \{blue\}$, and AC-3 revises the arcs of the map of Australia (all domains are $\{red, green, blue\}$) as follows, listing only the revisions that remove values:

1. $(SA, WA)$ removes $red$ and $(SA, V)$ removes $blue$, so that $D_{SA} = \{green\}$;
2. $(NT, WA)$ removes $red$, and then $(NT, SA)$ removes $green$, so that $D_{NT} = \{blue\}$;
3. $(NSW, V)$ removes $blue$, and then $(NSW, SA)$ removes $green$, so that $D_{NSW} = \{red\}$;
4. $(Q, SA)$, $(Q, NT)$ and $(Q, NSW)$ remove $green$, $blue$ and $red$, so that $D_Q = \{\,\}$.

The empty domain shows that the partial assignment $WA = red$, $V = blue$ is inconsistent. With another order of the arcs a different domain may be emptied (e.g., if $Q$ is reduced to $\{green\}$ before $SA$ is revised against it, it is $D_{SA}$ that is emptied, since $SA$ is adjacent to five regions that by then use all three colors), but some domain is always emptied.
