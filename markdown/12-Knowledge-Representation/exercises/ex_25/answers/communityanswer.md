With $\mathit{Son}(x,y)$, $\mathit{Daughter}(x,y)$ and $\mathit{Spouse}(x,y)$ for the roles ($y$ is a son, daughter, spouse of $x$), $\mathit{Department}(x,y)$ for the role filled by the departments of $x$, and unary predicates for the concepts, the description denotes the set of objects $x$ such that

$$
\begin{aligned}
&\mathit{Man}(x)\\
\land\ &\exists\,s_1, s_2, s_3\ \ \mathit{Son}(x,s_1) \land \mathit{Son}(x,s_2) \land \mathit{Son}(x,s_3) \land s_1 \ne s_2 \land s_1 \ne s_3 \land s_2 \ne s_3\\
\land\ &\lnot\exists\,d_1, d_2, d_3\ \ \mathit{Daughter}(x,d_1) \land \mathit{Daughter}(x,d_2) \land \mathit{Daughter}(x,d_3) \land d_1 \ne d_2 \land d_1 \ne d_3 \land d_2 \ne d_3\\
\land\ &\forall\,s\ \ \mathit{Son}(x,s) \Rightarrow \bigl(\mathit{Unemployed}(s) \land \mathit{Married}(s) \land \forall\,p\ (\mathit{Spouse}(s,p) \Rightarrow \mathit{Doctor}(p))\bigr)\\
\land\ &\forall\,d\ \ \mathit{Daughter}(x,d) \Rightarrow \bigl(\mathit{Professor}(d) \land \mathit{Department}(d, \mathit{Physics}) \land \mathit{Department}(d, \mathit{Math})\bigr),
\end{aligned}
$$

i.e., a concept $C$ defined by this description is $\forall\,x\ C(x) \Leftrightarrow \phi(x)$, with $\phi(x)$ the formula above.

Some comments on the result. (i) The first-order version is much longer and less readable, mainly because of the number restrictions: $\mathit{AtLeast}(n, R)$ needs $n$ variables and $n(n-1)/2$ inequalities, and $\mathit{AtMost}(n, R)$ the negation of the same with $n+1$ variables, so their size grows quadratically with $n$. (ii) $\mathit{Fills}(\mathit{Department}, \mathit{Physics}, \mathit{Math})$ means that both individuals fill the role, so each daughter must be in both departments; the English gloss of the chapter ("professors in physics or math departments") would require a disjunction, which CLASSIC deliberately does not allow here. (iii) $\mathit{Married}$ is an atomic concept unrelated to the role $\mathit{Spouse}$; if it is meant as "has a spouse", it should be $\exists\,p\ \mathit{Spouse}(s,p)$, which the description logic would write $\mathit{AtLeast}(1, \mathit{Spouse})$. (iv) The translation is into a fragment of first-order logic in which every quantifier is guarded by a role and the formula has a single free variable. Subsumption in description logics is decidable because of this restricted form (and, for CLASSIC, tractable), while the same question in full first-order logic is undecidable in general.
