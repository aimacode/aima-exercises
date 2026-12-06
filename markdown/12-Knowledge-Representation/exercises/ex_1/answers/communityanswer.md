I use situation calculus, with situations $S_0$ and $Result(a,s)$.

**Objects and vocabulary.**

- Squares: nine constants $Q_{11},\ldots,Q_{33}$ ($Q_{ij}$ is row $i$, column $j$), with $Square(q) \Leftrightarrow q = Q_{11} \lor q = Q_{12} \lor \cdots \lor q = Q_{33}$ and unique-names axioms $Q_{11} \neq Q_{12}$, etc.
- Players $PX$ and $PO$, marks $X$, $O$ and $Blank$, all distinct; $Player(p) \Leftrightarrow p = PX \lor p = PO$; $MarkOf(PX) = X$, $MarkOf(PO) = O$; $Opponent(PX) = PO$, $Opponent(PO) = PX$.
- Fluents: $Mark(q,m,s)$ (square $q$ carries mark $m$ in $s$) and $ToMove(p,s)$.
- Actions: $Place(p,q)$, player $p$ puts its mark on square $q$.
- Lines: $Line(q_1,q_2,q_3)$ for the 8 winning lines, i.e., the 3 rows $Line(Q_{11},Q_{12},Q_{13}),\ldots$, the 3 columns $Line(Q_{11},Q_{21},Q_{31}),\ldots$ and the 2 diagonals $Line(Q_{11},Q_{22},Q_{33})$, $Line(Q_{13},Q_{22},Q_{31})$; no other triple is a line.

**Initial situation.** $\forall\,q\;\; Square(q) \Rightarrow Mark(q,Blank,S_0)$, and $ToMove(PX,S_0) \land \lnot ToMove(PO,S_0)$.

**Actions.**

$$Poss(Place(p,q),s) \Leftrightarrow ToMove(p,s) \land Mark(q,Blank,s) \land \lnot Terminal(s)$$

$$Mark(q,m,Result(a,s)) \Leftrightarrow \big(\exists\,p\;\, a = Place(p,q) \land m = MarkOf(p)\big) \lor \big(Mark(q,m,s) \land \lnot\exists\,p\;\, a = Place(p,q)\big)$$

$$ToMove(p,Result(a,s)) \Leftrightarrow ToMove(Opponent(p),s)$$

(the last two hold whenever $Poss(a,s)$).

**Winning, losing and drawing.**

$$Wins(p,s) \Leftrightarrow \exists\,q_1,q_2,q_3\;\; Line(q_1,q_2,q_3) \land Mark(q_1,MarkOf(p),s) \land Mark(q_2,MarkOf(p),s) \land Mark(q_3,MarkOf(p),s)$$

$$Full(s) \Leftrightarrow \forall\,q\;\; Square(q) \Rightarrow \lnot Mark(q,Blank,s)$$

$$Terminal(s) \Leftrightarrow Wins(PX,s) \lor Wins(PO,s) \lor Full(s)$$

$$Loses(p,s) \Leftrightarrow Wins(Opponent(p),s) \qquad Draw(s) \Leftrightarrow Full(s) \land \lnot Wins(PX,s) \land \lnot Wins(PO,s)$$

**Forced win and forced draw.** Player $p$ can force a win from $s$ if it has already won, or it is its turn and some legal move leads to a forced win, or it is the opponent's turn and every legal move of the opponent leads to a forced win:

$$\begin{array}{rl}
ForcedWin(p,s) \Leftrightarrow & Wins(p,s) \\
\lor & \lnot Terminal(s) \land ToMove(p,s) \land \exists\,q\;\, Poss(Place(p,q),s) \land ForcedWin(p,Result(Place(p,q),s)) \\
\lor & \lnot Terminal(s) \land ToMove(Opponent(p),s) \land \forall\,q\;\, Poss(Place(Opponent(p),q),s) \Rightarrow ForcedWin(p,Result(Place(Opponent(p),q),s))
\end{array}$$

$ForcedDraw(p,s)$, meaning that $p$ can at least force a draw, is defined in the same way with base case $Wins(p,s) \lor Draw(s)$. The recursion is well founded because every move fills a square, so a game lasts at most 9 moves. (As is well known, $ForcedDraw(PX,S_0) \land ForcedDraw(PO,S_0)$ holds, while neither player has a forced win.)
