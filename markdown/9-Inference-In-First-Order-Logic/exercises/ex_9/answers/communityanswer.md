FC starts from $P(A)$ and $Q(B)$. The second rule with $Q(B)$ adds $P(F(B))$, then the first rule with $P(F(B))$ adds $P(B)$. No rule applies to $P(A)$ or $P(B)$ (they do not match $P(F(x))$), so FC stops with the facts $P(A)$, $Q(B)$, $P(F(B))$, $P(B)$.

1. False: nothing produces a $Q$ fact, and $Q(A)$ is not entailed.
2. True, as shown above.
3. True: FC is complete for definite clauses, and here it reaches a fixed point, so any literal it did not derive is not entailed.
4. False: for $P(B)$, BC tries the first clause, with subgoal $P(F(B))$, then again the first clause with subgoal $P(F(F(B)))$, and so on forever, never reaching the second clause; it does not return.
5. False: $P(B)$ is entailed but BC does not return true for it, because depth-first BC can loop on infinite paths and is therefore incomplete.
