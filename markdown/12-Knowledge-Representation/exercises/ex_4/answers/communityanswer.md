We use the situation calculus, with the ontology of situations, actions, integers (screen coordinates) and windows, plus the three constants for the states of a window. The screen has $x$ growing to the right and $y$ growing upward, so that the top edge of a window has a larger $y$ than its bottom edge.

Language:

- $S_0$ (constant): the initial situation; $\mathit{Result}(a, s)$: the situation after doing action $a$ in situation $s$; $\mathit{Poss}(a, s)$: $a$ can be done in $s$ (all symbols of the text).
- $\mathit{Minimized}$, $\mathit{Displayed}$, $\mathit{Nonexistent}$ (constants): the three possible states of a window; $\mathit{State}(w, st, s)$: window $w$ is in state $st$ in situation $s$; we abbreviate $\mathit{State}(w, \mathit{Displayed}, s)$ as $\mathit{IsDisplayed}(w, s)$.
- $\mathit{Active}(w, s)$: $w$ is the active window in $s$ (at most one window is active).
- $\mathit{Left}(w, s)$, $\mathit{Right}(w, s)$, $\mathit{Bottom}(w, s)$, $\mathit{Top}(w, s)$ (functions to integers): the coordinates of the edges of $w$ in $s$; $L_0, R_0, B_0, T_0$ (constants): the default position of a new window.
- $\mathit{InFront}(w_1, w_2, s)$: $w_1$ and $w_2$ are both displayed in $s$ and $w_1$ is in front of $w_2$ (a strict total order on the displayed windows, which matters only where they overlap).
- Actions: $\mathit{Create}(w)$, $\mathit{Destroy}(w)$, $\mathit{Minimize}(w)$, $\mathit{Restore}(w)$ (from minimized to displayed), $\mathit{BringToFront}(w)$, $\mathit{Move}(w, dx, dy)$, $\mathit{Resize}(w, l, r, b, t)$ (new edges).

Each window is in exactly one state in every situation, and every window is nonexistent in $S_0$ unless stated otherwise. Possibility axioms:

$$
\begin{aligned}
&\mathit{Poss}(\mathit{Create}(w), s) \Leftrightarrow \mathit{State}(w, \mathit{Nonexistent}, s), \qquad \mathit{Poss}(\mathit{Destroy}(w), s) \Leftrightarrow \lnot\mathit{State}(w, \mathit{Nonexistent}, s),\\
&\mathit{Poss}(\mathit{Restore}(w), s) \Leftrightarrow \mathit{State}(w, \mathit{Minimized}, s),\\
&\mathit{Poss}(a, s) \Leftrightarrow \mathit{IsDisplayed}(w, s) \ \text{ for } a \in \lbrace \mathit{Minimize}(w), \mathit{BringToFront}(w), \mathit{Move}(w,dx,dy) \rbrace,\\
&\mathit{Poss}(\mathit{Resize}(w,l,r,b,t), s) \Leftrightarrow \mathit{IsDisplayed}(w, s) \land l < r \land b < t .
\end{aligned}
$$

Successor-state axioms (each assumes $\mathit{Poss}(a, s)$); we write $\mathit{ToFront}(a, w)$ for $a = \mathit{Create}(w) \lor a = \mathit{Restore}(w) \lor a = \mathit{BringToFront}(w)$, the actions that put $w$ in front of all the others and make it active:

$$
\begin{aligned}
\mathit{IsDisplayed}(w, \mathit{Result}(a,s)) \Leftrightarrow\ & a = \mathit{Create}(w) \lor a = \mathit{Restore}(w) \lor \bigl(\mathit{IsDisplayed}(w,s) \land a \ne \mathit{Minimize}(w) \land a \ne \mathit{Destroy}(w)\bigr),\\
\mathit{State}(w, \mathit{Minimized}, \mathit{Result}(a,s)) \Leftrightarrow\ & a = \mathit{Minimize}(w) \lor \bigl(\mathit{State}(w, \mathit{Minimized}, s) \land a \ne \mathit{Restore}(w) \land a \ne \mathit{Destroy}(w)\bigr),\\
\mathit{State}(w, \mathit{Nonexistent}, \mathit{Result}(a,s)) \Leftrightarrow\ & a = \mathit{Destroy}(w) \lor \bigl(\mathit{State}(w, \mathit{Nonexistent}, s) \land a \ne \mathit{Create}(w)\bigr),\\
\mathit{Active}(w, \mathit{Result}(a,s)) \Leftrightarrow\ & \mathit{ToFront}(a, w) \lor \bigl(\mathit{Active}(w,s) \land \lnot\exists\,w'\ (w' \ne w \land \mathit{ToFront}(a, w')) \land a \ne \mathit{Minimize}(w) \land a \ne \mathit{Destroy}(w)\bigr),\\
\mathit{InFront}(w_1, w_2, \mathit{Result}(a,s)) \Leftrightarrow\ & w_1 \ne w_2 \land \mathit{IsDisplayed}(w_1, \mathit{Result}(a,s)) \land \mathit{IsDisplayed}(w_2, \mathit{Result}(a,s))\\
& \land \bigl(\mathit{ToFront}(a, w_1) \lor (\mathit{InFront}(w_1, w_2, s) \land \lnot\mathit{ToFront}(a, w_2))\bigr),\\
\mathit{Left}(w, \mathit{Result}(a,s)) = x \Leftrightarrow\ & (a = \mathit{Create}(w) \land x = L_0) \lor \exists\,dx, dy\ \bigl(a = \mathit{Move}(w,dx,dy) \land x = \mathit{Left}(w,s) + dx\bigr)\\
& \lor \exists\,r,b,t\ a = \mathit{Resize}(w,x,r,b,t)\\
& \lor \bigl(x = \mathit{Left}(w,s) \land a \ne \mathit{Create}(w) \land \lnot\exists\,dx,dy,l,r,b,t\ (a = \mathit{Move}(w,dx,dy) \lor a = \mathit{Resize}(w,l,r,b,t))\bigr),
\end{aligned}
$$

and similarly for $\mathit{Right}$ (with $R_0$, $+dx$ and the second argument of $\mathit{Resize}$), $\mathit{Bottom}$ (with $B_0$, $+dy$ and the third) and $\mathit{Top}$ (with $T_0$, $+dy$ and the fourth). When the active window is minimized or destroyed no window becomes active (a real interface would activate the frontmost remaining window, which can be added to the axiom for $\mathit{Active}$). Two useful defined predicates are

$$
\mathit{Overlap}(w_1, w_2, s) \Leftrightarrow \mathit{Left}(w_1,s) < \mathit{Right}(w_2,s) \land \mathit{Left}(w_2,s) < \mathit{Right}(w_1,s) \land \mathit{Bottom}(w_1,s) < \mathit{Top}(w_2,s) \land \mathit{Bottom}(w_2,s) < \mathit{Top}(w_1,s),
$$

$$
\mathit{Behind}(w_1, w_2, s) \Leftrightarrow \mathit{InFront}(w_2, w_1, s) \land \mathit{Overlap}(w_1, w_2, s).
$$
