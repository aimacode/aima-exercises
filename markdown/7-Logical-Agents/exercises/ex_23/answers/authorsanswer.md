**a.** A simple truth table has eight rows, and shows that the sentence is true for all models and hence valid.

**b.** For the left-hand side we have:

$$\begin{array}{lll} (Food \Rightarrow Party) \lor (Drinks \Rightarrow Party)\\ (\lnot Food \lor Party) \lor (\lnot Drinks \lor Party)\\ (\lnot Food \lor Party \lor \lnot Drinks \lor Party)\\ (\lnot Food \lor \lnot Drinks \lor Party) \end{array}$$

and for the right-hand side we have

$$\begin{array}{lll} ( Food \land Drinks ) \Rightarrow Party\\ \lnot ( Food \land Drinks ) \lor Party\\ (\lnot Food \lor \lnot Drinks ) \lor Party\\ (\lnot Food \lor \lnot Drinks \lor Party) \end{array}$$

The two sides are identical in CNF, and hence the original sentence is of the form $P\Rightarrow P$, which is valid for any $P$.

**c.** To prove that a sentence is valid, prove that its negation is unsatisfiable. I.e., negate it, convert to CNF, use resolution to prove a contradiction. We can use the above CNF result for the LHS.

$$\begin{array}{lll} \lnot [[ (Food \Rightarrow Party) \lor (Drinks \Rightarrow Party) ] \Rightarrow [ ( Food \land Drinks ) \Rightarrow Party]]\\ \,[ (Food \Rightarrow Party) \lor (Drinks \Rightarrow Party) ] \land \lnot [ ( Food \land Drinks ) \Rightarrow Party]\\ ( \lnot Food \lor \lnot Drinks \lor Party) \land Food \land Drinks \land \lnot Party \end{array}$$

Each of the three unit clauses resolves in turn against the first clause, leaving an empty clause.
