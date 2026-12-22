

The DPLL satisfiability algorithm is a backtracking search algorithm with 3 heuristic improvements: <span style="font-variant:small-caps">pure-symbols</span>, <span style="font-variant:small-caps">unit-clauses</span>, and <span style="font-variant:small-caps">early termination</span>. This question connects these improvements to more general CSP techniques used with backtracking search.<br>

1.  In the following CNF expression, which symbols are pure and what value does the <span style="font-variant:small-caps">pure-symbols</span> heuristic assign to those symbols?<br>

    $$(C \lor D) \land (C \lor \lnot A) \land (\lnot D \lor A) \land (\lnot B \lor A)$$

2.  Which of the following CSP techniques are equivalent to the <span style="font-variant:small-caps">pure-symbols</span> and <span style="font-variant:small-caps">unit-clauses</span> heuristics when applied to SAT for CNF sentences?<br>

    <span style="font-variant:small-caps">minimum-remaining-values</span><br>

    <span style="font-variant:small-caps">forward-checking</span><br>

    <span style="font-variant:small-caps">least-constraining-value</span><br>

    <span style="font-variant:small-caps">backtracking</span><br>

    No equivalent CSP technique<br>

3.  DPLL performs early termination in two steps: <span style="font-variant:small-caps">success-detection</span> and <span style="font-variant:small-caps">failure-detection</span>. First, <span style="font-variant:small-caps">success-detection</span> checks to see if <i>all</i> clauses evaluate to true. If so, the sentence is satisfiable and any unassigned propositional symbols can be assigned arbitrarily. Next, <span style="font-variant:small-caps">failure-detection</span> checks if <i>any</i> clause evaluates to false. In this case the sentence is unsatisfiable and this branch of the search can be pruned. Which, if any, of these forms of early termination does the general CSP backtracking algorithm use?
