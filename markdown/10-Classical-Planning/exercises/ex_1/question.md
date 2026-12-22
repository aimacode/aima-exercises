

Consider a robot whose operation is described by the following PDDL
operators:<br>

$$
\begin{array}{l}
Op(\text{Action: }Go(x,y),\text{Precond: }At(Robot,x),\text{Effect: }\lnot At(Robot,x) \land At(Robot,y))\\
Op(\text{Action: }Pick(o),\text{Precond: }At(Robot,x)\land At(o,x),\text{Effect: }\lnot At(o,x) \land Holding(o))\\
Op(\text{Action: }Drop(o),\text{Precond: }At(Robot,x)\land Holding(o),\text{Effect: }At(o,x) \land \lnot Holding(o))
\end{array}
$$

1.  The operators allow the robot to hold more than one object. Show how
    to modify them with an $EmptyHand$ predicate for a robot that can
    hold only one object.<br>

2.  Assuming that these are the only actions in the world, write a
    successor-state axiom for $EmptyHand$.<br>
