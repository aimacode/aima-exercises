The chapter defines, for a set of categories $s$ and a category $c$, $Disjoint(s)$ (no two members share an element), $ExhaustiveDecomposition(s,c)$ (every element of $c$ is in some member of $s$) and $Partition(s,c) \Leftrightarrow Disjoint(s) \land ExhaustiveDecomposition(s,c)$. The analogues replace membership by $PartOf$, which is reflexive and transitive. Write $Overlap(x,y) \Leftrightarrow \exists\,z\;\, PartOf(z,x) \land PartOf(z,y)$.

**a.** $s$ is an exhaustive part decomposition of $w$ if all members of $s$ are parts of $w$ and nothing in $w$ is left out, i.e., every part of $w$ overlaps some member of $s$:

$$ExhaustivePartDecomposition(s,w) \Leftrightarrow \big(\forall\,p\;\, p \in s \Rightarrow PartOf(p,w)\big) \land \big(\forall\,q\;\, PartOf(q,w) \Rightarrow \exists\,p\;\, p \in s \land Overlap(q,p)\big)$$

**b.**

$$PartPartition(s,w) \Leftrightarrow PartwiseDisjoint(s) \land ExhaustivePartDecomposition(s,w)$$

**c.**

$$PartwiseDisjoint(s) \Leftrightarrow \forall\,p_1,p_2\;\; p_1 \in s \land p_2 \in s \land p_1 \neq p_2 \Rightarrow \lnot Overlap(p_1,p_2)$$

**Does $PartPartition(s, BunchOf(s))$ hold?** Not in general. $BunchOf(s)$ is the smallest object having every member of $s$ as a part, so $ExhaustivePartDecomposition(s,BunchOf(s))$ does hold: every member is a part of it by definition, and, reading $BunchOf(s)$ as the mereological sum of its members (the usual intended meaning of "smallest object"), a part of it overlapping no member could be removed leaving a smaller object that still contains all the members, contradicting minimality. But nothing forces the members to be disjoint. Counterexample: $s = \{Arm, Hand\}$ with $PartOf(Hand,Arm)$; $BunchOf(s) = Arm$, and $Hand$ and $Arm$ overlap (they share $Hand$), so $PartwiseDisjoint(s)$ is false.

A sufficient condition is that the members of $s$ are pairwise disjoint:

$$PartwiseDisjoint(s) \Rightarrow PartPartition(s,BunchOf(s)),$$

which follows directly from the definition of $PartPartition$ and the exhaustiveness shown above.
