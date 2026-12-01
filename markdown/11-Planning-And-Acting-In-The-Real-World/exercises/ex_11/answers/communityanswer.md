Describe the state from the point of view of the robot, with the three propositions $\mathit{AtL}$ (the robot is in the left square), $\mathit{DirtHere}$ (the square where the robot is, is dirty) and $\mathit{DirtThere}$ (the other square is dirty). Then

$$
\mathit{Action}(\mathit{Suck},\ \textsc{Effect}: \lnot\mathit{DirtHere})
$$

is unconditional. The moves now carry the condition: when the robot changes square, "here" and "there" are exchanged, so the two dirt propositions swap their values,

$$
\begin{aligned}
&\mathit{Action}(\mathit{Right},\ \textsc{Precond}: \mathit{AtL},\ \textsc{Effect}: \lnot\mathit{AtL} \land (\textbf{when}\ \mathit{DirtHere}: \mathit{DirtThere}) \land (\textbf{when}\ \lnot\mathit{DirtHere}: \lnot\mathit{DirtThere})\\
&\hspace{14em} \land (\textbf{when}\ \mathit{DirtThere}: \mathit{DirtHere}) \land (\textbf{when}\ \lnot\mathit{DirtThere}: \lnot\mathit{DirtHere})),\\
&\mathit{Action}(\mathit{Left},\ \textsc{Precond}: \lnot\mathit{AtL},\ \textsc{Effect}: \mathit{AtL} \land (\text{the same four conditional effects})),
\end{aligned}
$$

where the conditions are evaluated in the state before the action. (Without the preconditions, a move into the wall would leave everything unchanged, which needs a further condition on $\mathit{AtL}$.) The conditional effects have, therefore, moved from *Suck* to the moves. With propositions of this kind one cannot make all three actions unconditional, since the effect of a move on the dirt propositions depends on the dirt.

The three propositions describe all the states of the world: the map that takes a state (location, dirt in the left square, dirt in the right square) to $(\mathit{AtL}, \mathit{DirtHere}, \mathit{DirtThere})$, with $\mathit{DirtHere}$ the dirt in the robot's square and $\mathit{DirtThere}$ the dirt in the other one, is a bijection between the 8 states and the 8 assignments. Its inverse reads the location from $\mathit{AtL}$ and then assigns $\mathit{DirtHere}$ and $\mathit{DirtThere}$ to the left and right squares accordingly. One checks on the 8 states that the three actions above correspond, through this bijection, to the usual ones (e.g., *Suck* cleans the robot's square, and *Right* from the left square leaves the dirt where it was, which in the new propositions is the exchange of $\mathit{DirtHere}$ and $\mathit{DirtThere}$).
