Section 10.3 includes a couple of axioms for the wumpus world:

$$\begin{array}{lll} \mathit{Initiates}(e, \mathit{HaveArrow(a)}, t) \Leftrightarrow e = \mathit{Start} \\ \mathit{Terminates}(e, \mathit{HaveArrow(a)}, t) \Leftrightarrow e \in \mathit{Shootings(a)} \end{array}$$

Here is an axiom for turning; the others are similar albeit more complex. Let the term $\mathit{TurnRight}(a)$ denote the event category of the agent turning right. We want to say about it that if (say) the agent is facing south up to the beginning of the action, then it is facing west after the action ends, and so on.

$$\begin{aligned} T(\mathit{TurnRight}(a),i) &\Leftrightarrow \\ & [\exists\,h\; \mathit{Meets}(h,i) \land T(\mathit{FacingSouth}(a),h) \Rightarrow \\ & \quad \mathit{Clipped}(\mathit{FacingSouth}(a),i) \land \mathit{Restored}(\mathit{FacingWest}(a),i)] \\ &\lor \ldots \end{aligned}$$
