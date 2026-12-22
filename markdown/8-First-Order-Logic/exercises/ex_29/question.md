

For each of the following sentences in English, decide if the
accompanying first-order logic sentence is a good translation. If not,
explain why not and correct it.<br>

1.  Any apartment in London has lower rent than some apartments
    in Paris.<br>

    $$
    \begin{array}{l}
    {\forall\,x\;\;} [{\mathit{Apt}}(x) \land {\mathit{In}}(x,{\mathit{London}})] {\:\;{\Rightarrow}\:\;}{\exists\,y\;\;} ([{\mathit{Apt}}(y) \land {\mathit{In}}(y,{\mathit{Paris}})] {\:\;{\Rightarrow}\:\;}{}\\
    \ \ \ \ \ \ ({\mathit{Rent}}(x) \lt {\mathit{Rent}}(y))) \ .
    \end{array}
    $$

2.  There is exactly one apartment in Paris with rent below \$1000.<br>

    $$
    \begin{array}{l}
    {\exists\,x\;\;} {\mathit{Apt}}(x) \land {\mathit{In}}(x,{\mathit{Paris}}) \land {}\\
    \ \ \ \ \ \ {\forall\,y\;\;} [{\mathit{Apt}}(y) \land {\mathit{In}}(y,{\mathit{Paris}}) \land ({\mathit{Rent}}(y) \lt {\mathit{Dollars}}(1000)) ]{\:\;{\Rightarrow}\:\;}(y{ {\,=\,}}x).
    \end{array}
    $$

3.  If an apartment is more expensive than all apartments in London, it
    must be in Moscow.<br>

    $$
    \begin{array}{l}
    {\forall\,x\;\;} {\mathit{Apt}}(x) \land [{\forall\,y\;\;} {\mathit{Apt}}(y) \land {\mathit{In}}(y,{\mathit{London}}) \land ({\mathit{Rent}}(x) \gt {\mathit{Rent}}(y))] {\:\;{\Rightarrow}\:\;}{}\\
    \ \ \ \ \ \ {\mathit{In}}(x,{\mathit{Moscow}}).
    \end{array}
    $$
