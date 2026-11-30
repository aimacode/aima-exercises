Values are from the pursuer's point of view (MAX, the $\triangle$ nodes), and are minus the number of moves made when the players meet. A node $XY$ has the pursuer on $X$ and the evader on $Y$.

**a.** The terminal nodes are:
- $cc$ (below $cd$): the evader moves onto the pursuer after $2$ moves, value $-2$;
- $dd$ below $de$ and $dd$ below $df$: the players meet after $4$ moves (P: $b\to c$, E: $d \to e$, P: $c \to d$, E: $e \to d$), value $-4$.

**b.** Working upwards:
- $de = -4$ and $df = -4$ (the evader has only one move);
- $ce \ge -4$ and $cf \ge -4$ (MAX nodes with one known child $-4$ and one "?");
- $cd = \min(ce, cf, -2)$, so $-4 \le cd \le -2$;
- $ae$, $af$, $ac$ and $ad$: "?" (nothing is known below them);
- $bd = \max(cd, ad) \ge -4$.

**c.** Each "?" is a move of the pursuer:
- below $ce$: P moves $c \to b$, node $be$;
- below $cf$: node $bf$;
- below $ae$: P moves $a \to b$, node $be$;
- below $af$: node $bf$;
- below $ac$: node $bc$.

**d.** The distance between the players decreases by at most $1$ per move, so from a node where they are $\delta$ edges apart at least $\delta$ more moves are needed. A node reached after $m$ moves, with the players at distance $\delta$, therefore has value at most $-(m+\delta)$:
- $be$ below $ce$: $m=3$, $\delta = 3$ ($b$-$c$-$d$-$e$), value $\le -6$;
- $bf$ below $cf$: $m=3$, $\delta=3$, value $\le -6$;
- $be$ below $ae$: $m=3$, $\delta=3$, value $\le -6$;
- $bf$ below $af$: $m=3$, $\delta=3$, value $\le -6$;
- $bc$ below $ac$: $m=3$, $\delta=1$, value $\le -4$.

These bounds propagate: $ae \le -6$ and $af \le -6$ (one child each), $ac \le -4$.

**e.** Evaluating from left to right:
- at $ce$ the child $de=-4$ is known and $be \le -6 < -4$, so $ce=-4$ and $be$ need not be expanded (circled); likewise at $cf$, $bf$ is circled and $cf=-4$;
- hence $cd = \min(-4,-4,-2) = -4$ and the root has $\alpha = -4$;
- at $ad$, the first child $ae$ has the single child $be \le -6$, which needs no expansion either (circled), so $ae \le -6$ and therefore $ad \le -6 < -4$: the remaining children $af$ and $ac$ are pruned, and the "?" below them are crossed out.

The root value is $-4$ and the pursuer's best move is $b \to c$.

**f.** On a finite tree the pursuer always wins (the evader is always caught). Take the pursuer's current node $p$ as the root: the evader is in the subtree of one child $c$ of $p$, and the pursuer moves to $c$. The evader can never get past the pursuer, since in a tree the only way out of the subtree of $c$ goes through $c$ itself, where the pursuer stands; so after each of the pursuer's moves the evader is confined to a subtree that is strictly smaller than before. Since the tree is finite, the evader is caught after at most as many pursuer moves as the depth of the tree (as seen from the pursuer's initial node). On graphs with cycles this fails: on a cycle of length at least $4$ the evader can run around forever.
