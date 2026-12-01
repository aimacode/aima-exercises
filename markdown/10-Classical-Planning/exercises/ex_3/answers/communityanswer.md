The schema of Figure 10.1 is

$$Action(Fly(p, from, to),\ \textsc{Precond}: At(p, from) \land Plane(p) \land Airport(from) \land Airport(to),\ \textsc{Effect}: \lnot At(p, from) \land At(p, to)).$$

An instance is applicable when its precondition holds in the state, i.e., when $p$ is a plane, $from$ is the airport where $p$ is, and $to$ is any airport. Since $P_1$ is at $JFK$ and $P_2$ at $SFO$, the applicable instances are

$$Fly(P_1, JFK, SFO),\quad Fly(P_2, SFO, JFK),\quad Fly(P_1, JFK, JFK),\quad Fly(P_2, SFO, SFO).$$

The last two are legal according to the schema, since nothing requires $from \ne to$, although they are useless (and their effect $\lnot At(p, from) \land At(p, to)$ is contradictory when $from = to$: with the convention that the delete list is applied before the add list, the plane stays where it is); adding the precondition $from \ne to$ (or $\lnot (from = to)$) removes them, which leaves the first two.
