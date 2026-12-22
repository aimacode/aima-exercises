A plausible language might contain the following primitives:

**Temporal Predicates:**

> $Poss(a,s)$ &ndash; Predicate: Action $a$ is possible in situation $s$. As in the situation calculus.
>
> $Result(a,s)$ &ndash; Function from action $a$ and situation $s$ to situation. As in the situation calculus.

**Arithmetic:** $x \lt y$, $x \leq y$, $x+y$, 0.

**Window State:**

> $Minimized(w,s)$, $Displayed(w,s)$, $Nonexistent(w,s)$, $Active(w,s)$ &ndash; Predicates. In all these $w$ is a window and $s$ is a situation. ("$Displayed(w,s)$" means existent and non-minimized; it includes the case where all of $w$ is actually occluded by other windows.)

**Window Position:**

> $RightEdge(w,s)$, $LeftEdge(w,s)$, $TopEdge(w,s)$, $BottomEdge(w,s)$: Functions from a window $w$ and situation $s$ to a coordinate.
>
> $ScreenWidth, ScreenHeight$: Constants.

**Window Order:**

> $InFront(w1,w2,s)$: Predicate. Window $w1$ is in front of window $w2$ in situation $s$.

**Actions:**

> $Minimize(w)$, $MakeVisible(w)$, $Destroy(w)$, $BringToFront(w)$ &ndash; Functions from a window $w$ to an action.
>
> $Move(w,dx,dy)$ &ndash; Move window $w$ by $dx$ to the left and $dy$ upward. (Quantities $dx$ and $dy$ may be negative.)
>
> $Resize(w,dxl,dxr,dyb,dyt)$ &ndash; Resize window $w$ by $dxl$ on the left, $dxr$ on the right, $dyb$ on bottom, and $dyt$ on top.
