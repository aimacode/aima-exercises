**a.** Every cat loves its mother or father.

&emsp;(i) $\forall\,x\; \mathit{Cat}(x) \Rightarrow \mathit{Loves}(x,\mathit{Mother}(x)\lor \mathit{Father}(x))$.<br>
&emsp;&emsp;(2) Syntactically invalid. Cannot have a disjunction inside a term.

&emsp;(ii) $\forall\,x\; \lnot \mathit{Cat}(x) \lor \mathit{Loves}(x,\mathit{Mother}(x)) \lor \mathit{Loves}(x,\mathit{Father}(x))$.<br>
&emsp;&emsp;(1) Correct. (Rewrite as implication with disjunctive consequence.)

&emsp;(iii) $\forall\,x\; \mathit{Cat}(x) \land (\mathit{Loves}(x,\mathit{Mother}(x))\lor \mathit{Loves}(x,\mathit{Father}(x)))$.<br>
&emsp;&emsp;(3) Incorrect. Use of ${\land}$ with $\forall$ means that everything is asserted to be a cat.

**b.** Every dog who loves one of its brothers is happy.

&emsp;(i) $\forall\,x\; \mathit{Dog}(x) \land (\exists y\ \mathit{Brother}(y,x) \land \mathit{Loves}(x,y)) \Rightarrow \mathit{Happy}(x)$.<br>
&emsp;&emsp;(1) Correct.

&emsp;(ii) $\forall\,x,y\; \mathit{Dog}(x) \land \mathit{Brother}(y,x) \land \mathit{Loves}(x,y) \Rightarrow \mathit{Happy}(x)$.<br>
&emsp;&emsp;(1) Correct. Logically equivalent to (i).

&emsp;(iii) $\forall\,x\; \mathit{Dog}(x) \land [\forall\,y\; \mathit{Brother}(y,x) \Leftrightarrow \mathit{Loves}(x,y)] \Rightarrow \mathit{Happy}(x)$.<br>
&emsp;&emsp;(3) Incorrect. States that dogs are happy if they love all of, and only, their brothers.

**c.** No dog bites a child of its owner.

&emsp;(i) $\forall\,x\; \mathit{Dog}(x) \Rightarrow \lnot \mathit{Bites}(x,\mathit{Child}(\mathit{Owner}(x)))$.<br>
&emsp;&emsp;(3) Incorrect. Uses $\mathit{Child}$ as a function instead of a relation.

&emsp;(ii) $\lnot \exists\,x,y\; \mathit{Dog}(x) \land \mathit{Child}(y,\mathit{Owner}(x)) \land \mathit{Bites}(x,y)$.<br>
&emsp;&emsp;(1) Correct.

&emsp;(iii) $\forall\,x\; \mathit{Dog}(x) \Rightarrow (\forall\,y\; \mathit{Child}(y,\mathit{Owner}(x)) \Rightarrow \lnot \mathit{Bites}(x,y))$.<br>
&emsp;&emsp;(1) Correct. Logically equivalent to (ii).

&emsp;(iv) $\lnot \exists\,x\; \mathit{Dog}(x) \Rightarrow (\exists\,y\; \mathit{Child}(y,\mathit{Owner}(x)) \land \mathit{Bites}(x,y))$.<br>
&emsp;&emsp;(3) Incorrect. Uses $\Rightarrow$ with $\exists$.

**d.** Everyone's zip code within a state has the same first digit.

&emsp;(i) $\forall\,x,s,z_1\; [\mathit{State}(s) \land \mathit{LivesIn}(x,s) \land \mathit{Zip}(x)= z_1] \Rightarrow {}$ $[\forall\,y,z_2\; \mathit{LivesIn}(y,s) \land \mathit{Zip}(y)= z_2 \Rightarrow \mathit{Digit}(1,z_1) = \mathit{Digit}(1,z_2) ]$.<br>
&emsp;&emsp;(1) Correct.

&emsp;(ii) $\forall\,x,s\; [\mathit{State}(s) \land \mathit{LivesIn}(x,s) \land \exists\,z_1\; \mathit{Zip}(x)= z_1] \Rightarrow {}$ $[\forall\,y,z_2\; \mathit{LivesIn}(y,s) \land \mathit{Zip}(y)= z_2 \land \mathit{Digit}(1,z_1) = \mathit{Digit}(1,z_2) ]$.<br>
&emsp;&emsp;(2) Syntactically invalid. Uses $z_1$ outside scope of its quantifier. Also uses ${\land}$ as the main connective in the universally quantified RHS.

&emsp;(iii) $\forall\,x,y,s\; \mathit{State}(s) \land \mathit{LivesIn}(x,s) \land \mathit{LivesIn}(y,s) \Rightarrow \mathit{Digit}(1,\mathit{Zip}(x)= \mathit{Zip}(y))$.<br>
&emsp;&emsp;(2) Syntactically invalid. Cannot use equality within a term.

&emsp;(iv) $\forall\,x,y,s\; \mathit{State}(s) \land \mathit{LivesIn}(x,s) \land \mathit{LivesIn}(y,s) \Rightarrow {}$ $\mathit{Digit}(1,\mathit{Zip}(x)) = \mathit{Digit}(1,\mathit{Zip}(y))$.<br>
&emsp;&emsp;(1) Correct. Since $\mathit{Zip}$ is a function, there is no need to define additional variables to name the zip codes.
