**a.** States are $(s_A, s_B)$; $A$ moves at the even depths. Terminal states are in square brackets with their value, loop states in double brackets with "?".

```
(1,4)                       A to move
 └─ (2,4)                   B to move   (B on 4 can only go to 3)
     └─ (2,3)               A to move
         ├─ [(4,3)] +1          A jumps over B and reaches 4
         └─ (1,3)           B to move
             ├─ (1,2)       A to move
             │   └─ (3,2)   B to move   (A on 1 must jump over B)
             │       ├─ [(3,1)] -1      B reaches 1
             │       └─ (3,4)   A to move   (B jumps over A)
             │           └─ [[(2,4)]] ?  (A on 3 can only go back to 2)
             └─ [[(1,4)]] ?
```

**b.** Backed-up values, bottom up:
- $(3,4)$: its only child is the loop state $(2,4)$, value ?;
- $(3,2)$, B to move: $\min(-1, ?) = -1$, since $-1$ is the lowest possible value whatever "?" turns out to be;
- $(1,2)$: $-1$ (one child);
- $(1,3)$, B to move: $\min(-1, ?) = -1$;
- $(2,3)$, A to move: $\max(+1, -1) = +1$;
- $(2,4) = +1$ and $(1,4) = +1$.

The "?" were handled with the rules $\max(+1, ?) = +1$ and $\min(-1, ?) = -1$: when one child already has the best possible value for the player to move, the unknown value of the other child cannot matter. Here every "?" is resolved this way, so the root is $+1$: $A$ wins by moving to $2$ and then jumping over $B$.

**c.** Standard minimax is a depth-first search that recurses until it reaches terminal states. In this game the states repeat (e.g. $(1,4) \to (2,4) \to (2,3) \to (1,3) \to (1,4)$), so the recursion goes around the loop forever and never returns.

A fix, following (b): pass the current path to the recursive calls; when a state already on the path is reached, return the special value "?" instead of recursing. Extend $\max$ and $\min$ to "?": $\max(+1, ?) = +1$, $\min(-1, ?) = -1$, and otherwise a "?" child makes the result "?" unless it can be shown irrelevant (e.g. $\max(x, ?)$ with $x$ the largest possible utility).

This does not give optimal decisions for all games with loops. When the "?" cannot be resolved (e.g. a node with children $-1$ and "?" for MAX), the algorithm cannot tell whether looping is good or bad; the right answer depends on what an infinite play is worth (a draw, say $0$, would make "?" better than $-1$) and on the fact that a repeated state need not have the same value along different paths in the algorithm's bookkeeping. Games with cycles in general need a fixed-point computation over the whole state graph (retrograde analysis, or value iteration), which assigns each state the value it has under optimal play and labels the states from which neither player can force a result as draws.

**d.** Let $d = s_B - s_A$ be the distance between the tokens before they have passed each other; a forward move decreases $d$ by $1$ and a backward move increases it by $1$, so each move changes the parity of $d$. Initially $d = n-1$ and $A$ is to move.

*$n$ even, $A$ wins.* $A$'s strategy is to move forward every time (jumping when $B$ is adjacent). At $A$'s turns $d$ is odd (initially $n-1$ is odd, and two moves preserve the parity), so at $B$'s turns $d$ is even and at least $2$ (if $d \ge 3$, $A$'s forward move leaves $d-1 \ge 2$; if $d=1$, $A$ jumps and the tokens have passed each other): $B$ is never adjacent to $A$ on its turn and can never jump over $A$. $A$ can always move forward: if $d \ge 3$ the next square is free; if $d = 1$, $B$ has just arrived on $s_A+1$ from $s_A+2$ (it cannot have come from $s_A$), so $s_A+2$ is free and $A$ jumps. Since $A$ advances every turn the game cannot last forever, and $B$, who cannot get past $A$, cannot reach square $1$ first unless it wins the race after $A$'s jump. Suppose $A$ jumps at its $(k+1)$-th move, from $s_A = k+1$ over $B$ at $k+2$; $B$ has made $k$ moves, so $k+2 \ge n-k$, i.e., $k \ge (n-2)/2$. After the jump $A$ is on $k+3$ and needs $n-k-3$ more moves, while $B$ needs $k+1$ moves and moves first; $A$ arrives first iff $n-k-3 \le k$, i.e., $k \ge (n-3)/2$, which holds. So $A$ wins.

*$n$ odd, $B$ wins.* Now $d = n-1$ is even at $A$'s first turn, and $B$ uses the same strategy: always move forward (towards $1$). By the same parity argument $d$ is even and at least $2$ at $A$'s turns, so $A$ can never jump over $B$, while $B$ can always advance, jumping when $d=1$ on its turn (the square behind $A$ is free, because $A$ has just come from it). If $B$ jumps at its $(k+1)$-th move over $A$ on $s_A = n-k-1$, then $A$ has made $k+1$ moves, so $n-k-1 \le k+2$, i.e., $k \ge (n-3)/2$. After the jump $B$ is on $n-k-2$ and needs $n-k-3$ moves, $A$ needs $n - s_A = k+1$ moves and moves first; $B$ arrives first iff $n-k-3 \le k$, which holds. So $A$ loses.

(For $n=3$: $A$ must move to $2$ and $B$ jumps to $1$. For $n=4$ this is the line found in (b). An exhaustive retrograde analysis for $n = 3, \ldots, 11$ gives the same alternation.)
