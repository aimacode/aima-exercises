This question takes the student through the initial stages of developing a logical representation for actions that incorporates more and more realism. Implementing the reasoning tasks in a theorem-prover is also a good idea. Although the use of logical reasoning for the initial task&mdash;finding a route on a graph&mdash;may seem like overkill, the student should be impressed that we can keep making the situation more complicated simply by describing those added complications, with no additions to the reasoning system.

**a.** $At(Robot,Arad,S_0)$.

**b.** $\exists\,s\; At(Robot,Bucharest,s)$.

**c.** The successor-state axiom should be mechanical by now. $\forall\,a,x,y,s\;$:

$$\begin{aligned} At(Robot,y,Result(a,s)) &\Leftrightarrow [(a= Go(x,y) \\ & \land Road(x,y)\land At(Robot,x,s))\\ &\lor (At(Robot,y,s) \\ & \land \lnot(\exists\,z\; a= Go(y,z) \land z\neq y))] \end{aligned}$$

**d.** To represent the fuel the robot has in a given situation, use the function $FuelLevel(Robot,s)$; this refers not to actual fuel or to a number, but to an abstract amount. Let $Full= Gallons(20)$ be a constant denoting the fuel capacity of the tank. The initial situation is then described by $At(Robot,Arad,S_0)\land FuelLevel(Robot,S_0) = Full$. Also, $Distance(x,y)$ will return an abstract length object.

Perhaps the trickiest part is handling the measures properly. To simplify things, we have used a little trick, defining "inverse" unit functions such as $Miles^{-1}$, which returns the number of miles in a given length object:

$$\forall\,x\; Miles^{-1}(Miles(x)) = x\ .$$

Now, the successor-state axiom for location is extended as follows (note that we do not say what happens if the robot runs out of gas):

$$\begin{aligned} & At(Robot,y,Result(a,s)) \\ & \quad \Leftrightarrow [(a= Go(x,y) \\ & \quad \land Road(x,y)\land At(Robot,x,s) \\ & \quad \land 0.02 \times Miles^{-1}(Distance(x,y)) \leq Gallons^{-1}(FuelLevel(Robot,s))) \\ & \quad \lor (At(Robot,y,s) \\ & \quad \land \lnot(\exists\,z\; a= Go(y,z) \land z\neq y))] \\ & FuelLevel(Robot,Result(a,s)) = f \\ & \quad \Leftrightarrow [(a= Go(x,y) \\ & \quad \land Road(x,y)\land At(Robot,x,s) \\ & \quad \land 0.02 \times Miles^{-1}(Distance(x,y)) \leq Gallons^{-1}(FuelLevel(Robot,s)) \\ & \quad \land f = FuelLevel(Robot,s) - Gallons(0.02\times Miles^{-1}(Distance(x,y)))) \\ & \quad \lor (f = FuelLevel(Robot,s) \\ & \quad \land \lnot(\exists\,v,w\; a= Go(v,w) \land v\neq w))] \end{aligned}$$

**e.** The simplest way to extend the representation is to add the predicate $GasStation(x)$, which is true of cities with gas stations. The $Fillup$ action is described by adding another clause to the above axiom for $Fuel$, saying that $f = Full$ when $a = Fillup$.
