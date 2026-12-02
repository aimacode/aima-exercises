The assumptions of the book are: the performance measure awards one point for each clean square at each time step, over 1000 time steps; the geography (two squares $A$ and $B$) is known, but the dirt distribution and the initial location are not; clean squares stay clean and $Suck$ cleans the current square; the actions are $Left$, $Right$, $Suck$ (moving off the world leaves the agent where it is); the agent perceives its location and whether that square is dirty.

**a.** It suffices to show that, for every initial configuration, the reflex agent (suck if dirty, otherwise move to the other square) obtains the highest score that *any* agent could obtain in that configuration; then it also maximizes the expected score, whatever the prior over configurations. By symmetry, let the agent start in $A$ and count the clean squares after each step.

- Both clean: score $2$ at every step, the maximum.
- $A$ dirty, $B$ clean: it sucks at once and scores $2$ from step 1 on, the maximum.
- $A$ clean, $B$ dirty: $Right$, $Suck$ gives $1, 2, 2, \dots$. No agent can do better, because $B$ cannot be cleaned before step 2 (one step is needed to get there).
- Both dirty: $Suck$, $Right$, $Suck$ gives $1, 1, 2, 2, \dots$, total $1998$. At step 1 at most one square can be clean; and both squares cannot be clean before step 3, since that needs two sucks and a move. So $1, 1, 2, \dots$ is the best possible sequence (going to $B$ first gives $0, 1, 1, 2, \dots$, total $1996$).

After both squares are clean, the agent moves back and forth forever; this is useless but costs nothing under this performance measure. So the agent is rational.

**b.** If each move costs one point, the oscillation at the end is no longer free: over 1000 steps it costs almost 1000 points. A rational agent should suck if the current square is dirty, move to the other square if it does not yet know that the other square is clean, and do $NoOp$ once it knows both are clean. For example, starting in $A$ with both dirty: $Suck$, $Right$, $Suck$, then $NoOp$ forever. (Moving to check the other square costs 1 point and can save up to about 999, so it is worth it unless the prior probability of dirt there is below about $0.001$.)

This agent needs internal state. The percept $[A, Clean]$ occurs both when $B$ has not been visited yet (the agent should move) and after $B$ has been cleaned (it should stay), and a reflex agent must give the same action to the same percept. Remembering one bit per square ("known to be clean") is enough.

**c.** If clean squares can become dirty again, the agent can never be sure the world stays clean, so it must keep patrolling; if the geography is unknown, it must first explore. A reasonable design is a model-based agent that (i) explores systematically (e.g., depth-first exploration, using bumps to detect walls) and builds a map, (ii) keeps for each square an estimate of how likely it is to be dirty given the time since its last visit, and (iii) chooses its next target to maximize the expected dirt cleaned per unit of movement cost, doing nothing when no target is worth the cost.

Learning makes sense here, because the relevant facts are unknown in advance and can be estimated from experience: the map itself (geography), and the rate at which each square gets dirty. Squares that get dirty often (e.g., near a door) should be visited more often; squares that rarely do can be ignored. With movement costs, the learned rates also decide when it is better to stay still.

*A remark on the answer of Bhuwan Chandra:* an agent is rational when no other agent obtains a higher expected score, so part (a) needs the comparison with every other agent in every initial configuration, as above; checking that the world is clean after three steps in one case does not prove it. Moreover, the location and the dirt of the current square are the percept of the agent; its prior knowledge here is the geography and the effect of the actions.
