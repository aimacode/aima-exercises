**a.** The predicate $EmptyHand$ is true when the robot holds nothing. $Pick$ requires it and makes it false, and $Drop$ makes it true again:

$$Op(Pick(o),\ At(Robot, x) \land At(o, x) \land EmptyHand,\ \lnot At(o, x) \land Holding(o) \land \lnot EmptyHand)$$

$$Op(Drop(o),\ At(Robot, x) \land Holding(o),\ At(o, x) \land \lnot Holding(o) \land EmptyHand)$$

with $Go$ unchanged and $EmptyHand$ in the initial state. Since $Pick$ is the only action that adds a $Holding$ literal and it needs $EmptyHand$, the robot never holds more than one object. For instance, to move two objects $O_1$ and $O_2$ from room $R_1$ to room $R_2$ the shortest plan now has 7 steps, $Pick(O_1)$, $Go(R_1, R_2)$, $Drop(O_1)$, $Go(R_2, R_1)$, $Pick(O_2)$, $Go(R_1, R_2)$, $Drop(O_2)$, while with the original operators 5 steps are enough ($Pick(O_1)$, $Pick(O_2)$, $Go(R_1, R_2)$ and one $Drop$ for each object).

**b.** The hand becomes empty when the robot drops something, and stays empty unless it picks something up; hence

$$EmptyHand^{t+1} \Leftrightarrow \Big(\bigvee_{o} Drop(o)^t\Big) \lor \Big(EmptyHand^t \land \lnot \bigvee_{o} Pick(o)^t\Big).$$

(With the preconditions above, $Drop(o)^t$ is executable only when the robot holds $o$, and $Pick(o)^t$ only when $EmptyHand^t$ holds.)
