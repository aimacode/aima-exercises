Keep a table `solved` from states to subplans and a table `failed` of states, and change the two functions as follows.

- **What to store.** When `Or-Search` finds a plan for state $s$, record `solved[s] = plan`. When it fails on $s$, record $s$ in `failed` *only if the failure does not depend on the current path*, i.e., no subtree explored below $s$ was cut off because it reached a state on the path. A failure caused by the path check means "no plan from $s$ that avoids the current ancestors", and from another path $s$ may well be solvable, so it must not be cached (or it must be cached together with the set of path states that caused it).
- **How to use it.** At the start of `Or-Search(s)`, after the goal test: if $s$ is in `solved`, return the stored plan; if $s$ is in `failed`, return failure at once. The path check stays as before.
- **Propagating the information.** `Or-Search` and `And-Search` return, together with the plan or the failure, a flag saying whether some branch was cut by the path check; a failure is path-independent if no branch below it was cut.

Reusing a plan is correct because the subplan for $s$ depends only on $s$: if it reaches a goal from $s$ in every outcome, it does so in whatever context $s$ is reached.

**Labels.** Returning `solved[s]` copies the subplan into every place where $s$ is reached, and the plan can blow up exponentially. Instead, when the plan for $s$ is first built give it a label, i.e., store it as `L_s: plan`, and when $s$ is reached again return just the step `goto L_s` (the "$L_1$:" construct of the cyclic-plan section). The plan then becomes a DAG in which every state has one subplan, and its size is linear in the number of distinct states that occur in it.
