The action schema is
$Action(Fly(p,from,to)$, PRECOND: $At(p,from) \land Plane(p) \land Airport(from) \land Airport(to)$, EFFECT: $\lnot At(p,from) \land At(p,to))$.
In situation calculus $At$ is a fluent and gets a situation argument; $Plane$ and $Airport$ are never changed by an action, so they stay atemporal.

**a.**

$$Poss(Fly(p,from,to),s) \Leftrightarrow At(p,from,s) \land Plane(p) \land Airport(from) \land Airport(to)$$

**b.** For every action $a$ and situation $s$ with $Poss(a,s)$:

$$At(p,x,Result(a,s)) \Leftrightarrow \big(\exists\,f\;\, a = Fly(p,f,x)\big) \lor \big(At(p,x,s) \land \lnot\exists\,t\;\, a = Fly(p,x,t)\big)$$

i.e., $p$ is at $x$ after $a$ iff $a$ flew it there, or it was already there and $a$ did not fly it away. (A flight from $x$ to $x$ satisfies the first disjunct, which matches the convention that additions win over deletions.) Unique-names axioms for actions are also needed, e.g., $Fly(p,f,t) = Fly(p',f',t') \Rightarrow p=p' \land f=f' \land t=t'$.

**c.** Three changes are needed:

- $Warped$ becomes a fluent $Warped(p,s)$, with $\lnot Warped(p,S_0)$ for every plane in the initial situation;
- a possibility axiom for the new action:
  $Poss(Teleport(p,from,to),s) \Leftrightarrow At(p,from,s) \land Plane(p) \land Airport(from) \land Airport(to) \land \lnot Warped(p,s)$;
- the successor-state axiom of $At$ must mention $Teleport$, and $Warped$ needs its own axiom:

$$At(p,x,Result(a,s)) \Leftrightarrow \big(\exists\,f\;\, a = Fly(p,f,x) \lor a = Teleport(p,f,x)\big) \lor \big(At(p,x,s) \land \lnot\exists\,t\;\, (a = Fly(p,x,t) \lor a = Teleport(p,x,t))\big)$$

$$Warped(p,Result(a,s)) \Leftrightarrow \big(\exists\,f,t\;\, a = Teleport(p,f,t)\big) \lor Warped(p,s)$$

together with the unique-names axioms $Fly(\ldots) \neq Teleport(\ldots)$. The point is that the successor-state axioms are organized by fluent, not by action, so adding an action changes the axiom of every fluent it affects.

**d.** Given a set of action schemas:

1. A predicate is a **fluent** if it appears in the effect of some schema; add a last argument $s$ to every fluent atom. All other predicates are static and are left unchanged.
2. For each schema $A(x_1,\ldots,x_n)$ with precondition $P$, write $Poss(A(x_1,\ldots,x_n),s) \Leftrightarrow P[s]$, where $P[s]$ is $P$ with $s$ added to its fluents.
3. For each fluent $F(y_1,\ldots,y_k)$, with $y_1,\ldots,y_k$ new variables, build the positive cause $\gamma^+_F(y,a)$ as the disjunction, over every schema $A(x_1,\ldots,x_n)$ and every positive effect $F(t_1,\ldots,t_k)$ of it, of

$$\exists\,x_1,\ldots,x_n\;\; a = A(x_1,\ldots,x_n) \land y_1 = t_1 \land \cdots \land y_k = t_k ,$$

and the negative cause $\gamma^-_F(y,a)$ in the same way from the negative effects $\lnot F(t_1,\ldots,t_k)$ (an empty disjunction is $false$).
4. Write the successor-state axiom

$$Poss(a,s) \Rightarrow \Big(F(y,Result(a,s)) \Leftrightarrow \gamma^+_F(y,a) \lor \big(F(y,s) \land \lnot\gamma^-_F(y,a)\big)\Big).$$

5. Add unique-names axioms for actions (different schemas give different actions, equal actions have equal arguments) and, for the initial state, $F(y,S_0) \Leftrightarrow$ the disjunction of $y = c$ over the ground atoms $F(c)$ of the initial state (closed-world assumption).

The construction in (b) and (c) is this procedure applied to $Fly$ and $Teleport$, after simplifying the equalities.
