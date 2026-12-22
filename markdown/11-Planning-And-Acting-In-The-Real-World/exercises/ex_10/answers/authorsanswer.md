Using the second definition of $Clear$ in the chapter&mdash;namely, that there is a clear space for a block&mdash;the only change is that the destination remains clear if it is the table:

$$\begin{array}{l} Action(Move(b,x,y),\\ \quad \text{Precond: }On(b,x) \land Clear(b) \land Clear(y),\\ \quad \text{Effect: }On(b,y) \land Clear(x) \land \lnot On(b,x) \land (\mathbf{when}~y\neq Table{:}~\lnot Clear(y))) \end{array}$$
