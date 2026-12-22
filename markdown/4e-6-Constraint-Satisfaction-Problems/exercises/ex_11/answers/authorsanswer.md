The straightforward solution is to have variables $S_0,\ldots,S_T$ for the state at each time step, with the domain of each being the set of states $s$; and variables $A_0,\ldots,A_{T-1}$ for the action to be taken at each time step, with the domain of each being $A$. The constraints are

- $S_0 = s_0$;

- $S_T \in G$;

- For $t$ from $0$ to $T-1$, $S_{t+1} = Result(S_t,A_t)$.

This would always find a solution of $T$ steps if there is one; if there are shorter solutions it would pad them out with $NoOp$ actions. Alternatively, you could specify the goal as $(S_0 \in G) \lor (S_1 \in G) \lor \cdots \lor (S_T \in G)$, or you could run the CSP solver multiple times for successive values of $T$ starting from 0.
