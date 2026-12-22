The actions are quite similar to the monkey and bananas problem&mdash;you should probably assign only one of these two problems. The actions are:

$$\begin{array}{lll} Action(Go(x,y,r), \text{Precond: }At(Shakey,x)\land In(x,r) \land In(y,r), \\ \qquad 	\text{Effect: }At(Shakey,y)\land\lnot(At(Shakey,x))) \\ Action(Push(b,x,y,r), \text{Precond: }At(Shakey,x) \land At(b,x) \land Pushable(b) \land In(x,r) \land In(y,r), \\ \qquad 	\text{Effect: }At(b,y) \land At(Shakey,y) \land \lnot At(b,x) \land \lnot At(Shakey,x)) \\ Action(ClimbUp(x,b), \text{Precond: }At(Shakey,x) \land At(b,x) \land Climbable(b), \\ \qquad 	\text{Effect: }On(Shakey,b) \land \lnot On(Shakey,Floor)) \\ Action(ClimbDown(b,x), \text{Precond: }On(Shakey,b) \land At(b,x), \\ \qquad 	\text{Effect: }On(Shakey,Floor) \land \lnot On(Shakey,b)) \\ Action(TurnOn(s,b), \text{Precond: }On(Shakey,b) \land At(b,x) \land At(s,x), \\ \qquad 	\text{Effect: }TurnedOn(s)) \\ Action(TurnOff(s,b), \text{Precond: }On(Shakey,b) \land At(b,x) \land At(s,x), \\ \qquad 	\text{Effect: }\lnot TurnedOn(s)) \\ \end{array}$$

The initial state is:

$$\begin{array}{lll} In(Switch_1, Room_1) \land In(Door_1, Room_1) \land In(Door_1, Corridor) \\ In(Switch_2, Room_2) \land In(Door_2, Room_2) \land In(Door_2, Corridor) \\ In(Switch_3, Room_3) \land In(Door_3, Room_3) \land In(Door_3, Corridor) \\ In(Switch_4, Room_4) \land In(Door_4, Room_4) \land In(Door_4, Corridor) \\ In(X_S, Room_3) \land At(Shakey, X_S)\\ In(X_1, Room_1) \land In(X_2, Room_1) \land In(X_3, Room_1) \land In(X_4, Room_1) \\ Climbable(Box_1) \land Climbable(Box_2) \land Climbable(Box_3) \land Climbable(Box_4) \\ Pushable(Box_1) \land Pushable(Box_2) \land Pushable(Box_3) \land Pushable(Box_4) \\ At(Box_1, X_1) \land At(Box_2, X_2) \land At(Box_3, X_3) \land At(Box_4, X_4) \\ TurnedOn(Switch_1) \land TurnedOn(Switch_4) \end{array}$$

A plan to achieve the goal is:

$$\begin{array}{lll} Go(X_S, Door_3, Room_3) \\ Go(Door_3, Door_1, Corridor) \\ Go(Door_1, X_2, Room_1) \\ Push(Box_2, X_2, Door_1, Room_1) \\ Push(Box_2, Door_1, Door_2, Corridor) \\ Push(Box_2, Door_2, Switch_2, Room_2) \end{array}$$
