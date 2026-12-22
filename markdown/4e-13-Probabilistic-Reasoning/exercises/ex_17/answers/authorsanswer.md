**a.** &emsp;(i) Given B, E is guaranteed to be independent of A, D, G.

&emsp;(ii) Given B and F, G is guaranteed to be independent of A.

**b.**

- **State Space:** $(n,d)$ where $n$ is a node and $d \in \{\textrm{in,out,either} \}$.
- **Initial State:** $(X,\textrm{either})$.
- **Successor Function:** The successor function extends the current state using active triples (from the Bayes' ball algorithm). Every node and edge direction that can be appended to the current state to yield a valid active triple in the graph is returned. The direction 'either' can be interpreted as either 'in' or 'out' for extension using an active triple.
- **Goal Test:** the state is $(Y,\textrm{in})$ or $(Y,\textrm{out})$.

**c.** The length of the shortest path from the node $n$ in the current state to $Y$, where edge direction is ignored.
