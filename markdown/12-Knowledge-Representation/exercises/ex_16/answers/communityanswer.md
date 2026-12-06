I use situation calculus with the fluent $At(Robot,x,s)$; $Road$ and $Distance$ are static.

**a.**

$$At(Robot,Arad,S_0)$$

together with the map: $Road(Arad,Zerind) \land Distance(Arad,Zerind) = 75$, $Road(Arad,Sibiu) \land Distance(Arad,Sibiu) = 140$, $Road(Arad,Timisoara) \land Distance(Arad,Timisoara) = 118$, and so on for every road of the map, plus symmetry: $Road(x,y) \Leftrightarrow Road(y,x)$ and $Distance(x,y) = Distance(y,x)$. The robot is in one place at a time: $At(Robot,x,s) \land At(Robot,y,s) \Rightarrow x = y$.

**b.**

$$\exists\,s\;\; At(Robot,Bucharest,s)$$

Each answer binds $s$ to a term such as $Result(Go(Fagaras,Bucharest),Result(Go(Sibiu,Fagaras),Result(Go(Arad,Sibiu),S_0)))$, which spells out a path.

**c.**

$$Poss(Go(x,y),s) \Leftrightarrow At(Robot,x,s) \land Road(x,y)$$

$$Poss(a,s) \Rightarrow \Big(At(Robot,y,Result(a,s)) \Leftrightarrow \big(\exists\,x\;\, a = Go(x,y)\big) \lor \big(At(Robot,y,s) \land \lnot\exists\,z\;\, a = Go(y,z)\big)\Big)$$

**d.** Add the fluent function $Fuel(s)$, in gallons:

$$Fuel(S_0) = 20$$

$$Poss(Go(x,y),s) \Leftrightarrow At(Robot,x,s) \land Road(x,y) \land Fuel(s) \geq 0.02 \times Distance(x,y)$$

$$Poss(Go(x,y),s) \Rightarrow Fuel(Result(Go(x,y),s)) = Fuel(s) - 0.02 \times Distance(x,y)$$

With 20 gallons the robot can travel 1000 miles, so here fuel does not prevent any of the shortest routes from Arad to Bucharest.

**e.** Add the static predicate $GasStation(c)$ (e.g., $GasStation(Sibiu)$, ...), a tank capacity $Capacity = 20$, and the action $Fillup$:

$$Poss(Fillup,s) \Leftrightarrow \exists\,c\;\, At(Robot,c,s) \land GasStation(c)$$

The fuel axiom becomes a full successor-state axiom covering both actions:

$$\begin{array}{rl}
Poss(a,s) \Rightarrow \Big(Fuel(Result(a,s)) = f \Leftrightarrow & \big(a = Fillup \land f = Capacity\big) \\
\lor & \big(\exists\,x,y\;\, a = Go(x,y) \land f = Fuel(s) - 0.02 \times Distance(x,y)\big) \\
\lor & \big(a \neq Fillup \land \lnot\exists\,x,y\;\, a = Go(x,y) \land f = Fuel(s)\big)\Big)
\end{array}$$

$Fillup$ does not change the robot's location, which the axiom of (c) already says, since $Fillup$ is not a $Go$ action; the unique-names axiom $Fillup \neq Go(x,y)$ is needed for this.
