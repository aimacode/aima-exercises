Given the action schemas and initial state
from Figure <a class="insideBookFigRef" target="_blank" href="https://aimacode.github.io/aima-exercises/figures/airport-pddl-algorithm.png">airport-pddl-algorithm</a>, what are all the
applicable concrete instances of ${\mathit{Fly}}(p,{\mathit{from}},{\mathit{to}})$ in the
state described by<br>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/airport-pddl-algorithm.png" alt="airport-pddl-algorithm" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/airport-pddl-algorithm.png">airport-pddl-algorithm</a></small></figcaption>
</figure>

$$
\begin{array}{l}
{\mathit{At}}(P_1,{\mathit{JFK}}) \land {\mathit{At}}(P_2,{\mathit{SFO}}) \land {\mathit{Plane}}(P_1) \land {\mathit{Plane}}(P_2) \\
\qquad {} \land {\mathit{Airport}}(\mathit{JFK}) \land {\mathit{Airport}}(\mathit{SFO})\ ?
\end{array}
$$
