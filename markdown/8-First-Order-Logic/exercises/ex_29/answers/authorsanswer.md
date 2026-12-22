**a.** Any apartment in London has lower rent than some apartments in Paris.

$$\begin{array}{lll} \forall\,x\; [\mathit{Apt}(x) \land \mathit{In}(x,\mathit{London})] \Rightarrow \exists\,y\; ([\mathit{Apt}(y) \land \mathit{In}(y,\mathit{Paris})] \Rightarrow {}\\ \ \ \ \ \ \ (\mathit{Rent}(x) \lt \mathit{Rent}(y))) \ . \end{array}$$

This uses $\Rightarrow$ with $\exists$; replacing it with $\land$ makes the sentence correct:

$$\begin{array}{lll} \forall\,x\; [\mathit{Apt}(x) \land \mathit{In}(x,\mathit{London})] \Rightarrow \exists\,y\; ([\mathit{Apt}(y) \land \mathit{In}(y,\mathit{Paris})] \land {}\\ \ \ \ \ \ \ (\mathit{Rent}(x) \lt \mathit{Rent}(y))) \ . \end{array}$$

**b.** There is exactly one apartment in Paris with rent below \$1000.

$$\begin{array}{lll} \exists\,x\; \mathit{Apt}(x) \land \mathit{In}(x,\mathit{Paris}) \land {}\\ \ \ \ \ \ \ \forall\,y\; [\mathit{Apt}(y) \land \mathit{In}(y,\mathit{Paris}) \land (\mathit{Rent}(y) \lt \mathit{Dollars}(1000)) ]\Rightarrow (y= x). \end{array}$$

This sentence would hold in a world with no apartments below \$1000. We need to say that $x$ has the required property:

$$\begin{array}{lll} \exists\,x\; \mathit{Apt}(x) \land \mathit{In}(x,\mathit{Paris}) \land (\mathit{Rent}(x) \lt \mathit{Dollars}(1000)) \land {}\\ \ \ \ \ \ \ \forall\,y\; [\mathit{Apt}(y) \land \mathit{In}(y,\mathit{Paris}) \land (\mathit{Rent}(y) \lt \mathit{Dollars}(1000)) ]\Rightarrow (y= x). \end{array}$$

**c.** If an apartment is more expensive than all apartments in London, it must be in Moscow.

$$\begin{array}{lll} \forall\,x\; \mathit{Apt}(x) \land [\forall\,y\; \mathit{Apt}(y) \land \mathit{In}(y,\mathit{London}) \land (\mathit{Rent}(x) \gt \mathit{Rent}(y))] \Rightarrow {}\\ \ \ \ \ \ \ \mathit{In}(x,\mathit{Moscow}). \end{array}$$

This uses ${\land}$ with $\forall$. Replacing it with an implication fixes the problem:

$$\begin{array}{lll} \forall\,x\; \mathit{Apt}(x) \land [\forall\,y\; \mathit{Apt}(y) \land \mathit{In}(y,\mathit{London}) \Rightarrow (\mathit{Rent}(x) \gt \mathit{Rent}(y))] \Rightarrow {}\\ \ \ \ \ \ \ \mathit{In}(x,\mathit{Moscow}). \end{array}$$
