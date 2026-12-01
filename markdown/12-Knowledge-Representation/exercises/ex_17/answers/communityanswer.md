In the event calculus nothing forbids two events from happening at overlapping times, since $\mathit{Happens}(e_1, t_1, t_2)$ and $\mathit{Happens}(e_2, t_3, t_4)$ are independent assertions, and when the effects of simultaneous events are just the union of their individual effects no extension is needed. The difficulty arises when the events interact: lifting one end of a table tips it over and spills the soup, while lifting both ends at once raises it level; two people pushing a door from opposite sides cancel out; two agents grabbing the same object cannot both succeed.

The naive extension defines a compound event for every set of events that may happen together, with its own $\mathit{Initiates}$ and $\mathit{Terminates}$ axioms; with $n$ kinds of events this needs up to $2^{n}$ sets of axioms, which is the combinatorial explosion of the question. It can be avoided, at least when interactions are rare and local, by writing the effects of each event separately and by assuming that they combine by union unless an explicit axiom says otherwise. The interactions are then described by a small number of axioms that mention only the events involved, e.g.,

$$
\begin{aligned}
&\mathit{Happens}(e_1, t_1, t_2) \land e_1 \in \mathit{Lift}(a, \mathit{LeftEnd}(x)) \land \lnot\exists\,e_2\ \bigl(\mathit{Happens}(e_2, t_1, t_2) \land e_2 \in \mathit{Lift}(b, \mathit{RightEnd}(x))\bigr)\\
&\quad\Rightarrow \mathit{Initiates}(e_1, \mathit{Tilted}(x), t_2),
\end{aligned}
$$

and a general axiom says that an effect of an event is *cancelled* when another event happening at the same time is declared to cancel it ($\mathit{Cancels}(e_2, e_1, f)$). Since the default "no interaction unless stated" is nonmonotonic, the axioms must be read under circumscription of $\mathit{Cancels}$ and of the interaction predicates (as is done for $\mathit{Initiates}$ and $\mathit{Terminates}$ in the circumscriptive event calculus of Shanahan). The number of axioms is then proportional to the number of actual interactions, which is usually small; the explosion is avoided in the typical case but not in the worst case, when every subset of events interacts in a different way.
