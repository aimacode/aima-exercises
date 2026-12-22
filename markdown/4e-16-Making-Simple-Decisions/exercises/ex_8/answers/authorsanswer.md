1.  (i) No. $VPI(SMove, SRead) = VPI(SMove | SRead) + VPI(SRead)$, therefore we can cancel $VPI(SRead)$ from both sides, which becomes asking if $VPI(SMove | SRead) \gt 0$. And we can see that cannot be true, because after shading in $SRead$, there is no active path connecting $SMove$ and $U$.

    (ii) No. $VPI(SRead)$ could be $\gt 0$ because $SRead-MOVE-U$ is an active path between $SRead$ and $U$.

2.  $EU(action) = \sum_{loc}P(loc)\sum_{move} P(move) U(action, loc, move)$

    We can eliminate $SRead$ and $SLoc$ via marginalization, so they don't need to be included in the expression.

3.  (i) Substituting in the definitions:

    $$\begin{split} VPI (SLoc) &= MEU(SLoc) - MEU(\emptyset) \\ &= \left(\sum_{sloc} P(sloc) \, MEU(SLoc = sloc)\right) - \max_a EU(a) \end{split}$$

    (ii) We should pay

    $$\begin{split} VPI (SRead | SLoc) &= VPI (SRead, SLoc) - VPI (SLoc) \\ &= VPI(SRead) + VPI(SLoc|SRead) - VPI(SLoc)\\ &= VPI(SRead) + 0 - VPI(SLoc)\\ &= VPI(SRead) - VPI(SLoc) \end{split}$$
