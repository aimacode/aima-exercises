**a.** A sequence $\pi$ is a solution for $b$ if, for every physical state $s \in b$, every possible execution of $\pi$ from $s$ ends in a goal state. If $b' \subseteq b$, every $s \in b'$ is also in $b$, so the condition holds for $b'$ too: $\pi$ solves $b'$. (Equivalently, the prediction is monotone, $b' \subseteq b \Rightarrow \textsc{Result}(b',a) \subseteq \textsc{Result}(b,a)$, so the final belief state of $b'$ is a subset of that of $b$, and a subset of a goal belief state is a goal.)

Nothing positive can be said about supersets: a superset may contain a state from which $\pi$ fails. The contrapositive does hold: if $\pi$ is *not* a solution for $b$, it is not a solution for any superset of $b$.

**b.** Keep the explored set and the frontier as in graph search, but compare belief states by inclusion and not only by equality.
- When a new belief state $b$ is generated and some $b'$ with $b' \subseteq b$ is already in the frontier or the explored set (reached with path cost no larger), discard $b$: by (a), any solution from $b$ also works from $b'$, so $b$ cannot lead to a better solution.
- When $b$ is added to the frontier, remove from the frontier every $b''$ with $b \subseteq b''$ reached with no smaller cost, for the same reason.
- If a solution is already known from some belief state $b'$ (e.g. in a bidirectional or incremental search), then every $b \subseteq b'$ is solved by the same sequence.

With the cost conditions above, the pruning keeps optimality; without them it keeps completeness only. Inclusion tests are more expensive than hashing, so in practice one indexes the stored belief states (e.g. by size, or by their physical states) to find subsets and supersets quickly.

**c.** In and–or search the OR nodes are belief states and a solution is a conditional plan. Part (a) holds for conditional plans as well: if a plan solves $b$, it solves every $b' \subseteq b$, because from $b'$ the possible percepts are a subset of those from $b$ and each branch is followed on a subset of the states. Hence, in addition to (b):
- **Cycle check.** In `Or-Search`, fail if $b$ is a *superset* of some belief state on the current path (not only equal to it): a plan for $b$ would also solve that ancestor, so going through $b$ cannot help.
- **Reuse of solved nodes.** Store the plans found for belief states; when a new $b$ is a subset of a solved belief state $b'$, return (a labelled reference to) the plan of $b'$ instead of searching.
- **Reuse of failures.** Store the belief states for which `Or-Search` failed independently of the path; when a new $b$ is a superset of one of them, fail at once.
- **Percept branches.** In `And-Search` the outcomes are the belief states $b_o$ obtained after each possible percept $o$; each $b_o$ is checked against the stored plans and failures as above, so a branch whose belief state is a subset of an already solved one costs no search at all.
