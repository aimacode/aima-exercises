The requirements below are those of a typical three-year computer science degree (a set of compulsory courses, a number of electives from given areas, prerequisites, a maximum load per term); the details change from institution to institution, but the representation does not.

**Vocabulary.**

- $Course(c)$, $Credits(c) = n$, $Area(c,a)$ (e.g., $Area(CS340, AI)$);
- $Required(c)$: compulsory course; $ElectivesNeeded(a) = k$: at least $k$ electives from area $a$; $TotalCredits = 180$;
- $Prereq(d,c)$: $d$ must be passed before $c$ is taken; $Equivalent(c,d)$: the two courses count as the same (symmetric);
- $Offered(c,t)$: course $c$ is taught in term $t$; terms are ordered by $<$; $MaxCredits = 30$ per term;
- $Taken(st,c)$: student $st$ has already passed $c$ (or an equivalent), asserted from the student's answers when the system starts;
- a program $p$ is a set of pairs $\langle c,t \rangle$, and $Done(st,c,p,t)$ means $c$ (or an equivalent) is passed before term $t$:

$$Done(st,c,p,t) \Leftrightarrow \exists\,d\;\, (d = c \lor Equivalent(c,d)) \land \big(Taken(st,d) \lor \exists\,t'\;\, \langle d,t' \rangle \in p \land t' < t\big)$$

with $Done(st,c,p,\infty)$ meaning "by the end".

**Legal programs.**

$$\begin{array}{rl}
Legal(st,p) \Leftrightarrow & \forall\,c,t\;\, \langle c,t \rangle \in p \Rightarrow Offered(c,t) \land \lnot Done(st,c,p,t) \land \forall\,d\;\, (Prereq(d,c) \Rightarrow Done(st,d,p,t)) \\
\land & \forall\,t\;\, \textstyle\sum_{\langle c,t \rangle \in p} Credits(c) \leq MaxCredits \\
\land & \forall\,c\;\, Required(c) \Rightarrow Done(st,c,p,\infty) \\
\land & \forall\,a\;\, |\{c : Area(c,a) \land Done(st,c,p,\infty)\}| \geq ElectivesNeeded(a) \\
\land & \textstyle\sum_{c\,:\,Done(st,c,p,\infty)} Credits(c) \geq TotalCredits
\end{array}$$

The clause $\lnot Done(st,c,p,t)$ is what prevents repeating a course the student has already taken, or an equivalent one.

**Query.** For a student $Ann$, after asserting her $Taken$ facts: $\exists\,p\;\; Legal(Ann,p)$. The binding of $p$ is a program of study. In practice this is a constraint satisfaction problem (one variable per course, whose value is a term or "not taken"), and a logic programming system with constraints, or a CSP solver, finds solutions efficiently; naive backward chaining over sets of pairs would be very slow.

**Improvements.**

- Preferences: $Likes(st,a)$ for areas, $Avoid(st,c)$; as hard constraints ($\lnot\exists\,t\; \langle c,t \rangle \in p$ for avoided courses) or as soft ones, contributing to a score.
- Workload: $Workload(c) = h$ hours per week, with a constraint $\sum_{\langle c,t \rangle \in p} Workload(c) \leq MaxHours(st)$ per term.
- Instructors: $Teaches(i,c,t)$ and $Rating(i) = r$, with, e.g., a penalty for courses taught by poorly rated instructors, or a hard constraint $Rating(i) \geq 3$.

Hard constraints of this kind fit easily: they are just more conjuncts of $Legal$, and enumerating all answers of the query gives all feasible programs (a finite but possibly very large set). Finding the *best* program is another matter. One can define a utility $U(st,p)$ combining preferences, workload and ratings and write $Best(st,p) \Leftrightarrow Legal(st,p) \land \forall\,p'\;\, Legal(st,p') \Rightarrow U(st,p') \leq U(st,p)$, but a logical inference engine has no efficient way to answer this query except by enumerating every legal program; it is better handled by an optimization method (branch and bound, constrained optimization, integer programming) over the same constraints.
