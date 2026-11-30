Start from `And-Or-Graph-Search` (where `Or-Search` fails when the state is already on the path) and make three changes.

**1. Labels.** Every time `Or-Search(s, path)` builds a plan for $s$ it returns it as `L_s: [action, subplan]`, a step with the label $L_s$. A state found on the path no longer returns failure: it returns the one-step plan `goto L_s`, which points back to the step where $s$ was first planned.

**2. Marking plans as cyclic.** A plan carries a flag `cyclic`. The plan `goto L_s` is cyclic; a plan `[a, if s1 then p1 else ...]` is cyclic if any of its subplans is; the empty plan (goal reached) is acyclic. To be useful a cyclic plan must keep a way out: in `And-Search` we reject the plan when *every* outcome is a `goto` back to the path, since such a plan can loop forever without ever making progress (e.g. *Left* in the left square). More generally, a cyclic plan is acceptable only if from every step of the plan graph some leaf is a goal; this guarantees reaching the goal under the usual assumption that every outcome of a nondeterministic action eventually occurs.

**3. Preferring acyclic plans.** In `Or-Search`, loop over the actions as before, but:
- if an action yields an acyclic plan, return it at once;
- if it yields a cyclic plan, remember the first one found and go on with the other actions;
- after all actions, return the remembered cyclic plan if any, and failure otherwise.

So a cyclic plan is returned only when no acyclic plan exists below that state.

**(a) Slippery vacuum world.** States are numbered as in the book (odd: agent on the left; $1$ both dirty, $5$ only the right square dirty, $6$ the same with the agent on the right, $7/8$ both clean). From $1$, *Suck* gives $5$. From $5$, *Left* and *Suck* lead back to $5$ only (pure loops, rejected); *Right* gives $\{5,6\}$: from $6$, *Suck* gives $8$ (goal), and $5$ is on the path, so it becomes `goto L_5`. Since every move may fail, no acyclic plan exists, and the result is the book's plan

$$[\textit{Suck},\ L_5:\ \textit{Right},\ \textbf{if}\ \textit{State}=5\ \textbf{then}\ L_5\ \textbf{else}\ \textit{Suck}]$$

(with another order of the actions the algorithm may first return an equivalent cyclic plan that goes right before sucking).

**(b) Slippery, erratic vacuum world.** Now *Suck* in $1$ gives $\{5,7\}$; $7$ is a goal, and from $5$ the reasoning is as in (a), since sucking the dirty right square in $6$ gives $8$ only. The plan is

$$[\textit{Suck},\ \textbf{if}\ \textit{State}=5\ \textbf{then}\ [L_5:\ \textit{Right},\ \textbf{if}\ \textit{State}=5\ \textbf{then}\ L_5\ \textbf{else}\ \textit{Suck}]\ \textbf{else}\ [\,]]$$

which is again cyclic, because of the slippery move.
