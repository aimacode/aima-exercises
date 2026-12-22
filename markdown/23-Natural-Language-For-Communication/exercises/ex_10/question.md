

In this exercise you will transform $\mathcal{E}_0$  into
Chomsky Normal Form (CNF). There are five steps: (a) Add a new start
symbol, (b) Eliminate $\epsilon$ rules, (c) Eliminate multiple words on
right-hand sides, (d) Eliminate rules of the form
($X \;\rightarrow\; Y$),
(e) Convert long right-hand sides into binary rules.<br>

1.  The start symbol, $S$, can occur only on the left-hand side in CNF.
    Replace $S$ everywhere by a new symbol
    $S'$ and add a rule of the form
    $S \;\rightarrow\; S'$.<br>

2.  The empty string, $\epsilon$ cannot appear on the right-hand side
    in CNF. $\mathcal{E}_0$ does not have any rules with $\epsilon$, so this is not
    an issue.<br>

3.  A word can appear on the right-hand side in a rule only of the form
    ($X \;\rightarrow\; \mathit{word}$).
    Replace each rule of the form
    ($X \;\rightarrow\; \ldots\, \mathit{word}\, \ldots$)
    with ($X \;\rightarrow\; \ldots\, W'\, \ldots$)
    and ($W' \;\rightarrow\; \mathit{word}$),
    using a new symbol $W'$.<br>

4.  A rule ($X \;\rightarrow\; Y$)
    is not allowed in CNF; it must be ($X \;\rightarrow\; Y\; Z$)
    or ($X \;\rightarrow\; \mathit{word}$).
    Replace each rule of the form ($X \;\rightarrow\; Y$)
    with a set of rules of the form ($X \;\rightarrow\; \ldots$), one
    for each rule ($Y \;\rightarrow\; \ldots$),
    where ($\ldots$) indicates one or more symbols.<br>

5.  Replace each rule of the form ($X \;\rightarrow\; Y\; Z\, \ldots$)
    with two rules, ($X \;\rightarrow\; Y\; Z'$)
    and ($Z' \;\rightarrow\; Z\, \ldots$), where $Z'$ is a new symbol.<br>

Show each step of the process and the final set of rules.<br>
