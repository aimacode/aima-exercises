**a.** With $Value(v,x)$ meaning that variable $v$ holds value $x$, the assignment $v \leftarrow w$ is

$$\begin{array}{l}
Action(Assign(v,w,x,y), \\
\quad \text{PRECOND: } Value(v,x) \land Value(w,y), \\
\quad \text{EFFECT: } \lnot Value(v,x) \land Value(v,y))
\end{array}$$

The negative effect $\lnot Value(v,x)$ models the overwriting of the old value: after the action $x$ is no longer stored in $v$ (and is lost unless another variable holds it).

**b.** Let the initial state be $Value(A,a) \land Value(B,b)$ and the goal $Value(A,b) \land Value(B,a)$. With only $A$ and $B$ there is no plan: whichever variable is assigned first loses its value, which is stored nowhere else. Object creation is modelled by an action that introduces a new variable, e.g.,

$$Action(New(t),\ \text{PRECOND: } Unused(t),\ \text{EFFECT: } \lnot Unused(t) \land Value(t,Undefined))$$

where the problem supplies a pool of constants $T_1, T_2, \ldots$ with $Unused(T_i)$ (in a planner with real object creation, $t$ is a fresh constant). Working backward from the goal, the planner needs $Value(B,a)$, achieved by $Assign(B,w,b,a)$ with $Value(w,a)$; $w$ cannot be $A$, because $Value(A,b)$ is achieved by $Assign(A,B,a,b)$, which deletes $Value(A,a)$ and must precede the overwriting of $B$. So $w$ must be a new variable $T$ that receives $a$ before $A$ is overwritten, and the plan is

$$[New(T),\; Assign(T,A,Undefined,a),\; Assign(A,B,a,b),\; Assign(B,T,b,a)],$$

i.e., `T = A; A = B; B = T`.
