The fluents of the propositional wumpus world are the location of the agent $L^{t}_{x,y}$, its orientation $\mathit{FacingEast}^{t}$, $\mathit{FacingNorth}^{t}$, $\mathit{FacingWest}^{t}$, $\mathit{FacingSouth}^{t}$, $\mathit{HaveArrow}^{t}$ and $\mathit{WumpusAlive}^{t}$, to which we add $\mathit{HaveGold}^{t}$ (true after a successful *Grab*) and $\mathit{ClimbedOut}^{t}$. The atemporal symbols $W_{x,y}$ (the wumpus is in $[x,y]$) and $G_{x,y}$ (the gold is in $[x,y]$) describe the cave. The section gives the axioms for $\mathit{HaveArrow}$ and for $L_{1,1}$; the remaining ones are as follows, for every $t$.

Location. For every square $[x,y]$ of the cave, the agent is there at $t+1$ if it was there and did not move (it did not go *Forward*, or it bumped into a wall), or if it was in an adjacent square facing $[x,y]$ and went *Forward*:

$$
\begin{aligned}
L^{t+1}_{x,y} \Leftrightarrow\ & \bigl(L^{t}_{x,y} \land (\lnot \mathit{Forward}^{t} \lor \mathit{Bump}^{t+1})\bigr) \\
\lor\ & (L^{t}_{x-1,y} \land \mathit{FacingEast}^{t} \land \mathit{Forward}^{t}) \lor (L^{t}_{x+1,y} \land \mathit{FacingWest}^{t} \land \mathit{Forward}^{t}) \\
\lor\ & (L^{t}_{x,y-1} \land \mathit{FacingNorth}^{t} \land \mathit{Forward}^{t}) \lor (L^{t}_{x,y+1} \land \mathit{FacingSouth}^{t} \land \mathit{Forward}^{t}),
\end{aligned}
$$

where the disjuncts that mention a square outside the cave are omitted (for $[1,1]$ this is Equation (7.3)).

Orientation. *TurnLeft* rotates counterclockwise and *TurnRight* clockwise, and any other action leaves the orientation unchanged:

$$
\begin{aligned}
\mathit{FacingEast}^{t+1} &\Leftrightarrow (\mathit{FacingEast}^{t} \land \lnot\mathit{TurnLeft}^{t} \land \lnot\mathit{TurnRight}^{t}) \lor (\mathit{FacingNorth}^{t} \land \mathit{TurnRight}^{t}) \lor (\mathit{FacingSouth}^{t} \land \mathit{TurnLeft}^{t}),\\
\mathit{FacingNorth}^{t+1} &\Leftrightarrow (\mathit{FacingNorth}^{t} \land \lnot\mathit{TurnLeft}^{t} \land \lnot\mathit{TurnRight}^{t}) \lor (\mathit{FacingWest}^{t} \land \mathit{TurnRight}^{t}) \lor (\mathit{FacingEast}^{t} \land \mathit{TurnLeft}^{t}),\\
\mathit{FacingWest}^{t+1} &\Leftrightarrow (\mathit{FacingWest}^{t} \land \lnot\mathit{TurnLeft}^{t} \land \lnot\mathit{TurnRight}^{t}) \lor (\mathit{FacingSouth}^{t} \land \mathit{TurnRight}^{t}) \lor (\mathit{FacingNorth}^{t} \land \mathit{TurnLeft}^{t}),\\
\mathit{FacingSouth}^{t+1} &\Leftrightarrow (\mathit{FacingSouth}^{t} \land \lnot\mathit{TurnLeft}^{t} \land \lnot\mathit{TurnRight}^{t}) \lor (\mathit{FacingEast}^{t} \land \mathit{TurnRight}^{t}) \lor (\mathit{FacingWest}^{t} \land \mathit{TurnLeft}^{t}).
\end{aligned}
$$

Wumpus. The wumpus dies when the agent shoots while it has the arrow and the wumpus is in the line of fire, i.e., in some square ahead of the agent in the direction it faces; with $\mathit{InLineOfFire}^{t}$ standing for

$$
\bigvee_{x,y} L^{t}_{x,y} \land \Bigl[ \bigl(\mathit{FacingEast}^{t} \land \textstyle\bigvee_{x'>x} W_{x',y}\bigr) \lor \bigl(\mathit{FacingWest}^{t} \land \bigvee_{x'<x} W_{x',y}\bigr) \lor \bigl(\mathit{FacingNorth}^{t} \land \bigvee_{y'>y} W_{x,y'}\bigr) \lor \bigl(\mathit{FacingSouth}^{t} \land \bigvee_{y'<y} W_{x,y'}\bigr) \Bigr],
$$

one has

$$
\mathit{WumpusAlive}^{t+1} \Leftrightarrow \mathit{WumpusAlive}^{t} \land \lnot\bigl(\mathit{Shoot}^{t} \land \mathit{HaveArrow}^{t} \land \mathit{InLineOfFire}^{t}\bigr).
$$

(One could write more simply $\mathit{WumpusAlive}^{t+1} \Leftrightarrow \mathit{WumpusAlive}^{t} \land \lnot \mathit{Scream}^{t+1}$, using the percept as the axiom for $L$ uses $\mathit{Bump}$; the version above, however, is the one that lets the agent predict the effect of a shot.)

Gold and climbing. *Grab* picks up the gold if it is in the agent's square, nothing makes the agent lose it, and *Climb* takes the agent out of the cave only from $[1,1]$:

$$
\mathit{HaveGold}^{t+1} \Leftrightarrow \mathit{HaveGold}^{t} \lor \Bigl(\mathit{Grab}^{t} \land \bigvee_{x,y} (L^{t}_{x,y} \land G_{x,y})\Bigr), \qquad
\mathit{ClimbedOut}^{t+1} \Leftrightarrow \mathit{ClimbedOut}^{t} \lor (\mathit{Climb}^{t} \land L^{t}_{1,1}).
$$

Together with the axiom for $\mathit{HaveArrow}$, and given that exactly one action is done at each step and exactly one orientation holds at time 0, the orientation axioms keep exactly one orientation true at every step, and the location axioms keep exactly one $L^{t}_{x,y}$ true.
