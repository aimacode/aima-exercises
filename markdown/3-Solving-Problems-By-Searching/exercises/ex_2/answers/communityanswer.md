Each formulation gives states, initial state, actions, transition model, goal test and path cost.

**a.** Boxes are numbered $1,\dots,6$; box $i$ ($i<6$) contains key $i+1$, box 6 the banana.

- *States:* $(O, K, b)$, where $O \subseteq \{1,\dots,6\}$ is the set of open boxes, $K$ the set of keys held, $b \in \{true, false\}$ whether the banana is held.
- *Initial state:* $(\emptyset, \{1\}, false)$.
- *Actions:* $Open(i)$, applicable if $i \notin O$ and $i \in K$; $Take(i)$, applicable if $i \in O$ and the content of box $i$ has not been taken yet.
- *Transition model:* $Open(i)$ adds $i$ to $O$; $Take(i)$ adds key $i+1$ to $K$ if $i<6$, and sets $b = true$ if $i = 6$.
- *Goal test:* $b = true$. *Path cost:* 1 per action.

Only 13 states are reachable, and the unique solution is $Open(1), Take(1), Open(2), \dots, Open(6), Take(6)$, of cost 12.

**b.**

- *States:* strings over $\{A, B, C, E\}$.
- *Initial state:* $ABABAECCEC$.
- *Actions:* $Rewrite(k, r)$: apply rewrite rule $r$ at position $k$ of the string, where the rules are $AC \to E$, $AB \to BC$, $BB \to E$, and $Ex \to x$ for $x \in \{A, B, C, E\}$; the action is applicable if the left side of $r$ occurs at position $k$.
- *Transition model:* replace that occurrence by the right side.
- *Goal test:* the string is $E$. *Path cost:* 1 per rewrite.

I apply the equalities left to right only: used right to left they make strings longer and the state space infinite, which a search algorithm would then have to handle with care (e.g., by bounding the length). With rules used left to right no rule makes a string longer, so the space is finite (58 strings are reachable from $ABABAECCEC$).

For this particular initial string the goal is not reachable, even if the equalities are used in both directions. Map $A \mapsto a$, $B \mapsto b$, $C \mapsto a^{-1}$, $E \mapsto 1$ into the infinite dihedral group, where $b^2 = 1$ and $bab = a^{-1}$; every equality holds there ($a a^{-1} = 1$, $ab = ba^{-1}$, $b^2 = 1$, $1x = x$), so every rewrite preserves the image of the string. The image of $ABABAECCEC$ is $abab\,a\,a^{-1}a^{-1}a^{-1} = (ab)^2 a^{-2} = a^{-2} \ne 1$, while the image of $E$ is $1$. A complete search algorithm would report failure after exploring the 58 reachable strings. (The example $ABBC \to AEC \to AC \to E$ of the question does work.)

**c.** The grid has squares $(i, j)$, $1 \le i, j \le n$; the set $F$ of floor squares (not pits) is part of the problem definition.

- *States:* $(p, P)$, where $p \in F$ is the agent's square and $P \subseteq F$ the set of painted squares.
- *Initial state:* $(p_0, \emptyset)$.
- *Actions:* $Paint$, applicable if $p \notin P$; $Move(d)$ for $d \in \{N, S, E, W\}$, applicable if the adjacent square $q$ in direction $d$ is in $F$ and $q \notin P$.
- *Transition model:* $Paint$ adds $p$ to $P$; $Move(d)$ sets $p = q$.
- *Goal test:* $P = F$. *Path cost:* 1 per action.

Since a painted square can no longer be entered, the squares must be painted in an order that keeps the unpainted ones reachable, e.g., the leaves of a spanning tree of $F$ rooted at $p_0$ first and $p_0$ last (removing a leaf leaves the rest of the tree connected, and the agent walks to the next leaf through unpainted squares); hence an instance has a solution if and only if $F$ is connected. A solution paints $|F|$ squares and enters each square but $p_0$ at least once, and therefore costs at least $2|F| - 1$, with equality when the squares are painted along a Hamiltonian path of $F$ starting at $p_0$.

**d.** Stacks are indexed by $(r, c)$ with $1 \le r, c \le 13$.

- *States:* the heights $h_{r,c} \in \{0, \dots, 5\}$ of the 169 stacks, plus the crane position $x$ (a stack position or the dock $D$).
- *Initial state:* all $h_{r,c} = 5$, crane at the dock.
- *Actions:* $Unload(r, c)$, applicable if $h_{r,c} > 0$: the crane moves above stack $(r, c)$, picks up its top container and puts it on the dock.
- *Transition model:* $h_{r,c}$ decreases by 1, and the crane ends at the dock.
- *Goal test:* all $h_{r,c} = 0$. *Path cost:* the distance traveled by the crane, $2\,d(D, (r, c))$ for each unload.

With this cost every solution has the same cost (each container must be carried once from its stack to the dock), and there are 845 unload actions in any solution; the order matters only if the cost model is richer, e.g., if the crane does not return to the dock after each container, or if the ship's balance must be kept. If every action costs 1, the crane position can be dropped from the state.
