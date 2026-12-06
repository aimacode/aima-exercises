I use the event calculus of the chapter, with $\mathit{Happens}(e, t_1, t_2)$, $\mathit{Initiates}(e, f, t)$, $\mathit{Terminates}(e, f, t)$ and $T(f, t_1, t_2)$; the events are the actions of the agent, $\mathit{Forward}$, $\mathit{TurnLeft}$, $\mathit{TurnRight}$, $\mathit{Grab}$, $\mathit{Shoot}$ and $\mathit{Climb}$, each happening between $t$ and $t+1$, and the fluents are $\mathit{At}(\mathit{Agent}, s)$, $\mathit{Facing}(\mathit{Agent}, d)$, $\mathit{HaveArrow}$, $\mathit{Holding}(\mathit{Gold})$, $\mathit{Alive}(\mathit{Wumpus})$ and $\mathit{OutOfCave}$. The static facts are the squares and walls ($\mathit{Square}(s)$), the function $\mathit{Ahead}(s, d)$ giving the square next to $s$ in direction $d$, the functions $\mathit{Left}(d)$ and $\mathit{Right}(d)$ that rotate a direction, the location of the wumpus $W$ and of the gold $G$, and $\mathit{InLine}(s, d, w)$ (square $w$ lies ahead of $s$ in direction $d$). The axioms below hold for all values of the variables.

Moving forward:

$$
\begin{aligned}
&\mathit{Happens}(\mathit{Forward}, t, t+1) \land T(\mathit{At}(\mathit{Agent}, s), t) \land T(\mathit{Facing}(\mathit{Agent}, d), t) \land \mathit{Square}(\mathit{Ahead}(s,d))\\
&\quad\Rightarrow \mathit{Terminates}(\mathit{Forward}, \mathit{At}(\mathit{Agent}, s), t+1) \land \mathit{Initiates}(\mathit{Forward}, \mathit{At}(\mathit{Agent}, \mathit{Ahead}(s,d)), t+1).
\end{aligned}
$$

(If the square ahead is a wall, nothing changes and the agent perceives a bump.)

Turning:

$$
\begin{aligned}
&\mathit{Happens}(\mathit{TurnLeft}, t, t+1) \land T(\mathit{Facing}(\mathit{Agent}, d), t)\\
&\quad\Rightarrow \mathit{Terminates}(\mathit{TurnLeft}, \mathit{Facing}(\mathit{Agent}, d), t+1) \land \mathit{Initiates}(\mathit{TurnLeft}, \mathit{Facing}(\mathit{Agent}, \mathit{Left}(d)), t+1),
\end{aligned}
$$

and the same for $\mathit{TurnRight}$ with $\mathit{Right}(d)$.

Grabbing:

$$
\mathit{Happens}(\mathit{Grab}, t, t+1) \land T(\mathit{At}(\mathit{Agent}, G), t) \Rightarrow \mathit{Initiates}(\mathit{Grab}, \mathit{Holding}(\mathit{Gold}), t+1).
$$

Shooting:

$$
\begin{aligned}
&\mathit{Happens}(\mathit{Shoot}, t, t+1) \land T(\mathit{HaveArrow}, t) \Rightarrow \mathit{Terminates}(\mathit{Shoot}, \mathit{HaveArrow}, t+1),\\
&\mathit{Happens}(\mathit{Shoot}, t, t+1) \land T(\mathit{HaveArrow}, t) \land T(\mathit{At}(\mathit{Agent}, s), t) \land T(\mathit{Facing}(\mathit{Agent}, d), t) \land \mathit{InLine}(s, d, W)\\
&\quad\Rightarrow \mathit{Terminates}(\mathit{Shoot}, \mathit{Alive}(\mathit{Wumpus}), t+1).
\end{aligned}
$$

Climbing:

$$
\mathit{Happens}(\mathit{Climb}, t, t+1) \land T(\mathit{At}(\mathit{Agent}, [1,1]), t) \Rightarrow \mathit{Terminates}(\mathit{Climb}, \mathit{At}(\mathit{Agent}, [1,1]), t+1) \land \mathit{Initiates}(\mathit{Climb}, \mathit{OutOfCave}, t+1).
$$

The initial state is described by the distinguished event $\mathit{Start}$, which initiates $\mathit{At}(\mathit{Agent}, [1,1])$, $\mathit{Facing}(\mathit{Agent}, \mathit{East})$, $\mathit{HaveArrow}$ and $\mathit{Alive}(\mathit{Wumpus})$ at time 0; the persistence of the fluents between events is given by the general axioms for $T$ of the chapter, which play the role of the frame axioms.
