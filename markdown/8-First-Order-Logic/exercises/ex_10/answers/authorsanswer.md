**a.** Paris and Marseilles are both in France.

&emsp;(i) $\mathit{In}(\mathit{Paris} \land \mathit{Marseilles}, \mathit{France})$.<br>
&emsp;&emsp;(2) Syntactically invalid. Cannot use conjunction inside a term.

&emsp;(ii) $\mathit{In}(\mathit{Paris},\mathit{France}) \land \mathit{In}(\mathit{Marseilles},\mathit{France})$.<br>
&emsp;&emsp;(1) Correct.

&emsp;(iii) $\mathit{In}(\mathit{Paris},\mathit{France}) \lor \mathit{In}(\mathit{Marseilles},\mathit{France})$.<br>
&emsp;&emsp;(3) Incorrect. Disjunction does not express "both."

**b.** There is a country that borders both Iraq and Pakistan.

&emsp;(i) $\exists\,c\;$ $\mathit{Country}(c) \land \mathit{Border}(c,\mathit{Iraq}) \land \mathit{Border}(c,\mathit{Pakistan})$.<br>
&emsp;&emsp;(1) Correct.

&emsp;(ii) $\exists\,c\;$ $\mathit{Country}(c) \Rightarrow [\mathit{Border}(c,\mathit{Iraq}) \land \mathit{Border}(c,\mathit{Pakistan})]$.<br>
&emsp;&emsp;(3) Incorrect. Use of implication in existential.

&emsp;(iii) $[\exists\,c\;$ $\mathit{Country}(c)] \Rightarrow [\mathit{Border}(c,\mathit{Iraq}) \land \mathit{Border}(c,\mathit{Pakistan})]$.<br>
&emsp;&emsp;(2) Syntactically invalid. Variable $c$ used outside the scope of its quantifier.

&emsp;(iv) $\exists\,c\;$ $\mathit{Border}(\mathit{Country}(c),\mathit{Iraq} \land \mathit{Pakistan})$.<br>
&emsp;&emsp;(2) Syntactically invalid. Cannot use conjunction inside a term.

**c.** All countries that border Ecuador are in South America.

&emsp;(i) $\forall\,c\; Country(c) \land \mathit{Border}(c,\mathit{Ecuador}) \Rightarrow \mathit{In}(c,\mathit{SouthAmerica})$.<br>
&emsp;&emsp;(1) Correct.

&emsp;(ii) $\forall\,c\; \mathit{Country}(c) \Rightarrow [\mathit{Border}(c,\mathit{Ecuador}) \Rightarrow \mathit{In}(c,\mathit{SouthAmerica})]$.<br>
&emsp;&emsp;(1) Correct. Equivalent to (i).

&emsp;(iii) $\forall\,c\; [\mathit{Country}(c) \Rightarrow \mathit{Border}(c,\mathit{Ecuador})] \Rightarrow \mathit{In}(c,\mathit{SouthAmerica})$.<br>
&emsp;&emsp;(3) Incorrect. The implication in the LHS is effectively an implication in an existential; in particular, it sanctions the RHS for all non-countries.

&emsp;(iv) $\forall\,c\; Country(c) \land \mathit{Border}(c,\mathit{Ecuador}) \land \mathit{In}(c,\mathit{SouthAmerica})$.<br>
&emsp;&emsp;(3) Incorrect. Uses conjunction as main connective of a universal quantifier.

**d.** No region in South America borders any region in Europe.

&emsp;(i) $\lnot [\exists\,c,d\; \mathit{In}(c,\mathit{SouthAmerica}) \land \mathit{In}(d,\mathit{Europe}) \land \mathit{Borders}(c,d)]$.<br>
&emsp;&emsp;(1) Correct.

&emsp;(ii) $\forall\,c,d\; [\mathit{In}(c,\mathit{SouthAmerica}) \land \mathit{In}(d,\mathit{Europe})] \Rightarrow \lnot \mathit{Borders}(c,d)]$.<br>
&emsp;&emsp;(1) Correct.

&emsp;(iii) $\lnot \forall\,c\; \mathit{In}(c,\mathit{SouthAmerica}) \Rightarrow \exists\,d\; \mathit{In}(d,\mathit{Europe}) \land \lnot \mathit{Borders}(c,d)$.<br>
&emsp;&emsp;(3) Incorrect. This says there is some country in South America that borders every country in Europe!

&emsp;(iv) $\forall\,c\; \mathit{In}(c,\mathit{SouthAmerica}) \Rightarrow \forall\,d\; \mathit{In}(d,\mathit{Europe}) \Rightarrow \lnot \mathit{Borders}(c,d)$.<br>
&emsp;&emsp;(1) Correct.

**e.** No two adjacent countries have the same map color.

&emsp;(i) $\forall\,x,y\; \lnot \mathit{Country}(x) \lor \lnot \mathit{Country}(y) \lor \lnot \mathit{Borders}(x,y) \lor {}$ $\lnot (\mathit{MapColor}(x) = \mathit{MapColor}(y))$.<br>
&emsp;&emsp;(1) Correct.

&emsp;(ii) $\forall\,x,y\; (\mathit{Country}(x) \land \mathit{Country}(y) \land \mathit{Borders}(x,y) \land \lnot(x=y)) \Rightarrow {}$ $\lnot (\mathit{MapColor}(x) = \mathit{MapColor}(y))$.<br>
&emsp;&emsp;(1) Correct. The inequality is unnecessary because no country borders itself.

&emsp;(iii) $\forall\,x,y\; \mathit{Country}(x) \land \mathit{Country}(y) \land \mathit{Borders}(x,y) \land {}$ $\lnot (\mathit{MapColor}(x) = \mathit{MapColor}(y))$.<br>
&emsp;&emsp;(3) Incorrect. Uses conjunction as main connective of a universal quantifier.

&emsp;(iv) $\forall\,x,y\; (\mathit{Country}(x) \land \mathit{Country}(y) \land \mathit{Borders}(x,y) ) \Rightarrow \mathit{MapColor}(x\neq y)$.<br>
&emsp;&emsp;(2) Syntactically invalid. Cannot use inequality inside a term.
