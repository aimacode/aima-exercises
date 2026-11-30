The primitive actions are $Forward(t)$, $TurnLeft(t)$, $TurnRight(t)$, $Load(p,t)$ and $Unload(p,t)$. One possible hierarchy, from the top:

- $DeliverAll$: refines to $Assign$ followed by $Route(t_1), \ldots, Route(t_m)$, one per truck, where $Assign$ chooses for each truck the set of packages it will carry (a refinement for every partition of the packages among the trucks).
- $Route(t)$: refines to $[\,]$ if truck $t$ has no undelivered packages; otherwise to $Pickup(p,t)$ or $Dropoff(p,t)$ for some package $p$ assigned to $t$ (not yet loaded, respectively loaded), followed by $Route(t)$. The choice of $p$ gives the order in which the truck visits pick-up and delivery locations.
- $Pickup(p,t)$: $[Navigate(t,Loc(p)),\; Load(p,t)]$. $\;Dropoff(p,t)$: $[Navigate(t,Dest(p)),\; Unload(p,t)]$.
- $Navigate(t,g)$: $[\,]$ if $t$ is at $g$; otherwise $[Step(t,c),\; Navigate(t,g)]$ for an adjacent free cell $c$.
- $Step(t,c)$: $[Face(t,d),\; Forward(t)]$, where $d$ is the direction of $c$.
- $Face(t,d)$: $[\,]$, $[TurnLeft(t)]$, $[TurnRight(t)]$ or $[TurnLeft(t), TurnLeft(t)]$, whichever turns $t$ from its heading to $d$.

The hierarchy encodes the following knowledge about solutions: (i) each package is carried by a single truck from its start to its destination, so packages are never transferred between trucks or left at intermediate places; (ii) a truck only goes somewhere to pick up or deliver one of its packages, so there are no pointless trips; (iii) a package is loaded before it is unloaded; (iv) moving between places is done cell by cell, and moving one cell means first turning to face it (with at most two turns) and then going forward. Point (i) is a real restriction: there may be instances in which a transfer between trucks gives a cheaper plan, and this hierarchy cannot find it.
