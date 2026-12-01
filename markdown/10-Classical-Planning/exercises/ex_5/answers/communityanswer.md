**Actions.** We use the predicates $At(o, x)$ (object or robot $o$ at location $x$), $In(x, r)$ (location $x$ is in room $r$, a door being in both its rooms), $Box(b)$, $On(o, b)$ (Shakey on a box, or on the $Floor$), $Switch(s)$ and $TurnedOn(s)$:

- $Action(Go(x, y, r),\ \textsc{Precond}: At(Shakey, x) \land In(x, r) \land In(y, r) \land On(Shakey, Floor),\ \textsc{Effect}: At(Shakey, y) \land \lnot At(Shakey, x))$;
- $Action(Push(b, x, y, r),\ \textsc{Precond}: At(Shakey, x) \land At(b, x) \land Box(b) \land In(x, r) \land In(y, r) \land On(Shakey, Floor),\ \textsc{Effect}: At(b, y) \land At(Shakey, y) \land \lnot At(b, x) \land \lnot At(Shakey, x))$;
- $Action(ClimbUp(x, b),\ \textsc{Precond}: At(Shakey, x) \land At(b, x) \land Box(b) \land On(Shakey, Floor),\ \textsc{Effect}: On(Shakey, b) \land \lnot On(Shakey, Floor))$;
- $Action(ClimbDown(b, x),\ \textsc{Precond}: On(Shakey, b) \land At(b, x),\ \textsc{Effect}: On(Shakey, Floor) \land \lnot On(Shakey, b))$;
- $Action(TurnOn(s, b),\ \textsc{Precond}: On(Shakey, b) \land At(b, x) \land At(s, x) \land Switch(s) \land \lnot TurnedOn(s),\ \textsc{Effect}: TurnedOn(s))$;
- $Action(TurnOff(s, b),\ \textsc{Precond}: On(Shakey, b) \land At(b, x) \land At(s, x) \land Switch(s) \land TurnedOn(s),\ \textsc{Effect}: \lnot TurnedOn(s))$.

**Initial state.** In the figure Shakey and the four boxes are in $Room_1$, and each room $Room_i$ has a door $Door_i$ to the corridor and a switch $Switch_i$. With one landmark location per object, the initial state contains $At(Shakey, L_S)$, $On(Shakey, Floor)$, $At(Box_i, L_{B_i})$ and $Box(Box_i)$ for $i = 1, \ldots, 4$, $At(Switch_i, L_{S_i})$ and $Switch(Switch_i)$ with the lights as drawn, the facts $In(\cdot, Room_1)$ for the locations of Shakey, of the boxes and of $Switch_1$, $In(L_{S_i}, Room_i)$ for the other switches, a location $L_i$ in each room, and $In(Door_i, Room_i)$ and $In(Door_i, Corridor)$ for each door.

**Plan.** To get $Box_2$ into $Room_2$, Shakey goes to the box, pushes it to the door of its room, through the corridor to the door of $Room_2$, and into the room:

$$Go(L_S, L_{B_2}, Room_1),\ Push(Box_2, L_{B_2}, Door_1, Room_1),\ Push(Box_2, Door_1, Door_2, Corridor),\ Push(Box_2, Door_2, L_2, Room_2).$$

On a reduced version of the problem, with Shakey and $Box_2$ at a location $L_1$ of $Room_1$, a door $D_{12}$ between $Room_1$ and $Room_2$ and the goal $At(Box_2, L_2)$, a breadth-first forward planner finds the plan $Push(Box_2, L_1, D_{12}, Room_1)$, $Push(Box_2, D_{12}, L_2, Room_2)$, which has the same structure.
