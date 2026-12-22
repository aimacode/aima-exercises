This is a fairly straightforward exercise that can be done in direct analogy to the corresponding definitions for sets.

**a.** $ExhaustivePartDecomposition$ holds between a set of parts and a whole, saying that every member of the set is a part of the whole and that anything that is a part of the whole must overlap (share a part with) one of the set of parts.

$$\begin{array}{lll} \forall\,s,w\; ExhaustivePartDecomposition(s,w) \Leftrightarrow \\ \ \qquad (\forall\,p_2\; p_2 \in s \Rightarrow PartOf(p_2,w)) \\ \ \qquad {}\land (\forall\,p\; PartOf(p,w) \Rightarrow \exists\,p_2,p_3\; p_2 \in s \land PartOf(p_3,p) \land PartOf(p_3,p_2)) \end{array}$$

**b.** $PartPartition$ holds between a set of parts and a whole when the set is disjoint and is an exhaustive decomposition.

$$\begin{array}{lll} \forall\,s,w\; PartPartition(s,w) \Leftrightarrow \\ \qquad PartwiseDisjoint(s) \land ExhaustivePartDecomposition(s,w) \end{array}$$

**c.** A set of parts is $PartwiseDisjoint$ if when you take any two parts from the set, there is nothing that is a part of both parts.

$$\begin{array}{lll} \forall\,s\; PartwiseDisjoint(s) \Leftrightarrow \\ \; \forall\,p_1,p_2\; p_1 \in s \land p_2 \in s \land p_1 \neq p_2 \Rightarrow \lnot\exists p_3\; PartOf(p_3,p_1) \land PartOf(p_3,p_2) \end{array}$$

It is *not* the case that $\mathit{PartPartition}(s,\mathit{BunchOf}(s))$ for any $s$. A set $s$ may consist of physically overlapping objects, such as a hand and the fingers of the hand. In that case, $\mathit{BunchOf}(s)$ is equal to the hand, but $s$ is not a partition of it. We need to ensure that the elements of $s$ are partwise disjoint:

$$\forall\,s\; PartwiseDisjoint(s) \Rightarrow \mathit{PartPartition}(s,\mathit{BunchOf}(s))\ .$$
