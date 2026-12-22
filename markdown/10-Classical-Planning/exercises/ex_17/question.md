

Consider how to translate a set of action
schemas into the successor-state axioms of situation calculus.<br>

1.  Consider the schema for ${\mathit{Fly}}(p,{\mathit{from}},{\mathit{to}})$. Write a
    logical definition for the predicate
    ${\mathit{Poss}}({\mathit{Fly}}(p,{\mathit{from}},{\mathit{to}}),s)$, which is true if the
    preconditions for ${\mathit{Fly}}(p,{\mathit{from}},{\mathit{to}})$ are satisfied in
    situation $s$.<br>

2.  Next, assuming that ${\mathit{Fly}}(p,{\mathit{from}},{\mathit{to}})$ is the only action
    schema available to the agent, write down a successor-state axiom
    for ${\mathit{At}}(p,x,s)$ that captures the same information as the
    action schema.<br>

3.  Now suppose there is an additional method of travel:
    ${\mathit{Teleport}}(p,{\mathit{from}},{\mathit{to}})$. It has the additional
    precondition $\lnot {\mathit{Warped}}(p)$ and the additional effect
    ${\mathit{Warped}}(p)$. Explain how the situation calculus knowledge base
    must be modified.<br>

4.  Finally, develop a general and precisely specified procedure for
    carrying out the translation from a set of action schemas to a set
    of successor-state axioms.<br>
