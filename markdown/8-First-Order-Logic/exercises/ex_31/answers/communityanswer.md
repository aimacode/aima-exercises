**Vocabulary.**

- $\mathit{Student}(x)$, $\mathit{Person}(x)$, $\mathit{Man}(x)$, $\mathit{Politician}(x)$, $\mathit{Agent}(x)$, $\mathit{Barber}(x)$, $\mathit{Smart}(x)$, $\mathit{Insured}(x)$, $\mathit{InTown}(x)$: unary predicates with the obvious meaning;
- $\mathit{Takes}(x, c, s)$, $\mathit{Passes}(x, c, s)$: student $x$ takes / passes course $c$ in semester $s$; $\mathit{Score}(x, c, s)$: function, the score of $x$ in $c$ in semester $s$;
- $\mathit{French}$, $\mathit{Greek}$: constants for the courses; $\mathit{Spring2001}$: a semester;
- $\mathit{Policy}(p)$, $\mathit{Expensive}(p)$; $\mathit{Buys}(x, p)$: $x$ buys policy $p$; $\mathit{Sells}(a, p, x)$: $a$ sells policy $p$ to $x$;
- $\mathit{Shaves}(x, y)$: $x$ shaves $y$;
- $\mathit{Born}(x, c)$: $x$ was born in country $c$; $\mathit{Parent}(p, x)$; $\mathit{Resident}(x, c)$; $\mathit{Citizen}(x, c, r)$: $x$ is a citizen of $c$ for reason $r$, with constants $\mathit{UK}$, $\mathit{Birth}$, $\mathit{Descent}$;
- $\mathit{Fools}(x, y, t)$: $x$ fools $y$ at time $t$;
- $\mathit{Hellene}(x)$: $x$ is Greek (a person); $\mathit{Speaks}(x, l)$.

**Sentences.**

1. $\exists x \ \mathit{Student}(x) \land \mathit{Takes}(x, \mathit{French}, \mathit{Spring2001})$.
2. $\forall x, s \ \mathit{Student}(x) \land \mathit{Takes}(x, \mathit{French}, s) \Rightarrow \mathit{Passes}(x, \mathit{French}, s)$.
3. $\exists x \ \mathit{Student}(x) \land \mathit{Takes}(x, \mathit{Greek}, \mathit{Spring2001}) \land \forall y \ (\mathit{Student}(y) \land \mathit{Takes}(y, \mathit{Greek}, \mathit{Spring2001}) \Rightarrow y = x)$.
4. $\forall s \ \exists x \ \mathit{Takes}(x, \mathit{Greek}, s) \land \forall y \ (\mathit{Takes}(y, \mathit{French}, s) \Rightarrow \mathit{Score}(x, \mathit{Greek}, s) \gt \mathit{Score}(y, \mathit{French}, s))$.
   ("Always" is read as "in every semester"; some Greek score beats every French score, so the best Greek score does. If Greek is not offered in every semester, add $\exists z \ \mathit{Takes}(z, \mathit{Greek}, s)$ as an antecedent.)
5. $\forall x, p \ \mathit{Person}(x) \land \mathit{Policy}(p) \land \mathit{Buys}(x, p) \Rightarrow \mathit{Smart}(x)$.
6. $\lnot \exists x, p \ \mathit{Person}(x) \land \mathit{Policy}(p) \land \mathit{Expensive}(p) \land \mathit{Buys}(x, p)$.
7. $\exists a \ \mathit{Agent}(a) \land \forall p, x \ (\mathit{Policy}(p) \land \mathit{Sells}(a, p, x) \Rightarrow \mathit{Person}(x) \land \lnot \mathit{Insured}(x))$.
8. $\exists b \ \mathit{Barber}(b) \land \forall x \ (\mathit{Man}(x) \land \mathit{InTown}(x) \land \lnot \mathit{Shaves}(x, x) \Rightarrow \mathit{Shaves}(b, x))$.
9. $\forall x \ \mathit{Person}(x) \land \mathit{Born}(x, \mathit{UK}) \land [\forall p \ (\mathit{Parent}(p, x) \Rightarrow (\exists r \ \mathit{Citizen}(p, \mathit{UK}, r)) \lor \mathit{Resident}(p, \mathit{UK}))] \Rightarrow \mathit{Citizen}(x, \mathit{UK}, \mathit{Birth})$.
10. $\forall x \ \mathit{Person}(x) \land \lnot \mathit{Born}(x, \mathit{UK}) \land [\exists p \ \mathit{Parent}(p, x) \land \mathit{Citizen}(p, \mathit{UK}, \mathit{Birth})] \Rightarrow \mathit{Citizen}(x, \mathit{UK}, \mathit{Descent})$.
11. $\forall x \ \mathit{Politician}(x) \Rightarrow [\exists y \ \forall t \ \mathit{Person}(y) \land \mathit{Fools}(x, y, t)] \land [\exists t \ \forall y \ \mathit{Person}(y) \Rightarrow \mathit{Fools}(x, y, t)] \land \lnot [\forall t \ \forall y \ \mathit{Person}(y) \Rightarrow \mathit{Fools}(x, y, t)]$.
12. $\exists l \ \forall x \ \mathit{Hellene}(x) \Rightarrow \mathit{Speaks}(x, l)$.
    (This reads "the same language" as "some language spoken by all Greeks". The alternative reading, that all Greeks speak exactly the same languages, is $\forall x, y, l \ \mathit{Hellene}(x) \land \mathit{Hellene}(y) \land \mathit{Speaks}(x, l) \Rightarrow \mathit{Speaks}(y, l)$.)
