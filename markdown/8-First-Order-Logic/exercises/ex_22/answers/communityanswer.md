I use $\mathit{At}(\mathit{Wumpus}, l)$ for the (fixed) location $l$ of the wumpus, the predicate $\mathit{Adjacent}$ of the chapter, $\mathit{Square}(l)$ for the squares of the cave, $\mathit{Smelly}(l)$ for "there is a stench in $l$", and $\mathit{At}(\mathit{Agent}, l, t)$ and $\mathit{Percept}([s, b, g, u, c], t)$ as in the chapter.

1. There is a wumpus, and it is in a square of the cave other than $[1,1]$:

   $$\exists\,l\ \ \mathit{At}(\mathit{Wumpus}, l), \qquad \forall\,l\ \ \mathit{At}(\mathit{Wumpus}, l) \Rightarrow \mathit{Square}(l) \land l \ne [1,1].$$

2. There is only one wumpus, i.e., it is in at most one square:

   $$\forall\,l_1, l_2\ \ \mathit{At}(\mathit{Wumpus}, l_1) \land \mathit{At}(\mathit{Wumpus}, l_2) \Rightarrow l_1 = l_2 .$$

3. A square is smelly if and only if the wumpus is in an adjacent square (or in the square itself, which matters only for the percept received when entering it):

   $$\forall\,s\ \ \mathit{Smelly}(s) \Leftrightarrow \exists\,l\ \ \mathit{At}(\mathit{Wumpus}, l) \land (l = s \lor \mathit{Adjacent}(l, s)).$$

4. The stench percept tells whether the agent's square is smelly:

   $$\forall\,s, b, g, u, c, l, t\ \ \mathit{Percept}([s,b,g,u,c],t) \land \mathit{At}(\mathit{Agent},l,t) \Rightarrow \bigl(\mathit{Smelly}(l) \Leftrightarrow s = \mathit{Stench}\bigr).$$

5. A square in which the agent is alive does not contain a live wumpus:

   $$\forall\,l, t\ \ \mathit{At}(\mathit{Agent}, l, t) \land \mathit{Alive}(\mathit{Agent}, t) \Rightarrow \lnot\bigl(\mathit{At}(\mathit{Wumpus}, l) \land \mathit{Alive}(\mathit{Wumpus}, t)\bigr).$$

The wumpus never moves, which is why $\mathit{At}(\mathit{Wumpus}, l)$ has no time argument. The biconditional in 3 allows the agent to locate the wumpus: a square without stench excludes the wumpus from all its neighbors, and axiom 2 turns the knowledge that only one of the candidate squares is left into the knowledge of where the wumpus is.
